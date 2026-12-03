from PIL import Image, ImageFilter, ImageStat
import numpy as np
L=Image.open('/home/claude/974-social/posts/2026-11/pilates-socks/src/logo-white.png').convert('RGBA')
ids=['7c727075','e5a0e8f1','38164986','249b7753','50babd5c','0ac3bd16','f42393a1','dc5152d0']
names=['silver','black','rose-gold','black-mg','gold-mg','rose-gold-mg','silver-mg','gold']
G={(1220,1400):(1037,850,58),(1308,1501):(1112,908,64)}
def solid(size,col,a): 
    s=Image.new('RGBA',size,col+(0,)); s.putalpha(a); return s
for k,n in zip(ids,names):
    im=Image.open(f'/mnt/user-data/uploads/{k}-image.jpg').convert('RGBA')
    cx,cy,h=G[im.size]
    w=round(h*L.width/L.height); a0=L.resize((w,h),Image.LANCZOS).split()[3]
    S=0.17; pad=int(S*h)+4
    a0=a0.crop((-pad,0,w+pad,h))
    a0=a0.transform(a0.size,Image.AFFINE,(1,-S,S*h/2,0,1,0),resample=Image.BICUBIC)
    a=a0.rotate(1.2,expand=True,resample=Image.BICUBIC); w,h=a.size
    x,y=cx-w//2,cy-h//2
    base=np.array(im.convert('RGB').crop((x-20,y,x+w+20,y+h)),dtype=float).reshape(-1,3).mean(0)
    lum=base.mean()
    if lum<130:   # dark plate: laser exposes lighter steel tone
        fill=np.clip(base*0+150,0,255)
    else:        # light metal: laser leaves a deeper, matte tone of same colour
        f0=base*0.6; fill=np.clip(f0.mean()+(f0-f0.mean())*2.4,0,255)
    fill=tuple(int(v) for v in fill)
    dark=tuple(int(v) for v in np.clip(base*0.35,0,255)); lite=tuple(int(v) for v in np.clip(base*1.12+25,0,255))
    a_in=a.filter(ImageFilter.MinFilter(3))
    im.alpha_composite(solid(a.size,lite,a.point(lambda v:int(v*.8))),(x+1,y+1))   # lit lower-right inner wall
    im.alpha_composite(solid(a.size,dark,a.point(lambda v:int(v*.8))),(x-1,y-1))   # shaded upper-left wall
    # matte grain inside the engraving
    g=(np.random.default_rng(1).normal(0,7,(h,w,1))+np.array(fill)).clip(0,255).astype('uint8')
    f=Image.fromarray(g,'RGB').convert('RGBA'); f.putalpha(a_in.filter(ImageFilter.GaussianBlur(.4)))
    im.alpha_composite(f,(x,y))
    im.convert('RGB').save(f'974-mesh-{n}.jpg',quality=93)
    im.convert('RGB').crop((cx-230,cy-140,cx+230,cy+140)).save(f'c-{n}.jpg')
    print(n,[int(v) for v in base],fill)
