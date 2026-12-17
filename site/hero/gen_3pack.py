# Home hero slide: 3 Pack Socks NEW DROP (17 Dec 2026). Desktop 2400x630, mobile 1200x630, like the other slides.
import os, subprocess, sys
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
H=os.path.dirname(os.path.abspath(__file__)); P='/home/claude/974-social/posts/2026-12/3pack-product/'
MD='#4E0529'; GOLD='#C9A24B'; LT='#F4F1F2'
def html(W,img,imgw,pos,s):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{G.FONTS}
*{{margin:0;padding:0;box-sizing:border-box}} body{{width:{W}px;height:630px;overflow:hidden;background:{MD};font-family:Cairo;position:relative}}
.abs{{position:absolute}} .p{{font-family:Poppins;font-weight:900;line-height:.9;letter-spacing:-3px;color:#fff}}
.out{{color:transparent;-webkit-text-stroke:{3*s}px {LT}}}</style></head><body>
{''.join(f'<div class="abs" style="left:{i*504}px;top:0;width:504px;height:630px;background:url(file://{P}{im}) center/cover no-repeat;-webkit-mask-image:linear-gradient(90deg,#000 85%,transparent)"></div>' for i,im in enumerate(img))}
<div class="abs" style="right:{60*s}px;top:0;bottom:0;width:{W-imgw}px;display:flex;flex-direction:column;justify-content:center;align-items:flex-end;text-align:right">
  <div style="background:{GOLD};color:{MD};font-family:Poppins;font-weight:900;font-size:{int(20*s)}px;letter-spacing:4px;border-radius:30px;padding:6px 20px 8px">NEW DROP</div>
  <div class="p" style="font-size:{int(118*s)}px;margin-top:{int(18*s)}px">3 PACK <span class="out">SOCKS</span></div>
  <div style="direction:rtl;color:#fff;font-weight:900;font-size:{int(40*s)}px;margin-top:{int(14*s)}px">ثلاث أزواج.. <span style="color:{GOLD}">لكل طلعة</span></div>
  <div style="display:flex;align-items:center;gap:{int(26*s)}px;margin-top:{int(22*s)}px;direction:rtl">
    <div style="color:#fff;font-weight:900;font-size:{int(26*s)}px"><span style="font-family:Poppins;font-size:{int(64*s)}px"><bdi dir="ltr">89</bdi></span> ر.ق</div>
    <div style="background:#fff;color:{MD};border-radius:40px;padding:{int(8*s)}px {int(30*s)}px {int(12*s)}px;font-weight:900;font-size:{int(28*s)}px">شوفها <span style="font-family:Poppins">←</span></div>
  </div>
</div></body></html>'''
def shot(name,W,doc):
    p=f'{H}/{name}.html'; open(p,'w').write(doc)
    js=f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const pg=await b.newPage({{viewport:{{width:{W},height:630}}}});await pg.goto('file://{p}');await pg.waitForTimeout(900);await pg.screenshot({{path:'{H}/{name}.png'}});await b.close();}})()"
    subprocess.run(['node','-e',js],check=True,env={**os.environ,'PLAYWRIGHT_BROWSERS_PATH':'/opt/pw-browsers','NODE_PATH':subprocess.check_output(['npm','root','-g']).decode().strip()})
    from PIL import Image; Image.open(f'{H}/{name}.png').convert('RGB').save(f'{H}/{name}-v1.jpg',quality=88)
shot('3pack-socks-desktop',2400,html(2400,['ai-block.png','ai-fly.png'],1100,'',1.25))
shot('3pack-socks-mobile',1200,html(1200,['ai-fly.png'],520,'',.86))
