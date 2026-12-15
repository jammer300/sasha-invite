import html, json, re
from cards_data import CARDS, CATS

MENU_SRC = open('/workspace/sasha-invite/menu/menu.src.html', encoding='utf8').read()
seal_svg = re.search(r'<div class="seal">\s*(<svg.*?</svg>)\s*</div>', MENU_SRC, re.S).group(1)

CORNER = '<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width=".9" stroke-linecap="round"><path d="M2 22C2 10 10 2 22 2"/><path d="M6 22c0-9 7-16 16-16"/><path d="M22 2c4 0 6 2 5 5-1 2-4 2-4 0 0-1 1-2 2-1"/><path d="M2 22c0 4 2 6 5 5 2-1 2-4 0-4-1 0-2 1-1 2"/><circle cx="9" cy="9" r="1.3" fill="currentColor" stroke="none"/></svg>'
ORN = '<svg width="46" height="12" viewBox="0 0 46 14" fill="none" stroke="currentColor" stroke-width=".9" stroke-linecap="round"><path d="M2 7c6 0 8-5 12-5s3 6-1 5 0-5 4-4"/><path d="M44 7c-6 0-8-5-12-5s-3 6 1 5 0-5-4-4"/><path d="M23 2.5 26 7l-3 4.5L20 7z" fill="currentColor" stroke="none"/></svg>'

ICONS = {
 "talk": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 5.5h12v8h-6l-3.5 3v-3h-2.5z"/><path d="M17.5 8.5h3v7h-2v2.5l-3-2.5h-4"/></svg>',
 "sasha": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20s-7.5-4.4-7.5-9.6A4 4 0 0 1 12 8a4 4 0 0 1 7.5 2.4C19.5 15.6 12 20 12 20z"/></svg>',
 "riddle": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"><circle cx="10.5" cy="10.5" r="6"/><path d="M15 15l5 5"/><path d="M8.8 8.8a1.8 1.8 0 1 1 2.4 1.8c-.5.2-.7.6-.7 1.1"/><circle cx="10.5" cy="13.3" r=".4" fill="currentColor"/></svg>',
 "dare": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"><path d="M7 4h10l-1 6a4 4 0 0 1-8 0z"/><path d="M12 14v5M8.5 19.5h7"/><path d="M7 6H4.5a2.5 2.5 0 0 0 3 3M17 6h2.5a2.5 2.5 0 0 1-3 3"/></svg>',
}

FONTS = """
@font-face{font-family:"Cormorant SC";src:url("{FP}CormorantSC-Regular.woff2") format("woff2");font-weight:400;font-display:block}
@font-face{font-family:"Cormorant SC";src:url("{FP}CormorantSC-Medium.woff2") format("woff2");font-weight:500;font-display:block}
@font-face{font-family:"Cormorant Garamond";src:url("{FP}CormorantGaramond-VariableFont_wght.woff2") format("woff2");font-weight:300 700;font-style:normal;font-display:block}
@font-face{font-family:"Cormorant Garamond";src:url("{FP}CormorantGaramond-Italic-VariableFont_wght.woff2") format("woff2");font-weight:300 700;font-style:italic;font-display:block}
"""

PAPER = 'url("{TP}paper-texture.png")'
VELVET_NOISE = 'url("{TP}velvet-texture.png")'

