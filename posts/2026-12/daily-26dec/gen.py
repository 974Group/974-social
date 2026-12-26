# Daily plan 26 Dec 2026 (Saturday): Fitbit Air nylon (11:00 + story 12:00), Garmin CIRQA magnetic (18:30 + story 19:00),
# poll background (20:00, Mesh gold vs silver), Mesh Whoop (20:30 + story 21:30). 13:30 post / 19:30 story = ski week (already in Buffer).
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
R='/home/claude/974-social/'
F=R+'reels/2026-11/nov-deals/assets/fonts/'
G.FONTS=G.FONTS.replace(G.SP+'/aw/fonts/cairo-SLXVc1nY6HkvangtZmpQdkhzfH5lkSscQyyS8p4_RHH1.woff2',F+'cairo-ar.woff2').replace(G.SP+'/aw/fonts/cairo-SLXVc1nY6HkvangtZmpQdkhzfH5lkSscRiyS8p4_RA.woff2',F+'cairo-lat.woff2')
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
NY=R+'posts/2026-12/fitbit-nylon/cut/'
CQ=R+'products/garmin-cirqa-magnetic/src/'
ME=R+'posts/2026-12/mesh/cut/'
GOLDLOGO=R+'posts/2026-11/soft-fabric-gold/src/logo-gold.png'
CSS=G.CTA_CSS+'''.h{direction:rtl;font-weight:900;line-height:1.16}
.kick{font-family:Poppins;font-weight:700;letter-spacing:6px;font-size:20px;direction:ltr}
.price{display:inline-flex;align-items:baseline;gap:10px;direction:rtl;font-weight:900;font-size:34px}
.price b{font-family:Poppins;font-weight:900;font-size:88px;line-height:1}
.chip{border-radius:40px;padding:6px 26px 10px;font-weight:800;font-size:27px;white-space:nowrap}'''
NY9=['black','navy','navy-black','army','plum','seashell','ice-mint','silver','starlight-grey']

# ---------- 11:00 Fitbit Air nylon post: photo on top, solid panel below (layout 8), ice-mint tones ----------
def ny_post():
    G.STORY=False
    SH='filter:drop-shadow(0 26px 24px rgba(20,70,66,.28))'
    chip=lambda t:f'<span class="chip" style="background:rgba(255,255,255,.14);color:#fff;border:2px solid rgba(255,255,255,.35)">{t}</span>'
    body=f'''<div class="abs" style="inset:0;background:linear-gradient(180deg,#E4F6F3 0%,#C9ECE6 100%)"></div>
<div class="abs" style="left:0;right:0;top:790px;bottom:0;background:#1E4B47"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:50px;top:66px;color:#2E7A72">FITBIT AIR · NYLON LOOP</div>
<div class="abs h" style="right:56px;top:112px;font-size:100px;color:#14302D">خفيف.. <span style="color:#2E8C82">ما تحس فيه</span></div>
<img class="abs" src="file://{NY}seashell.png" style="left:70px;top:290px;width:380px;transform:rotate(-8deg);{SH}">
<img class="abs" src="file://{NY}army.png" style="left:630px;top:290px;width:380px;transform:rotate(8deg);{SH}">
<img class="abs" src="file://{NY}ice-mint.png" style="left:315px;top:255px;width:450px;{SH}">
<div class="abs en" style="left:56px;top:838px;font-weight:900;font-size:96px;line-height:1;color:#fff;letter-spacing:-2px">NYLON LOOP</div>
<div class="abs h" style="right:56px;left:56px;top:950px;font-size:31px;font-weight:700;color:#BFE6E0">سير نايلون منسوج لـ <span class="en">Fitbit Air</span> · سير فقط بدون الجهاز</div>
<div class="abs" style="right:56px;top:1010px;display:flex;gap:12px;direction:rtl">{chip('يتنفّس')}{chip('يتسكر باللزقة')}{chip('يناسب كل المقاسات')}</div>
<div class="abs" style="left:56px;right:56px;top:1088px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <div class="price" style="color:#fff"><b>79</b> ر.ق</div>{G.cta('اختار لونك','#9EE3D8','#14302D')}</div>'''
    return G.doc('#1E4B47','#fff',body,pf_ink='#fff',extra=CSS+'.pf{bottom:22px!important}'.replace('X',''))

