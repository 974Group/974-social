# Universal Fitbit Air FABRIC box — same die as the nylon-loop box (packaging/fitbit-box):
# 70 W x 95 H x 25 D mm, 300 dpi, panels stacked: flap / front / side / back (rotated) / glue.
# New: a vertical window cut in the middle of the front so the band colour shows; colour goes on a sticker.
import sys
sys.path.insert(0, '/home/claude/974-social/posts/2026-11/best-sellers-3')
from gen import FONTS
from playwright.sync_api import sync_playwright
B = '/home/claude/974-social/packaging/fitbit-box/'
LW = '/home/claude/974-social/posts/2026-11/pilates-socks/src/logo-black.png'
ANTON = '/home/claude/974-social/posts/2026-11/gta/fonts/anton.woff2'
BAND = '/home/claude/974-social/products/fitbit-fabric-blush/src/'
PX = 300/25.4                      # px per mm
BG, FG, STRIPE, GOLD = '#E6E6E4', '#111111', '#F26A1B', '#111111'
# window in FRONT-panel coordinates (px); front panel = 898 x 1122 (70 x 95 mm + 3 mm side bleed)
WIN_W, WIN_H = round(22*PX), round(42*PX)
WIN_X = (898 - WIN_W)//2; WIN_Y = round(38*PX)   # same spot as the printed sample

def stripes(h=355, y0=34, hh=None):
    # twill-weave motif as plain vector shapes (no SVG <pattern>: Chrome rasterises patterns in PDF -> blurry)
    hh = h - 2*y0 if hh is None else hh
    import math
    a = math.radians(-28); ca, sa = math.cos(a), math.sin(a)
    shapes = []
    for j in range(-12, 40):
        for i in range(-8, 40):
            for (bx, by) in ((2, 4), (24, 19)):
                x = i*44 + bx; y = j*30 + by
                X = x*ca - y*sa; Y = x*sa + y*ca
                if -60 < X < 960 and y0-40 < Y < y0+hh+40:
                    shapes.append(f'<rect x="{X:.1f}" y="{Y:.1f}" width="34" height="9" rx="4.5" transform="rotate(-28 {X:.1f} {Y:.1f})" fill="{STRIPE}"/>')
    return (f'<svg width="898" height="{h}" style="position:absolute;left:0;top:0">'
            f'<defs><clipPath id="c{h}"><rect x="0" y="{y0}" width="898" height="{hh}"/></clipPath></defs>'
            f'<g clip-path="url(#c{h})">{"".join(shapes)}</g></svg>')

VARIANT = 'C'
def front(band=None, v=None):
    v = v or VARIANT
    win_inner = (f'<div class="tray"></div><img src="file://{band}" style="position:absolute;top:-20px;left:50%;transform:translateX(-50%);height:{round(52*PX)}px">' if band else '')
    win = f'<div class="win" style="left:{WIN_X}px;top:{WIN_Y}px;width:{WIN_W}px;height:{WIN_H}px;z-index:2">{win_inner}</div>'
    strip = f'<div class="abs" style="left:0;right:0;bottom:0;height:100px;overflow:hidden">{stripes(100, 14, 86)}</div>'
    if v == 'C':   # big horizontal logo on top, window lower (like the sample)
        return f'''<img class="abs" src="file://{LW}" style="left:62px;top:34px;width:620px">{win}
<div class="abs en" style="left:70px;top:{WIN_Y-46}px;font-weight:700;font-size:22px;letter-spacing:7px;color:{STRIPE}">FABRIC BAND</div>
<div class="abs ar" style="right:70px;top:{WIN_Y-54}px;font-size:26px;font-weight:700;opacity:.8">سير فابريك لـ <span class="en">Fitbit Air</span></div>
<div class="abs ar" style="left:0;right:0;top:{WIN_Y+WIN_H+24}px;text-align:center;font-size:24px;font-weight:700;opacity:.75">يتسكر باللزقة · خفيف · يتنفس</div>{strip}'''
    if v == 'A':   # huge logo behind the window
        LWD = 790; LH = round(LWD*665/1196)
        return f'''<img class="abs" src="file://{LW}" style="left:{(898-LWD)//2}px;top:{WIN_Y+WIN_H//2-LH//2}px;width:{LWD}px">{win}
<div class="abs en" style="left:0;right:0;top:{WIN_Y-150}px;text-align:center;font-weight:700;font-size:26px;letter-spacing:8px">FABRIC BAND · FITBIT AIR</div>
<div class="abs ar" style="left:0;right:0;top:{WIN_Y+WIN_H+60}px;text-align:center;font-size:28px;font-weight:700;opacity:.8">سير فابريك لـ <span class="en">Fitbit Air</span> · يتسكر باللزقة · خفيف</div>{strip}'''
    # B: big logo standing up on the left, text on the right
    L = 420; T = round(L*665/1196)
    return f'''<img class="abs" src="file://{LW}" style="left:{176 - L//2}px;top:{WIN_Y+WIN_H//2-T//2}px;width:{L}px;transform:rotate(-90deg)">{win}
<div class="abs en" style="left:{WIN_X+WIN_W+40}px;top:{WIN_Y+10}px;width:230px;font-weight:700;font-size:26px;letter-spacing:6px;line-height:1.4">FABRIC<br>BAND</div>
<div class="abs ar" style="left:{WIN_X+WIN_W+40}px;top:{WIN_Y+110}px;width:230px;text-align:left;font-size:26px;font-weight:700;line-height:1.5;opacity:.8">سير فابريك<br>لـ <span class="en">Fitbit Air</span></div>
<div class="abs ar" style="left:{WIN_X+WIN_W+40}px;top:{WIN_Y+WIN_H-90}px;width:230px;text-align:left;font-size:22px;font-weight:700;line-height:1.6;opacity:.7">يتسكر باللزقة<br>خفيف · يتنفس</div>{strip}'''