CARD_CSS = """
:root{--burg:#6b0f1a;--deep:#4a0a12;--cream:#f4ead9}
.pc{position:relative;width:63mm;height:88mm;overflow:hidden;flex:none;color:var(--burg);
  background:#f3e8d6 url("{TP}card-bg-front.jpg") center/100% 100% no-repeat;}
.pc .fr{position:absolute;inset:2.6mm;border:.25mm solid rgba(107,15,26,.55);pointer-events:none;z-index:2}
.pc .fr::before{content:"";position:absolute;inset:.8mm;border:.15mm solid rgba(107,15,26,.32)}
.pc .cn{position:absolute;width:5.5mm;height:5.5mm;z-index:3;color:var(--burg)}
.pc .cn svg{width:100%;height:100%;display:block}
.pc .cn.tl{left:3.4mm;top:3.4mm}.pc .cn.tr{right:3.4mm;top:3.4mm;transform:scaleX(-1)}
.pc .cn.bl{left:3.4mm;bottom:3.4mm;transform:scaleY(-1)}.pc .cn.br{right:3.4mm;bottom:3.4mm;transform:scale(-1)}
.pc .in{position:absolute;inset:0;z-index:4;padding:7.5mm 7mm 7mm;display:flex;flex-direction:column;align-items:center;text-align:center}
.pc .cat{display:flex;align-items:center;gap:1.4mm;font-family:"Cormorant SC",serif;font-weight:500;font-size:3.1mm;letter-spacing:.28em;padding-left:.28em;text-transform:uppercase;color:var(--burg)}
.pc .cat .ic{width:4mm;height:4mm;display:block}
.pc .cat .ic svg{width:100%;height:100%;display:block}
.pc .caten{font-family:"Cormorant Garamond",serif;font-style:italic;font-size:2.9mm;margin-top:.4mm;opacity:.8;letter-spacing:.04em}
.pc .orn{display:flex;align-items:center;justify-content:center;gap:1.6mm;width:100%;margin-top:2.2mm}
.pc .orn .ln{height:.2mm;flex:1;background:linear-gradient(90deg,transparent,rgba(107,15,26,.65))}
.pc .orn .ln.r{background:linear-gradient(90deg,rgba(107,15,26,.65),transparent)}
.pc .orn svg{width:8mm;height:auto}
.pc .body{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;width:100%;padding:1mm 0}
.pc .ru{font-family:"Cormorant Garamond",serif;font-weight:500;font-size:5.6mm;line-height:1.16;color:#4d0b14;text-wrap:balance}
.pc .ru.sm{font-size:5mm}
.pc .en{font-family:"Cormorant Garamond",serif;font-style:italic;font-weight:500;font-size:3.8mm;line-height:1.2;margin-top:3mm;color:var(--burg);opacity:.9;text-wrap:balance}
.pc .foot{width:100%;display:flex;flex-direction:column;align-items:center;gap:1.2mm;min-height:9mm;justify-content:flex-end}
.pc .num{font-family:"Cormorant SC",serif;font-size:2.7mm;letter-spacing:.25em;padding-left:.25em;opacity:.7}
.pc .ans{transform:rotate(180deg);font-family:"Cormorant Garamond",serif;font-size:2.9mm;line-height:1.15;opacity:.85}
.pc .ans b{font-weight:600}
.pc .ans i{font-style:italic;opacity:.85}

/* back */
.bk{position:relative;width:63mm;height:88mm;overflow:hidden;flex:none;color:#f1e3cf;
  background:#4a0a12 url("{TP}card-bg-back.jpg") center/100% 100% no-repeat;}
.bk .fr{position:absolute;inset:3mm;border:.25mm solid rgba(241,227,207,.6);z-index:2}
.bk .fr::before{content:"";position:absolute;inset:.8mm;border:.15mm solid rgba(241,227,207,.32)}
.bk .cn{position:absolute;width:5.5mm;height:5.5mm;z-index:3;color:#f1e3cf;opacity:.85}
.bk .cn svg{width:100%;height:100%;display:block}
.bk .cn.tl{left:3.8mm;top:3.8mm}.bk .cn.tr{right:3.8mm;top:3.8mm;transform:scaleX(-1)}
.bk .cn.bl{left:3.8mm;bottom:3.8mm;transform:scaleY(-1)}.bk .cn.br{right:3.8mm;bottom:3.8mm;transform:scale(-1)}
.bk .in{position:absolute;inset:0;z-index:4;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:8mm 6mm}
.bk .seal{width:19mm;height:19mm;filter:drop-shadow(0 1mm 1.5mm rgba(10,0,2,.5))}
.bk .seal svg{width:100%;height:100%;display:block}
.bk .t{font-family:"Cormorant Garamond",serif;font-style:italic;font-weight:600;font-size:7.4mm;line-height:1.05;margin-top:5mm;color:#f4ead9}
.bk .orn{display:flex;align-items:center;justify-content:center;gap:1.6mm;width:70%;margin-top:3mm;color:#e8d3b5}
.bk .orn .ln{height:.2mm;flex:1;background:linear-gradient(90deg,transparent,rgba(232,211,181,.7))}
.bk .orn .ln.r{background:linear-gradient(90deg,rgba(232,211,181,.7),transparent)}
.bk .orn svg{width:8mm;height:auto}
.bk .d{font-family:"Cormorant SC",serif;font-weight:500;font-size:3.3mm;letter-spacing:.32em;padding-left:.32em;margin-top:2.6mm;color:#ecd9bd}
.bk .p{font-family:"Cormorant Garamond",serif;font-style:italic;font-size:3.1mm;margin-top:1.2mm;color:#e8d3b5;opacity:.85}
"""

def corners(cls="cn"):
    return ''.join(f'<span class="{cls} {p}">{CORNER}</span>' for p in ("tl","tr","bl","br"))

def orn():
    return f'<div class="orn"><span class="ln"></span>{ORN}<span class="ln r"></span></div>'

def front(i, c):
    cat, ru, en, aru, aen = c
    ru_name, en_name = CATS[cat]
    e = html.escape
    long = len(ru) > 78
    ans = ''
    if aru:
        ans = f'<div class="ans"><b>{e(aru)}</b> · <i>{e(aen)}</i></div>'
    return f'''<div class="pc" data-cat="{cat}"><div class="fr"></div>{corners()}
<div class="in">
  <div class="cat"><span class="ic">{ICONS[cat]}</span><span>{e(ru_name)}</span></div>
  <div class="caten">{e(en_name)}</div>
  {orn()}
  <div class="body"><div class="ru{' sm' if long else ''}">{e(ru)}</div><div class="en">{e(en)}</div></div>
  <div class="foot">{ans}<div class="num">{i:02d}</div></div>
</div></div>'''

def back():
    return f'''<div class="bk"><div class="fr"></div>{corners()}
<div class="in"><div class="seal">{seal_svg}</div>
<div class="t">Sasha Shemet’s<br>Birthday</div>
{orn()}
<div class="d">19 · 12 · 2026</div>
<div class="p">Bedugul, Bali</div>
</div></div>'''