# ---------- 12:00 nylon story: colour choice, 3x3 grid ----------
def ny_story():
    G.STORY=True
    cells=''.join(f'<div class="c"><img src="file://{NY}{k}.png"></div>' for k in NY9)
    body=f'''<div class="abs" style="inset:0;background:#F4F1EA"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs h" style="left:0;right:0;text-align:center;top:92px;font-size:96px;color:#1E2A2A">9 ألوان..<br><span style="color:#2E8C82">وش لونك؟</span></div>
<div class="abs" style="left:70px;right:70px;top:352px;display:grid;grid-template-columns:repeat(3,1fr);gap:18px">{cells}</div>
<div class="abs" style="left:0;right:0;top:1150px;display:flex;justify-content:center;align-items:center;gap:26px;direction:rtl">
 <div class="h" style="font-size:34px;color:#1E2A2A">سير <span class="en">Fitbit Air</span> نايلون</div><div class="price" style="color:#1E2A2A"><b style="font-size:74px">79</b> ر.ق</div></div>'''
    return G.doc('#F4F1EA','#1E2A2A',body,extra=CSS+'''.c{background:#fff;border-radius:30px;height:248px;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 20px rgba(30,42,42,.06)}
.c img{height:220px;filter:drop-shadow(0 12px 12px rgba(30,42,42,.2))}''')

