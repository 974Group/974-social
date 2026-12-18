import math, numpy as np
from PIL import Image, ImageDraw, ImageFilter
S=2; SW,SH=4000*S,200*S   # 500 x 25 mm (20:1)
LX=0.04; RX=0.13   # logo offsets: right logo kept out of the 50 mm end zone
LOGO=Image.open('/home/claude/974-social/brand/logo-white/974-logo-white-transparent.png').convert('RGBA')
def logo(h,col):
    l=LOGO.resize((int(LOGO.width*h/LOGO.height),h),Image.LANCZOS); c=Image.new('RGBA',l.size,col+(255,)); c.putalpha(l.getchannel('A')); return c
def hx(c): c=c.lstrip('#'); return tuple(int(c[i:i+2],16) for i in (0,2,4))
def base(col):
    im=Image.new('RGBA',(SW,SH),hx(col)+(255,)); return im,ImageDraw.Draw(im)
def stamp(im,col,x=None,h=None):   # big 974 near each end, like the current strap
    h=h or int(SH*0.62); l=logo(h,col)
    for xx in ([int(SW*LX)] if x is None else [x]): im.alpha_composite(l,(xx,(SH-h)//2))
    im.alpha_composite(l,(SW-int(SW*RX)-l.width,(SH-h)//2))
def weave(im,a=10):  # woven elastic texture
    rng=np.random.default_rng(1); n=rng.normal(0,a,(SH,SW)).astype(np.float32)
    import cv2; n=cv2.GaussianBlur(n,(0,0),1)
    yy,xx=np.mgrid[0:SH,0:SW]; tw=4*np.sin((xx+yy)*0.9)
    arr=np.asarray(im).astype(np.float32); arr[...,:3]+= (n+tw)[...,None]; return Image.fromarray(np.clip(arr,0,255).astype(np.uint8))
LW_=int(SH*0.62*LOGO.width/LOGO.height)
LZ=[(int(SW*LX)-30*S,int(SW*LX)+LW_+30*S),(SW-int(SW*RX)-LW_-30*S,SW-int(SW*RX)+30*S)]
def clear(im,col):
    d=ImageDraw.Draw(im)
    for a,b in LZ: d.rectangle([a,0,b,SH],fill=col)
D={}
# ---------------- GREY ----------------
def g1():  # Dune contours: topo lines of sand dunes, tonal grey
    im,d=base('#7A7E85')
    for j in range(-6,16):
        pts=[(x, SH*0.5+j*26*S+28*S*math.sin(x/(260*S)+j*0.5)+12*S*math.sin(x/(90*S)+j)) for x in range(0,SW+8,8)]
        d.line(pts,fill=(150,155,162,255) if j%3 else (60,63,68,255),width=3*S)
    stamp(im,(255,255,255)); return im
def g2():  # Fade stripes + one silver reflective line
    im,d=base('#5E6168')
    for i,c in enumerate(['#6E7279','#878B92','#A2A6AC','#BDC0C5']):
        y0=int(SH*(0.12+i*0.19)); d.rectangle([0,y0,SW,y0+int(SH*0.17)],fill=c)
    d.rectangle([0,int(SH*0.48),SW,int(SH*0.52)],fill='#E9ECEF')
    stamp(im,(255,255,255)); return im
def g3():  # Checker fade: chequered flag dissolving from both ends to the middle
    im,d=base('#8A8E95'); s=20*S
    for x in range(0,SW,s):
        e=min(abs(x-LZ[0][1]),abs(x-LZ[1][0])); inside=LZ[0][1]<x<LZ[1][0]; p=max(0,1-e/(340*S)) if inside else 0
        for y in range(0,SH,s):
            if ((x//s)+(y//s))%2 and np.random.default_rng(x*7+y).random()<p*1.1: d.rectangle([x,y,x+s,y+s],fill='#3E4146')
    stamp(im,(255,255,255)); return im
# ---------------- BLACK ----------------
def b1():  # Ghost 974: tonal gloss repeat + reflective piping
    im,d=base('#111113')
    for i,x in enumerate(range(0,SW,300*S)):
        xx=x+(60*S if i%2 else 0); w=int(SH*0.42*LOGO.width/LOGO.height)
        if any(not(xx+w<a or xx>b) for a,b in LZ): continue
        im.alpha_composite(logo(int(SH*0.42),(34,34,38)),(xx,int(SH*0.29)))
    d.rectangle([0,0,SW,8*S],fill='#BFC3C8'); d.rectangle([0,SH-8*S,SW,SH],fill='#BFC3C8')
    stamp(im,(235,236,238)); return im
def b2():  # Signal: thin white serrated line (9-point edge) running along the strap
    im,d=base('#0E0E10'); n=0; tw=60*S; pts=[]
    for x in range(0,SW+tw,tw): pts+=[(x,SH*0.38),(x+tw/2,SH*0.62)]
    d.line(pts,fill='#E9EAEC',width=3*S,joint='curve'); clear(im,'#0E0E10')
    stamp(im,(255,255,255)); return im
def b3():  # Static: scan-line glitch bands
    im,d=base('#121214'); rng=np.random.default_rng(9)
    for _ in range(70):
        y=rng.integers(0,SH); x=rng.integers(0,SW); w=rng.integers(40,520)*S//2; h=rng.integers(2,7)*S
        d.rectangle([x,y,x+w,y+h],fill=(55,56,60,255) if rng.random()<.8 else (200,202,206,255))
    clear(im,'#121214'); stamp(im,(255,255,255)); return im
# ---------------- RED ----------------
def r1():  # Heat fade: red into orange-gold at the ends (matches the fire lens)
    x=np.linspace(-1,1,SW); t=np.clip(np.abs(x)*1.6-0.6,0,1)[None,:,None]
    a=np.array(hx('#E3261E'),np.float32); b=np.array(hx('#FF8A1F'),np.float32)
    arr=(a*(1-t)+b*t)*np.ones((SH,1,1)); im=Image.fromarray(arr.astype(np.uint8)).convert('RGBA')
    stamp(im,(255,255,255)); return im
def r2():  # Pit lane: diagonal white/black hazard blocks only near the ends
    im,d=base('#E3261E'); w=34*S
    for side in (0,1):
        x0=LZ[0][1]+20*S if side==0 else LZ[1][0]-20*S-11*w
        for i in range(10): 
            c='#FFFFFF' if i%2 else '#111113'
            d.polygon([(x0+i*w,SH),(x0+i*w+w,SH),(x0+i*w+w+w,0),(x0+i*w+w,0)],fill=c)
    stamp(im,(255,255,255)); return im
def r3():  # Halftone: black dots fading out toward the centre
    im,d=base('#E3261E'); s=22*S
    for x in range(0,SW,s):
        t=min(x,SW-x)/(SW/2); r=max(0,(1-t*1.7))*s*0.48
        for y in range(s//2,SH,s):
            off=s//2 if (y//s)%2 else 0
            if r>1: d.ellipse([x+off-r,y-r,x+off+r,y+r],fill='#6E0B07')
    stamp(im,(255,255,255)); return im
print('ok')

# ---- owner picks 18 Dec ----
def w1():  # White Dune Lines (g1 layout on white, ice-blue + grey lines)
    im,d=base('#F1F2F4')
    for j in range(-6,16):
        pts=[(x, SH*0.5+j*26*S+28*S*math.sin(x/(260*S)+j*0.5)+12*S*math.sin(x/(90*S)+j)) for x in range(0,SW+8,8)]
        d.line(pts,fill=(200,204,210,255) if j%3 else (126,195,234,255),width=3*S)
    stamp(im,(150,156,164)); return im
def r_static():  # Static from black #3, on the red strap
    im,d=base('#E3261E'); rng=np.random.default_rng(9)
    for _ in range(115):
        y=rng.integers(0,SH); x=rng.integers(0,SW); w=rng.integers(40,520)*S//2; h=rng.integers(2,7)*S
        d.rectangle([x,y,x+w,y+h],fill=(150,18,14,255) if rng.random()<.75 else (255,255,255,255))
    clear(im,'#E3261E'); stamp(im,(255,255,255)); return im
PX=(5906,295)   # 500 x 25 mm at 300 dpi
for k,f in [('grey-silver-line',g2),('black-ghost-974',b1),('red-static',r_static),('white-dune-lines',w1)]:
    im=weave(f()).convert('RGB').resize(PX,Image.LANCZOS)
    im.save(f'prod/{k}_500x25mm.png',dpi=(300,300)); im.save(f'prod/{k}_500x25mm.pdf',resolution=300)
