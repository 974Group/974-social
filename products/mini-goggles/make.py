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
    elif k=='lusail':
        d.rectangle([0,0,SW,SHh],fill='#6E7177')
        for x in range(-200,SW+200,26): d.line([(x,0),(x+90,SHh)],fill=(255,255,255,40),width=3)
        d.text((60,48),'LUSAIL  25.42° N',font=font(PB,34),fill=(255,255,255,210))
    elif k=='dune':
        d.rectangle([0,0,SW,SHh],fill='#C9A57A')
        for j in range(7):
            pts=[(x,18+j*20+8*math.sin(x/90+j)) for x in range(0,SW+10,10)]; d.line(pts,fill=(120,80,45,150),width=3)
    elif k=='maroon':
        d.rectangle([0,0,SW,SHh],fill='#720842')
        tw=40
        for x in range(0,SW,tw): d.polygon([(x,0),(x+tw,0),(x+tw/2,30)],fill='#F4F1F2')
        im.alpha_composite(logo(56),(70,62)); im.alpha_composite(logo(56),(SW-260,62))
        d.text((420,70),'A QATARI BRAND',font=font(PB,30),fill=(244,241,242,200))
    elif k=='pearl':
        d.rectangle([0,0,SW,SHh],fill='#F2F4F6')
        for j in range(4):
            pts=[(x,30+j*26+10*math.sin(x/60+j*1.3)) for x in range(0,SW+10,8)]; d.line(pts,fill=(120,190,225,200),width=4)
    elif k=='sealine':
        g=np.linspace(0,1,SW)[None,:,None]; a=hx('#0E2A4F'); b=hx('#7EC3EA')
        arr=(a*(1-g)+b*g)*np.ones((SHh,1,1)); im=Image.fromarray((arr*255).astype('uint8')).convert('RGBA'); d=ImageDraw.Draw(im)
        for j in range(3):
            pts=[(x,40+j*30+12*math.sin(x/110+j)) for x in range(0,SW+10,10)]; d.line(pts,fill=(255,255,255,120),width=3)
        im.alpha_composite(logo(50),(SW-230,46))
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
        d.text((60,58),'NIGHT RIDE · 974 · NIGHT RIDE · 974 · NIGHT RIDE',font=font(PF,20),fill='#0B0B0D')
    return im

# ---------- colourways ----------
CW={ # frame, lens mirror A->B, strap key, tab colour, tab ink
 'onyx':   ('#151517',('#26262A','#5A5D66'),'#1E1E21','#FFFFFF'),
 'lusail': ('#5F636A',('#BFD9EE','#E9F3FA'),'#2B2D31','#FFFFFF'),
 'dune':   ('#4A3324',('#7A4A22','#C88A45'),'#4A3324','#EBD8B5'),
 'maroon': ('#3A0620',('#B8862E','#F0CF6A'),'#F4F1F2','#720842'),
 'pearl':  ('#E9ECEF',('#4FA7D8','#B9E3F6'),'#0E2A4F','#FFFFFF'),
 'sealine':('#132A4A',('#1E5BB8','#5DB7F0'),'#7EC3EA','#0E2A4F'),
 'rose':   ('#E7A2B8',('#C96A86','#F3B49C'),'#FFFFFF','#C2446E'),
 'night':  ('#0E0E10',('#8C949E','#C7CDD3'),'#C9CDD3','#0B0B0D'),
}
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
    out[LENS]=lcol[LENS]
    # strap: flat print laid along the strap box, times the strap's own shading
    pr=strap_print(k).convert('RGB')
    crop=pr.crop((0,0,300+int((SX1-SX0)*SHh/(SY1-SY0)*1.0),SHh)).resize((SX1-SX0,SY1-SY0))
    sp=np.zeros((H,W,3),np.float32); sp[SY0:SY1,SX0:SX1]=np.asarray(crop,np.float32)/255
    st=L/np.median(L[STRAP]); ss=np.clip(0.65+0.35*st,0.5,1.25)[...,None]
    out[STRAP]=np.clip(sp*ss,0,1)[STRAP]
    # 974 tab over the supplier label (426-472, 461-485)
    img=Image.fromarray((out*255).astype('uint8'))
    d=ImageDraw.Draw(img); d.rounded_rectangle([424,458,476,488],radius=3,fill=tab)
    lg=logo(20,tuple(int(c*255) for c in hx(ink))); img.paste(lg,(450-lg.width//2,463),lg)
    # alpha: product + soft original shadow
    a=np.zeros((H,W),np.float32); a[FG]=1
    a=cv2.GaussianBlur(a,(3,3),0)
    rgba=np.dstack([np.asarray(img),(a*255).astype('uint8')])
    res=Image.fromarray(rgba,'RGBA')
    bb=res.getchannel('A').point(lambda v:255 if v>10 else 0).getbbox()
    res.crop(bb).save(f'{D}/mock/{k}.png'); strap_print(k).save(f'{D}/strap/{k}.png')
for k in CW: recolour(k)
print('ok')
