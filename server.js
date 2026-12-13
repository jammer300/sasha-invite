// Sasha's birthday invite: tiny dependency-light server (static site + RSVP API + admin API)
const http = require("http");
const fs = require("fs");
const path = require("path");
const crypto = require("crypto");

const PORT = process.env.PORT || 3000;
const ADMIN_KEY = process.env.ADMIN_KEY || "";
const DATABASE_URL = process.env.DATABASE_URL || "";
const PUBLIC = path.join(__dirname, "public");

// ---------- storage: Postgres when DATABASE_URL is set, else a local JSON file (dev only) ----------
let store;
if (DATABASE_URL) {
  const { Pool } = require("pg");
  const pool = new Pool({
    connectionString: DATABASE_URL,
    ssl: /render\.com/.test(DATABASE_URL) ? { rejectUnauthorized: false } : undefined,
    max: 4,
  });
  const ready = pool.query(`
    CREATE TABLE IF NOT EXISTS sasha_rsvp (
      id SERIAL PRIMARY KEY,
      name TEXT NOT NULL,
      name_key TEXT NOT NULL UNIQUE,
      attend TEXT NOT NULL,
      stay TEXT NOT NULL,
      transfer TEXT NOT NULL,
      guests INTEGER NOT NULL DEFAULT 1,
      comment TEXT NOT NULL DEFAULT '',
      created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
      updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
    )`);
  store = {
    async upsert(r) {
      await ready;
      await pool.query(
        `INSERT INTO sasha_rsvp (name,name_key,attend,stay,transfer,guests,comment)
         VALUES ($1,$2,$3,$4,$5,$6,$7)
         ON CONFLICT (name_key) DO UPDATE SET name=$1, attend=$3, stay=$4, transfer=$5, guests=$6, comment=$7, updated_at=now()`,
        [r.name, r.name.toLowerCase(), r.attend, r.stay, r.transfer, r.guests, r.comment]
      );
    },
    async list() {
      await ready;
      const q = await pool.query("SELECT id,name,attend,stay,transfer,guests,comment,created_at,updated_at FROM sasha_rsvp ORDER BY created_at DESC");
      return q.rows;
    },
    async remove(id) {
      await ready;
      await pool.query("DELETE FROM sasha_rsvp WHERE id=$1", [id]);
    },
  };
} else {
  const dir = path.join(__dirname, "data");
  const file = path.join(dir, "rsvp.json");
  fs.mkdirSync(dir, { recursive: true });
  const load = () => (fs.existsSync(file) ? JSON.parse(fs.readFileSync(file, "utf8")) : []);
  const save = (a) => fs.writeFileSync(file, JSON.stringify(a, null, 2));
  store = {
    async upsert(r) {
      const a = load();
      const now = new Date().toISOString();
      const i = a.findIndex((x) => x.name.toLowerCase() === r.name.toLowerCase());
      if (i >= 0) a[i] = { ...a[i], ...r, updated_at: now };
      else a.unshift({ id: Date.now(), ...r, created_at: now, updated_at: now });
      save(a);
    },
    async list() { return load(); },
    async remove(id) { save(load().filter((x) => String(x.id) !== String(id))); },
  };
}

// ---------- helpers ----------
const MIME = { ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".css": "text/css; charset=utf-8", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp", ".svg": "image/svg+xml", ".ico": "image/x-icon", ".txt": "text/plain; charset=utf-8" };
const ATTEND = ["yes", "no", "maybe"];
const TRANSFER = ["both", "there", "back", "none"];

function send(res, code, body, headers = {}) {
  const isObj = typeof body === "object" && !Buffer.isBuffer(body);
  res.writeHead(code, { "Content-Type": isObj ? "application/json; charset=utf-8" : "text/plain; charset=utf-8", "Cache-Control": "no-store", ...headers });
  res.end(isObj ? JSON.stringify(body) : body);
}
function readBody(req, limit = 20000) {
  return new Promise((resolve, reject) => {
    let d = "";
    req.on("data", (c) => { d += c; if (d.length > limit) { reject(new Error("too large")); req.destroy(); } });
    req.on("end", () => resolve(d));
    req.on("error", reject);
  });
}
function isAdmin(req, url) {
  if (!ADMIN_KEY) return false;
  const given = String(req.headers["x-admin-key"] || url.searchParams.get("key") || "");
  const a = crypto.createHash("sha256").update(given).digest();
  const b = crypto.createHash("sha256").update(ADMIN_KEY).digest();
  return crypto.timingSafeEqual(a, b);
}
const hits = new Map();
function limited(ip) {
  const now = Date.now();
  const arr = (hits.get(ip) || []).filter((t) => now - t < 600000);
  arr.push(now);
  hits.set(ip, arr);
  return arr.length > 20;
}
const clean = (s, n) => String(s == null ? "" : s).replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F]/g, "").trim().slice(0, n);

