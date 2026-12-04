from PIL import Image, ImageDraw, ImageFilter
import numpy as np
P='/home/claude/974-social/products/glow-whoop5-fabric/'
BAR=[(700,190),(740,166),(792,168),(832,198),(868,318),(903,458),(933,598),(963,718),(998,868),(1010,930),(992,962),(940,968),(898,952),(878,902),(838,802),(788,652),(743,482),(713,332),(698,252)]
PLATE=[(988,768),(1312,768),(1338,800),(1348,900),(1333,952),(1292,964),(988,968)]
UNDER=[(890,945),(1335,940),(1305,990),(945,1005)]
RIM=[(1093,178),(1147,198),(1197,298),(1242,418),(1282,558),(1307,698),(1322,770)]
def mask(size):
    m=Image.new('L',size,0); d=ImageDraw.Draw(m)
    for poly in (BAR,PLATE,UNDER): d.polygon(poly,fill=255)
    r=Image.new('L',size,0); ImageDraw.Draw(r).line(RIM,fill=255,width=48,joint='curve')
    return m.filter(ImageFilter.GaussianBlur(1.5)), r.filter(ImageFilter.GaussianBlur(1.5))
for k in ['1','2']:
    im=Image.open(P+f'black-glow-whoop5-fabric-{k}.jpg').convert('RGB'); a=np.array(im).astype(float)
    mb,mr=mask(im.size)
    L0=a.mean(2); fg=np.clip((250-L0)/8,0,1)   # never touch the white background
    M=np.maximum(np.array(mb).astype(float)/255, np.array(mr).astype(float)/255*fg)
    sat=a.max(2)-a.min(2); L=a.mean(2)
    metal=np.clip((40-sat)/20,0,1)   # only greyish pixels
    w=(M*metal)[...,None]
    dark=18+(L/255)**1.5*110
    out=np.stack([dark*1.0,dark*1.0,dark*1.04],2)
    if k=='1':   # printed 974 on the plate: light gold like the real buckle
        pm=np.zeros(L.shape,bool); pm[790:880,1060:1240]=True
        logo=pm&(L>242)
        from scipy import ndimage as nd
        lg=nd.gaussian_filter(logo.astype(float),1.0)[...,None]
        gold=np.array([214,186,120.])*(0.85+0.15*(L[...,None]/255))
        out=out*(1-lg)+gold*lg
    res=a*(1-w)+out*w
    Image.fromarray(res.clip(0,255).astype('uint8')).save(f'black-glow-whoop5-fabric-{k}.jpg',quality=93)
    Image.fromarray(res.clip(0,255).astype('uint8')).resize((600,600)).save(f'/tmp/r{k}.png')
