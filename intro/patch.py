import re
BASE='/workspace/sasha-invite/'
ORN='<div class="{c}-orn" aria-hidden="true"><i></i><svg width="46" height="14" viewBox="0 0 46 14" fill="none" stroke="currentColor" stroke-width=".9" stroke-linecap="round"><path d="M2 7c6 0 8-5 12-5s3 6-1 5 0-5 4-4"/><path d="M44 7c-6 0-8-5-12-5s-3 6 1 5 0-5-4-4"/><path d="M23 2.5 26 7l-3 4.5L20 7z" fill="currentColor" stroke="none"/></svg><i class="r"></i></div>'
RU=["У этого вечера нет программы — и это специально. Никаких ведущих, конкурсов и расписания.",
"Нам хочется собрать вечер настоящих разговоров: неспешных, честных, глубоких. Главная ценность сегодня — люди за столом и то, что рождается между ними.",
"Чем больше будет диалогов, тем удачнее получится вечер. Знакомьтесь, задавайте вопросы, спорьте, слушайте. А если разговор вдруг затихнет — на столе вас ждут карточки с вопросами.",
"Давайте вместе сделаем его вечером интеллектуальных бесед."]
EN=["There is no program tonight — and that’s on purpose. No host, no contests, no schedule.",
"We want to gather an evening of real conversations: unhurried, honest and deep. The true value tonight is the people at the table and what happens between them.",
"The more conversations, the better the evening. Meet each other, ask questions, argue, listen. And if a conversation fades, the question cards on the table are there to help.",
"Let’s make it an evening of meaningful talk together."]
def block(c,label,head,paras):
    ps='\n'.join(f'    <p{" class=\"last\"" if i==len(paras)-1 else ""}>{t}</p>' for i,t in enumerate(paras))
    return f'<div class="{c}-card">\n    <div class="{c}-k">{label}</div>\n    <h2 class="{c}-h">{head}</h2>\n    {ORN.format(c=c)}\n{ps}\n  </div>'

# ---- index
p=BASE+'public/index.html'; s=open(p,encoding='utf8').read()
if 'id="idea"' not in s:
    css='''/* idea of the evening */
.idea{padding:40px 0 18px}
.idea-card{position:relative;background:radial-gradient(120% 120% at 20% 0%,#f9f1e4 0%,#f3e8d6 55%,#eadcc6 100%);color:#4d0b14;border:1px solid rgba(226,200,143,.7);border-radius:8px;padding:34px 24px 30px;text-align:center;box-shadow:0 16px 40px rgba(0,0,0,.35)}
.idea-card::before{content:"";position:absolute;inset:7px;border-radius:4px;border:1px solid rgba(107,15,26,.3);pointer-events:none}
.idea-k{font-family:var(--serif);font-size:13px;font-weight:600;letter-spacing:.36em;padding-left:.36em;text-transform:uppercase;color:#6b0f1a}
.idea-h{font-family:var(--serif);font-style:italic;font-weight:600;font-size:42px;line-height:1.05;color:#6b0f1a;margin:8px 0 0}
.idea-orn{display:flex;align-items:center;justify-content:center;gap:10px;margin:14px auto 16px;width:70%;color:#6b0f1a}
.idea-orn i{flex:1;height:1px;background:linear-gradient(90deg,transparent,rgba(107,15,26,.65))}
.idea-orn i.r{background:linear-gradient(90deg,rgba(107,15,26,.65),transparent)}
.idea-card p{font-family:var(--serif);font-weight:500;font-size:21px;line-height:1.38;margin:0 0 12px;color:#3f0a12;text-wrap:pretty}
.idea-card p.last{font-style:italic;font-weight:600;font-size:23px;color:#6b0f1a;margin:16px 0 0}
@media (max-width:380px){.idea-card{padding:30px 18px 26px}.idea-h{font-size:38px}.idea-card p{font-size:20px}}
'''
    s=s.replace('</style>', css+'</style>',1)
    html='<section class="rv idea" id="idea">\n  '+block('idea','Идея вечера','Вечер разговоров',RU)+'\n</section>\n\n<section class="rv" id="party">'
    assert s.count('<section class="rv" id="party">')==1
    s=s.replace('<section class="rv" id="party">',html,1)
    open(p,'w',encoding='utf8').write(s)

# ---- menu page (public + generator)
CSS='''@font-face{font-family:"Cormorant Garamond";src:url("/menu-assets/CormorantGaramond-VariableFont_wght.woff2") format("woff2");font-weight:300 700;font-style:normal;font-display:swap}
.idea{width:calc(100% - 28px);max-width:640px;margin:16px auto 6px}
.idea-card{position:relative;background:radial-gradient(120% 120% at 20% 0%,#f9f1e4 0%,#f3e8d6 55%,#eadcc6 100%);color:#4d0b14;border:1px solid rgba(226,200,143,.7);border-radius:8px;padding:32px 26px 28px;text-align:center;box-shadow:0 16px 40px rgba(0,0,0,.35)}
.idea-card::before{content:"";position:absolute;inset:7px;border-radius:4px;border:1px solid rgba(107,15,26,.3);pointer-events:none}
.idea-k{font-family:"Cormorant SC",serif;font-weight:500;font-size:13px;letter-spacing:.38em;padding-left:.38em;text-transform:uppercase;color:#6b0f1a}
.idea-h{font-family:"Cormorant Garamond",Georgia,serif;font-style:italic;font-weight:600;font-size:42px;line-height:1.05;color:#6b0f1a;margin:8px 0 0}
.idea-orn{display:flex;align-items:center;justify-content:center;gap:10px;margin:14px auto 16px;width:60%;color:#6b0f1a}
.idea-orn i{flex:1;height:1px;background:linear-gradient(90deg,transparent,rgba(107,15,26,.65))}
.idea-orn i.r{background:linear-gradient(90deg,rgba(107,15,26,.65),transparent)}
.idea-card p{font-family:"Cormorant Garamond",Georgia,serif;font-weight:500;font-size:21px;line-height:1.38;margin:0 0 12px;color:#3f0a12;text-wrap:pretty}
.idea-card p.last{font-style:italic;font-weight:600;font-size:23px;color:#6b0f1a;margin:16px 0 0}
@media (max-width:380px){.idea-card{padding:28px 18px 24px}.idea-h{font-size:38px}.idea-card p{font-size:20px}}
'''
def patch_menu(p):
    s=open(p,encoding='utf8').read()
    if 'class="idea"' in s: return
    s=s.replace('</style>', CSS+'</style>',1)
    a='<div class="panel" id="p-ru">\n'
    b='<div class="panel" id="p-en" hidden>\n'
    assert s.count(a)==1 and s.count(b)==1
    s=s.replace(a, a+'  <div class="idea" lang="ru">\n  '+block('idea','Идея вечера','Вечер разговоров',RU)+'\n  </div>\n',1)
    s=s.replace(b, b+'  <div class="idea" lang="en">\n  '+block('idea','The idea','An evening of conversations',EN)+'\n  </div>\n',1)
    open(p,'w',encoding='utf8').write(s)
patch_menu(BASE+'public/menu.html')
patch_menu(BASE+'menu/publish.py')
print('ok')
