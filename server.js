// Sasha's birthday invite: tiny dependency-light server (static site + RSVP API + admin API)
const http = require("http");
const fs = require("fs");
const path = require("path");
const crypto = require("crypto");
const zlib = require("zlib");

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
    pickupReady: pool.query(`
    CREATE TABLE IF NOT EXISTS sasha_pickup (
      item_id TEXT PRIMARY KEY,
      done BOOLEAN NOT NULL DEFAULT false,
      note TEXT NOT NULL DEFAULT '',
      updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
    )`),
    async pickupGet() {
      await this.pickupReady;
      const q = await pool.query("SELECT item_id,done,note,updated_at FROM sasha_pickup");
      const items = {};
      let upd = null;
      for (const r of q.rows) {
        items[r.item_id] = { done: r.done, note: r.note };
        const t = new Date(r.updated_at).toISOString();
        if (!upd || t > upd) upd = t;
      }
      return { items, updated_at: upd };
    },
    async pickupMerge(items) {
      await this.pickupReady;
      for (const [id, v] of Object.entries(items)) {
        await pool.query(
          `INSERT INTO sasha_pickup (item_id,done,note,updated_at) VALUES ($1,$2,$3,now())
           ON CONFLICT (item_id) DO UPDATE SET done=$2, note=$3, updated_at=now()`,
          [id, v.done, v.note]
        );
      }
    },
    async pickupReset() {
      await this.pickupReady;
      await pool.query("DELETE FROM sasha_pickup");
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
    pfile: path.join(dir, "pickup.json"),
    pload() { return fs.existsSync(this.pfile) ? JSON.parse(fs.readFileSync(this.pfile, "utf8")) : { items: {}, updated_at: null }; },
    async pickupGet() { return this.pload(); },
    async pickupMerge(items) {
      const d = this.pload();
      for (const [id, v] of Object.entries(items)) d.items[id] = { done: v.done, note: v.note };
      d.updated_at = new Date().toISOString();
      fs.writeFileSync(this.pfile, JSON.stringify(d, null, 2));
    },
    async pickupReset() { fs.writeFileSync(this.pfile, JSON.stringify({ items: {}, updated_at: new Date().toISOString() }, null, 2)); },
  };
}

// ---------- helpers ----------
const MIME = { ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".css": "text/css; charset=utf-8", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp", ".svg": "image/svg+xml", ".ico": "image/x-icon", ".txt": "text/plain; charset=utf-8", ".pdf": "application/pdf", ".woff2": "font/woff2" };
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
const pickupHits = new Map();
function pickupLimited(ip) {
  const now = Date.now();
  const arr = (pickupHits.get(ip) || []).filter((t) => now - t < 600000);
  arr.push(now);
  pickupHits.set(ip, arr);
  return arr.length > 400;
}
const clean = (s, n) => String(s == null ? "" : s).replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F]/g, "").trim().slice(0, n);

// content hashes for cache-busting (?v=...) — computed once per file, refreshed if the file changes
const hashCache = new Map();
function fileHash(name) {
  try {
    const f = path.join(PUBLIC, "img", name);
    const st = fs.statSync(f);
    const c = hashCache.get(name);
    if (c && c.mtime === st.mtimeMs) return c.h;
    const h = crypto.createHash("md5").update(fs.readFileSync(f)).digest("hex").slice(0, 8);
    hashCache.set(name, { mtime: st.mtimeMs, h });
    return h;
  } catch { return "0"; }
}

const COMPRESSIBLE = new Set([".html", ".js", ".css", ".svg", ".txt", ".json"]);
function sendBuffer(req, res, code, buf, headers, ext) {
  const ae = String(req.headers["accept-encoding"] || "");
  if (COMPRESSIBLE.has(ext) && buf.length > 512) {
    headers["Vary"] = "Accept-Encoding";
    if (/\bbr\b/.test(ae)) { buf = zlib.brotliCompressSync(buf, { params: { [zlib.constants.BROTLI_PARAM_QUALITY]: 5 } }); headers["Content-Encoding"] = "br"; }
    else if (/\bgzip\b/.test(ae)) { buf = zlib.gzipSync(buf, { level: 6 }); headers["Content-Encoding"] = "gzip"; }
  }
  headers["Content-Length"] = buf.length;
  res.writeHead(code, headers);
  res.end(req.method === "HEAD" ? undefined : buf);
}

