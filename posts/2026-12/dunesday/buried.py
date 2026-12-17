# DUNESDAY v2 (owner reference 17 Dec): both goggles half-buried in green sand, thin wide title.
# Composite in PIL (sand foreground cut from the same background so the goggles sink in), text in HTML.
import sys, os, math
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
A='/home/claude/974-social/assets/'
BROWN=Image.open(A+'brown-goggles/brown-edition-cut.png').convert('RGBA')
GREEN=Image.open(A+'green-goggles/green-edition-cut.png').convert('RGBA')

def cover(path,W,H,yfrac=.5):
    im=Image.open(path).convert('RGB'); s=max(W/im.width,H/im.height)
    im=im.resize((math.ceil(im.width*s),math.ceil(im.height*s)),Image.LANCZOS)
    x=(im.width-W)//2; y=int((im.height-H)*yfrac); return im.crop((x,y,x+W,y+H))

def tint(img,amt=.06,col=(40,120,95)):
    # a little green bounce light so the product sits in the scene
    rgb=img.convert('RGB'); ov=Image.new('RGB',img.size,col)
    out=Image.blend(rgb,ov,amt); out.putalpha(img.getchannel('A')); return out

def bury(bg,prod,x,y,w,rot,sink=.36,phase=0):
    """paste prod at (x,y) width w rotated rot; then repaint bg's sand over the bottom `sink` of it along a wavy line."""
    p=prod.resize((w,int(prod.height*w/prod.width)),Image.LANCZOS).rotate(rot,expand=True,resample=Image.BICUBIC)
    p=tint(p)
    W,H=bg.size; comp=bg.copy().convert('RGBA')
    # contact shadow
    sh=Image.new('L',(W,H),0); d=ImageDraw.Draw(sh)
    line_y=y+int(p.height*(1-sink))
    d.ellipse((x+p.width*.05,line_y-28,x+p.width*.95,line_y+34),fill=150); sh=sh.filter(ImageFilter.GaussianBlur(22))
    comp=Image.composite(Image.new('RGBA',(W,H),(4,18,14,255)),comp,sh.point(lambda v:int(v*.8)))
    comp.alpha_composite(p,(x,y))
    # sand mask: below a wavy line across the product's width, feathered
    m=Image.new('L',(W,H),0); pts=[]
    for i in range(0,p.width+1,8):
        xx=x+i; yy=line_y+10*math.sin(i/p.width*math.pi*2.2+phase)+6*math.sin(i/37.+phase)
        pts.append((xx,yy))
    pts+= [(x+p.width,H),(x,H)]
    ImageDraw.Draw(m).polygon(pts,fill=255)
    m=m.filter(ImageFilter.GaussianBlur(3))
    # fade the mask out at the product's left/right ends so it blends into the ground
    comp=Image.composite(bg.convert('RGBA'),comp,m)
    # thin sand lip highlight along the line
    lip=Image.new('L',(W,H),0); ImageDraw.Draw(lip).line(pts[:-2],fill=120,width=5); lip=lip.filter(ImageFilter.GaussianBlur(4))
    comp=Image.composite(Image.new('RGBA',(W,H),(180,225,205,255)),comp,lip.point(lambda v:int(v*.35)))
    return comp

def scene(kind):
    if kind=='post':
        W,H=1080,1350; bg=cover(D+'/bg-sand-post.png',W,H,.35)
        c=bury(bg,BROWN,34,640,520,6,phase=.4)
        c=bury(c,GREEN,548,676,500,-6,phase=2.1)
    else:
        W,H=1080,1920; bg=cover(D+'/bg-sand-story.png',W,H,.0)
        c=bury(bg,BROWN,30,960,520,6,phase=.4)
        c=bury(c,GREEN,544,1000,506,-6,phase=2.1)
    p=f'{D}/scene-{kind}.png'; c.convert('RGB').save(p); return p

