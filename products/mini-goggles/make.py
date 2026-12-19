# 974 MINI goggles: 8 colourway concepts on the supplier's mini desert/ATV goggle shape.
# Recolours src.jpg (frame / lens / strap masks), swaps the supplier's strap label for a 974 tab,
# and prints a strap pattern per colourway. Colours follow what sells at 974 (Shopify, last 120 days).
import os, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D=os.path.dirname(os.path.abspath(__file__))
os.makedirs(D+'/mock',exist_ok=True); os.makedirs(D+'/strap',exist_ok=True)
SRC=cv2.cvtColor(cv2.imread(D+'/src.jpg'),cv2.COLOR_BGR2RGB).astype(np.float32)/255
H,W=SRC.shape[:2]
L=SRC.mean(2)
def M(n): return cv2.imread(f'{D}/m_{n}.png',0)>127
FG,LENS,STRAP=M('fg'),M('lens'),M('strap')
FRAME=FG&~LENS&~STRAP&(SRC.max(2)<0.78)          # drop the light floor shadow
SH=FG&~LENS&~STRAP&~FRAME                          # leftover soft shadow pixels
PF='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
PB='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
LOGO_W=Image.open('/home/claude/974-social/products/winter-masks/logo-white.png').convert('RGBA')
def hx(c): c=c.lstrip('#'); return np.array([int(c[i:i+2],16) for i in (0,2,4)],np.float32)/255

# ---------- strap prints (flat, 1600 x 140 px ≈ 40 mm strap) ----------
SW,SHh=1600,140
def logo(h,col=(255,255,255)):
    l=LOGO_W.copy(); l=l.resize((int(l.width*h/l.height),h)); a=l.getchannel('A')
    c=Image.new('RGBA',l.size,col+(255,)); c.putalpha(a); return c
