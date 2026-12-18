# Builds public/cards.html as a web-only "spin the deck" page with 100 bilingual cards.
# The printed deck (print-pack/, cards/cards_data.py) is not modified.
import html, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build_cards import corners, ICONS, seal_svg  # noqa
from cards_data import CARDS, CATS
from web_deck_extra import EXTRA, EXTRA_CATS

ROOT = os.path.dirname(HERE)
e = html.escape

# keep the original 36 questions, but replace em dashes in the web copy only
FIX = {
 "Какой комплимент ты запомнил надолго — и почему именно его?": "Какой комплимент ты запомнил надолго, и почему именно его?",
 "Which compliment have you remembered for a long time — and why that one?": "Which compliment have you remembered for a long time, and why that one?",
 "Чему тебя научила Саша — даже если она об этом не знает?": "Чему тебя научила Саша, даже если она об этом не знает?",
 "What have you learned from Sasha — even if she doesn’t know it?": "What have you learned from Sasha, even if she doesn’t know it?",
 "Какой подарок — не вещь, а жест — ты бы сделал Саше?": "Какой подарок, не вещь, а жест, ты бы сделал Саше?",
 "What gift — not a thing, but a gesture — would you give Sasha?": "What gift, not a thing but a gesture, would you give Sasha?",
 "Расскажи историю, где одна деталь — выдумка. Пусть гости угадают, какая.": "Расскажи историю, где одна деталь выдумана. Пусть гости угадают, какая.",
 "Сделай комплимент соседу слева — так, будто пишешь открытку.": "Сделай комплимент соседу слева так, будто пишешь открытку.",
 "Pay your neighbour on the left a compliment — as if you were writing them a postcard.": "Pay your neighbour on the left a compliment, as if you were writing them a postcard.",
 "Скажи тост на английском — пусть даже совсем короткий.": "Скажи тост на английском, пусть даже совсем короткий.",
 "Give a toast in English — even a very short one will do.": "Give a toast in English, even a very short one will do.",
}
def fix(s):
    if s is None: return None
    return FIX.get(s, s)

deck = [tuple(fix(x) for x in c) for c in CARDS] + list(EXTRA)
assert len(deck) == 100, len(deck)

