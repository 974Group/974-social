# Daily plan 22 Dec 2026: Photochromic (13:30 + story 14:30), Garmin Quickfit (19:30 + story 20:30), poll image (20:00).
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
R='/home/claude/974-social/'
F=R+'reels/2026-11/nov-deals/assets/fonts/'
G.FONTS=G.FONTS.replace(G.SP+'/aw/fonts/cairo-SLXVc1nY6HkvangtZmpQdkhzfH5lkSscQyyS8p4_RHH1.woff2',F+'cairo-ar.woff2').replace(G.SP+'/aw/fonts/cairo-SLXVc1nY6HkvangtZmpQdkhzfH5lkSscRiyS8p4_RA.woff2',F+'cairo-lat.woff2')
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
CLR=R+'posts/2026-11/photochromic-v2/src/front-clear.png'; DRK=R+'posts/2026-11/photochromic-v2/src/front-dark.png'
LIFE=R+'reels/2026-11/src/photochromic-still-final.png'
S=R+'posts/2026-11/garmin-bands-stories/src/'
QF=[('silicone_c','Black'),('sil_white_c','White'),('sil_grey_c','Grey'),('sil_or_c','Orange'),('sil_lgreen_c','Light green'),('sil_army_c','Army green')]
CSS=G.CTA_CSS+'''.h{direction:rtl;font-weight:900;line-height:1.08}
.kick{font-family:Poppins;font-weight:700;letter-spacing:6px;font-size:20px}
.price{display:inline-flex;align-items:baseline;gap:10px;direction:rtl;font-weight:900}
.price b{font-family:Poppins;font-weight:900}'''

# ---------- Photochromic post: lifestyle photo, sun glow ----------
def ph_post():
    G.STORY=False
    body=f'''<img class="abs" src="file://{LIFE}" style="left:0;top:-180px;width:1080px">
<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(10,8,6,.78) 0%,rgba(10,8,6,.15) 30%,rgba(10,8,6,0) 55%,rgba(10,8,6,.85) 82%,rgba(10,8,6,.95) 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:56px;top:66px;color:#F6B860">PHOTOCHROMIC EDITION</div>
<div class="abs h" style="right:56px;top:115px;font-size:92px;color:#fff">عدسة وحدة..<br><span style="color:#F6B860">تغمق بروحها ☀️</span></div>
<div class="abs h" style="right:56px;top:905px;font-size:34px;font-weight:800;color:#fff">تطلع الشمس، تغمق. تدخل، ترجع شفافة.</div>
<div class="abs" style="right:56px;top:975px;display:flex;align-items:center;gap:26px;direction:rtl">
 <div class="price" style="color:#fff;font-size:34px"><b style="font-size:84px">349</b> ر.ق</div>{G.cta('اطلبها الحين','#F6B860','#1A1208')}</div>'''
    return G.doc('#0E0B08','#fff',body,pf_ink='#fff',extra=CSS)

# ---------- Photochromic story: before / after stacked ----------
def ph_story():
    G.STORY=True
    body=f'''<div class="abs" style="left:0;right:0;top:0;height:960px;background:linear-gradient(180deg,#0B1026,#1E2550)"></div>
<div class="abs" style="left:0;right:0;top:960px;bottom:0;background:linear-gradient(180deg,#F6B860,#E99A4A)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:-200px;height:42px">
<div class="abs h" style="left:0;right:0;text-align:center;top:-140px;font-size:70px;color:#fff">نفس النظارة..</div>
<img class="abs" src="file://{CLR}" style="left:215px;top:-70px;width:650px;filter:drop-shadow(0 20px 26px rgba(0,0,0,.5))">
<div class="abs h" style="left:0;right:0;text-align:center;top:350px;font-size:42px;color:#fff">داخل.. شفافة 🌙</div>
<img class="abs" src="file://{DRK}" style="left:215px;top:760px;width:650px;filter:drop-shadow(0 20px 26px rgba(0,0,0,.4))">
<div class="abs h" style="left:0;right:0;text-align:center;top:1160px;font-size:42px;color:#2A1A08">في الشمس.. تغمق ☀️</div>
<div class="abs" style="left:0;right:0;top:1230px;display:flex;justify-content:center;align-items:center;gap:26px;direction:rtl">
 <div class="price" style="color:#2A1A08;font-size:30px"><b style="font-size:66px">349</b> ر.ق</div>{G.cta('اطلبها من 974group.net','#2A1A08','#fff')}</div>'''
    return G.doc('#E99A4A','#2A1A08',body,pf_ink='#2A1A08',extra=CSS)

