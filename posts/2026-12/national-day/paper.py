import numpy as np, cv2
W,H=1080,1920; rng=np.random.default_rng(18)
def noise(s):
    n=rng.random((H//s+2,W//s+2)).astype(np.float32); return cv2.resize(n,(W,H),interpolation=cv2.INTER_CUBIC)
base=np.array([226,232,238],np.float32)[::-1]  # RGB #EEE8E2 -> BGR
base=np.array([0xD4,0xE6,0xF1],np.float32)     # BGR of #F1E6D4
n=0.5*noise(240)+0.3*noise(60)+0.2*noise(8)
img=base[None,None,:]*(0.93+0.10*n[...,None])
# crumple creases
cr=np.zeros((H,W),np.float32)
for _ in range(38):
    x0,y0=rng.integers(0,W),rng.integers(0,H); a=rng.uniform(0,np.pi); L=rng.integers(200,900)
    x1,y1=int(x0+L*np.cos(a)),int(y0+L*np.sin(a)); cv2.line(cr,(x0,y0),(x1,y1),float(rng.uniform(.3,1)),1,cv2.LINE_AA)
cr=cv2.GaussianBlur(cr,(0,0),1.2); sh=cv2.GaussianBlur(cr,(0,0),6)
img=img*(1-0.05*sh[...,None])+ 6*cr[...,None]
# fibres + speckle
sp=(rng.random((H,W))>0.9985).astype(np.float32); sp=cv2.GaussianBlur(sp,(0,0),0.8)
img=img-40*sp[...,None]*np.array([1,1.1,1.2])
# vignette / aged edges
yy,xx=np.mgrid[0:H,0:W]; d=np.minimum.reduce([xx,yy,W-xx,H-yy]).astype(np.float32)
edge=np.exp(-d/70)*(0.6+0.8*noise(30)); img=img*(1-0.06*edge[...,None])-np.array([48,30,12])*edge[...,None]
cv2.imwrite('paper.jpg',np.clip(img,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,94])
