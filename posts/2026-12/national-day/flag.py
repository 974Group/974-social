import numpy as np, cv2
from PIL import Image, ImageDraw
FW,FH=1100,430                         # flat flag 11:28-ish proportion
im=Image.new('RGBA',(FW,FH),(0,0,0,0)); d=ImageDraw.Draw(im)
M=(114,8,66,255); Wt=(247,242,234,255)
hx=int(FW*0.30)                        # hoist width
d.rectangle([0,0,hx+60,FH],fill=Wt)
pts=[(FW,0),(hx+60,0)]; n=9; h=FH/n
for i in range(n):                     # 9 serrations
    pts+= [(hx,i*h+h/2),(hx+60,(i+1)*h)]
pts+=[(FW,FH)]; d.polygon(pts,fill=M)
a=np.asarray(im).astype(np.float32)
# wave warp
OW,OH=FW+40,FH+260
yy,xx=np.mgrid[0:OH,0:OW].astype(np.float32)
t=xx/FW
amp=30+90*t                            # more flutter toward the fly end
off=amp*np.sin(t*2.6*np.pi-0.4)
mapx=xx*1.0; mapy=yy-130-off
w=cv2.remap(a,mapx,mapy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
# shading from slope
slope=np.gradient(off,axis=1)
shade=np.clip(1+0.55*slope,0.55,1.25)[...,None]
w[...,:3]=np.clip(w[...,:3]*shade,0,255)
# engraved hatch like a print
hatch=(np.sin((xx+yy*0.6)/2.2)>0.55).astype(np.float32)
dark=0.06+0.32*np.clip(-slope*1.4,0,1)
white=(w[...,0]>200).astype(np.float32)
dark=dark*(1-0.7*white)
w[...,:3]*= (1-hatch*dark)[...,None]
Image.fromarray(w.astype(np.uint8)).save('flag.png')