# ---------- Quickfit post: colour fan ----------
def qf_post():
    G.STORY=False
    imgs=''.join(f'<img src="file://{S}{f}.png" style="height:270px;margin:0 -14px;filter:drop-shadow(0 18px 16px rgba(0,0,0,.35))">' for f,_ in QF)
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 55%,#2A2F36 0,#15181C 70%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:56px;top:66px;color:#C6F432">GARMIN · QUICKFIT</div>
<div class="abs h" style="right:56px;top:115px;font-size:100px;color:#fff">غيّر سيرك<br><span style="color:#C6F432">في ثانية ⌚</span></div>
<div class="abs h" style="right:58px;top:350px;font-size:32px;font-weight:700;color:#C9CED6">سير سيليكون لـ <span class="en">Garmin</span>، خفيف وما يتأثر بالعرق</div>
<div class="abs" style="left:0;right:0;top:500px;display:flex;justify-content:center;direction:ltr">{imgs}</div>
<div class="abs" style="left:0;right:0;top:860px;display:flex;justify-content:center;gap:14px">
 <span class="en" style="background:#fff;color:#15181C;border-radius:30px;padding:6px 26px;font-weight:700;font-size:26px">22 mm</span>
 <span class="en" style="background:#fff;color:#15181C;border-radius:30px;padding:6px 26px;font-weight:700;font-size:26px">26 mm</span></div>
<div class="abs" style="left:0;right:0;top:960px;display:flex;justify-content:center;align-items:center;gap:26px;direction:rtl">
 <div class="price" style="color:#fff;font-size:34px"><b style="font-size:84px">99</b> ر.ق</div>{G.cta('اطلبه الحين','#C6F432','#15181C')}</div>'''
    return G.doc('#15181C','#fff',body,pf_ink='#fff',extra=CSS)

# ---------- Quickfit story: price card + named colour grid ----------
def qf_story():
    G.STORY=True
    tiles=''.join(f'<div class="t"><img src="file://{S}{f}.png"><i>{n}</i></div>' for f,n in QF)
    body=f'''<div class="abs" style="inset:0;background:#C6F432"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:50%;transform:translateX(-50%);top:-190px;height:42px">
<div class="abs h" style="left:0;right:0;text-align:center;top:-130px;font-size:78px;color:#15181C">أي لون يمشي معك؟</div>
<div class="abs" style="left:60px;right:60px;top:20px;display:grid;grid-template-columns:repeat(3,1fr);gap:18px">{tiles}</div>
<div class="abs" style="left:0;right:0;top:900px;display:flex;justify-content:center">
 <div style="background:#15181C;color:#fff;border-radius:36px;padding:26px 60px;text-align:center;direction:rtl">
  <div style="font-weight:800;font-size:30px;color:#C6F432"><span class="en">Garmin Quickfit · 22 / 26 mm</span></div>
  <div class="price" style="font-size:40px;justify-content:center"><b style="font-size:110px">99</b> ر.ق</div>
  <div style="font-weight:800;font-size:30px">اطلبه من <span class="en">974group.net</span></div></div></div>'''
    extra=CSS+'''.t{background:#fff;border-radius:28px;height:390px;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 10px 24px rgba(0,0,0,.12)}
.t img{height:300px}.t i{font-style:normal;font-family:Poppins;font-weight:700;font-size:22px;color:#15181C;margin-top:6px}'''
    return G.doc('#C6F432','#15181C',body,pf_ink='#15181C',extra=extra)

# ---------- 20:00 poll image (no footer, space for the sticker) ----------
def poll():
    p='''<!doctype html><html><head><meta charset="utf-8"><style>'''+G.FONTS+'''
body{width:1080px;height:1920px;background:#15181C;color:#fff}
.h{direction:rtl;font-weight:900;text-align:center}</style></head><body>
<div class="abs" style="left:0;top:0;width:540px;height:1920px;background:#C6F432"></div>
<div class="abs" style="left:540px;top:0;width:540px;height:1920px;background:#FF7A1A"></div>
<img class="abs" src="file://'''+G.LW+'''" style="left:50%;transform:translateX(-50%);top:120px;height:46px;filter:drop-shadow(0 2px 6px rgba(0,0,0,.4))">
<div class="abs h" style="left:0;right:0;top:200px;font-size:84px;color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.45)">أي لون تختار؟</div>
<img class="abs" src="file://'''+S+'''sil_lgreen_c.png" style="left:50px;top:470px;height:620px;filter:drop-shadow(0 24px 22px rgba(0,0,0,.35))">
<img class="abs" src="file://'''+S+'''sil_or_c.png" style="left:590px;top:470px;height:620px;filter:drop-shadow(0 24px 22px rgba(0,0,0,.35))">
<div class="abs en" style="left:0;width:540px;top:1120px;text-align:center;font-weight:900;font-size:46px;color:#15181C">LIGHT GREEN</div>
<div class="abs en" style="left:540px;width:540px;top:1120px;text-align:center;font-weight:900;font-size:46px;color:#15181C">ORANGE</div>
</body></html>'''
    return p

if __name__=='__main__':
    G.shot('974-photochromic-22dec-post',ph_post(),1350)
    G.shot('974-photochromic-22dec-story',ph_story(),1920)
    G.shot('974-quickfit-22dec-post',qf_post(),1350)
    G.shot('974-quickfit-22dec-story',qf_story(),1920)
    G.shot('974-quickfit-22dec-poll',poll(),1920)