function serveStatic(req, res, url) {
  let p = decodeURIComponent(url.pathname);
  if (p === "/") p = "/index.html";
  if (p === "/admin") p = "/admin.html";
  const full = path.normalize(path.join(PUBLIC, p));
  if (!full.startsWith(PUBLIC) || !fs.existsSync(full) || fs.statSync(full).isDirectory()) return send(res, 404, "Not found");
  const ext = path.extname(full).toLowerCase();
  const headers = { "Content-Type": MIME[ext] || "application/octet-stream", "Cache-Control": ext === ".html" || p === "/config.js" ? "no-cache" : "public, max-age=3600" };
  if (p === "/admin.html") headers["X-Robots-Tag"] = "noindex, nofollow";
  if (p === "/index.html") {
    const origin = (req.headers["x-forwarded-proto"] || "https").split(",")[0] + "://" + req.headers.host;
    res.writeHead(200, headers);
    return res.end(fs.readFileSync(full, "utf8").replace(/\{\{ORIGIN\}\}/g, origin));
  }
  res.writeHead(200, headers);
  fs.createReadStream(full).pipe(res);
}

// ---------- server ----------
http.createServer(async (req, res) => {
  try {
    const url = new URL(req.url, "http://x");
    if (url.pathname === "/healthz") return send(res, 200, "ok");

    if (url.pathname === "/api/rsvp" && req.method === "POST") {
      const ip = String(req.headers["x-forwarded-for"] || req.socket.remoteAddress || "").split(",")[0].trim();
      if (limited(ip)) return send(res, 429, { error: "Слишком много попыток, попробуйте позже" });
      let b;
      try { b = JSON.parse(await readBody(req)); } catch { return send(res, 400, { error: "Некорректный запрос" }); }
      if (b.website) return send(res, 200, { ok: true }); // honeypot
      const name = clean(b.name, 80);
      const attend = clean(b.attend, 10);
      if (!name) return send(res, 400, { error: "Напишите, пожалуйста, ваше имя" });
      if (!ATTEND.includes(attend)) return send(res, 400, { error: "Выберите, придёте ли вы" });
      let stay = clean(b.stay, 5), transfer = clean(b.transfer, 5);
      let guests = parseInt(b.guests, 10);
      if (attend === "no") { stay = "no"; transfer = "none"; guests = 0; }
      else {
        if (!["yes", "no"].includes(stay)) return send(res, 400, { error: "Выберите, останетесь ли на ночёвку" });
        if (!TRANSFER.includes(transfer)) return send(res, 400, { error: "Выберите вариант трансфера" });
        if (!(guests >= 1 && guests <= 20)) guests = 1;
      }
      await store.upsert({ name, attend, stay, transfer, guests, comment: clean(b.comment, 1000) });
      return send(res, 200, { ok: true });
    }

    if (url.pathname === "/api/admin/responses") {
      if (!isAdmin(req, url)) return send(res, 401, { error: "unauthorized" });
      if (req.method === "GET") return send(res, 200, { responses: await store.list() });
      if (req.method === "DELETE") {
        const id = parseInt(url.searchParams.get("id"), 10);
        if (!id) return send(res, 400, { error: "bad id" });
        await store.remove(id);
        return send(res, 200, { ok: true });
      }
    }

    if (req.method === "GET" || req.method === "HEAD") return serveStatic(req, res, url);
    send(res, 405, "Method not allowed");
  } catch (e) {
    console.error(e);
    send(res, 500, { error: "Ошибка сервера" });
  }
}).listen(PORT, () => console.log("sasha-invite listening on " + PORT + (DATABASE_URL ? " (postgres)" : " (json file)")));
