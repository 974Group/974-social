import subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
C=os.getcwd()+'/cut/'
LOGO='/home/claude/974-social/posts/2026-11/pilates-socks/src/logo-white.png'
FD='/home/claude/974-social/reels/2026-11/nov-deals/assets/fonts/'
FONTS=f'''@font-face{{font-family:'Cairo';font-weight:400 900;src:url(file://{FD}cairo-ar.woff2)}}
@font-face{{font-family:'Cairo';font-weight:400 900;src:url(file://{FD}cairo-lat.woff2);unicode-range:U+0000-00FF}}
@font-face{{font-family:'Poppins';font-weight:700;src:url(file:///usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf)}}
@font-face{{font-family:'Poppins';font-weight:900;src:url(file:///usr/share/fonts/truetype/google-fonts/Poppins-Black.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}'''
G='#C9A24B'
ORDER=['fitbit','croc','sil','garmin','trail']
def bands(h,gap,big):
    out=''
    for k in ORDER:
        hh=int(h*big) if k=='sil' else h
        out+=f'<img src="file://{C}{k}.png" style="height:{hh}px;width:auto;object-fit:contain">'
    return f'<div class="bd" style="gap:{gap}px">{out}</div>'
def page(mob,W,H):
    if not mob:
        body=f'''<div class="pl" style="left:0;top:0;width:1480px;height:{H}px"></div>
<div class="ab" style="left:60px;top:50%;transform:translateY(-50%)">{bands(300,26,1.2)}</div>
<div class="tx" style="right:110px;top:50%;transform:translateY(-50%);width:820px">
<div class="eb" style="font-size:26px;letter-spacing:10px">THE MAROON EDIT</div>
<h2 style="font-size:90px">كل سيورنا <em>العنابية</em></h2>
<div class="sub" style="font-size:33px">مارون، برغندي وريد واين.. لووب، فتبت، أبل وقارمن</div>
<div class="btn" style="font-size:36px;padding:10px 46px 14px;margin-top:32px">تسوّق العنابي ←</div></div>'''
    else:
        body=f'''<div class="pl" style="left:0;right:0;bottom:0;height:360px"></div>
<div class="tx" style="right:56px;left:56px;top:34px">
<div style="display:flex;justify-content:space-between;align-items:flex-end">
<div><div class="eb" style="font-size:20px;letter-spacing:7px">THE MAROON EDIT</div><h2 style="font-size:66px">كل سيورنا <em>العنابية</em></h2></div>
<div class="btn" style="font-size:28px;padding:6px 30px 10px;margin-bottom:14px">تسوّق العنابي ←</div></div></div>
<div class="ab" style="left:50%;bottom:34px;transform:translateX(-50%)">{bands(250,16,1.18)}</div>'''
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}
body{{width:{W}px;height:{H}px;background:#51022D;font-family:Cairo;color:#fff;position:relative;overflow:hidden}}
.pl{{position:absolute;background:#F4F1F2}}
.tx,.ab{{position:absolute}} .tx{{direction:rtl;text-align:right}}
.eb{{font-family:Poppins;font-weight:700;color:{G};direction:ltr;text-align:right}}
h2{{font-weight:900;line-height:1.15;white-space:nowrap}} h2 em{{font-style:normal;color:{G}}}
.sub{{font-weight:700;opacity:.85;white-space:nowrap}}
.btn{{display:inline-block;background:{G};color:#2E0119;border-radius:60px;font-weight:800;white-space:nowrap}}
.bd{{display:flex;align-items:center;direction:ltr}}
.bd img{{filter:drop-shadow(0 14px 18px rgba(81,2,45,.25))}}
</style></head><body>{body}</body></html>'''
for nm,W,H,mob in (('desktop',2400,630,False),('mobile',1200,630,True)):
    name=f'maroon-{nm}'
    open(name+'.html','w').write(page(mob,W,H))
    js=f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{W},height:{H}}}}});await p.goto('file://'+process.cwd()+'/{name}.html');await p.waitForTimeout(900);await p.screenshot({{path:'{name}.png'}});await b.close();}})()"
    subprocess.run(['node','-e',js],check=True)
    subprocess.run(['python3','-c',f"from PIL import Image;Image.open('{name}.png').convert('RGB').save('{name}-v1.jpg',quality=88)"],check=True)
print('ok')