# ---------- 18:30 Garmin CIRQA magnetic post: three overlapping + all colours row, light stone + orange ----------
CQ10=['black','white','starlight','grey','dark-blue','wine-red','pink','orange','lime','army-green']
def cq_post():
    G.STORY=False
    SH='filter:drop-shadow(0 30px 26px rgba(40,30,20,.28))'
    row=''.join(f'<img src="file://{CQ}{k}-cut.png" style="width:96px;filter:drop-shadow(0 8px 8px rgba(40,30,20,.22))">' for k in CQ10)
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(70% 50% at 50% 50%,#F6F3EE 0%,#E7E2DA 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:50px;top:66px;color:#D8641A">GARMIN CIRQA · MAGNETIC</div>
<div class="abs h" style="right:56px;top:118px;font-size:86px;color:#1E1A16">عرق وتمرين.. <span style="color:#E2701F">ولا يهمه</span></div>
<div class="abs h" style="right:56px;top:258px;font-size:31px;font-weight:700;color:#5A5047">سيليكون ناعم لـ <span class="en">Garmin CIRQA</span> · ما يتأثر بالعرق · تغسله بثواني</div>
<img class="abs" src="file://{CQ}black-cut.png" style="left:20px;top:330px;width:470px;{SH}">
<img class="abs" src="file://{CQ}lime-cut.png" style="left:590px;top:330px;width:470px;{SH}">
<img class="abs" src="file://{CQ}orange-cut.png" style="left:270px;top:300px;width:540px;{SH}">
<div class="abs" style="left:40px;right:40px;top:880px;display:flex;justify-content:space-between">{row}</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:990px;font-size:29px;font-weight:800;color:#5A5047">10 ألوان · يتسكر بالمغناطيس · سير فقط بدون الجهاز</div>
<div class="abs" style="left:56px;right:56px;top:1080px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <div class="price" style="color:#1E1A16"><b>99</b> ر.ق</div>{G.cta('اختار لونك','#E2701F','#fff')}</div>'''
    return G.doc('#E7E2DA','#1E1A16',body,extra=CSS)

# ---------- 19:00 CIRQA story: one lime hero, magnet angle ----------
def cq_story():
    G.STORY=True
    chip=lambda t:f'<span class="chip" style="background:#E3F04A;color:#1F2408">{t}</span>'
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(75% 48% at 50% 48%,#66734A 0%,#47512F 62%,#333B20 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs h" style="left:0;right:0;text-align:center;top:92px;font-size:96px;color:#fff">ثانية وحدة..<br><span style="color:#E3F04A">ويتسكر</span></div>
<img class="abs" src="file://{CQ}lime-cut.png" style="left:50%;transform:translateX(-50%);top:360px;width:650px;filter:drop-shadow(0 40px 34px rgba(10,14,0,.5))">
<div class="abs" style="left:0;right:0;top:1060px;display:flex;justify-content:center;gap:14px;direction:rtl">{chip('بدون قفل · بالمغناطيس')}{chip('يتضبط على أي معصم')}</div>
<div class="abs" style="left:0;right:0;top:1140px;display:flex;justify-content:center;align-items:center;gap:26px;direction:rtl">
 <div class="h" style="font-size:34px;color:#fff">سير <span class="en">Garmin CIRQA</span> المغناطيسي</div><div class="price" style="color:#fff"><b style="font-size:74px">99</b> ر.ق</div></div>'''
    return G.doc('#47512F','#fff',body,pf_ink='#fff',extra=CSS)

# ---------- 20:00 poll background: Mesh Gold vs Silver, left / right split, sticker space in the middle ----------
def poll():
    return '''<!doctype html><html><head><meta charset="utf-8"><style>'''+G.FONTS+CSS+'''
body{width:1080px;height:1920px;background:#111}</style></head><body>
<div class="abs" style="left:0;top:0;width:540px;height:1920px;background:linear-gradient(180deg,#3A2E1A 0%,#1A140B 100%)"></div>
<div class="abs" style="left:540px;top:0;width:540px;height:1920px;background:linear-gradient(180deg,#3B3F45 0%,#16181B 100%)"></div>
<img class="abs" src="file://'''+G.LW+'''" style="left:50%;transform:translateX(-50%);top:250px;height:48px">
<div class="abs h" style="left:0;right:0;text-align:center;top:318px;font-size:96px;color:#fff">ذهبي ولا فضي؟</div>
<img class="abs" src="file://'''+ME+'''gold.png" style="left:40px;top:520px;width:470px;filter:drop-shadow(0 30px 26px rgba(0,0,0,.5))">
<img class="abs" src="file://'''+ME+'''silver.png" style="left:570px;top:520px;width:470px;filter:drop-shadow(0 30px 26px rgba(0,0,0,.5))">
<div class="abs en" style="left:0;width:540px;text-align:center;top:1300px;font-weight:900;font-size:70px;color:#E2C27A;letter-spacing:4px">GOLD</div>
<div class="abs en" style="left:540px;width:540px;text-align:center;top:1300px;font-weight:900;font-size:70px;color:#DDE2E8;letter-spacing:4px">SILVER</div>
<div class="abs kick" style="left:0;right:0;top:1420px;text-align:center;color:rgba(255,255,255,.75);font-size:19px">WHOOP 5.0 · MG · MESH</div>
</body></html>'''

# ---------- 20:30 Mesh post: rose gold tone-on-tone, two bands overlapping ----------
def me_post():
    G.STORY=False
    chip=lambda a,b:f'<span class="chip" style="background:rgba(255,255,255,.7);color:#3B1F17;padding:6px 18px 10px;font-size:25px"><span class="en" style="font-weight:700;font-size:23px">{a}</span> · <span class="en" style="font-weight:900">{b}</span> ر.ق</span>'
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(80% 60% at 55% 55%,#F3DDD2 0%,#DDB3A0 60%,#C99682 100%)"></div>
<div class="abs en" style="left:0;right:0;top:420px;text-align:center;font-weight:900;font-size:330px;letter-spacing:10px;color:rgba(255,255,255,.28);line-height:1">MESH</div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:50px;top:66px;color:#8E4E3A">WHOOP 5.0 · MG · MESH</div>
<div class="abs h" style="right:56px;top:112px;font-size:96px;color:#3B1F17">فخامة الساعة.. <br><span style="color:#8E4E3A">على الووب</span></div>
<img class="abs" src="file://{ME}gold.png" style="left:80px;top:375px;width:410px;transform:rotate(-10deg);filter:drop-shadow(0 30px 26px rgba(70,30,15,.3))">
<img class="abs" src="file://{ME}rose-gold.png" style="left:440px;top:395px;width:500px;filter:drop-shadow(0 36px 30px rgba(70,30,15,.36))">
<div class="abs h" style="right:56px;left:56px;top:1000px;font-size:29px;font-weight:700;color:#4E2A1F">ستانلس ستيل · شعار <span class="en">974</span> محفور بالليزر على القفل · سير فقط بدون الجهاز</div>
<div class="abs" style="left:56px;right:56px;top:1072px;display:flex;align-items:center;justify-content:space-between;direction:rtl"><div style="display:flex;gap:10px;direction:rtl">{chip('Silver · Black','279')}{chip('Gold · Rose gold','299')}</div>{G.cta('اختار لونك','#3B1F17','#F3DDD2')}</div>'''
    return G.doc('#DDB3A0','#3B1F17',body,extra=CSS+'.pf{bottom:22px!important}')

# ---------- 21:30 Mesh story: the engraved buckle up close, dark ----------
def me_story():
    G.STORY=True
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(70% 45% at 50% 45%,#2C2620 0%,#16120E 70%,#0E0B08 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs h" style="left:0;right:0;text-align:center;top:92px;font-size:96px;color:#fff">التفاصيل تفرق</div>
<div class="abs h" style="left:0;right:0;top:232px;display:flex;justify-content:center;align-items:center;gap:18px;font-size:46px;color:#E2C27A">بتوقيع <img src="file://{GOLDLOGO}" style="height:44px"></div>
<div class="abs" style="left:90px;top:340px;width:900px;height:640px;border-radius:44px;overflow:hidden;background:#F4EFE7">
 <img src="file://{ME}gold.png" style="position:absolute;width:1700px;left:-930px;top:-700px"></div>
<div class="abs h" style="left:0;right:0;text-align:center;top:1010px;font-size:34px;font-weight:700;color:#D9CDBB">شعار <span class="en">974</span> محفور بالليزر على قفل سير <span class="en">Mesh</span></div>
<div class="abs" style="left:0;right:0;top:1090px;display:flex;justify-content:center;align-items:center;gap:26px;direction:rtl">
 <div class="price" style="color:#E2C27A"><span style="font-size:32px">من</span> <b style="font-size:74px">279</b> ر.ق</div>
 <span class="chip en" style="background:#E2C27A;color:#16120E;font-weight:700">Whoop 5.0 · MG</span></div>'''
    return G.doc('#16120E','#fff',body,pf_ink='#fff',extra=CSS)


# ---------- 18:30 Fitbit Air croc-embossed leather post (NEW, replaces CIRQA magnetic, owner 26 Dec) ----------
CR=R+'products/fitbit-croc-leather/'
CR7=[('grey','Grey'),('pink','Pink'),('plum','Plum'),('green','Green'),('navy','Navy'),('black','Black'),('brown','Brown')]
def cr_post():
    G.STORY=False
    SH='filter:drop-shadow(0 30px 26px rgba(0,0,0,.45))'
    row=''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px"><img src="file://{CR}{k}-cut.png" style="height:108px;filter:drop-shadow(0 8px 8px rgba(0,0,0,.35))"><i class="en" style="font-style:normal;font-weight:700;font-size:17px;letter-spacing:2px;color:#E9DCC6">{n.upper()}</i></div>' for k,n in CR7)
    body=f"""<div class="abs" style="inset:0;background:radial-gradient(70% 55% at 50% 48%,#2E5440 0%,#1C3829 60%,#11241A 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:56px;top:56px;height:44px">
<div class="abs en" style="right:56px;top:56px;background:#E9DCC6;color:#11241A;border-radius:30px;padding:6px 20px;font-weight:700;font-size:18px;letter-spacing:4px">NEW · FITBIT AIR</div>
<div class="abs h" style="right:56px;top:112px;font-size:84px;color:#fff">جلد طبيعي..<br><span style="color:#E9DCC6">بنقشة التمساح</span></div>
<div class="abs h" style="right:56px;top:325px;font-size:29px;font-weight:700;color:#BFD3C4">سير لـ <span class="en">Fitbit Air</span> · لمعة الكروك من برا وجلد بيج ناعم من داخل</div>
<img class="abs" src="file://{CR}brown-cut.png" style="left:90px;top:415px;height:420px;transform:rotate(-9deg);{SH}">
<img class="abs" src="file://{CR}black-cut.png" style="left:700px;top:415px;height:420px;transform:rotate(9deg);{SH}">
<img class="abs" src="file://{CR}green-cut.png" style="left:375px;top:395px;height:470px;{SH}">
<div class="abs" style="left:46px;right:46px;top:905px;display:flex;justify-content:space-between">{row}</div>
<div class="abs" style="left:56px;right:56px;top:1090px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <div class="price" style="color:#fff"><b>179</b> ر.ق</div>{G.cta('اختار لونك','#E9DCC6','#11241A')}</div>"""
    return G.doc('#1C3829','#fff',body,pf_ink='#fff',extra=CSS)

# ---------- 19:00 croc story: new on the site, texture close-up on cream ----------
def cr_story():
    G.STORY=True
    chip=lambda t:f'<span class="chip" style="background:#3A2216;color:#F4ECDF">{t}</span>'
    body=f"""<div class="abs" style="inset:0;background:radial-gradient(75% 48% at 50% 45%,#FBF6EE 0%,#EFE4D3 65%,#E2D3BC 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs" style="left:0;right:0;top:90px;display:flex;justify-content:center"><span class="chip" style="background:#3A2216;color:#F4ECDF;font-size:26px">جديد في الموقع</span></div>
<div class="abs h" style="left:0;right:0;text-align:center;top:160px;font-size:86px;color:#3A2216">لمسة جلد..<br><span style="color:#8A5235">تبيّن من بعيد</span></div>
<div class="abs" style="left:100px;top:420px;width:880px;height:560px;border-radius:44px;overflow:hidden;background:#F6EFE4;box-shadow:0 30px 60px rgba(58,34,22,.18)">
 <img src="file://{CR}brown-cut.png" style="position:absolute;height:1500px;left:-120px;top:-210px"></div>
<div class="abs" style="left:0;right:0;top:1010px;display:flex;justify-content:center;gap:14px;direction:rtl">{chip('جلد طبيعي')}{chip('نقشة تمساح')}{chip('7 ألوان')}</div>
<div class="abs" style="left:0;right:0;top:1100px;display:flex;justify-content:center;align-items:center;gap:26px;direction:rtl">
 <div class="h" style="font-size:34px;color:#3A2216">سير <span class="en">Fitbit Air</span> جلد كروك</div><div class="price" style="color:#3A2216"><b style="font-size:74px">179</b> ر.ق</div></div>"""
    return G.doc('#EFE4D3','#3A2216',body,extra=CSS)

if __name__=='__main__':
    J={'1100-post-fitbit-nylon':(ny_post,1350),'1200-story-fitbit-nylon':(ny_story,1920),
       '1830-post-cirqa-magnetic':(cq_post,1350),'1900-story-cirqa-magnetic':(cq_story,1920),'1830-post-fitbit-croc':(cr_post,1350),'1900-story-fitbit-croc':(cr_story,1920),
       '2000-poll-background':(poll,1920),'2030-post-mesh':(me_post,1350),'2130-story-mesh':(me_story,1920)}
    for k in (sys.argv[1:] or J):
        G.shot(k,J[k][0](),J[k][1])
