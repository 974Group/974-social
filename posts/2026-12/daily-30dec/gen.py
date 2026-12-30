# Daily plan 30 Dec 2026 (Wednesday). Slots 10:00 · 14:00⭐ · 19:30 · 21:30.
# Already in Buffer (owner-approved): 12:30 mask story Khor Al Adaid, 21:00 mask story Dune Racing.
# 14:00 -> 14:15 and 19:30 -> 19:15 (1 h 45 min from those stories); 21:30 dropped (30 min after the 21:00 story).
# Ours: 10:00 MX Clear goggles (109) + story 11:00 · 14:15 Whoop silicone Maroon + Creamy (99) + story 15:15
#       poll bg 20:00 (maroon vs creamy) · 19:15 Garmin CIRQA fabric 3.0 (109) + story 20:30.
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
R='/home/claude/974-social/'
F=R+'reels/2026-11/nov-deals/assets/fonts/'
G.FONTS=G.FONTS.replace(G.SP+'/aw/fonts/cairo-SLXVc1nY6HkvangtZmpQdkhzfH5lkSscQyyS8p4_RHH1.woff2',F+'cairo-ar.woff2').replace(G.SP+'/aw/fonts/cairo-SLXVc1nY6HkvangtZmpQdkhzfH5lkSscRiyS8p4_RA.woff2',F+'cairo-lat.woff2')
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
MX=R+'posts/2026-11/goggles-guide/cut/'
MQ=R+'products/maroon-qatar-edition/'
MZ=R+'products/maroon-silicone-zoom/'
CR=R+'reels/2026-11/whoop-sky/cut/creamy-raw.png'
CQ=R+'products/garmin-cirqa-fabric3/cut/'
CSS=G.CTA_CSS+'''.h{direction:rtl;font-weight:900;line-height:1.16}
.kick{font-family:Poppins;font-weight:700;letter-spacing:6px;font-size:20px;direction:ltr}
.price{display:inline-flex;align-items:baseline;gap:10px;direction:rtl;font-weight:900;font-size:34px}
.price b{font-family:Poppins;font-weight:900;font-size:88px;line-height:1}
.lab{font-family:Poppins;font-weight:700;font-size:17px;letter-spacing:4px}
.num{width:58px;height:58px;border-radius:29px;display:flex;align-items:center;justify-content:center;font-family:Poppins;font-weight:900;font-size:28px;flex:none}'''

