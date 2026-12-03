from PIL import Image, ImageFilter, ImageChops
import sys
L=Image.open('/home/claude/974-social/posts/2026-11/pilates-socks/src/logo-white.png').convert('RGBA')
ids=['7c727075','e5a0e8f1','38164986','249b7753','50babd5c','0ac3bd16','f42393a1','dc5152d0']
names=['silver','black','rose-gold','black-mg','gold-mg','rose-gold-mg','silver-mg','gold']
G={(1220,1400):(1037,852,46),(1308,1501):(1112,910,51)}
ROT=float(sys.argv[1]) if len(sys.argv)>1 else 0
for k,n in zip(ids,names):
    im=Image.open(f'/mnt/user-data/uploads/{k}-image.jpg').convert('RGBA')
    cx,cy,h=G[im.size]
    w=round(h*L.width/L.height); lg=L.resize((w,h),Image.LANCZOS).rotate(ROT,expand=True,resample=Image.BICUBIC)
    a=lg.split()[3]
    # shadow (engraved/embossed depth)
    sh=Image.new('RGBA',lg.size,(0,0,0,0)); sh.putalpha(a.point(lambda v:int(v*.28)))
    sh=sh.filter(ImageFilter.GaussianBlur(1.6))
    x,y=cx-lg.width//2, cy-lg.height//2
    im.alpha_composite(sh,(x+1,y+2))
    im.alpha_composite(lg,(x,y))
    im.convert('RGB').save(f'out-{n}.jpg',quality=93)
    im.convert('RGB').crop((cx-230,cy-140,cx+230,cy+140)).save(f'c-{n}.jpg')
