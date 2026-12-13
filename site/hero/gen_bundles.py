import subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
LOGO='/home/claude/974-social/posts/2026-11/pilates-socks/src/logo-white.png'
FD='/home/claude/974-social/reels/2026-11/nov-deals/assets/fonts/'
FONTS=f'''@font-face{{font-family:'Cairo';font-weight:400 900;src:url(file://{FD}cairo-ar.woff2)}}
@font-face{{font-family:'Cairo';font-weight:400 900;src:url(file://{FD}cairo-lat.woff2);unicode-range:U+0000-00FF}}
@font-face{{font-family:'Poppins';font-weight:700;src:url(file:///usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf)}}
@font-face{{font-family:'Poppins';font-weight:900;src:url(file:///usr/share/fonts/truetype/google-fonts/Poppins-Black.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}'''
GOLD='#C9A24B'
T=[('5+1','<bdi>6</bdi> سيور بسعر <bdi>5</bdi>'),('2+2','نظارتين + ماسكين ببلاش'),('3=99','أي <bdi>3</bdi> دلاغات Grip'),('50%','تشارم بنص السعر')]
def tiles(sz,fs1,fs2,gap):
    return f'<div class="tl" style="gap:{gap}px">'+''.join(f'<div class="ti" style="width:{sz}px;height:{sz}px"><b style="font-size:{fs1}px">{a}</b><span style="font-size:{fs2}px">{c}</span></div>' for a,c in T)+'</div>'
def page(mob,W,H):
    if not mob:
        body=f'''<div class="tx" style="right:110px;top:50%;transform:translateY(-50%);width:880px">
<img src="file://{LOGO}" style="height:54px;margin-bottom:16px">
<div class="eb" style="font-size:26px;letter-spacing:9px">974 BUNDLES</div>
<h2 style="font-size:92px">خذ أكثر.. <em>ووفّر أكثر</em></h2>
<div class="sub" style="font-size:34px">عروض الباكجات تنزل تلقائي في السلة، بدون كود</div>
<div class="btn" style="font-size:36px;padding:10px 44px 14px;margin-top:30px">شوف العروض ←</div></div>
<div class="ab" style="left:90px;top:50%;transform:translateY(-50%)">{tiles(270,86,26,24)}</div>'''
    else:
        body=f'''<div class="tx" style="right:50px;top:36px;left:50px">
<div style="display:flex;justify-content:space-between;align-items:center">
<div><div class="eb" style="font-size:20px;letter-spacing:6px">974 BUNDLES</div><h2 style="font-size:62px">خذ أكثر.. <em>ووفّر أكثر</em></h2></div>
<div class="btn" style="font-size:28px;padding:6px 30px 10px">شوف العروض ←</div></div></div>
<div class="ab" style="left:50%;top:200px;transform:translateX(-50%)">{tiles(258,80,25,22)}</div>
<div class="sub" style="position:absolute;left:0;right:0;top:505px;text-align:center;font-size:30px;direction:rtl">العروض تنزل تلقائي في السلة، بدون كود</div>'''
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}
body{{width:{W}px;height:{H}px;background:radial-gradient(ellipse at 70% 40%,#8A1450 0%,#720842 35%,#51022D 75%,#2E0119 100%);font-family:Cairo;color:#fff;position:relative;overflow:hidden}}
.tx,.ab{{position:absolute}} .tx{{direction:rtl;text-align:right}}
.eb{{font-family:Poppins;font-weight:700;color:{GOLD};direction:ltr;text-align:right}}
h2{{font-weight:900;line-height:1.15;white-space:nowrap}} h2 em{{font-style:normal;color:{GOLD}}}
.sub{{font-weight:700;opacity:.85;white-space:nowrap}}
.btn{{display:inline-block;background:{GOLD};color:#2E0119;border-radius:60px;font-weight:800;white-space:nowrap}}
.tl{{display:flex;direction:ltr}}
.ti{{border:2px solid rgba(201,162,75,.55);border-radius:28px;background:rgba(255,255,255,.06);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 14px}}
.ti b{{font-family:Poppins;font-weight:900;color:{GOLD};line-height:1;direction:ltr}}
.ti span{{font-weight:800;margin-top:14px;line-height:1.25;direction:rtl}}
</style></head><body>{body}</body></html>'''
for nm,W,H,mob in (('desktop',2400,630,False),('mobile',1200,630,True)):
    name=f'bundles-{nm}'
    open(name+'.html','w').write(page(mob,W,H))
    js=f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{W},height:{H}}}}});await p.goto('file://'+process.cwd()+'/{name}.html');await p.waitForTimeout(900);await p.screenshot({{path:'{name}.png'}});await b.close();}})()"
    subprocess.run(['node','-e',js],check=True)
    subprocess.run(['python3','-c',f"from PIL import Image;Image.open('{name}.png').convert('RGB').save('{name}-v1.jpg',quality=88)"],check=True)
print('ok')