ALL_CATS = dict(CATS); ALL_CATS.update(EXTRA_CATS)
ICONS = dict(ICONS)
ICONS["modern"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"><rect x="7" y="2.8" width="10" height="18.4" rx="2.2"/><path d="M10.6 18.2h2.8"/></svg>'
ICONS["mystic"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"><path d="M19.5 14.6A8 8 0 0 1 9.4 4.5a8 8 0 1 0 10.1 10.1z"/><path d="M17.5 3.2l.7 1.8 1.8.7-1.8.7-.7 1.8-.7-1.8-1.8-.7 1.8-.7z" fill="currentColor" stroke="none"/></svg>'
ICONS["future"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.8l1.9 6.1 6.1 1.9-6.1 1.9L12 18.8l-1.9-6.1L4 10.8l6.1-1.9z"/><path d="M18.6 16.4l.6 1.7 1.7.6-1.7.6-.6 1.7-.6-1.7-1.7-.6 1.7-.6z" fill="currentColor" stroke="none"/></svg>'

# ink marks: the abstract burgundy marks used on the printed cards, cycled so neighbours differ
MARKS = ["a13","a07","a22","a12","a41","a27","a14","a33","a10","a49","a29","a15","a42","a08","a19","a26","a54","a31","a17","a44","a09","a50","a21","a40","a55","a30","a25","a16","a53","a23","a34","a51","a18","a37","a28","a56","a32"]
ALL_MARKS = sorted(f[:-4] for f in os.listdir(os.path.join(ROOT, "public/menu-assets/abstract")) if f.endswith(".png") and f != "a38c.png")
for m in ALL_MARKS:
    if m not in MARKS: MARKS.append(m)

def orn(mark):
    return f'<div class="orn"><span class="ln"></span><img class="am" src="/menu-assets/abstract/{mark}.png" alt="" decoding="async"><span class="ln r"></span></div>'

def front(i, c, mark):
    cat, ru, en, aru, aen = c
    ru_name, en_name = ALL_CATS[cat]
    long = len(ru) > 78
    ans = f'<div class="ans"><b>{e(aru)}</b> · <i>{e(aen)}</i></div>' if aru else ''
    return (f'<div class="pc" data-cat="{cat}"><div class="fr"></div>{corners()}'
            f'<div class="in"><div class="cat"><span class="ic">{ICONS[cat]}</span><span>{e(ru_name)}</span></div>'
            f'<div class="caten">{e(en_name)}</div>{orn(mark)}'
            f'<div class="body"><div class="ru{" sm" if long else ""}">{e(ru)}</div><div class="en">{e(en)}</div></div>'
            f'<div class="foot">{ans}<div class="num">{i:02d}</div></div></div></div>')

fronts = [front(i + 1, c, MARKS[i % len(MARKS)]) for i, c in enumerate(deck)]
answers = [[c[3], c[4]] if c[3] else None for c in deck]

CARD_CSS = open("/tmp/cardcss.css", encoding="utf8").read()
BACK = open("/tmp/back.html", encoding="utf8").read()

PAGE_CSS = r'''
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#4a0a12;overflow-x:hidden}
body{color:#f4ead9;font-family:"Cormorant Garamond",Georgia,serif;-webkit-font-smoothing:antialiased;min-height:100svh;
  background:radial-gradient(120% 60% at 50% 0%,rgba(255,190,170,.10),transparent 60%),
   repeating-linear-gradient(90deg,#3d0810 0px,#560b16 22px,#741322 46px,#8a1a2a 62px,#6d1020 80px,#4c0a14 104px,#3a070e 120px),#4a0a12;background-attachment:fixed}
button{-webkit-tap-highlight-color:transparent;touch-action:manipulation}
.pc .orn img.am{height:9.5mm;width:auto;max-width:19mm;object-fit:contain;display:block;flex:none}

.page{min-height:100svh;display:flex;flex-direction:column;align-items:center;padding:22px 16px 26px}
.hd{text-align:center}
.hd .k{font-family:"Cormorant SC",serif;font-weight:500;font-size:12.5px;letter-spacing:.36em;padding-left:.36em;color:#ecd9bd}
.hd .t{font-family:"Cormorant Garamond",serif;font-style:italic;font-weight:600;font-size:42px;line-height:1.02;margin-top:6px}
.hd .s{font-family:"Cormorant Garamond",serif;font-style:italic;font-weight:500;font-size:20px;color:#ecd9bd;margin-top:3px}

/* stage */
.stage{position:relative;width:var(--dw,280px);height:var(--dh,391px);margin:16px auto 0;perspective:1400px;cursor:pointer;
  -webkit-tap-highlight-color:transparent;outline:none}
.stage:focus-visible{outline:1px solid rgba(236,217,189,.6);outline-offset:10px;border-radius:12px}
.ghost{position:absolute;inset:0;border-radius:10px;overflow:hidden;box-shadow:0 10px 26px rgba(10,0,2,.45);transition:transform .6s cubic-bezier(.2,.7,.2,1)}
.ghost > .bk,.layer > .bk,.reel .it > .pc,#front > .pc{transform:scale(var(--dk,1.18));transform-origin:top left}
.g1{transform:rotate(-5deg) translate(-7px,3px);opacity:.92}
.g2{transform:rotate(4.5deg) translate(8px,4px);opacity:.85}
.stage.busy .g1{animation:riffL 2.9s ease-in-out both}
.stage.busy .g2{animation:riffR 2.9s ease-in-out both}
@keyframes riffL{0%{transform:rotate(-5deg) translate(-7px,3px)}12%{transform:rotate(-16deg) translate(-46px,-6px)}24%{transform:rotate(-4deg) translate(-5px,2px)}36%{transform:rotate(-13deg) translate(-38px,-4px)}48%{transform:rotate(-5deg) translate(-6px,3px)}60%{transform:rotate(-10deg) translate(-26px,-2px)}74%{transform:rotate(-5deg) translate(-7px,3px)}100%{transform:rotate(-5deg) translate(-7px,3px)}}
@keyframes riffR{0%{transform:rotate(4.5deg) translate(8px,4px)}12%{transform:rotate(15deg) translate(48px,-6px)}24%{transform:rotate(4deg) translate(6px,2px)}36%{transform:rotate(12deg) translate(40px,-4px)}48%{transform:rotate(5deg) translate(7px,3px)}60%{transform:rotate(9deg) translate(28px,-2px)}74%{transform:rotate(4.5deg) translate(8px,4px)}100%{transform:rotate(4.5deg) translate(8px,4px)}}

.hero{position:absolute;inset:0;transform-style:preserve-3d;transition:transform .62s cubic-bezier(.3,.7,.2,1);border-radius:10px;
  box-shadow:0 22px 50px rgba(0,0,0,.55),0 3px 8px rgba(0,0,0,.35)}
.hero.shown{transform:rotateY(180deg)}
.hero.land{animation:land .55s cubic-bezier(.2,.8,.3,1.2)}
@keyframes land{0%{scale:1}40%{scale:1.035}100%{scale:1}}
.layer{position:absolute;inset:0;border-radius:10px;overflow:hidden;backface-visibility:hidden;-webkit-backface-visibility:hidden;background:#4a0a12}
.layer.front{transform:rotateY(180deg);background:#f3e8d6}
.layer.front .pc{border-radius:0}

/* roulette reel on the back side while spinning */
.reelwin{position:absolute;inset:0;overflow:hidden;border-radius:10px;opacity:0;transition:opacity .18s}
.reelwin.on{opacity:1}
.reel{position:absolute;left:0;top:0;width:100%;will-change:transform}
.reel .it{position:relative;width:var(--dw,280px);height:var(--dh,391px);overflow:hidden}
.reel.rolling{filter:blur(.6px)}
.shade{position:absolute;inset:0;pointer-events:none;opacity:0;transition:opacity .2s;border-radius:10px;
  background:linear-gradient(180deg,rgba(30,3,7,.55),transparent 22%,transparent 78%,rgba(30,3,7,.55))}
.shade.on{opacity:1}
.backlayer.hidebk .bk .in,.backlayer.hidebk .bk .fr,.backlayer.hidebk .bk .cn{opacity:0;transition:opacity .15s}

/* idle float */
.floaty{animation:floaty 5.5s ease-in-out infinite}
@keyframes floaty{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}

/* progress + status */
.meta{margin-top:14px;text-align:center;min-height:62px}
.count{font-family:"Cormorant SC",serif;font-weight:500;font-size:17px;letter-spacing:.34em;padding-left:.34em;color:#ecd9bd}
.count b{font-weight:500;color:#fff}
.bar{width:min(220px,60vw);height:1px;margin:9px auto 0;background:rgba(236,217,189,.22);position:relative}
.bar i{position:absolute;left:0;top:0;bottom:0;background:linear-gradient(90deg,#c9a36a,#ecd9bd);transition:width .5s ease}
.status{margin-top:9px;font-style:italic;font-size:16.5px;line-height:1.25;color:#e8d3b5;min-height:21px;transition:opacity .25s}
.status small{display:block;font-size:14.5px;opacity:.75}

.answer{margin-top:4px;min-height:40px;display:flex;align-items:center;justify-content:center}
.answer button{font-family:"Cormorant Garamond",serif;font-style:italic;font-size:17px;color:#f4ead9;background:rgba(244,234,217,.08);
  border:1px solid rgba(236,217,189,.45);border-radius:999px;padding:8px 18px;cursor:pointer}
.answer .ans-open{font-family:"Cormorant Garamond",serif;font-size:21px;color:#f4ead9;text-align:center;animation:fadein .45s ease both}
.answer .ans-open b{font-weight:600}
.answer .ans-open i{font-style:italic;color:#ecd9bd}
.answer .ans-open span{display:block;font-family:"Cormorant SC",serif;font-size:11.5px;letter-spacing:.3em;padding-left:.3em;color:#c9a36a;margin-bottom:2px}
@keyframes fadein{from{opacity:0;transform:translateY(4px)}to{opacity:1;transform:none}}

.actions{margin-top:4px;display:flex;flex-direction:column;align-items:center;gap:12px;width:100%}
.spin{position:relative;display:inline-flex;flex-direction:column;align-items:center;justify-content:center;gap:1px;
  min-width:min(320px,86vw);min-height:64px;padding:11px 34px 12px;border-radius:999px;cursor:pointer;
  color:#f8ecd8;border:1px solid #c9a36a;
  background:radial-gradient(120% 160% at 50% 0%,#8e1a2a 0%,#6b0f1a 48%,#4a0a12 100%);
  box-shadow:0 0 0 4px rgba(74,10,18,.9),0 0 0 5px rgba(201,163,106,.55),0 14px 30px rgba(10,0,2,.55),inset 0 1px 0 rgba(255,230,200,.18);
  transition:transform .12s ease,box-shadow .2s ease,filter .2s ease}
.spin .ru{font-family:"Cormorant SC",serif;font-weight:500;font-size:19px;letter-spacing:.24em;padding-left:.24em;line-height:1.15}
.spin .en{font-family:"Cormorant Garamond",serif;font-style:italic;font-size:15px;letter-spacing:.08em;color:#e6c996;line-height:1.1}
.spin::before,.spin::after{content:"✦";position:absolute;top:50%;transform:translateY(-50%);color:#c9a36a;font-size:12px}
.spin::before{left:18px}.spin::after{right:18px}
.spin:hover{filter:brightness(1.08)}
.spin:active{transform:translateY(2px) scale(.985);box-shadow:0 0 0 4px rgba(74,10,18,.9),0 0 0 5px rgba(201,163,106,.55),0 6px 14px rgba(10,0,2,.5),inset 0 1px 0 rgba(255,230,200,.18)}
.spin[disabled]{cursor:default;filter:saturate(.7) brightness(.85)}
.spin.pulse:not([disabled]){animation:glow 2.8s ease-in-out infinite}
@keyframes glow{0%,100%{box-shadow:0 0 0 4px rgba(74,10,18,.9),0 0 0 5px rgba(201,163,106,.55),0 14px 30px rgba(10,0,2,.55),inset 0 1px 0 rgba(255,230,200,.18)}50%{box-shadow:0 0 0 4px rgba(74,10,18,.9),0 0 0 5px rgba(230,201,150,.9),0 14px 36px rgba(201,163,106,.28),inset 0 1px 0 rgba(255,230,200,.18)}}
.link{font-family:"Cormorant SC",serif;font-size:12.5px;letter-spacing:.22em;padding:8px 14px 8px calc(14px + .22em);color:#ecd9bd;background:none;border:0;cursor:pointer;opacity:.85;text-decoration:none}
.link:hover{opacity:1}
footer{margin-top:6px;text-align:center}
footer a{color:#ecd9bd;opacity:.75;font-style:italic;font-size:16px;text-decoration:none}

@media (min-width:760px){
  .page{padding-top:30px}
  .hd .t{font-size:54px}
  .hd .s{font-size:23px}
}
@media (max-height:720px){
  .page{padding-top:14px}
  .hd .t{font-size:36px}
  .stage{margin-top:14px}
  .meta{margin-top:14px}
}
@media (prefers-reduced-motion:reduce){
  .floaty,.spin.pulse{animation:none}
  .stage.busy .g1,.stage.busy .g2{animation:none}
}
'''

JS = r'''
(function(){
  var FRONTS = __FRONTS__;
  var ANSWERS = __ANSWERS__;
  var N = FRONTS.length;
  var KEY = 'sasha-cards-deck-v100';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  var stage = document.getElementById('stage'), hero = document.getElementById('hero');
  var reel = document.getElementById('reel');
  var reelwin = document.getElementById('reelwin'), shade = document.getElementById('shade');
  var frontEl = document.getElementById('front');
  var countEl = document.getElementById('count'), barEl = document.getElementById('bar');
  var statusEl = document.getElementById('status'), answerEl = document.getElementById('answer');
  var spinBtn = document.getElementById('spin'), reshufBtn = document.getElementById('reshuffle');

  // layout: card size in px, fixed before interaction so nothing shifts
  function layout(){
    var vw = document.documentElement.clientWidth, vh = window.innerHeight;
    var dw = Math.min(300, vw - 84, (vh - 392) * 63 / 88);
    dw = Math.max(190, dw);
    var r = document.documentElement.style;
    r.setProperty('--dw', dw + 'px');
    r.setProperty('--dh', (dw * 88 / 63) + 'px');
    r.setProperty('--dk', dw / 238.11);
  }
  layout(); window.addEventListener('resize', layout);

  // deck state: shuffled order, no repeats until all 100 are drawn
  var order = [], pos = 0, current = -1, busy = false, finished = false;
  function shuffled(){
    var a = []; for (var i = 0; i < N; i++) a.push(i);
    for (var j = N - 1; j > 0; j--) {
      var k = Math.floor(Math.random() * (j + 1)); var t = a[j]; a[j] = a[k]; a[k] = t;
    }
    return a;
  }
  function save(){ try { sessionStorage.setItem(KEY, JSON.stringify({o: order, p: pos})); } catch (e) {} }
  function load(){
    try {
      var s = JSON.parse(sessionStorage.getItem(KEY) || 'null');
      if (s && Array.isArray(s.o) && s.o.length === N) {
        var seen = {}; for (var i = 0; i < N; i++) { var v = s.o[i]; if (typeof v !== 'number' || v < 0 || v >= N || seen[v]) return false; seen[v] = 1; }
        order = s.o; pos = Math.max(0, Math.min(N, s.p | 0)); return true;
      }
    } catch (e) {}
    return false;
  }
  if (!load()) { order = shuffled(); pos = 0; }

  function setStatus(ru, en){ statusEl.innerHTML = ru + '<small>' + en + '</small>'; }
  function renderCount(){
    countEl.innerHTML = '<b>' + pos + '</b> / ' + N;
    barEl.style.width = (pos / N * 100) + '%';
  }
  function clearAnswer(){ answerEl.innerHTML = ''; }
  function showAnswerPrompt(i){
    clearAnswer();
    if (!ANSWERS[i]) return;
    var b = document.createElement('button');
    b.type = 'button';
    b.textContent = 'Показать ответ · Reveal the answer';
    b.addEventListener('click', function(ev){ ev.stopPropagation(); revealAnswer(i); });
    answerEl.appendChild(b);
  }
  function revealAnswer(i){
    var a = ANSWERS[i]; if (!a) return;
    answerEl.innerHTML = '<div class="ans-open"><span>Ответ · Answer</span><b>' + a[0] + '</b> · <i>' + a[1] + '</i></div>';
  }

  function idle(){
    hero.classList.remove('shown');
    stage.classList.add('idle');
    setStatus('Нажмите кнопку, и колода выберет карту', 'Press the button and the deck will choose a card');
  }

  function buildReel(target){
    // a strip of card fronts racing past, ending on the chosen card
    var len = reduce ? 3 : 26;
    var html = '';
    for (var s = 0; s < len - 1; s++) {
      var r = Math.floor(Math.random() * N);
      if (s === len - 2 && r === target) r = (r + 1) % N;
      html += '<div class="it">' + FRONTS[r] + '</div>';
    }
    html += '<div class="it">' + FRONTS[target] + '</div>';
    reel.innerHTML = html;
    reel.style.transition = 'none';
    reel.style.transform = 'translate3d(0,0,0)';
    return len;
  }

  function spin(){
    if (busy) return;
    busy = true;
    spinBtn.disabled = true;
    reshufBtn.disabled = true;
    clearAnswer();

    var reshuffled = false;
    if (pos >= N) { order = shuffled(); pos = 0; reshuffled = true; }
    var i = order[pos];
    pos++;
    current = i;
    finished = false;
    save();

    // reset to back side
    hero.classList.remove('shown', 'land');
    stage.classList.remove('idle');
    stage.classList.add('busy');
    setStatus(reshuffled ? 'Колода перемешана заново, крутим' : 'Колода крутится', reshuffled ? 'Deck reshuffled, spinning' : 'The deck is spinning');

    var H = stage.getBoundingClientRect().height;
    var len = buildReel(i);
    var flipDelay = reduce ? 0 : 520;

    setTimeout(function(){
      // turn the deck over to the racing reel
      hero.classList.add('shown');
      setTimeout(function(){
        reelwin.classList.add('on'); shade.classList.add('on');
        reel.classList.add('rolling');
        void reel.offsetHeight;
        var dur = reduce ? 600 : 2500;
        reel.style.transition = 'transform ' + dur + 'ms cubic-bezier(.12,.62,.08,1)';
        reel.style.transform = 'translate3d(0,' + (-(len - 1) * H) + 'px,0)';
        setTimeout(function(){ reel.classList.remove('rolling'); }, dur * 0.72);
        setTimeout(function(){ land(i); }, dur + 60);
      }, reduce ? 50 : 640);
    }, flipDelay);
  }

  function land(i){
    frontEl.innerHTML = FRONTS[i];
    // swap reel for the final front (identical image) without visible change
    reelwin.classList.remove('on'); shade.classList.remove('on');
    stage.classList.remove('busy');
    hero.classList.add('land');
    renderCount();
    var left = N - pos;
    if (left === 0) {
      finished = true;
      setStatus('Карта ' + (i + 1) + ' · выпала последняя из ' + N, 'Card ' + (i + 1) + ' · the last of ' + N + '. Next spin reshuffles the deck');
      spinBtn.querySelector('.ru').textContent = 'Перемешать и крутить';
      spinBtn.querySelector('.en').textContent = 'Reshuffle and spin';
    } else {
      setStatus('Карта ' + (i + 1) + ' · осталось в колоде: ' + left, 'Card ' + (i + 1) + ' · left in deck: ' + left);
      spinBtn.querySelector('.ru').textContent = 'Крутить ещё';
      spinBtn.querySelector('.en').textContent = 'Spin again';
    }
    showAnswerPrompt(i);
    if (navigator.vibrate) { try { navigator.vibrate(18); } catch (e) {} }
    busy = false;
    spinBtn.disabled = false;
    reshufBtn.disabled = false;
  }

  function reshuffle(){
    if (busy) return;
    order = shuffled(); pos = 0; current = -1; finished = false;
    save();
    clearAnswer();
    reelwin.classList.remove('on'); shade.classList.remove('on');
    spinBtn.querySelector('.ru').textContent = 'Крутить колоду';
    spinBtn.querySelector('.en').textContent = 'Spin the deck';
    renderCount();
    idle();
    setStatus('Колода перемешана: все ' + N + ' карт снова в игре', 'Deck reshuffled: all ' + N + ' cards are back in play');
  }

  // tap on a revealed card: riddles reveal the answer first, otherwise flip back to the deck side
  stage.addEventListener('click', function(){
    if (busy || current < 0) return;
    if (ANSWERS[current] && answerEl.querySelector('button')) { revealAnswer(current); return; }
    hero.classList.toggle('shown');
  });
  stage.addEventListener('keydown', function(e){ if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); if (!busy) spin(); } });
  spinBtn.addEventListener('click', spin);
  reshufBtn.addEventListener('click', reshuffle);

  renderCount();
  if (pos > 0) {
    // restore the last drawn card after a reload
    current = order[pos - 1];
    frontEl.innerHTML = FRONTS[current];
    hero.classList.add('shown');
    var left = N - pos;
    if (left === 0) { spinBtn.querySelector('.ru').textContent = 'Перемешать и крутить'; spinBtn.querySelector('.en').textContent = 'Reshuffle and spin'; }
    else { spinBtn.querySelector('.ru').textContent = 'Крутить ещё'; spinBtn.querySelector('.en').textContent = 'Spin again'; }
    setStatus('Карта ' + (current + 1) + ' · осталось в колоде: ' + left, 'Card ' + (current + 1) + ' · left in deck: ' + left);
    showAnswerPrompt(current);
  } else idle();

  // expose for testing
  window.__deckState = function(){ return {pos: pos, order: order.slice(), current: current, busy: busy, n: N}; };
})();
'''

page = f'''<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex">
<title>Карточки для игры · Sasha Shemet’s Birthday · 19.12.2026</title>
<meta name="description" content="Карточки для игры и разговоров на дне рождения Саши Шемет, 19 декабря 2026.">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<style>
{CARD_CSS}
{PAGE_CSS}
</style>
</head>
<body>
<main class="page">
  <header class="hd">
    <div class="k">Карточки для игры · Game cards</div>
    <div class="t">Sasha Shemet’s Birthday</div>
    <div class="s">19 · 12 · 2026 · Бедугул, Бали</div>
  </header>

  <div class="stage idle" id="stage" role="button" tabindex="0" aria-label="Карта · Card">
    <div class="floaty" style="position:absolute;inset:0">
      <div class="ghost g2" aria-hidden="true">{BACK}</div>
      <div class="ghost g1" aria-hidden="true">{BACK}</div>
      <div class="hero" id="hero">
        <div class="layer back backlayer" id="backlayer">{BACK}</div>
        <div class="layer front">
          <div id="front" style="position:absolute;inset:0"></div>
          <div class="reelwin" id="reelwin"><div class="reel" id="reel"></div></div>
          <div class="shade" id="shade"></div>
        </div>
      </div>
    </div>
  </div>

  <div class="meta">
    <div class="count" id="count"><b>0</b> / 100</div>
    <div class="bar"><i id="bar"></i></div>
    <div class="status" id="status" aria-live="polite"></div>
  </div>

  <div class="answer" id="answer"></div>

  <div class="actions">
    <button class="spin pulse" id="spin" type="button"><span class="ru">Крутить колоду</span><span class="en">Spin the deck</span></button>
    <button class="link" id="reshuffle" type="button">Перемешать заново · Reshuffle</button>
  </div>

  <footer><a href="/menu">← Меню вечера · Dinner menu</a></footer>
</main>

<script>
{JS.replace("__FRONTS__", json.dumps(fronts, ensure_ascii=False)).replace("__ANSWERS__", json.dumps(answers, ensure_ascii=False))}
</script>
</body>
</html>
'''
bad = [ch for ch in ("\u2014", "\u2013") if ch in page]
if bad:
    import re
    for m in re.finditer("[\u2014\u2013]", page):
        print("DASH:", page[max(0, m.start()-60):m.end()+60].replace("\n", " "))
    raise SystemExit("dashes found")
open(os.path.join(ROOT, "public/cards.html"), "w", encoding="utf8").write(page)
print("cards.html", len(page), "cards:", len(fronts), "marks:", len(set(MARKS)))