SAND='#EBD8B5'; MINT='#A9E6CF'
CSS=f'''@font-face{{font-family:'Zeta';src:url(file://{D}/LexendZetta.ttf);font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1080px;overflow:hidden;font-family:Cairo;position:relative}}
.abs{{position:absolute}} .z{{font-family:Zeta;text-align:center;text-transform:uppercase}}'''
def page(kind):
    H=1350 if kind=='post' else 1920; img=scene(kind); s=0 if kind=='post' else 1
    t=[150,250][s]; f=[1080,1450][s]; pfb=[26,250][s]
    parts=f'''<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:{t-110}px;height:38px;opacity:.95">
<div class="abs z" style="left:0;right:0;top:{t-50}px;font-weight:300;font-size:15px;letter-spacing:9px;color:#dff3ea">974 Group presents</div>
<div class="abs z" style="left:0;right:0;top:{t}px;font-weight:200;font-size:{[92,100][s]}px;letter-spacing:{[14,16][s]}px;padding-left:14px;color:{MINT};line-height:1;text-shadow:0 0 30px rgba(120,220,180,.35)">Dunesday</div>
<div class="abs z" style="left:0;right:0;top:{t+[128,140][s]}px;font-weight:300;font-size:22px;letter-spacing:14px;padding-left:14px;color:#fff">Dec <bdi dir="ltr">18</bdi> · <bdi dir="ltr">2026</bdi></div>
<div class="abs z" style="left:0;right:0;top:{f}px;font-weight:300;font-size:22px;letter-spacing:7px;padding-left:7px;color:#fff"><span style="color:{SAND}">Brown Edition</span> &nbsp;×&nbsp; <span style="color:{MINT}">Green Edition</span></div>
<div class="abs z" style="left:0;right:0;top:{f+44}px;font-weight:300;font-size:12px;letter-spacing:4px;color:#fff;opacity:.75">Magnetic day &amp; night lenses · Anti-fog · Sand &amp; dust proof</div>
<div class="abs" style="left:0;right:0;top:{f+72}px;text-align:center;direction:rtl;color:#fff;font-weight:900;font-size:26px"><span style="font-family:Poppins;font-weight:900;font-size:56px;color:#fff"><bdi dir="ltr">319</bdi></span> ر.ق <span style="font-weight:700;font-size:22px;opacity:.85">للحبة</span></div>'''
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{G.FONTS}{G.payfoot.css(1.0,text='#fff',label='#fff')}{CSS}
body{{height:{H}px;background:#06150F}} .pf{{bottom:{pfb}px!important}}</style></head><body>
<img class="abs" src="file://{img}" style="left:0;top:0;width:1080px;height:{H}px">
<div class="abs" style="left:0;right:0;top:0;height:{int(H*.25)}px;background:linear-gradient(180deg,rgba(4,16,12,.7),rgba(4,16,12,0))"></div>
<div class="abs" style="left:0;right:0;bottom:0;height:{int(H*.34)}px;background:linear-gradient(0deg,#06150F 25%,rgba(6,21,15,.8) 55%,rgba(6,21,15,0))"></div>
{parts}<div class="pf">{G.payfoot.html()}</div></body></html>'''
# ---------- v3: + Whoop fabric bands (Espresso, Pine Green) + face masks (Beige, Green) ----------
R='/home/claude/974-social/'
ITEMS=[('Espresso band', R+'products/whoop5-fabric/cut/espresso.png','99'),
       ('Brown mask', R+'posts/2026-11/face-mask/src/cut/brown.png','39'),
       ('Army green mask', R+'posts/2026-11/face-mask/src/cut/armygreen.png','39'),
       ('Pine Green band', R+'products/whoop5-fabric/cut/pine-green.png','99')]
def trim(p):
    im=Image.open(p).convert('RGBA'); return im.crop(im.getchannel('A').point(lambda v:255 if v>8 else 0).getbbox())
def scene3(kind):
    if kind=='post':
        W,H=1080,1350; bg=cover(D+'/bg-sand-post.png',W,H,.35)
        c=bury(bg,BROWN,40,452,470,6,phase=.4); c=bury(c,GREEN,566,476,462,-6,phase=2.1)
        row,iw,x0,step=772,178,52,252
    else:
        W,H=1080,1920; bg=cover(D+'/bg-sand-story.png',W,H,.0)
        c=bury(bg,BROWN,30,700,500,6,phase=.4); c=bury(c,GREEN,556,726,494,-6,phase=2.1)
        row,iw,x0,step=1070,206,38,256
    for i,(n,f,pr) in enumerate(ITEMS):
        c=bury(c,trim(f),x0+i*step,row,iw,(-5,4,-4,5)[i],sink=.22,phase=i*1.3)
    p=f'{D}/scene3-{kind}.png'; c.convert('RGB').save(p); return p
def page3(kind):
    H=1350 if kind=='post' else 1920; img=scene3(kind); s=0 if kind=='post' else 1
    t=[150,250][s]; pfb=[26,250][s]
    lab=[1000,1318][s]; f=[1082,1420][s]; x0,step,iw=[(52,252,178),(38,256,206)][s]
    labels=''.join(f'''<div class="abs" style="left:{x0+i*step-30}px;width:{iw+60}px;top:{lab}px;text-align:center"><div class="z" style="font-weight:300;font-size:12px;letter-spacing:3px;color:#fff;font-weight:400;text-shadow:0 1px 4px rgba(0,0,0,.9),0 0 12px rgba(0,0,0,.7)">{n}</div><div style="font-family:Poppins;font-weight:800;font-size:22px;color:#fff;direction:rtl;text-shadow:0 1px 6px rgba(0,0,0,.8)"><bdi dir="ltr">{pr}</bdi> <span style="font-family:Cairo;font-size:16px">ر.ق</span></div></div>''' for i,(n,_,pr) in enumerate(ITEMS))
    parts=f'''<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:{t-110}px;height:38px;opacity:.95">
<div class="abs z" style="left:0;right:0;top:{t-50}px;font-weight:300;font-size:15px;letter-spacing:9px;color:#dff3ea">974 Group presents</div>
<div class="abs z" style="left:0;right:0;top:{t}px;font-weight:200;font-size:{[92,100][s]}px;letter-spacing:{[14,16][s]}px;padding-left:14px;color:{MINT};line-height:1;text-shadow:0 0 30px rgba(120,220,180,.35)">Dunesday</div>
<div class="abs z" style="left:0;right:0;top:{t+[128,140][s]}px;font-weight:300;font-size:22px;letter-spacing:14px;padding-left:14px;color:#fff">Dec <bdi dir="ltr">17</bdi> · <bdi dir="ltr">2026</bdi></div>
{labels}
<div class="abs z" style="left:0;right:0;top:{f}px;font-weight:300;font-size:21px;letter-spacing:6px;padding-left:6px;color:#fff"><span style="color:{SAND}">Brown Edition</span> &nbsp;×&nbsp; <span style="color:{MINT}">Green Edition</span> goggles</div>
<div class="abs" style="left:0;right:0;top:{f+34}px;text-align:center;direction:rtl;color:#fff;font-weight:900;font-size:26px"><span style="font-family:Poppins;font-weight:900;font-size:56px;color:#fff"><bdi dir="ltr">319</bdi></span> ر.ق <span style="font-weight:700;font-size:22px;opacity:.85">للنظارة</span></div>'''
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{G.FONTS}{G.payfoot.css(1.0,text='#fff',label='#fff')}{CSS}
body{{height:{H}px;background:#06150F}} .pf{{bottom:{pfb}px!important}}</style></head><body>
<img class="abs" src="file://{img}" style="left:0;top:0;width:1080px;height:{H}px">
<div class="abs" style="left:0;right:0;top:0;height:{int(H*.25)}px;background:linear-gradient(180deg,rgba(4,16,12,.7),rgba(4,16,12,0))"></div>
<div class="abs" style="left:0;right:0;bottom:0;height:{int(H*.3)}px;background:linear-gradient(0deg,#06150F 30%,rgba(6,21,15,.75) 60%,rgba(6,21,15,0))"></div>
{parts}<div class="pf">{G.payfoot.html()}</div></body></html>'''

if __name__=='__main__':
    if sys.argv[1:]==['v3']:
        G.shot('974-dunesday-v3-post',page3('post'),1350); G.shot('974-dunesday-v3-story',page3('story'),1920); sys.exit()
    G.shot('974-dunesday-v2-post',page('post'),1350)
    G.shot('974-dunesday-v2-story',page('story'),1920)