def font(p,s): return ImageFont.truetype(p,s)
def strap_print(k):
    im=Image.new('RGBA',(SW,SHh)); d=ImageDraw.Draw(im)
    if k=='onyx':
        d.rectangle([0,0,SW,SHh],fill='#111113')
        for x in range(-40,SW,150):
            l=logo(44,(42,42,46)); im.alpha_composite(l,(x,48 if (x//150)%2 else 20));
    elif k=='lusail':   # colour-block: light grey / graphite split on a gold diagonal, big LUSAIL type
        d.rectangle([0,0,SW,SHh],fill='#2E3136')
        d.polygon([(0,0),(190,0),(110,SHh),(0,SHh)],fill='#B9BDC3')
        d.polygon([(212,0),(250,0),(170,SHh),(132,SHh)],fill='#C9A24B')
        for x in range(520,SW,240): d.polygon([(x,0),(x+30,0),(x-50,SHh),(x-80,SHh)],fill='#C9A24B')
    elif k=='dune':     # Sadu weave (Gulf Bedouin weaving) in brown / cream / rust
        d.rectangle([0,0,SW,SHh],fill='#4A3324')
        d.rectangle([0,0,SW,14],fill='#EBD8B5'); d.rectangle([0,SHh-14,SW,SHh],fill='#EBD8B5')
        d.rectangle([0,18,SW,24],fill='#A4552A'); d.rectangle([0,SHh-24,SW,SHh-18],fill='#A4552A')
        for x in range(0,SW,70):
            cx,cy=x+35,SHh/2
            d.polygon([(cx,cy-36),(cx+30,cy),(cx,cy+36),(cx-30,cy)],fill='#EBD8B5')
            d.polygon([(cx,cy-20),(cx+16,cy),(cx,cy+20),(cx-16,cy)],fill='#A4552A')
            d.polygon([(cx,cy-7),(cx+6,cy),(cx,cy+7),(cx-6,cy)],fill='#4A3324')
            for dy in (-1,1): d.polygon([(x,cy+dy*40),(x+8,cy+dy*30),(x+16,cy+dy*40)],fill='#C88A45')
    elif k=='maroon':
        d.rectangle([0,0,SW,SHh],fill='#720842')
        tw=40
        for x in range(0,SW,tw): d.polygon([(x,0),(x+tw,0),(x+tw/2,30)],fill='#F4F1F2')
        im.alpha_composite(logo(56),(70,62)); im.alpha_composite(logo(56),(SW-260,62))
    elif k=='pearl':
        d.rectangle([0,0,SW,SHh],fill='#F2F4F6')
        for j in range(4):
            pts=[(x,30+j*26+10*math.sin(x/60+j*1.3)) for x in range(0,SW+10,8)]; d.line(pts,fill=(120,190,225,200),width=4)
    elif k=='sealine':  # navy with baby-blue speed chevrons
        d.rectangle([0,0,SW,SHh],fill='#0E2A4F')
        for x in range(-60,SW,64):
            d.polygon([(x,8),(x+26,8),(x+62,SHh/2),(x+26,SHh-8),(x,SHh-8),(x+36,SHh/2)],fill='#7EC3EA' if (x//64)%3 else '#FFFFFF')
        d.rectangle([0,0,SW,6],fill='#7EC3EA'); d.rectangle([0,SHh-6,SW,SHh],fill='#7EC3EA')
    elif k=='rose':
        d.rectangle([0,0,SW,SHh],fill='#EBA9BE')
        rng=np.random.default_rng(4)
        for _ in range(60):
            x,y=rng.uniform(0,SW),rng.uniform(0,SHh); pts=[(x,y)]
            for _ in range(5): x+=rng.uniform(-40,40); y+=rng.uniform(-25,25); pts.append((x,y))
            d.line(pts,fill=(255,255,255,170),width=2)
    elif k=='night':
        d.rectangle([0,0,SW,SHh],fill='#0B0B0D')
        d.rectangle([0,56,SW,84],fill='#C9CDD3')
        for x in range(60,SW,330): d.text((x,58),'NIGHT RIDE · 974 ·',font=font(PF,20),fill='#0B0B0D')
    return im

# ---------- colourways ----------
CW={ # frame, lens mirror A->B, strap key, tab colour, tab ink
 'onyx':   ('#151517',('#26262A','#5A5D66'),'#1E1E21','#FFFFFF'),
 'lusail': ('#9AA0A7',('#24272C','#7E858F'),'#C9A24B','#2E3136'),
 'dune':   ('#4A3324',('#7A4A22','#C88A45'),'#EBD8B5','#4A3324'),
 'maroon': ('#EEF0F2',('#4A0628','#B0123E'),'#720842','#FFFFFF'),
 'pearl':  ('#E9ECEF',('#4FA7D8','#B9E3F6'),'#0E2A4F','#FFFFFF'),
 'sealine':('#132A4A',('#1E5BB8','#5DB7F0'),'#7EC3EA','#0E2A4F'),
 'rose':   ('#E7A2B8',('#C96A86','#F3B49C'),'#FFFFFF','#C2446E'),
 'night':  ('#0E0E10',('#8C949E','#C7CDD3'),'#C9CDD3','#0B0B0D'),
}
MIRROR={'maroon','lusail'}
SY0,SY1,SX0,SX1=405,525,486,760     # strap bounding box in src
def recolour(k):
    fcol,(la,lb),tab,ink=CW[k]
    out=SRC.copy()
    # frame: tint by target colour, keep the shading of the original dark plastic
    fr=L[FRAME]; m=np.median(fr)
    shade=np.clip(L/ max(m,1e-3),0.35,2.6)
    tgt=hx(fcol); lum=tgt.mean()
    if lum>0.55:   # light frames: compress shading so they don't go muddy
        s=np.clip(0.80+0.20*shade,0.6,1.12)[...,None]; col=np.clip(tgt*s,0,1)
    else:
        s=(np.clip(shade,0.45,1.35)**0.8 if tgt.max()-tgt.min()>0.25 else np.clip(shade,0.4,2.2)); s=s[...,None]; col=np.clip(tgt*s+ (shade[...,None]>1.6)*0.08,0,1)
    out[FRAME]=col[FRAME]
    # lens: two-tone mirror gradient (left->right) * original lens light pattern
    ys,xs=np.where(LENS); x0,x1=xs.min(),xs.max()
    t=np.clip((np.arange(W)-x0)/(x1-x0),0,1)[None,:,None]
    grad=hx(la)*(1-t)+hx(lb)*t
    ll=L/np.median(L[LENS]); ls=np.clip(ll,0.55,1.6)[...,None]
    lcol=np.clip(grad*ls*np.ones((H,1,1)),0,1)
    if k in MIRROR:
        yy,xx=np.mgrid[0:H,0:W]; band=np.exp(-((xx-x0)-(yy-ys.min())*0.9-(x1-x0)*0.42)**2/(2*28**2))[...,None]
        hi=np.clip((ll-1.05)*1.6,0,1)[...,None]
        lcol=np.clip(lcol*(1-0.55*band)+0.55*band+hi*0.6,0,1)
    out[LENS]=lcol[LENS]
    # strap: flat print laid along the strap box, times the strap's own shading
    pr=strap_print(k).convert('RGB')
    crop=pr.crop((0,0,300+int((SX1-SX0)*SHh/(SY1-SY0)*1.0),SHh)).resize((SX1-SX0,SY1-SY0))
    sp=np.zeros((H,W,3),np.float32); sp[SY0:SY1,SX0:SX1]=np.asarray(crop,np.float32)/255
    st=L/np.median(L[STRAP]); ss=np.clip(0.65+0.35*st,0.5,1.25)[...,None]
    out[STRAP]=np.clip(sp*ss,0,1)[STRAP]
    # 974 tab over the supplier label (426-472, 461-485)
    img=Image.fromarray((out*255).astype('uint8'))
    # factory: this patch keeps the part's own colour (no coloured tab) - only the logo is printed (colour per design)
    ring=np.zeros((H,W),bool); ring[450:496,414:486]=True; ring[456:490,422:478]=False
    pc=np.median(out[ring & FRAME],axis=0) if (ring & FRAME).any() else hx(fcol)
    d=ImageDraw.Draw(img); d.rounded_rectangle([423,457,477,489],radius=4,fill=tuple(int(c*255) for c in pc))
    LOGO_INK={'onyx':'#6B6F78','lusail':'#111113','maroon':'#720842','pearl':'#4FA7D8','rose':'#FFFFFF','night':'#B9BEC5'}
    lg=logo(20,tuple(int(c*255) for c in hx(LOGO_INK.get(k,'#999999')))); img.paste(lg,(450-lg.width//2,463),lg)
    # alpha: product + soft original shadow
    a=np.zeros((H,W),np.float32); a[FG]=1
    a=cv2.GaussianBlur(a,(3,3),0)
    rgba=np.dstack([np.asarray(img),(a*255).astype('uint8')])
    res=Image.fromarray(rgba,'RGBA')
    bb=res.getchannel('A').point(lambda v:255 if v>10 else 0).getbbox()
    res.crop(bb).save(f'{D}/mock/{k}.png'); strap_print(k).save(f'{D}/strap/{k}.png')
for k in CW: recolour(k)
print('ok')
