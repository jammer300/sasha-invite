# Builds public/cards.html as a web-only "spin the deck" page with 100 bilingual cards.
# The printed deck (print-pack/, cards/cards_data.py) is not modified.
import html, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build_cards import corners, ICONS, seal_svg  # noqa
from deck_100 import DECK, THEMES, TYPES

ROOT = os.path.dirname(HERE)
e = html.escape

deck = list(DECK)
assert len(deck) == 100, len(deck)

ALL_CATS = dict(THEMES)
ICONS = dict(ICONS)
ICONS["culture"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2.2 5-5 2.2 2.2-5z"/></svg>'
ICONS["cinema"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="1.5"/><path d="M3 9h18M7 5l2 4M12 5l2 4M17 5l2 4"/></svg>'
ICONS["art"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="3.5" width="16" height="17" rx="1"/><path d="M7.5 16.5l3.5-5 2.5 3 1.8-2.2 2.2 4.2z"/><circle cx="15.5" cy="8" r="1.4"/></svg>'
ICONS["travel"] = ICONS["culture"]
ICONS["tech"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.8l1.9 6.1 6.1 1.9-6.1 1.9L12 18.8l-1.9-6.1L4 10.8l6.1-1.9z"/><path d="M18.6 16.4l.6 1.7 1.7.6-1.7.6-.6 1.7-.6-1.7-1.7-.6 1.7-.6z" fill="currentColor" stroke="none"/></svg>'
ICONS["mystic"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"><path d="M19.5 14.6A8 8 0 0 1 9.4 4.5a8 8 0 1 0 10.1 10.1z"/><path d="M17.5 3.2l.7 1.8 1.8.7-1.8.7-.7 1.8-.7-1.8-1.8-.7 1.8-.7z" fill="currentColor" stroke="none"/></svg>'
ICONS["spicy"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20.5s-7.5-4.4-7.5-9.6A4 4 0 0 1 12 8.5a4 4 0 0 1 7.5 2.4c0 5.2-7.5 9.6-7.5 9.6z"/><path d="M14.5 3.2c.2 1.4 1.3 1.8 1.1 3.2"/></svg>'

# ink marks: the abstract burgundy marks used on the printed cards, cycled so neighbours differ
MARKS = ["a13","a07","a22","a12","a41","a27","a14","a33","a10","a49","a29","a15","a42","a08","a19","a26","a54","a31","a17","a44","a09","a50","a21","a40","a55","a30","a25","a16","a53","a23","a34","a51","a18","a37","a28","a56","a32"]
ALL_MARKS = sorted(f[:-4] for f in os.listdir(os.path.join(ROOT, "public/menu-assets/abstract")) if f.endswith(".png") and f != "a38c.png")
for m in ALL_MARKS:
    if m not in MARKS: MARKS.append(m)

def orn(mark):
    return f'<div class="orn"><span class="ln"></span><img class="am" src="/menu-assets/abstract/{mark}.png" alt="" decoding="async"><span class="ln r"></span></div>'

def front(i, c, mark):
    theme, typ = c["theme"], c["type"]
    ru, en, aru, aen = c["ru"], c["en"], c["answer_ru"], c["answer_en"]
    # riddles and tasks show their type; questions show their theme
    if typ == "question":
        ru_name, en_name = ALL_CATS[theme]
        icon = ICONS[theme]
    else:
        ru_name, en_name = TYPES[typ]
        icon = ICONS["riddle" if typ == "riddle" else "dare"]
    long = len(ru) > 78
    ans = f'<div class="ans"><b>{e(aru)}</b> · <i>{e(aen)}</i></div>' if aru else ''
    return (f'<div class="pc" data-cat="{theme}" data-type="{typ}"><div class="fr"></div>{corners()}'
            f'<div class="in"><div class="cat"><span class="ic">{icon}</span><span>{e(ru_name)}</span></div>'
            f'<div class="caten">{e(en_name)}</div>{orn(mark)}'
            f'<div class="body"><div class="ru{" sm" if long else ""}">{e(ru)}</div><div class="en">{e(en)}</div></div>'
            f'<div class="foot">{ans}<div class="num">{i:02d}</div></div></div></div>')

fronts = [front(i + 1, c, MARKS[i % len(MARKS)]) for i, c in enumerate(deck)]
answers = [[c["answer_ru"], c["answer_en"]] if c["answer_ru"] else None for c in deck]
types_list = [c["type"] for c in deck]
themes_list = [c["theme"] for c in deck]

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

.page{min-height:100svh;display:flex;flex-direction:column;align-items:center;padding:16px 0 18px}
.hd,.meta,.answer,.actions,footer{padding-left:14px;padding-right:14px}
.hd{text-align:center}
.hd .k{font-family:"Cormorant SC",serif;font-weight:500;font-size:12.5px;letter-spacing:.36em;padding-left:.36em;color:#ecd9bd}
.hd .t{font-family:"Cormorant Garamond",serif;font-style:italic;font-weight:600;font-size:36px;line-height:1.02;margin-top:4px}
.hd .s{font-family:"Cormorant Garamond",serif;font-style:italic;font-weight:500;font-size:18px;color:#ecd9bd;margin-top:2px}

.controls{width:min(340px,calc(100vw - 36px));margin:16px auto 0;display:flex;flex-direction:column;gap:8px}
.seg{display:grid;grid-template-columns:repeat(3,1fr);gap:3px;padding:3px;border-radius:999px;border:1px solid rgba(243,231,211,.34);
  background:rgba(40,4,10,.42);box-shadow:inset 0 1px 3px rgba(0,0,0,.35)}
.seg button{font-family:"Cormorant SC",serif;font-weight:500;font-size:15px;letter-spacing:.08em;padding:0 2px 0 calc(2px + .08em);
  min-height:40px;border:0;border-radius:999px;background:transparent;color:#f7efe2;cursor:pointer;white-space:nowrap;
  transition:background .2s,color .2s}
.seg button[aria-pressed="true"]{background:#f3e7d3;color:#4a0d18;box-shadow:0 1px 4px rgba(0,0,0,.35)}
.seg button.empty{color:rgba(247,239,226,.42)}
.seg button[disabled]{cursor:default}
.themebox{position:relative;display:flex;align-items:center;height:48px;border-radius:999px;border:1px solid rgba(243,231,211,.34);
  background:rgba(40,4,10,.42);padding:0 18px}
.themebox .tl{font-family:"Cormorant SC",serif;font-weight:500;font-size:13px;letter-spacing:.2em;color:#d9b98a;flex:none;margin-right:10px;pointer-events:none}
.themebox select{flex:1;min-width:0;height:100%;appearance:none;-webkit-appearance:none;background:transparent;border:0;outline:none;
  font-family:"Cormorant Garamond",serif;font-weight:600;font-size:19px;color:#f7efe2;text-align:right;text-align-last:right;
  padding:0 24px 0 0;cursor:pointer;direction:rtl}
.themebox select option{direction:ltr;color:#2a0509;background:#f7efe2;font-size:17px}
.themebox select:disabled{opacity:.6}
.themebox .chev{position:absolute;right:18px;top:50%;width:9px;height:9px;margin-top:-6px;border-right:1.5px solid #d9b98a;border-bottom:1.5px solid #d9b98a;
  transform:rotate(45deg);pointer-events:none}
.themebox:focus-within{border-color:rgba(243,231,211,.7)}
@media (min-width:760px){.controls{width:400px;margin-top:20px}}

/* stage */
.stage{position:relative;width:var(--dw,280px);height:var(--dh,391px);margin:14px auto 0;perspective:1400px;cursor:pointer;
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
  var TYPES = __TYPES__;
  var THEMES = __THEMES__;
  var N = FRONTS.length;
  var KEY = 'sasha-cards-deck-v2';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  var stage = document.getElementById('stage'), hero = document.getElementById('hero');
  var reel = document.getElementById('reel');
  var reelwin = document.getElementById('reelwin'), shade = document.getElementById('shade');
  var frontEl = document.getElementById('front');
  var countEl = document.getElementById('count'), barEl = document.getElementById('bar');
  var statusEl = document.getElementById('status'), answerEl = document.getElementById('answer');
  var spinBtn = document.getElementById('spin'), reshufBtn = document.getElementById('reshuffle');
  var typeBtns = [].slice.call(document.querySelectorAll('#types button'));
  var themeSel = document.getElementById('themeSel');
  var themeOpts = [].slice.call(themeSel.options);

  function layout(){
    var vw = document.documentElement.clientWidth, vh = window.innerHeight;
    var dw = Math.min(290, vw - 84, (vh - 486) * 63 / 88);
    dw = Math.max(180, dw);
    var r = document.documentElement.style;
    r.setProperty('--dw', dw + 'px');
    r.setProperty('--dh', (dw * 88 / 63) + 'px');
    r.setProperty('--dk', dw / 238.11);
  }
  layout(); window.addEventListener('resize', layout);

  // filters
  var fType = 'all', fTheme = 'all';
  function poolFor(t, th){
    var a = [];
    for (var i = 0; i < N; i++) if ((t === 'all' || TYPES[i] === t) && (th === 'all' || THEMES[i] === th)) a.push(i);
    return a;
  }
  function pool(){ return poolFor(fType, fTheme); }
  function comboKey(){ return fType + '|' + fTheme; }

  function shuffled(arr){
    var a = arr.slice();
    for (var j = a.length - 1; j > 0; j--) {
      var k = Math.floor(Math.random() * (j + 1)); var t = a[j]; a[j] = a[k]; a[k] = t;
    }
    return a;
  }
  function validOrder(o, p){
    if (!Array.isArray(o) || o.length !== p.length) return false;
    var s = {}; p.forEach(function(x){ s[x] = 1; });
    var seen = {};
    for (var i = 0; i < o.length; i++) { if (!s[o[i]] || seen[o[i]]) return false; seen[o[i]] = 1; }
    return true;
  }

  // separate progress for every type + theme combination
  var states = {};
  function st(){
    var k = comboKey();
    if (!states[k]) states[k] = {order: shuffled(pool()), pos: 0, current: -1};
    return states[k];
  }
  function save(){
    try { sessionStorage.setItem(KEY, JSON.stringify({t: fType, th: fTheme, s: states})); } catch (e) {}
  }
  function load(){
    try {
      var s = JSON.parse(sessionStorage.getItem(KEY) || 'null');
      if (!s || !s.s) return;
      var okT = ['all','question','riddle'], okTh = ['all','sasha','cinema','art','travel','tech','spicy','riddle'];
      if (okT.indexOf(s.t) >= 0) fType = s.t;
      if (okTh.indexOf(s.th) >= 0) fTheme = s.th;
      Object.keys(s.s).forEach(function(k){
        var parts = k.split('|'); if (parts.length !== 2) return;
        var p = poolFor(parts[0], parts[1]);
        var v = s.s[k];
        if (v && validOrder(v.order, p)) states[k] = {order: v.order, pos: Math.max(0, Math.min(p.length, v.pos | 0)), current: typeof v.current === 'number' ? v.current : -1};
      });
    } catch (e) {}
  }
  load();

  var busy = false;

  function setStatus(ru, en){ statusEl.innerHTML = ru + '<small>' + en + '</small>'; }
  function renderCount(){
    var s = st(), P = pool().length;
    countEl.innerHTML = '<b>' + s.pos + '</b> / ' + P;
    barEl.style.width = (P ? s.pos / P * 100 : 0) + '%';
  }
  function setSpinLabel(ru, en){
    spinBtn.querySelector('.ru').textContent = ru;
    spinBtn.querySelector('.en').textContent = en;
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

  function showBack(){
    hero.classList.remove('shown', 'land');
    stage.classList.add('idle');
    reelwin.classList.remove('on'); shade.classList.remove('on');
  }

  // reflect the current combination: its counter, its last card (or the deck back)
  function renderCombo(){
    var s = st(), P = pool().length;
    clearAnswer();
    renderCount();
    if (s.pos > 0 && s.current >= 0) {
      frontEl.innerHTML = FRONTS[s.current];
      hero.classList.add('shown');
      stage.classList.remove('idle');
      var left = P - s.pos;
      if (left === 0) {
        setStatus('Карта ' + (s.current + 1) + ' · выпала последняя из ' + P, 'Card ' + (s.current + 1) + ' · the last of ' + P + '. Next spin reshuffles');
        setSpinLabel('Перемешать и крутить', 'Reshuffle and spin');
      } else {
        setStatus('Карта ' + (s.current + 1) + ' · осталось: ' + left, 'Card ' + (s.current + 1) + ' · left: ' + left);
        setSpinLabel('Крутить ещё', 'Spin again');
      }
      showAnswerPrompt(s.current);
    } else {
      showBack();
      setSpinLabel('Крутить колоду', 'Spin the deck');
      setStatus('Нажмите кнопку, и колода выберет карту', 'Press the button and the deck will choose a card');
    }
  }

  var THEME_RU = {all: 'Все темы', sasha: 'Про Сашу', cinema: 'Кино и музыка', art: 'Арт, дизайн и архитектура', travel: 'Путешествия и отели', tech: 'Технологии и AI', spicy: 'С перчинкой', riddle: 'Загадки'};
  function syncPills(){
    typeBtns.forEach(function(b){ b.setAttribute('aria-pressed', b.dataset.type === fType ? 'true' : 'false'); });
    typeBtns.forEach(function(b){ b.classList.toggle('empty', poolFor(b.dataset.type, fTheme).length === 0); });
    // theme options show how many cards of the current type each theme holds
    themeOpts.forEach(function(o){
      var n = poolFor(fType, o.value).length;
      o.textContent = THEME_RU[o.value] + ' (' + n + ')';
      o.disabled = n === 0 && o.value !== fTheme;
    });
    themeSel.value = fTheme;
  }

  var TYPE_NAMES = {question: ['вопросов', 'questions'], riddle: ['загадок', 'riddles']};

  function choose(kind, value){
    if (busy) return;
    var note = null;
    if (kind === 'type') {
      fType = value;
      if (pool().length === 0) {
        fTheme = 'all';
        note = ['В этой теме нет ' + TYPE_NAMES[value][0] + ', показаны все темы', 'No ' + TYPE_NAMES[value][1] + ' in that theme, showing all themes'];
      }
    } else {
      fTheme = value;
      if (pool().length === 0) {
        var tn = TYPE_NAMES[fType];
        fType = 'all';
        note = ['Здесь нет ' + tn[0] + ', показаны все типы карт', 'No ' + tn[1] + ' here, showing all card types'];
      }
    }
    syncPills();
    renderCombo();
    if (note) setStatus(note[0], note[1]);
    save();
  }
  typeBtns.forEach(function(b){ b.addEventListener('click', function(){ choose('type', b.dataset.type); }); });
  themeSel.addEventListener('change', function(){ choose('theme', themeSel.value); });

  function buildReel(target){
    var p = pool();
    var len = reduce ? 3 : 26;
    var html = '';
    for (var s = 0; s < len - 1; s++) {
      var r = p[Math.floor(Math.random() * p.length)];
      if (s === len - 2 && r === target && p.length > 1) r = p[(p.indexOf(r) + 1) % p.length];
      html += '<div class="it">' + FRONTS[r] + '</div>';
    }
    html += '<div class="it">' + FRONTS[target] + '</div>';
    reel.innerHTML = html;
    reel.style.transition = 'none';
    reel.style.transform = 'translate3d(0,0,0)';
    return len;
  }

  function setFiltersDisabled(d){
    typeBtns.forEach(function(b){ b.disabled = d; }); themeSel.disabled = d;
  }

  function spin(){
    if (busy) return;
    var s = st(), P = pool().length;
    if (!P) return;
    busy = true;
    spinBtn.disabled = true;
    reshufBtn.disabled = true;
    setFiltersDisabled(true);
    clearAnswer();

    var reshuffled = false;
    if (s.pos >= P) { s.order = shuffled(pool()); s.pos = 0; reshuffled = true; }
    var i = s.order[s.pos];
    s.pos++;
    s.current = i;
    save();

    hero.classList.remove('shown', 'land');
    stage.classList.remove('idle');
    stage.classList.add('busy');
    setStatus(reshuffled ? 'Колода перемешана заново, крутим' : 'Колода крутится', reshuffled ? 'Deck reshuffled, spinning' : 'The deck is spinning');

    var H = stage.getBoundingClientRect().height;
    var len = buildReel(i);
    var flipDelay = reduce ? 0 : 520;

    setTimeout(function(){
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
    reelwin.classList.remove('on'); shade.classList.remove('on');
    stage.classList.remove('busy');
    hero.classList.add('land');
    renderCount();
    var s = st(), P = pool().length;
    var left = P - s.pos;
    if (left === 0) {
      setStatus('Карта ' + (i + 1) + ' · выпала последняя из ' + P, 'Card ' + (i + 1) + ' · the last of ' + P + '. Next spin reshuffles');
      setSpinLabel('Перемешать и крутить', 'Reshuffle and spin');
    } else {
      setStatus('Карта ' + (i + 1) + ' · осталось: ' + left, 'Card ' + (i + 1) + ' · left: ' + left);
      setSpinLabel('Крутить ещё', 'Spin again');
    }
    showAnswerPrompt(i);
    if (navigator.vibrate) { try { navigator.vibrate(18); } catch (e) {} }
    busy = false;
    spinBtn.disabled = false;
    reshufBtn.disabled = false;
    setFiltersDisabled(false);
  }

  function reshuffle(){
    if (busy) return;
    var s = st(), P = pool().length;
    s.order = shuffled(pool()); s.pos = 0; s.current = -1;
    save();
    renderCombo();
    setStatus('Перемешано: все ' + P + ' карт этого выбора снова в игре', 'Reshuffled: all ' + P + ' cards of this selection are back in play');
  }

  stage.addEventListener('click', function(){
    var s = st();
    if (busy || s.current < 0 || s.pos === 0) return;
    if (ANSWERS[s.current] && answerEl.querySelector('button')) { revealAnswer(s.current); return; }
    hero.classList.toggle('shown');
  });
  stage.addEventListener('keydown', function(e){ if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); if (!busy) spin(); } });
  spinBtn.addEventListener('click', spin);
  reshufBtn.addEventListener('click', reshuffle);

  syncPills();
  renderCombo();

  window.__deckState = function(){
    var s = st();
    return {pos: s.pos, order: s.order.slice(), current: s.current, busy: busy, n: pool().length, type: fType, theme: fTheme, pool: pool(), types: TYPES, themes: THEMES};
  };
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

  <div class="controls">
    <div class="seg" id="types" role="group" aria-label="Тип карты">
      <button type="button" data-type="all" aria-pressed="true">Все</button>
      <button type="button" data-type="question" aria-pressed="false">Вопросы</button>
      <button type="button" data-type="riddle" aria-pressed="false">Загадки</button>
    </div>
    <label class="themebox" for="themeSel">
      <span class="tl">Тема</span>
      <select id="themeSel" aria-label="Тема">
        <option value="all">Все темы</option>
        <option value="sasha">Про Сашу</option>
        <option value="cinema">Кино и музыка</option>
        <option value="art">Арт, дизайн и архитектура</option>
        <option value="travel">Путешествия и отели</option>
        <option value="tech">Технологии и AI</option>
        <option value="spicy">С перчинкой</option>
        <option value="riddle">Загадки</option>
      </select>
      <span class="chev" aria-hidden="true"></span>
    </label>
  </div>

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
{JS.replace("__FRONTS__", json.dumps(fronts, ensure_ascii=False)).replace("__ANSWERS__", json.dumps(answers, ensure_ascii=False)).replace("__TYPES__", json.dumps(types_list)).replace("__THEMES__", json.dumps(themes_list))}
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