# ---------- 10:00 MX Clear: three goggles overlapping on a diagonal (layout 2), icy light studio ----------
def mx_post():
    G.STORY=False
    sh='filter:drop-shadow(0 26px 22px rgba(30,45,60,.30))'
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(60% 45% at 50% 55%,#FFFFFF 0%,#E6ECF1 50%,#C7D2DC 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:50px;top:66px;color:#4F6578">974 GUARDS · MX CLEAR</div>
<div class="abs h" style="right:56px;top:112px;font-size:96px;color:#1B2833">نظارة <span class="en">MX Clear</span><br><span style="color:#4F6578">عدسة شفافة</span></div>
<div class="abs h" style="right:56px;left:56px;top:362px;font-size:31px;font-weight:700;color:#455563">ضد الضباب والخدوش · <span class="en">UV400</span> · وزنها <span class="en">176</span> جرام</div>
<img class="abs" src="file://{MX}mx-grey.png" style="left:470px;top:430px;width:560px;{sh};z-index:1">
<img class="abs" src="file://{MX}mx-white.png" style="left:270px;top:560px;width:560px;{sh};z-index:2">
<img class="abs" src="file://{MX}mx-black.png" style="left:50px;top:690px;width:560px;{sh};z-index:3">
<div class="abs lab" style="left:890px;top:822px;color:#5F6F7C;z-index:4">GREY</div>
<div class="abs lab" style="left:640px;top:965px;color:#5F6F7C;z-index:4">WHITE</div>
<div class="abs lab" style="left:80px;top:690px;color:#5F6F7C;z-index:4">BLACK</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:1068px;font-size:25px;font-weight:700;color:#455563">للبر والدبابات والبقيات · وللتزلج</div>
<div class="abs" style="left:56px;right:56px;top:1118px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <div class="price" style="color:#1B2833"><b>109</b> ر.ق</div>{G.cta('اختار لونك','#2C3E50','#fff')}</div>'''
    return G.doc('#E6ECF1','#1B2833',body,extra=CSS+'.pf{bottom:14px!important}')

# ---------- 11:00 MX story: front view + 3 numbered facts, night blue ----------
def mx_story():
    G.STORY=True
    it=lambda n,t:f'<div style="display:flex;align-items:center;gap:22px;direction:rtl"><div class="num" style="background:#9FC3E0;color:#0F1C28">{n}</div><div class="h" style="font-size:38px;font-weight:800;color:#fff;line-height:1.3">{t}</div></div>'
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(60% 38% at 50% 38%,#3A5670 0%,#1B2B3B 58%,#0F1822 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs h" style="left:0;right:0;text-align:center;top:92px;font-size:86px;color:#fff"><span class="en">MX Clear</span><br><span style="color:#9FC3E0">للنهار والليل</span></div>
<img class="abs" src="file://{MX}mx-white-front.png" style="left:150px;top:350px;width:780px;filter:drop-shadow(0 30px 30px rgba(0,0,0,.45))">
<div class="abs" style="left:150px;right:150px;top:790px;display:flex;flex-direction:column;gap:24px">
 {it('1','عدسة شفافة.. تشوف زين بالليل والغيم')}{it('2','ضد الضباب والخدوش')}{it('3','إطار مرن ما ينكسر')}</div>
<div class="abs" style="left:0;right:0;top:1105px;display:flex;justify-content:center;align-items:center;gap:26px;direction:rtl">
 <div class="h" style="font-size:34px;color:#fff">اطلبها من <span class="en">974group.net</span></div><div class="price" style="color:#fff"><b style="font-size:74px;color:#9FC3E0">109</b> ر.ق</div></div>'''
    return G.doc('#1B2B3B','#fff',body,pf_ink='#fff',extra=CSS)

# ---------- 14:15 Whoop silicone Maroon + Creamy: two large bands side by side, warm ivory with maroon glow ----------
def wh_post():
    G.STORY=False
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(45% 35% at 30% 58%,#EBC9C9 0%,rgba(235,201,201,0) 100%),radial-gradient(70% 50% at 55% 55%,#FFFDF9 0%,#F4ECE2 55%,#E6D8C8 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:50px;top:66px;color:#7A1F2B">WHOOP 5.0 · MG · SILICONE</div>
<div class="abs h" style="right:56px;top:112px;font-size:84px;color:#2A1A17">سير <span class="en">Whoop</span> سيليكون<br><span style="color:#7A1F2B">عنابي وكريمي</span></div>
<div class="abs h" style="right:56px;left:56px;top:350px;font-size:31px;font-weight:700;color:#5E4A42">لـ <span class="en">Whoop 5.0</span> و <span class="en">MG</span> · ما يتأثر بالعرق · سير فقط بدون الجهاز</div>
<img class="abs" src="file://{MQ}maroon-qatar-1.jpg" style="left:20px;top:420px;width:560px;mix-blend-mode:multiply">
<img class="abs" src="file://{CR}" style="left:520px;top:430px;width:540px;filter:drop-shadow(0 26px 22px rgba(90,60,40,.22))">
<div class="abs lab" style="left:20px;width:560px;text-align:center;top:985px;color:#7A1F2B">MAROON</div>
<div class="abs lab" style="left:520px;width:540px;text-align:center;top:985px;color:#8A7563">CREAMY</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:1048px;font-size:25px;font-weight:700;color:#5E4A42">كل لون بـ <span class="en">99</span> ر.ق</div>
<div class="abs" style="left:56px;right:56px;top:1100px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <div class="price" style="color:#2A1A17"><b>99</b> ر.ق</div>{G.cta('اختار لونك','#7A1F2B','#fff')}</div>'''
    return G.doc('#F4ECE2','#2A1A17',body,extra=CSS+'.pf{bottom:16px!important}')

# ---------- 15:15 maroon story: close-up of the clasp side, deep maroon ----------
def wh_story():
    G.STORY=True
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(60% 40% at 50% 45%,#8E2A36 0%,#5A1520 60%,#350B12 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs h" style="left:0;right:0;text-align:center;top:92px;font-size:84px;color:#fff">سير <span class="en">Whoop</span> عنابي<br><span style="color:#F1D9C9;font-size:52px">أبيض من داخل · قفل فضي لمّاع</span></div>
<div class="abs" style="left:140px;top:345px;width:800px;height:620px;border-radius:44px;overflow:hidden;background:#fff;box-shadow:0 30px 60px rgba(0,0,0,.4)">
 <img src="file://{MZ}maroon-qatar-1-zoom.jpg" style="position:absolute;width:820px;left:-10px;top:-100px"></div>
<div class="abs en" style="left:0;right:0;text-align:center;top:990px;font-weight:700;font-size:22px;letter-spacing:5px;color:#F1D9C9">WHOOP 5.0 · MG · MAROON</div>
<div class="abs" style="left:0;right:0;top:1050px;display:flex;justify-content:center;align-items:center;gap:26px;direction:rtl">
 <div class="h" style="font-size:34px;color:#fff">اطلبه من <span class="en">974group.net</span></div><div class="price" style="color:#fff"><b style="font-size:74px;color:#F1D9C9">99</b> ر.ق</div></div>'''
    return G.doc('#5A1520','#fff',body,pf_ink='#fff',extra=CSS)

# ---------- 20:00 poll background: maroon vs creamy, empty middle for the sticker ----------
def poll():
    return '''<!doctype html><html><head><meta charset="utf-8"><style>'''+G.FONTS+CSS+'''
body{width:1080px;height:1920px;background:#F4ECE2}</style></head><body>
<div class="abs" style="inset:0;background:radial-gradient(50% 35% at 25% 42%,#E9C3C3 0%,rgba(233,195,195,0) 100%),radial-gradient(50% 35% at 78% 42%,#FFF8EE 0%,rgba(255,248,238,0) 100%),linear-gradient(180deg,#FAF4EC 0%,#EADCCB 100%)"></div>
<img class="abs" src="file://'''+G.LB+'''" style="left:50%;transform:translateX(-50%);top:250px;height:48px">
<div class="abs h" style="left:0;right:0;text-align:center;top:320px;font-size:100px;color:#2A1A17">عنابي ولا كريمي؟</div>
<div class="abs" style="left:80px;top:520px;width:440px;height:520px;border-radius:40px;background:#fff;overflow:hidden;box-shadow:0 24px 50px rgba(90,40,40,.14)"><img src="file://'''+MQ+'''maroon-qatar-1.jpg" style="position:absolute;width:480px;left:-20px;top:20px;mix-blend-mode:multiply"></div>
<div class="abs" style="left:560px;top:520px;width:440px;height:520px;border-radius:40px;background:#fff;overflow:hidden;box-shadow:0 24px 50px rgba(90,60,40,.14)"><img src="file://'''+CR+'''" style="position:absolute;width:470px;left:-15px;top:25px"></div>
<div class="abs en" style="left:80px;width:440px;text-align:center;top:1065px;font-weight:900;font-size:52px;color:#7A1F2B;letter-spacing:4px">MAROON</div>
<div class="abs en" style="left:560px;width:440px;text-align:center;top:1065px;font-weight:900;font-size:52px;color:#A08A74;letter-spacing:4px">CREAMY</div>
<div class="abs kick" style="left:0;right:0;top:1540px;text-align:center;color:#8A7363;font-size:19px">WHOOP 5.0 · MG · SILICONE</div>
</body></html>'''

# ---------- 19:15 Garmin CIRQA fabric 3.0: all 9 in-stock colours overlapping in two rows (layout 2), dark plum studio ----------
C9=[('purple','Purple'),('pink','Pink'),('light-pink','Light pink'),('orange','Orange'),('green','Green'),('navy','Navy'),('black','Black'),('cement-gray','Cement Gray'),('starlight','Starlight')]
def crow(items,top,h,step,left,z0=0):
    return ''.join(f'<img class="abs" src="file://{CQ}{k}.png" style="left:{left+i*step}px;top:{top}px;height:{h}px;z-index:{z0+i};filter:drop-shadow(-12px 16px 14px rgba(0,0,0,.45))">' for i,(k,n) in enumerate(items))
def cq_post():
    G.STORY=False
    names=' · '.join(n for _,n in C9)
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(60% 45% at 50% 55%,#4A3554 0%,#2A1F31 55%,#18121C 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:50px;top:66px;color:#C9A9E0">GARMIN CIRQA · FABRIC 3.0</div>
<div class="abs h" style="right:56px;top:112px;font-size:92px;color:#fff">سير قماش<br><span style="color:#C9A9E0">لـ <span class="en">Garmin CIRQA</span></span></div>
<div class="abs h" style="right:56px;left:56px;top:352px;font-size:31px;font-weight:700;color:#D9CCE3">9 ألوان · يتسكر باللزقة · سير فقط بدون الجهاز</div>
{crow(C9[:5],420,300,170,95)}
{crow(C9[5:],660,300,190,180,20)}
<div class="abs en" style="left:56px;right:56px;top:982px;text-align:center;font-weight:700;font-size:16px;letter-spacing:1.5px;color:#C9A9E0;line-height:1.6">{names.upper()}</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:1030px;font-size:23px;font-weight:700;color:#BFAFCB"><span class="en">Navy · Starlight · Cement Gray</span> مقاس <span class="en">S/M</span> بس</div>
<div class="abs" style="left:56px;right:56px;top:1100px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <div class="price" style="color:#fff"><b>109</b> ر.ق</div>{G.cta('اختار لونك','#C9A9E0','#1E1524')}</div>'''
    return G.doc('#2A1F31','#fff',body,pf_ink='#fff',extra=CSS+'.pf{bottom:16px!important}')

# ---------- 20:30 CIRQA story: three most-stocked colours big, warm peach-rose ----------
def cq_story():
    G.STORY=True
    b3=[('orange','ORANGE'),('pink','PINK'),('purple','PURPLE')]
    imgs=''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:10px"><img src="file://{CQ}{k}.png" style="height:420px;filter:drop-shadow(0 20px 18px rgba(80,40,50,.28))"><i class="en" style="font-style:normal;font-weight:700;font-size:20px;letter-spacing:3px;color:#7E4A5E">{n}</i></div>' for k,n in b3)
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(60% 40% at 50% 50%,#FFF4EE 0%,#F5D9D2 60%,#E7BFC4 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs h" style="left:0;right:0;text-align:center;top:92px;font-size:78px;color:#3A1E2A">سير قماش<br>لـ <span class="en">Garmin CIRQA</span></div>
<div class="abs" style="left:40px;right:40px;top:400px;display:flex;justify-content:space-around">{imgs}</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:930px;font-size:32px;font-weight:700;color:#5A3A46">9 ألوان · سير فقط بدون الجهاز</div>
<div class="abs" style="left:0;right:0;top:1010px;display:flex;justify-content:center;align-items:center;gap:26px;direction:rtl">
 <div class="h" style="font-size:34px;color:#3A1E2A">اطلبه من <span class="en">974group.net</span></div><div class="price" style="color:#3A1E2A"><b style="font-size:74px;color:#7E4A5E">109</b> ر.ق</div></div>'''
    return G.doc('#F5D9D2','#3A1E2A',body,extra=CSS)

if __name__=='__main__':
    J={'1000-post-mx-clear':(mx_post,1350),'1100-story-mx-clear':(mx_story,1920),
       '1415-post-whoop-maroon-creamy':(wh_post,1350),'1515-story-whoop-maroon':(wh_story,1920),
       '1915-post-cirqa-fabric3':(cq_post,1350),'2000-poll-background-maroon-creamy':(poll,1920),'2030-story-cirqa-fabric3':(cq_story,1920)}
    for k in (sys.argv[1:] or J):
        G.shot(k,J[k][0](),J[k][1])