function serveStatic(req, res, url) {
  let p = decodeURIComponent(url.pathname);
  if (p === "/") p = "/index.html";
  if (p === "/admin") p = "/admin.html";
  if (p === "/menu") p = "/menu.html";
  if (p === "/menu-ru") p = "/menu-ru.html";
  if (p === "/menu-en") p = "/menu-en.html";
  if (p === "/cards") p = "/cards.html";
  if (p === "/pickup" || p === "/pickup/") p = "/pickup.html";
  if (p === "/favicon.ico" && !fs.existsSync(path.join(PUBLIC, "favicon.ico"))) { res.writeHead(204, { "Cache-Control": "public, max-age=604800" }); return res.end(); }
  const full = path.normalize(path.join(PUBLIC, p));
  if (!full.startsWith(PUBLIC) || !fs.existsSync(full) || fs.statSync(full).isDirectory()) return send(res, 404, "Not found");
  const ext = path.extname(full).toLowerCase();
  const st = fs.statSync(full);
  const etag = '"' + crypto.createHash("md5").update(full + st.size + st.mtimeMs).digest("hex").slice(0, 16) + '"';
  let cache;
  if (ext === ".html") cache = "no-cache";                                  // always revalidate the page
  else if (p === "/config.js" || p === "/pickup-items.js") cache = "no-cache";                          // editable texts: revalidate
  else if (url.searchParams.has("v")) cache = "public, max-age=31536000, immutable"; // versioned assets
  else cache = "public, max-age=86400";
  const headers = { "Content-Type": MIME[ext] || "application/octet-stream", "Cache-Control": cache, ETag: etag };
  if (p === "/admin.html" || p === "/pickup.html") headers["X-Robots-Tag"] = "noindex, nofollow";
  if (req.headers["if-none-match"] === etag) { res.writeHead(304, headers); return res.end(); }
  let buf = fs.readFileSync(full);
  if (p === "/index.html") {
    const origin = (req.headers["x-forwarded-proto"] || "https").split(",")[0] + "://" + req.headers.host;
    let html = buf.toString("utf8").replace(/\{\{ORIGIN\}\}/g, origin);
    html = html.replace(/\{\{V:([\w.-]+)\}\}/g, (_, n) => fileHash(n));
    buf = Buffer.from(html, "utf8");
  }
  sendBuffer(req, res, 200, buf, headers, ext);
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

    // pickup checklist (/pickup): shared state, merged per item so two phones don't overwrite each other
    if (url.pathname === "/api/pickup") {
      if (req.method === "GET") return send(res, 200, await store.pickupGet());
      if (req.method === "POST") {
        const ip = String(req.headers["x-forwarded-for"] || req.socket.remoteAddress || "").split(",")[0].trim();
        if (pickupLimited(ip)) return send(res, 429, { error: "Слишком много запросов, попробуйте позже" });
        let b;
        try { b = JSON.parse(await readBody(req, 100000)); } catch { return send(res, 400, { error: "Некорректный запрос" }); }
        if (b && b.reset === true) {
          await store.pickupReset();
        } else {
          const src = b && typeof b.items === "object" && b.items ? b.items : {};
          const items = {};
          let n = 0;
          for (const [id, v] of Object.entries(src)) {
            if (!/^[\w-]{1,64}$/.test(id) || !v || typeof v !== "object") continue;
            if (++n > 500) break;
            items[id] = { done: v.done === true, note: clean(v.note, 300) };
          }
          await store.pickupMerge(items);
        }
        return send(res, 200, { ok: true, ...(await store.pickupGet()) });
      }
      return send(res, 405, "Method not allowed");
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