def die(band=None, bc=None, colour=None):
    return f'''<div class="die">
 <div class="p flap"><div class="abs tag2" style="left:0;right:0;top:34px;text-align:center">FABRIC · FITBIT AIR</div>
   <img class="abs" src="file://{LW}" style="left:50%;top:{round(15.5*PX)}px;transform:translateX(-50%);width:140px"></div>
 <div class="p front">{front(band)}</div>
 <div class="p side"><div class="loops">{stripes(295, 28)}</div>
   <div class="abs pill">FABRIC · FITBIT AIR</div></div>
 <div class="p back"><div class="rot">
  <img class="abs" src="file://{LW}" style="left:87px;top:56px;width:170px">
  <div class="abs ar" style="left:87px;right:87px;top:170px;font-size:28px;font-weight:800;line-height:1.7">
   براند قطري بفخر.<br><span style="font-weight:500;opacity:.8">سيور بجودة عالية ترفع ستايلك اليومي. شكراً إنك تدعم مشروع محلي.</span></div>
  <div class="abs en" style="left:87px;right:87px;top:420px;font-size:18px;font-weight:500;line-height:1.55;opacity:.8">
   Proudly founded in Qatar. Premium bands that elevate your everyday style. Thank you for supporting a local business.</div>
  <div class="abs" style="left:0;right:0;top:560px;height:90px;overflow:hidden">{stripes(90, 10, 70)}</div>
  <div class="qr" style="left:87px;bottom:60px;width:220px"><img src="file://{B}qr.png"></div>
  <div class="abs ar" style="left:87px;bottom:300px;font-size:20px;font-weight:700;opacity:.85">امسح وتسوّق مباشرة</div>
  <div class="abs en" style="left:330px;bottom:75px;font-weight:700;font-size:16px;line-height:1.6">974GROUP.NET<br>+974 5555 6278<br>@974.Group</div>
  {barcode(bc, colour)}
  <div class="abs en" style="left:87px;bottom:24px;font-size:11px;letter-spacing:2px;opacity:.6">MADE IN CHINA · DESIGNED IN QATAR</div>
 </div></div>
 <div class="p glue"></div>
 <svg class="cut" width="898" height="3046"><rect x="{round(449-20*PX)}" y="{round(9*PX)}" width="{round(40*PX)}" height="{round(4.5*PX)}" rx="{round(2.25*PX)}" fill="none" stroke="#E3001B" stroke-width="2"/><rect x="{WIN_X}" y="{295+WIN_Y}" width="{WIN_W}" height="{WIN_H}" rx="{round(4*PX)}" fill="none" stroke="#E3001B" stroke-width="2"/></svg>
</div>'''

