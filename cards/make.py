import sys
from build_cards import *
from cards_data import CARDS

mode = sys.argv[1]  # print | preview
fp = sys.argv[2]

def marks_svg(cols_x, rows_y, W, H):
    # thin crop marks outside the card grid, aligned with each card edge
    L = []
    gap, ln = 1.0, 3.5
    for x in cols_x:
        L.append(f'<line x1="{x}" y1="{rows_y[0]-gap-ln}" x2="{x}" y2="{rows_y[0]-gap}"/>')
        L.append(f'<line x1="{x}" y1="{rows_y[-1]+gap}" x2="{x}" y2="{rows_y[-1]+gap+ln}"/>')
    for y in rows_y:
        L.append(f'<line x1="{cols_x[0]-gap-ln}" y1="{y}" x2="{cols_x[0]-gap}" y2="{y}"/>')
        L.append(f'<line x1="{cols_x[-1]+gap}" y1="{y}" x2="{cols_x[-1]+gap+ln}" y2="{y}"/>')
    return f'<svg class="marks" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm" stroke="#8a7a70" stroke-width="0.15">' + ''.join(L) + '</svg>'

CW, CH = 63, 88
ML, MT = (210 - 3*CW)/2, (297 - 3*CH)/2
xs = [ML + k*CW for k in range(4)]
ys = [MT + k*CH for k in range(4)]

PRINT_CSS = f"""
@page{{size:A4 portrait;margin:0}}
html,body{{margin:0;padding:0;background:#fff}}
.sheet{{position:relative;width:210mm;height:297mm;overflow:hidden;page-break-after:always;background:#fff}}
.sheet .grid{{position:absolute;left:{ML}mm;top:{MT}mm;display:grid;grid-template-columns:repeat(3,{CW}mm);grid-template-rows:repeat(3,{CH}mm)}}
.sheet .marks{{position:absolute;left:0;top:0}}
.cell{{position:relative;width:{CW}mm;height:{CH}mm}}
"""

def sheet(cells, mirror=False):
    return f'<div class="sheet">{marks_svg(xs, ys, 210, 297)}<div class="grid">{"".join(cells)}</div></div>'

def doc(css, body, lang="ru"):
    return f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><style>{FONTS.replace("{FP}", fp).replace("{TP}", fp)}*{{box-sizing:border-box}}{CARD_CSS.replace("{TP}", fp)}{css}</style></head><body>{body}</body></html>'

if mode == "print":
    pages = []
    n = len(CARDS)
    sheets = (n + 8)//9
    for s in range(sheets):
        idx = list(range(s*9, min(n, s*9+9)))
        fronts = [f'<div class="cell">{front(i+1, CARDS[i])}</div>' for i in idx]
        fronts += ['<div class="cell"></div>'] * (9 - len(fronts))
        pages.append(sheet(fronts))
        # backs: mirror columns for duplex flip on the long edge
        backs = []
        for r in range(3):
            for c in range(3):
                src = r*3 + (2 - c)
                backs.append(f'<div class="cell">{back() if src < len(idx) else ""}</div>')
        pages.append(sheet(backs))
    open('print.html', 'w', encoding='utf8').write(doc(PRINT_CSS, ''.join(pages)))
    print('print.html', sheets, 'front sheets')

if mode == "preview":
    # 6 sample fronts (mix of categories) + back, on velvet
    picks = [1, 16, 25, 31, 6, 27]
    PREV_CSS = """
html,body{margin:0;background:#3a070e}
.wrap{width:1500px;min-height:100vh;padding:56px 60px 56px;background:
  radial-gradient(120% 70% at 50% 0%,rgba(255,190,170,.10),transparent 60%),
  repeating-linear-gradient(90deg,#3d0810 0px,#560b16 22px,#741322 46px,#8a1a2a 62px,#6d1020 80px,#4c0a14 104px,#3a070e 120px),#4a0a12;position:relative}
.wrap:before{content:"";position:absolute;inset:0;background:radial-gradient(80% 60% at 50% 45%,transparent 40%,rgba(20,2,5,.55) 100%)}
.hd{position:relative;text-align:center;color:#f4ead9;margin-bottom:40px}
.hd .t{font-family:"Cormorant Garamond",serif;font-style:italic;font-weight:600;font-size:72px;line-height:1.05}
.hd .s{font-family:"Cormorant SC",serif;font-weight:500;font-size:22px;letter-spacing:.36em;padding-left:.36em;margin-top:8px;color:#ecd9bd}
.grid{position:relative;display:flex;flex-wrap:wrap;gap:40px;justify-content:center;width:1380px;margin:0 auto}
.sc{width:315px;height:440px;position:relative;box-shadow:0 18px 40px rgba(10,0,2,.55),0 3px 8px rgba(10,0,2,.35);border-radius:10px;overflow:hidden}
.sc > div{transform:scale(1.3228);transform-origin:top left}
.lbl{position:relative;text-align:center;margin-top:34px;font-family:"Cormorant Garamond",serif;font-style:italic;font-size:26px;color:#e8d3b5}
"""
    items = [front(i, CARDS[i-1]) for i in picks] + [back()]
    # arrange 7 items: 4 on first row, 3 on second centered -> use grid of 4 and pad
    cells = ''.join(f'<div class="sc">{it}</div>' for it in items)
    body = f'''<div class="wrap"><div class="hd"><div class="t">Sasha Shemet’s Birthday</div><div class="s">Карточки для игры · Game cards · 19 · 12 · 2026</div></div>
<div class="grid">{cells}</div></div>'''
    open('preview.html', 'w', encoding='utf8').write(doc(PREV_CSS, body))
    print('preview.html')
