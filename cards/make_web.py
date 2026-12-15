import json, html
from build_cards import *
from cards_data import CARDS, CATS

fp = "/menu-assets/"
fronts = [front(i+1, c) for i, c in enumerate(CARDS)]
bk = back()
cats_json = json.dumps({k: list(v) for k, v in CATS.items()}, ensure_ascii=False)
card_cats = json.dumps([c[0] for c in CARDS])

page = f'''<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<title>Карточки для игры — Sasha Shemet’s Birthday · 19.12.2026</title>
<meta name="description" content="Карточки для игры и разговоров на дне рождения Саши Шемет, 19 декабря 2026.">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<style>
{FONTS.replace("{FP}", fp)}
{CARD_CSS.replace("{TP}", "/menu-assets/")}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:#4a0a12;overflow-x:hidden}}
body{{color:#f4ead9;font-family:"Cormorant Garamond",Georgia,serif;-webkit-font-smoothing:antialiased;
  background:radial-gradient(120% 60% at 50% 0%,rgba(255,190,170,.10),transparent 60%),
   repeating-linear-gradient(90deg,#3d0810 0px,#560b16 22px,#741322 46px,#8a1a2a 62px,#6d1020 80px,#4c0a14 104px,#3a070e 120px),#4a0a12;background-attachment:fixed}}
.hd{{text-align:center;padding:34px 18px 8px}}
.hd .k{{font-family:"Cormorant SC",serif;font-weight:500;font-size:13px;letter-spacing:.36em;padding-left:.36em;color:#ecd9bd}}
.hd .t{{font-family:"Cormorant Garamond",serif;font-style:italic;font-weight:600;font-size:56px;line-height:1.05;margin-top:8px}}
.hd .s{{font-family:"Cormorant Garamond",serif;font-style:italic;font-weight:500;font-size:25px;color:#ecd9bd;margin-top:4px}}
.hd p{{max-width:560px;margin:14px auto 0;font-size:18px;line-height:1.35;color:#e8d3b5}}
.hd p i{{display:block;font-size:16px;opacity:.8;margin-top:2px}}
.btns{{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;padding:18px 12px 6px}}
.btn{{font-family:"Cormorant SC",serif;font-weight:500;font-size:14px;letter-spacing:.2em;color:#f4ead9;background:transparent;border:1px solid rgba(244,234,217,.55);padding:10px 18px;border-radius:999px;text-decoration:none;cursor:pointer;white-space:nowrap}}
.btn.pri{{background:#f4ead9;color:#6b0f1a;border-color:#f4ead9}}
.btn:hover{{filter:brightness(1.12)}}
.filters{{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;padding:14px 12px 4px}}
.filters button{{font-family:"Cormorant SC",serif;font-size:12.5px;letter-spacing:.18em;color:#ecd9bd;background:transparent;border:1px solid rgba(236,217,189,.35);padding:6px 12px;border-radius:999px;cursor:pointer}}
.filters button[aria-pressed="true"]{{background:rgba(244,234,217,.16);border-color:#ecd9bd;color:#fff}}
.grid{{display:flex;flex-wrap:wrap;justify-content:center;gap:18px 12px;padding:22px 12px 20px;max-width:1180px;margin:0 auto}}
.slot{{position:relative;width:var(--w,238px);height:var(--h,333px);border-radius:8px;overflow:hidden;box-shadow:0 12px 28px rgba(10,0,2,.5),0 2px 6px rgba(10,0,2,.3)}}
.slot > div{{transform:scale(var(--k,1));transform-origin:top left}}
.slot[hidden]{{display:none}}
.backrow{{display:flex;justify-content:center;padding:6px 12px 10px}}
.lbl{{text-align:center;font-style:italic;font-size:18px;color:#e8d3b5;opacity:.9;padding-top:10px}}
footer{{text-align:center;padding:18px 12px 40px}}
footer a{{color:#ecd9bd}}

/* draw overlay */
.ov{{position:fixed;inset:0;z-index:50;background:rgba(20,2,5,.82);backdrop-filter:blur(4px);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;padding:16px}}
.ov[hidden]{{display:none}}
.flip{{width:var(--dw,300px);height:var(--dh,419px);perspective:1200px;cursor:pointer}}
.flipin{{position:relative;width:100%;height:100%;transition:transform .7s cubic-bezier(.2,.7,.2,1);transform-style:preserve-3d}}
.flip.show .flipin{{transform:rotateY(180deg)}}
.face{{position:absolute;inset:0;border-radius:10px;overflow:hidden;backface-visibility:hidden;-webkit-backface-visibility:hidden;box-shadow:0 20px 50px rgba(0,0,0,.6)}}
.face > div{{transform:scale(var(--dk,1.26));transform-origin:top left}}
.face.front{{transform:rotateY(180deg)}}
.hint{{font-style:italic;font-size:18px;color:#e8d3b5;text-align:center}}
.ov .btns{{padding:0}}
</style>
</head>
<body>
<div class="hd">
  <div class="k">Карточки для игры · Game cards</div>
  <div class="t">Sasha Shemet’s Birthday</div>
  <div class="s">19 · 12 · 2026 · Бедугул, Бали</div>
  <p>Тяните карточку по очереди, читайте вслух и отвечайте — или передавайте ход тому, кому хотите задать вопрос.
    <i>Draw a card in turn, read it aloud and answer — or pass it to someone you’d like to ask.</i></p>
</div>
<div class="btns">
  <button class="btn pri" id="draw">✦ Вытянуть карточку · Draw a card</button>
  <a class="btn" href="/sasha-birthday-cards-print.pdf" download="sasha-birthday-cards-print.pdf">Скачать PDF для печати · Print PDF</a>
</div>
<div class="filters" id="filters">
  <button data-cat="all" aria-pressed="true">Все · All</button>
  <button data-cat="talk" aria-pressed="false">Поговорим · Let’s talk</button>
  <button data-cat="sasha" aria-pressed="false">Про Сашу · About Sasha</button>
  <button data-cat="riddle" aria-pressed="false">Загадка · Riddle</button>
  <button data-cat="dare" aria-pressed="false">Задание · Challenge</button>
</div>
<div class="grid" id="grid">
{chr(10).join(f'  <div class="slot" data-cat="{CARDS[i][0]}">{f}</div>' for i, f in enumerate(fronts))}
</div>
<div class="lbl">Рубашка · Back</div>
<div class="backrow"><div class="slot">{bk}</div></div>
<footer><a href="/menu">← Меню вечера · Dinner menu</a></footer>

<div class="ov" id="ov" hidden>
  <div class="flip" id="flip" title="Перевернуть">
    <div class="flipin">
      <div class="face back">{bk}</div>
      <div class="face front" id="drawn"></div>
    </div>
  </div>
  <div class="hint" id="hint">Нажмите на карту, чтобы перевернуть · Tap the card to flip</div>
  <div class="btns">
    <button class="btn pri" id="again">Ещё одну · Another</button>
    <button class="btn" id="close">Закрыть · Close</button>
  </div>
</div>

<script>
(function(){{
  var fronts = {json.dumps(fronts, ensure_ascii=False)};
  var cats = {card_cats};
  var slots = [].slice.call(document.querySelectorAll('#grid .slot, .backrow .slot'));
  function layout(){{
    var vw = document.documentElement.clientWidth;
    var w = vw < 560 ? Math.floor((vw - 24 - 12) / 2) : 238;
    w = Math.max(140, Math.min(238, w));
    var k = w / 238.11;
    document.documentElement.style.setProperty('--w', w + 'px');
    document.documentElement.style.setProperty('--h', (333.35 * k) + 'px');
    document.documentElement.style.setProperty('--k', k);
    var dw = Math.min(320, vw - 48, (window.innerHeight - 190) * 63 / 88);
    dw = Math.max(200, dw);
    var dk = dw / 238.11;
    document.documentElement.style.setProperty('--dw', dw + 'px');
    document.documentElement.style.setProperty('--dh', (333.35 * dk) + 'px');
    document.documentElement.style.setProperty('--dk', dk);
  }}
  layout(); window.addEventListener('resize', layout);

  // filters
  var fbs = [].slice.call(document.querySelectorAll('#filters button'));
  var filter = 'all';
  fbs.forEach(function(b){{ b.addEventListener('click', function(){{
    filter = b.dataset.cat;
    fbs.forEach(function(x){{ x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); }});
    [].forEach.call(document.querySelectorAll('#grid .slot'), function(s){{ s.hidden = !(filter === 'all' || s.dataset.cat === filter); }});
    deck = [];
  }}); }});

  // shuffle deck without repeats until exhausted
  var deck = [];
  function refill(){{
    deck = [];
    for (var i = 0; i < fronts.length; i++) if (filter === 'all' || cats[i] === filter) deck.push(i);
    for (var j = deck.length - 1; j > 0; j--) {{ var r = Math.floor(Math.random() * (j + 1)); var t = deck[j]; deck[j] = deck[r]; deck[r] = t; }}
  }}
  var ov = document.getElementById('ov'), flip = document.getElementById('flip'), drawn = document.getElementById('drawn'), hint = document.getElementById('hint');
  function draw(){{
    if (!deck.length) refill();
    var i = deck.pop();
    drawn.innerHTML = fronts[i];
    flip.classList.remove('show');
    hint.textContent = 'Нажмите на карту, чтобы перевернуть · Tap the card to flip';
    ov.hidden = false;
    document.body.style.overflow = 'hidden';
    setTimeout(function(){{ flip.classList.add('show'); hint.textContent = deck.length ? 'Осталось в колоде: ' + deck.length + ' · Left in deck: ' + deck.length : 'Колода закончилась — дальше перемешаем заново · Deck finished — reshuffling next'; }}, 350);
  }}
  document.getElementById('draw').addEventListener('click', draw);
  document.getElementById('again').addEventListener('click', draw);
  flip.addEventListener('click', function(){{ flip.classList.toggle('show'); }});
  function close(){{ ov.hidden = true; document.body.style.overflow = ''; }}
  document.getElementById('close').addEventListener('click', close);
  ov.addEventListener('click', function(e){{ if (e.target === ov) close(); }});
  document.addEventListener('keydown', function(e){{ if (e.key === 'Escape') close(); }});
}})();
</script>
</body>
</html>
'''
open('/workspace/sasha-invite/public/cards.html', 'w', encoding='utf8').write(page)
print('cards.html', len(page))
