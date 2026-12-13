import subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
P='/home/claude/974-social/posts/'
FD='/home/claude/974-social/reels/2026-11/nov-deals/assets/fonts/'
FONTS=f'''@font-face{{font-family:'Cairo';font-weight:400 900;src:url(file://{FD}cairo-ar.woff2)}}
@font-face{{font-family:'Cairo';font-weight:400 900;src:url(file://{FD}cairo-lat.woff2);unicode-range:U+0000-00FF}}
@font-face{{font-family:'Poppins';font-weight:900;src:url(file:///usr/share/fonts/truetype/google-fonts/Poppins-Black.ttf)}}
@font-face{{font-family:'Poppins';font-weight:700;src:url(file:///usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}'''
M='#720842'; DK='#51022D'; GO='#C9A24B'
S=P+'2026-11/whoop5-silicone-all/cut/'
from PIL import Image as _I
os.makedirs('crop',exist_ok=True)
def cc(f):
    o='crop/'+f.replace('/','_')
    if not os.path.exists(o):
        a=_I.open(f).convert('RGBA'); a.crop(a.split()[3].point(lambda v:255 if v>20 else 0).getbbox()).save(o)
    return os.path.abspath(o)
def im(f,x,y,w,h,z=1):
    f=cc(f)
    return f'<div class="b" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z}"><img src="file://{f}"></div>'
def plus(x,y,s=110): return f'<div class="pl" style="left:{x-s/2}px;top:{y-s/2}px;width:{s}px;height:{s}px;font-size:{s*0.8}px">+</div>'
def pill(t,x,y,fs=46): return f'<div class="pi" style="left:{x}px;top:{y}px;font-size:{fs}px">{t}</div>'
def zone(x,y,w,h): return f'<div class="zn" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"></div>'
C={}
# 1) 5 bands + 1 free
b5=['pink','iceblue','orange','creamy','black']
g=''
pos=[(555,200),(725,200),(895,200),(640,560),(810,560)]
for (x,y),c in zip(pos,b5): g+=im(S+c+'.png',x,y,150,280)
C['bands-5-1']=g+plus(470,520)+zone(40,250,370,560)+im(S+'navyyellow.png',70,330,310,420)+pill('FREE',120,200)
# 2) 2 goggles + 2 masks free
G=P+'2026-11/silver-black-goggles/cut/0.png'; BR=P+'2026-12/brown-goggles/cut.png'; FM=P+'2026-11/face-mask/src/cut/'
C['goggles-2-masks']=im(BR,580,230,440,280)+im(G,580,560,440,280)+plus(500,540)+zone(30,260,410,560)+im(FM+'black.png',55,330,180,230)+im(FM+'navy.png',235,560,180,230)+pill('FREE ×2',95,200)
# 3) maroon band + free maroon socks
C['national-day']=im(P+'2026-11/waterproof/src/cut/maroon.png',580,260,440,520)+plus(500,540)+zone(40,250,400,600)+im(P+'2026-11/grip-socks/cut/maroon.png',90,330,300,470)+pill('FREE',150,200)+f'<div class="tg" style="left:0;right:0;top:880px">طقم اليوم الوطني</div>'
# 4) whoop band + charm 50%
C['charm-half']=im(S+'black.png',600,250,400,520)+plus(500,540)+zone(40,300,400,480)+im(P+'2026-11/enamel-charms/cut/03-pink-car.png',60,420,360,200)+pill('-50%',140,240)
# 5) 3 runner socks = 149
R=P+'2026-11/runner-pro/cut/'
C['runner-3']=im(R+'white.png',50,230,270,500)+plus(375,480,80)+im(R+'blue.png',405,230,270,500)+plus(705,480,80)+im(P+'2026-11/runner-v2/src/cut/sideR.png',760,250,270,480)+pill('3 = 149 QAR',300,820,58)
# 6) 3 grip = 99
GR=P+'2026-11/grip-socks/cut/'
C['grip-3']=im(GR+'grey.png',50,230,270,500)+plus(375,480,80)+im(GR+'maroon.png',405,230,270,500)+plus(705,480,80)+im(GR+'blue.png',760,230,270,500)+pill('3 = 99 QAR',320,820,58)
for k,body in C.items():
    html=f'''<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}
body{{width:1080px;height:1080px;background:#F4F1F2;position:relative;overflow:hidden;font-family:Cairo}}
.b{{position:absolute;display:flex;align-items:center;justify-content:center}}
.b img{{max-width:100%;max-height:100%;object-fit:contain;filter:drop-shadow(0 18px 22px rgba(81,2,45,.18))}}
.pl{{position:absolute;border-radius:50%;background:{M};color:#fff;display:flex;align-items:center;justify-content:center;font-family:Poppins;font-weight:900;line-height:1;padding-bottom:.08em;z-index:5}}
.pi{{position:absolute;background:{GO};color:{DK};font-family:Poppins;font-weight:900;border-radius:60px;padding:6px 34px;white-space:nowrap;z-index:6;box-shadow:0 8px 20px rgba(81,2,45,.2)}}
.zn{{position:absolute;border:4px dashed {GO};border-radius:40px;background:rgba(201,162,75,.08)}}
.tg{{position:absolute;text-align:center;font-weight:900;font-size:52px;color:{M}}}
</style></head><body>{body}</body></html>'''
    open(k+'.html','w').write(html)
    js=f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:1080}}}});await p.goto('file://'+process.cwd()+'/{k}.html');await p.waitForTimeout(700);await p.screenshot({{path:'{k}.png'}});await b.close();}})()"
    subprocess.run(['node','-e',js],check=True)
    subprocess.run(['python3','-c',f"from PIL import Image;Image.open('{k}.png').convert('RGB').save('974-bundle-{k}.jpg',quality=90)"],check=True)
print('ok')
