import subprocess
subprocess.run(['python3','build.py','web'],check=True,cwd='/workspace/sasha-invite/menu')
P='/workspace/sasha-invite/public/'
for l in ('ru','en'):
    s=open(f'/workspace/sasha-invite/menu/card-{l}.web.html',encoding='utf8').read()
    s=s.replace('html,body{background:var(--deep)}','html,body{background:var(--deep);overflow-x:hidden}',1)
    s=s.replace("</body>", """<script>
(function(){
  var fit=document.getElementById('fit');
  function s(){ var w=document.documentElement.clientWidth; if(w<800){ var k=w/800; fit.style.transform='scale('+k+')'; fit.style.marginBottom=(1131*(k-1))+'px'; } else { fit.style.transform=''; fit.style.marginBottom=''; } }
  s(); window.addEventListener('resize',s);
})();
</script>
</body>""",1)
    open(P+f'menu-{l}.html','w',encoding='utf8').write(s)

page = '''<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<title>Sasha Shemet’s Birthday — меню вечера · 19.12.2026</title>
<meta name="description" content="Именное меню дня рождения Саши Шемет, 19 декабря 2026, Бедугул, Бали.">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<style>
@font-face{font-family:"Cormorant SC";src:url("/menu-assets/CormorantSC-Medium.woff2") format("woff2");font-weight:500;font-display:swap}
@font-face{font-family:"Cormorant Garamond";src:url("/menu-assets/CormorantGaramond-Italic-VariableFont_wght.woff2") format("woff2");font-weight:300 700;font-style:italic;font-display:swap}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#4a0a12;overflow-x:hidden}
body{color:#f4ead9;font-family:"Cormorant SC",Georgia,serif;display:flex;flex-direction:column;align-items:center}
.head{padding:22px 16px 6px;text-align:center}
.head .t{font-family:"Cormorant Garamond",Georgia,serif;font-style:italic;font-weight:600;font-size:46px;line-height:1.05;color:#f4ead9}
.tabs{display:flex;gap:10px;justify-content:center;margin:14px 0 4px}
.tabs button{font:inherit;font-size:14px;letter-spacing:.22em;color:#f4ead9;background:transparent;border:1px solid rgba(244,234,217,.55);padding:8px 20px;border-radius:999px;cursor:pointer}
.tabs button[aria-selected="true"]{background:#f4ead9;color:#6b0f1a;border-color:#f4ead9}
.frame{width:100%;max-width:800px;border:0;display:block;height:1131px;background:#4a0a12}
.panel[hidden]{display:none}
.panel{width:100%;display:flex;flex-direction:column;align-items:center}
.tools{margin:4px 0 30px;display:flex;flex-wrap:wrap;justify-content:center;gap:10px;padding:0 12px}
.tools a{font-size:13px;white-space:nowrap;letter-spacing:.18em;color:#f4ead9;border:1px solid rgba(244,234,217,.55);padding:8px 14px;border-radius:999px;text-decoration:none}
.tools a:hover{background:rgba(244,234,217,.12)}
@font-face{font-family:"Cormorant Garamond";src:url("/menu-assets/CormorantGaramond-VariableFont_wght.woff2") format("woff2");font-weight:300 700;font-style:normal;font-display:swap}
.idea{width:calc(100% - 28px);max-width:640px;margin:16px auto 6px}
.idea-card{position:relative;background:radial-gradient(120% 120% at 20% 0%,#f9f1e4 0%,#f3e8d6 55%,#eadcc6 100%);color:#4d0b14;border:1px solid rgba(226,200,143,.7);border-radius:8px;padding:32px 26px 28px;text-align:center;box-shadow:0 16px 40px rgba(0,0,0,.35)}
.idea-card::before{content:"";position:absolute;inset:7px;border-radius:4px;border:1px solid rgba(107,15,26,.3);pointer-events:none}
.idea-k{font-family:"Cormorant SC",serif;font-weight:500;font-size:13px;letter-spacing:.38em;padding-left:.38em;text-transform:uppercase;color:#6b0f1a}
.idea-h{font-family:"Cormorant Garamond",Georgia,serif;font-style:italic;font-weight:600;font-size:42px;line-height:1.05;color:#6b0f1a;margin:8px 0 0}
.idea-orn{display:flex;align-items:center;justify-content:center;gap:10px;margin:14px auto 16px;width:60%;color:#6b0f1a}
.idea-orn i{flex:1;height:1px;background:linear-gradient(90deg,transparent,rgba(107,15,26,.65))}
.idea-orn i.r{background:linear-gradient(90deg,rgba(107,15,26,.65),transparent)}
.idea-card p{font-family:"Cormorant Garamond",Georgia,serif;font-weight:500;font-size:21px;line-height:1.38;margin:0 0 12px;color:#3f0a12;text-wrap:pretty;text-align:left;hyphens:auto}
.idea-card p.last{font-style:italic;font-weight:600;font-size:23px;color:#6b0f1a;margin:16px 0 0;text-align:center}
@media (max-width:380px){.idea-card{padding:28px 18px 24px}.idea-h{font-size:38px}.idea-card p{font-size:20px}}
</style>
</head>
<body>
<div class="head">
  <div class="t">Sasha Shemet’s Birthday</div>
  <div class="tabs" role="tablist">
    <button role="tab" data-lang="ru" aria-selected="true">Русский</button>
    <button role="tab" data-lang="en" aria-selected="false">English</button>
  </div>
</div>

<div class="panel" id="p-ru">
  <div class="idea" lang="ru">
  <div class="idea-card">
    <div class="idea-k">Идея вечера</div>
    <h2 class="idea-h">Вечер разговоров</h2>
    <div class="idea-orn" aria-hidden="true"><i></i><svg width="46" height="14" viewBox="0 0 46 14" fill="none" stroke="currentColor" stroke-width=".9" stroke-linecap="round"><path d="M2 7c6 0 8-5 12-5s3 6-1 5 0-5 4-4"/><path d="M44 7c-6 0-8-5-12-5s-3 6 1 5 0-5-4-4"/><path d="M23 2.5 26 7l-3 4.5L20 7z" fill="currentColor" stroke="none"/></svg><i class="r"></i></div>
    <p>У этого вечера нет программы — и это специально. Никаких ведущих, конкурсов и расписания.</p>
    <p>Нам хочется собрать вечер настоящих разговоров: неспешных, честных, глубоких. Главная ценность сегодня — люди за столом и то, что рождается между ними.</p>
    <p>Чем больше будет диалогов, тем удачнее получится вечер. Знакомьтесь, задавайте вопросы, спорьте, слушайте. А если разговор вдруг затихнет — на столе вас ждут карточки с вопросами.</p>
    <p class="last">Давайте вместе сделаем его вечером интеллектуальных бесед.</p>
  </div>
  </div>
  <iframe class="frame" src="/menu-ru" title="Меню вечера — русская версия" scrolling="no"></iframe>
  <div class="tools">
    <a href="/menu-ru.png" download="sasha-birthday-menu-ru.png">Скачать PNG</a>
    <a href="/menu-ru.pdf" download="sasha-birthday-menu-ru.pdf">Скачать PDF</a>
    <a href="/">К приглашению</a>
  </div>
</div>

<div class="panel" id="p-en" hidden>
  <div class="idea" lang="en">
  <div class="idea-card">
    <div class="idea-k">The idea</div>
    <h2 class="idea-h">An evening of conversations</h2>
    <div class="idea-orn" aria-hidden="true"><i></i><svg width="46" height="14" viewBox="0 0 46 14" fill="none" stroke="currentColor" stroke-width=".9" stroke-linecap="round"><path d="M2 7c6 0 8-5 12-5s3 6-1 5 0-5 4-4"/><path d="M44 7c-6 0-8-5-12-5s-3 6 1 5 0-5-4-4"/><path d="M23 2.5 26 7l-3 4.5L20 7z" fill="currentColor" stroke="none"/></svg><i class="r"></i></div>
    <p>There is no program tonight — and that’s on purpose. No host, no contests, no schedule.</p>
    <p>We want to gather an evening of real conversations: unhurried, honest and deep. The true value tonight is the people at the table and what happens between them.</p>
    <p>The more conversations, the better the evening. Meet each other, ask questions, argue, listen. And if a conversation fades, the question cards on the table are there to help.</p>
    <p class="last">Let’s make it an evening of meaningful talk together.</p>
  </div>
  </div>
  <iframe class="frame" src="/menu-en" title="Dinner menu — English version" scrolling="no"></iframe>
  <div class="tools">
    <a href="/menu-en.png" download="sasha-birthday-menu-en.png">Download PNG</a>
    <a href="/menu-en.pdf" download="sasha-birthday-menu-en.pdf">Download PDF</a>
    <a href="/">Back to invitation</a>
  </div>
</div>

<script>
(function(){
  var tabs=[].slice.call(document.querySelectorAll('.tabs button'));
  function size(){
    var w=document.documentElement.clientWidth, k=w<800 ? w/800 : 1;
    [].forEach.call(document.querySelectorAll('.frame'), function(f){ f.style.height=(1131*k)+'px'; });
  }
  function pick(l,push){
    tabs.forEach(function(b){ b.setAttribute('aria-selected', b.dataset.lang===l ? 'true':'false'); });
    document.getElementById('p-ru').hidden = l!=='ru';
    document.getElementById('p-en').hidden = l!=='en';
    if(push){ try{ history.replaceState(null,'','#'+l); }catch(e){} }
    size();
  }
  tabs.forEach(function(b){ b.addEventListener('click', function(){ pick(b.dataset.lang,true); }); });
  window.addEventListener('resize', size);
  var h=(location.hash||'').replace('#','');
  pick(h==='en' ? 'en' : 'ru', false);
})();
</script>
</body>
</html>
'''
open(P+'menu.html','w',encoding='utf8').write(page)
print('published')