CSS = f'''{FONTS}
@font-face{{font-family:Anton;src:url(file://{ANTON})}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{background:#333;font-family:Cairo;display:flex;gap:60px;padding:40px;align-items:flex-start}}
.die{{position:relative;width:898px;height:3046px;overflow:hidden;background:{BG};color:{FG}}}
.p{{position:absolute;left:0;width:898px;overflow:hidden}}
.flap{{top:0;height:295px}} .front{{top:295px;height:1122px}} .side{{top:1417px;height:295px}} .back{{top:1712px;height:1122px}} .glue{{top:2834px;height:212px;background:#D6D6D4}}
.back .rot{{position:absolute;inset:0;transform:rotate(180deg)}}
.abs{{position:absolute}} .en{{font-family:Poppins;direction:ltr}} .ar{{direction:rtl}}
.tag2{{font-family:Poppins;font-weight:700;letter-spacing:4px;font-size:18px}}
.tag{{display:flex;align-items:center;gap:14px}} .tag span{{font-family:Poppins;font-weight:700;letter-spacing:4px;font-size:18px;color:{GOLD}}}
.tag b{{display:block;width:200px;height:52px;border:3px solid {GOLD};border-radius:26px}}
.win{{position:absolute;border-radius:{round(4*PX)}px;overflow:hidden;background:#F4F1F2;outline:3px solid #111;outline-offset:12px;display:flex;align-items:center;justify-content:center}}
.tray{{position:absolute;inset:0;background:linear-gradient(180deg,#E9E5E0 0%,#F7F5F2 18%,#F7F5F2 85%,#E9E5E0 100%)}}
.win span{{font-family:Poppins;color:#999;font-size:22px;text-align:center;line-height:1.5}}
.loops{{position:absolute;inset:0}} .loops i{{position:absolute;background:{STRIPE};border-radius:999px}}
.pill{{left:50%;top:50%;transform:translate(-50%,-50%);background:{BG};padding:14px 36px;border-radius:999px;font-family:Poppins;font-weight:700;letter-spacing:4px;font-size:20px;white-space:nowrap}}
.qr{{position:absolute;background:#fff;border-radius:14px;padding:10px}} .qr img{{display:block;width:100%}}
.bc{{width:220px;height:130px;background:#fff;border-radius:10px;display:flex;align-items:center;justify-content:center}} .bc span{{font-family:Poppins;color:#bbb;font-size:16px;letter-spacing:3px;text-align:center}}
.bcx{{width:230px;background:#fff;border-radius:10px;padding:8px 10px 6px;text-align:center;color:#111}} .bcx img{{display:block;width:100%;height:62px}}
.bcx div{{font-family:Poppins;font-weight:600;font-size:13px;letter-spacing:3px;margin-top:2px}} .bcx small{{font-family:Poppins;font-weight:700;font-size:12px;letter-spacing:2px;text-transform:uppercase}}
.cut{{position:absolute;left:0;top:0;pointer-events:none}}
.mk{{position:relative;width:898px;height:1122px;overflow:hidden;background:{BG};color:{FG};box-shadow:0 30px 60px rgba(0,0,0,.4)}}'''

def barcode(bc, colour):
    if not bc:
        # white pad 27 x 17 mm where the 25 x 15 mm barcode sticker goes
        return f'<div class="abs" style="right:87px;bottom:60px;width:{round(27*PX)}px;height:{round(17*PX)}px;background:#fff;border-radius:{round(1.5*PX)}px"></div>'
    import sys; sys.path.insert(0, B); from c128 import code128c
    path = f'/tmp/bc-{bc}.png'; code128c(bc, path)
    return (f'<div class="abs bcx" style="right:87px;bottom:40px"><img src="file://{path}">'
            f'<div>{bc}</div><small>{colour}</small></div>')

def page(inner):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{inner}</body></html>'


with sync_playwright() as p:
    br = p.chromium.launch()
    cols = ['grey', 'blush', 'fog', 'olive']
    for v in 'C':
        mk = ''.join(f'<div class="mk">{front("/home/claude/974-social/packaging/fitbit-fabric/strips/" + c + ".png", v)}</div>' for c in cols)
        open(f'box-white-mock-{v}.html', 'w').write(page(mk).replace('body{', 'body{background:#D9D4CE;'))
        pg2 = br.new_page(viewport={'width': 4*898 + 5*60, 'height': 1122 + 80})
        pg2.goto(f'file:///home/claude/974-social/packaging/fitbit-fabric/box-white-mock-{v}.html'); pg2.wait_for_timeout(600)
        pg2.screenshot(path=f'974-fitbit-fabric-white-box-mockup-{v}.png')
    import shutil
    OUT='/mnt/user-data/outputs/packaging/'
    pgp = br.new_page()
    for v in 'C':
        globals()["VARIANT"] = v
        html = page(die(None)).replace('body{background:#333;', 'body{background:#fff;').replace('padding:40px;', 'padding:0;')
        fn=f'/home/claude/974-social/packaging/fitbit-fabric/box-white-print-{v}.html'; open(fn,'w').write(html)
        pgp.goto('file://'+fn); pgp.wait_for_timeout(700)
        pdf=OUT+f'974-fitbit-fabric-white-box-70x95-{v}.pdf'
        pgp.pdf(path=pdf, width=f'{898/PX:.2f}mm', height=f'{3046/PX:.2f}mm', scale=96/300, print_background=True)
        shutil.copy(pdf, pdf[:-4]+'.ai')
        pgd = br.new_page(viewport={'width': 1000, 'height': 3300}); pgd.goto('file://'+fn); pgd.wait_for_timeout(500)
        pgd.locator('.die').screenshot(path=f'974-fitbit-fabric-white-box-70x95-{v}-dieline-300dpi.png')
    br.close()
