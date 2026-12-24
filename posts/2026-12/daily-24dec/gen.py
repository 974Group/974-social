# Daily 24 Dec 2026: 4 posts were designed 23 Dec (new-drops); this run makes only the 20:00 interactive poll background.
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
R='/home/claude/974-social/'
F=R+'reels/2026-11/nov-deals/assets/fonts/'
G.FONTS=G.FONTS.replace(G.SP+'/aw/fonts/cairo-SLXVc1nY6HkvangtZmpQdkhzfH5lkSscQyyS8p4_RHH1.woff2',F+'cairo-ar.woff2').replace(G.SP+'/aw/fonts/cairo-SLXVc1nY6HkvangtZmpQdkhzfH5lkSscRiyS8p4_RA.woff2',F+'cairo-lat.woff2')
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
P=D+'/src/'   # Photoroom cutouts of the Shopify mask photos, 24 Dec
CSS=G.CTA_CSS+'''.h{direction:rtl;font-weight:900;line-height:1.16}
.kick{font-family:Poppins;font-weight:700;letter-spacing:6px;font-size:20px;direction:ltr}'''

# 20:00 poll background: dark top band, sea | sand halves, empty strip for the poll sticker
def poll():
    sh='filter:drop-shadow(0 26px 22px rgba(0,0,0,.28))'
    return '''<!doctype html><html><head><meta charset="utf-8"><style>'''+G.FONTS+CSS+'''
body{width:1080px;height:1920px;background:#fff;margin:0}</style></head><body>
<div class="abs" style="left:0;top:0;width:1080px;height:560px;background:#0F2638"></div>
<div class="abs" style="left:0;top:560px;width:540px;height:1360px;background:linear-gradient(180deg,#2C93C9 0%,#1D6E9E 100%)"></div>
<div class="abs" style="left:540px;top:560px;width:540px;height:1360px;background:linear-gradient(180deg,#EBD6AC 0%,#D9B77E 100%)"></div>
<img class="abs" src="file://'''+G.LW+'''" style="left:50%;transform:translateX(-50%);top:260px;height:48px">
<div class="abs kick" style="left:0;right:0;text-align:center;top:334px;color:#E7C98F">974 EDITION MASKS</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:380px;font-size:104px;color:#fff">بحر <span style="color:#E7C98F">ولا</span> بر؟</div>
<img class="abs" src="file://'''+P+'''sealine.png" style="left:60px;top:650px;width:420px;'''+sh+'''">
<img class="abs" src="file://'''+P+'''dune-racing.png" style="left:600px;top:650px;width:420px;'''+sh+'''">
<div class="abs en" style="left:0;width:540px;text-align:center;top:1135px;font-weight:900;font-size:62px;color:#fff;letter-spacing:2px">SEALINE</div>
<div class="abs en" style="left:540px;width:540px;text-align:center;top:1135px;font-weight:900;font-size:62px;color:#5A3A14;letter-spacing:2px">DUNE RACING</div>
<div class="abs" style="left:0;right:0;top:1500px;display:flex;justify-content:center"><div style="background:#0F2638;color:#fff;border-radius:44px;padding:10px 34px 14px;font-weight:800;font-size:32px;direction:rtl;white-space:nowrap">8 تصاميم · <span class="en" style="font-weight:800">49</span> ر.ق · <span class="en" style="font-weight:700">974group.net</span></div></div>
</body></html>'''

if __name__=='__main__':
    J={'2000-poll-background':(poll,1920)}
    for k in (sys.argv[1:] or J):
        G.shot(k,J[k][0](),J[k][1])
