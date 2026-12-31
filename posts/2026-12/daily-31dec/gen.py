# Daily plan 31 Dec 2026 (Thursday). Slots 11:30 · 13:30⭐ · 16:30 · 20:30.
# Already in Buffer (owner-approved): 13:30 mask ski post, 19:30 mask story, 20:00 year thank-you carousel (takes the 20:30 slot).
# Ours: 11:30 Garmin CIRQA silicone 2.0 (89) + story 12:30 · 16:30 Trail Loop Apple Watch (79, was 99; any 3 for 220) + story 17:30
#       poll bg 20:00 (Trail Loop Blue/Gray vs Yellow/Beige).
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
R='/home/claude/974-social/'
F=R+'reels/2026-11/nov-deals/assets/fonts/'
G.FONTS=G.FONTS.replace(G.SP+'/aw/fonts/cairo-SLXVc1nY6HkvangtZmpQdkhzfH5lkSscQyyS8p4_RHH1.woff2',F+'cairo-ar.woff2').replace(G.SP+'/aw/fonts/cairo-SLXVc1nY6HkvangtZmpQdkhzfH5lkSscRiyS8p4_RA.woff2',F+'cairo-lat.woff2')
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
CS=R+'posts/2026-11/cirqa-silicone-2-v3/cut/'
AL=R+'products/apple-loops/cut/'
CSS=G.CTA_CSS+'''.h{direction:rtl;font-weight:900;line-height:1.16}
.kick{font-family:Poppins;font-weight:700;letter-spacing:6px;font-size:20px;direction:ltr}
.price{display:inline-flex;align-items:baseline;gap:10px;direction:rtl;font-weight:900;font-size:34px}
.price b{font-family:Poppins;font-weight:900;font-size:88px;line-height:1}
.lab{font-family:Poppins;font-weight:700;font-size:17px;letter-spacing:4px}
.num{width:58px;height:58px;border-radius:29px;display:flex;align-items:center;justify-content:center;font-family:Poppins;font-weight:900;font-size:28px;flex:none}
.chip{display:flex;flex-direction:column;align-items:center;gap:8px}
.chip i{font-style:normal;font-family:Poppins;font-weight:700;font-size:13px;letter-spacing:1.5px;white-space:nowrap}'''

C10=[('black','BLACK'),('starlight','STARLIGHT'),('lime','LIME'),('midnight-blue','MIDNIGHT'),('green','ARMY GREEN'),
     ('sea-mist-blue','SEA MIST'),('mousse-pink','MOUSSE PINK'),('orange','ORANGE'),('white','WHITE'),('light-gray','LIGHT GRAY')]

