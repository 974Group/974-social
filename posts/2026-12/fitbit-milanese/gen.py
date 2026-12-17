# Milanese Magnetic Fitbit Band launch (17 Dec 2026). 5 colours x 10 pcs, 99 QAR, band only.
# Look: dark steel stage, magnetic field lines behind, bands on a wave like a jewellery window, metallic type.
import sys, os, math
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
BG='#121214'
CS=[('black','Black'),('grey','Grey'),('starlight','Starlight'),('gold','Gold'),('rosegold','Rose gold')]
CSS='''.met{font-family:Poppins;font-weight:900;background:linear-gradient(100deg,#8d8d93 0%,#f4f4f6 22%,#b9b9bf 38%,#e8c77e 58%,#f2c2a6 76%,#9a9aa0 100%);-webkit-background-clip:text;color:transparent}
.nm{font-family:Poppins;font-weight:600;letter-spacing:2px;color:rgba(255,255,255,.7);text-align:center;text-transform:uppercase}
.bd{position:absolute;object-fit:contain;filter:drop-shadow(0 22px 22px rgba(0,0,0,.7))}
.chip{display:inline-block;border:1.5px solid rgba(255,255,255,.35);color:#fff;border-radius:30px;padding:5px 18px 7px;font-family:Poppins;font-weight:700;font-size:18px;letter-spacing:3px}'''
def field(cx,cy,W,H):
    # magnetic field lines: ellipses through two poles
    p=''.join(f'<ellipse cx="{cx}" cy="{cy}" rx="{70+i*62}" ry="{30+i*34}" fill="none" stroke="rgba(255,255,255,{.10-i*.008:.3f})" stroke-width="1.4"/>' for i in range(11))
    return f'<svg class="abs" style="left:0;top:0" width="{W}" height="{H}">{p}</svg>'
def bands(top,w,gap,amp,names=True):
    n=len(CS); x0=(1080-(n*w+(n-1)*gap))//2; out=''
    for i,(k,nm) in enumerate(CS):
        y=top+int(amp*math.sin(i/(n-1)*math.pi))*-1+amp
        x=x0+i*(w+gap)
        out+=f'<img class="bd" src="file://{D}/src/{k}-cut.png" style="left:{x}px;top:{y}px;width:{w}px;height:{int(w*1.29)}px">'
        if names: out+=f'<div class="abs nm" style="left:{x-20}px;width:{w+40}px;top:{y+int(w*1.29)+14}px;font-size:15px">{nm}</div>'
    return out
def foot(top):
    return f'''<div class="abs" style="left:56px;right:56px;top:{top}px;direction:rtl;text-align:center;color:#fff">
  <div style="font-weight:900;font-size:46px">سير حديد.. <span style="color:#E8C77E">يسكّر بالمغناطيس</span></div>
  <div style="font-weight:700;font-size:22px;opacity:.75;margin-top:6px">لـ Fitbit Air · <bdi dir="ltr">5</bdi> ألوان · السير بس بدون الجهاز</div>
</div>'''
def price(top):
    return f'''<div class="abs" style="left:0;right:0;top:{top}px;display:flex;justify-content:center;align-items:center;gap:30px;direction:rtl;color:#fff">
  <div><span style="font-family:Poppins;font-weight:900;font-size:74px"><bdi dir="ltr">99</bdi></span><span style="font-weight:900;font-size:28px"> ر.ق</span></div>
  {G.cta('اطلبه الحين','#E9E9EC','#121214')}
</div>'''
def post():
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(70% 55% at 50% 52%,#2a2a2f,{BG} 75%)"></div><!--/bk-->
{field(540,640,1080,1350)}
<div class="abs" style="left:56px;right:56px;top:44px;display:flex;justify-content:space-between;align-items:center"><img src="file://{G.LW}" style="height:40px"><span class="chip">NEW · FITBIT AIR</span></div>
<div class="abs met" style="left:0;right:0;top:120px;text-align:center;font-size:150px;letter-spacing:6px;line-height:1">MILANESE</div>
<div class="abs nm" style="left:0;right:0;top:282px;font-size:22px;letter-spacing:22px;padding-left:22px">Magnetic</div>
{bands(380,172,22,70)}{foot(890)}{price(1030)}'''
    return G.doc(BG,'#fff',body,pf_ink='#fff',extra=G.CTA_CSS+CSS)
def story():
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(70% 55% at 50% 50%,#2a2a2f,{BG} 75%)"></div><!--/bk-->
{field(540,560,1080,1500)}
<div class="abs" style="left:0;right:0;top:-150px;text-align:center"><img src="file://{G.LW}" style="height:42px"><div style="margin-top:16px"><span class="chip">NEW · FITBIT AIR</span></div></div>
<div class="abs met" style="left:0;right:0;top:40px;text-align:center;font-size:150px;letter-spacing:6px;line-height:1">MILANESE</div>
<div class="abs nm" style="left:0;right:0;top:202px;font-size:22px;letter-spacing:22px;padding-left:22px">Magnetic</div>
{bands(300,202,6,120)}{foot(960)}{price(1110)}'''
    return G.doc(BG,'#fff',body,pf_ink='#fff',extra=G.CTA_CSS+CSS)
if __name__=='__main__':
    G.STORY=False; G.shot('974-fitbit-milanese-post',post(),1350)
    G.STORY=True; G.shot('974-fitbit-milanese-story',story(),1920)