# ---------- 11:30 CIRQA silicone 2.0: one big Lime hero + two behind, chips of all 10 colours with names, fresh light-lime studio ----------
def cs_post():
    G.STORY=False
    sh='filter:drop-shadow(0 28px 24px rgba(40,55,20,.30))'
    chips=''.join(f'<div class="chip"><img src="file://{CS}{k}.png" style="height:92px;filter:drop-shadow(0 8px 8px rgba(40,55,20,.22))"><i style="color:#4E5A2E">{n}</i></div>' for k,n in C10)
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(55% 40% at 50% 52%,#FBFFE8 0%,#EEF4D2 50%,#D9E3B4 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:50px;top:66px;color:#5F7A12">GARMIN CIRQA · SILICONE 2.0</div>
<div class="abs h" style="right:56px;top:112px;font-size:92px;color:#1F2612">سير <span class="en">CIRQA</span> سيليكون<br><span style="color:#6E8C10">بفتحات تهوية</span></div>
<div class="abs h" style="right:56px;left:56px;top:362px;font-size:31px;font-weight:700;color:#4A5530">10 ألوان · ما يتأثر بالعرق · سير فقط بدون الجهاز</div>
<img class="abs" src="file://{CS}midnight-blue.png" style="left:600px;top:440px;height:390px;{sh};z-index:1">
<img class="abs" src="file://{CS}orange.png" style="left:70px;top:440px;height:390px;{sh};z-index:1">
<img class="abs" src="file://{CS}lime.png" style="left:300px;top:420px;height:470px;{sh};z-index:2">
<div class="abs" style="left:40px;right:40px;top:925px;display:flex;justify-content:space-between;direction:ltr">{chips}</div>
<div class="abs" style="left:56px;right:56px;top:1100px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <div class="price" style="color:#1F2612"><b>89</b> ر.ق</div>{G.cta('اختار لونك','#1F2612','#E4F25A')}</div>'''
    return G.doc('#EEF4D2','#1F2612',body,extra=CSS+'.pf{bottom:16px!important}')

# ---------- 12:30 CIRQA story: close-up of the air holes + 3 numbered facts, dark graphite with lime ----------
def cs_story():
    G.STORY=True
    it=lambda n,t:f'<div style="display:flex;align-items:center;gap:22px;direction:rtl"><div class="num" style="background:#D8EC3A;color:#1A1F10">{n}</div><div class="h" style="font-size:38px;font-weight:800;color:#fff;line-height:1.3">{t}</div></div>'
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(60% 38% at 50% 40%,#3B4430 0%,#1F241A 58%,#121510 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs h" style="left:0;right:0;text-align:center;top:92px;font-size:80px;color:#fff">سير <span class="en">CIRQA</span> سيليكون<br><span style="color:#D8EC3A">بفتحات تهوية</span></div>
<div class="abs" style="left:170px;top:345px;width:740px;height:470px;border-radius:44px;overflow:hidden;background:radial-gradient(70% 70% at 50% 50%,#F4F8E2 0%,#D9E3B4 100%);box-shadow:0 30px 60px rgba(0,0,0,.45)">
 <img src="file://{CS}lime.png" style="position:absolute;width:370px;left:185px;top:-8px"></div>
<div class="abs" style="left:150px;right:150px;top:850px;display:flex;flex-direction:column;gap:22px">
 {it('1','فتحات تخلي يدك باردة وناشفة')}{it('2','ناعم وما يتأثر بالعرق')}{it('3','ينغسل بسهولة')}</div>
<div class="abs" style="left:0;right:0;top:1120px;display:flex;justify-content:center;align-items:center;gap:26px;direction:rtl">
 <div class="h" style="font-size:34px;color:#fff">اطلبه من <span class="en">974group.net</span></div><div class="price" style="color:#fff"><b style="font-size:74px;color:#D8EC3A">89</b> ر.ق</div></div>'''
    return G.doc('#1F241A','#fff',body,pf_ink='#fff',extra=CSS)

# ---------- 16:30 Trail Loop: two big loops overlapping (layout 2), warm sand studio, price + bundle pill ----------
def tl_post():
    G.STORY=False
    sh='filter:drop-shadow(0 28px 24px rgba(70,55,30,.30))'
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(40% 35% at 70% 55%,#DCE3F2 0%,rgba(220,227,242,0) 100%),radial-gradient(65% 48% at 40% 55%,#FFFBF0 0%,#F2E9D6 55%,#E2D4BA 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:50px;top:66px;color:#8A6A2E">APPLE WATCH · TRAIL LOOP</div>
<div class="abs h" style="right:56px;top:112px;font-size:96px;color:#2B2316">سير <span class="en">Trail Loop</span><br><span style="color:#4D6FA8">لـ <span class="en">Apple Watch</span></span></div>
<div class="abs h" style="right:56px;left:56px;top:362px;font-size:31px;font-weight:700;color:#5C4E38">نايلون منسوج خفيف · يتنفّس · أكثر من 20 لون</div>
<img class="abs" src="file://{AL}trail-yellow-beige.png" style="left:50px;top:425px;width:550px;{sh};z-index:1">
<img class="abs" src="file://{AL}trail-blue-grey.png" style="left:470px;top:445px;width:550px;{sh};z-index:2">
<div class="abs lab" style="left:50px;width:550px;text-align:center;top:1012px;color:#8A6A2E;z-index:3">YELLOW / BEIGE</div>
<div class="abs lab" style="left:470px;width:550px;text-align:center;top:1012px;color:#4D6FA8;z-index:3">BLUE / GRAY</div>
<div class="abs" style="left:56px;right:56px;top:1100px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <div class="price" style="color:#2B2316"><b>79</b> ر.ق <s style="font-family:Poppins;font-size:34px;font-weight:600;color:#9A8A70">99</s></div>
 <div class="cta" style="background:#2B2316;color:#F2E9D6">أي 3 بـ <span class="en">220</span> ر.ق</div></div>'''
    return G.doc('#F2E9D6','#2B2316',body,extra=CSS+'.pf{bottom:16px!important}')

# ---------- 17:30 Trail Loop story: size card (Small / Large), deep navy ----------
def tl_story():
    G.STORY=True
    card=lambda t,s,n:f'<div style="flex:1;border-radius:34px;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.18);padding:26px 18px;text-align:center"><div class="en" style="font-weight:900;font-size:44px;color:#F2D58A">{t}</div><div class="en" style="font-weight:700;font-size:30px;color:#fff;margin-top:6px">{s}</div><div class="h" style="font-size:24px;font-weight:700;color:#C9D3E6;margin-top:10px">{n}</div></div>'
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(60% 40% at 50% 40%,#33507F 0%,#1C2B48 58%,#111A2C 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs h" style="left:0;right:0;text-align:center;top:92px;font-size:82px;color:#fff">شنو مقاس ساعتك؟</div>
<img class="abs" src="file://{AL}trail-blue-grey.png" style="left:255px;top:205px;width:570px;filter:drop-shadow(0 30px 30px rgba(0,0,0,.45))">
<div class="abs" style="left:110px;right:110px;top:805px;display:flex;gap:26px;direction:ltr">
 {card('Small','38 · 40 · 41 · 42mm','للساعات الصغيرة')}{card('Large','44 · 45 · 46 · 49mm','للساعات الكبيرة')}</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:1040px;font-size:28px;font-weight:700;color:#C9D3E6">المقاس مكتوب ورا ساعتك</div>
<div class="abs" style="left:0;right:0;top:1115px;display:flex;justify-content:center;align-items:center;gap:26px;direction:rtl">
 <div class="h" style="font-size:34px;color:#fff">اطلبه من <span class="en">974group.net</span></div><div class="price" style="color:#fff"><b style="font-size:74px;color:#F2D58A">79</b> ر.ق</div></div>'''
    return G.doc('#1C2B48','#fff',body,pf_ink='#fff',extra=CSS)

# ---------- 20:00 poll background: Trail Loop Blue/Gray vs Yellow/Beige, empty middle for the sticker ----------
def poll():
    return '''<!doctype html><html><head><meta charset="utf-8"><style>'''+G.FONTS+CSS+'''
body{width:1080px;height:1920px;background:#F2E9D6}</style></head><body>
<div class="abs" style="inset:0;background:radial-gradient(50% 30% at 25% 38%,#DCE3F2 0%,rgba(220,227,242,0) 100%),radial-gradient(50% 30% at 78% 38%,#F6EBC8 0%,rgba(246,235,200,0) 100%),linear-gradient(180deg,#FBF6EA 0%,#E6D9C0 100%)"></div>
<img class="abs" src="file://'''+G.LB+'''" style="left:50%;transform:translateX(-50%);top:250px;height:48px">
<div class="abs h" style="left:0;right:0;text-align:center;top:320px;font-size:96px;color:#2B2316">أي لون تختار؟</div>
<div class="abs" style="left:80px;top:500px;width:440px;height:500px;border-radius:40px;background:#fff;overflow:hidden;box-shadow:0 24px 50px rgba(60,70,110,.14)"><img src="file://'''+AL+'''trail-blue-grey.png" style="position:absolute;width:470px;left:-15px;top:15px"></div>
<div class="abs" style="left:560px;top:500px;width:440px;height:500px;border-radius:40px;background:#fff;overflow:hidden;box-shadow:0 24px 50px rgba(110,90,40,.14)"><img src="file://'''+AL+'''trail-yellow-beige.png" style="position:absolute;width:470px;left:-15px;top:15px"></div>
<div class="abs en" style="left:80px;width:440px;text-align:center;top:1025px;font-weight:900;font-size:44px;color:#4D6FA8;letter-spacing:2px">BLUE / GRAY</div>
<div class="abs en" style="left:560px;width:440px;text-align:center;top:1025px;font-weight:900;font-size:44px;color:#A9852F;letter-spacing:2px">YELLOW / BEIGE</div>
<div class="abs kick" style="left:0;right:0;top:1540px;text-align:center;color:#8A7A60;font-size:19px">APPLE WATCH · TRAIL LOOP</div>
</body></html>'''

if __name__=='__main__':
    J={'1130-post-cirqa-silicone2':(cs_post,1350),'1230-story-cirqa-silicone2':(cs_story,1920),
       '1630-post-trail-loop':(tl_post,1350),'1730-story-trail-loop':(tl_story,1920),
       '2000-poll-background-trail-loop':(poll,1920)}
    for k in (sys.argv[1:] or J):
        G.shot(k,J[k][0](),J[k][1])
