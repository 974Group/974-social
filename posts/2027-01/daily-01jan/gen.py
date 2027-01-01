# Daily plan 1 Jan 2027 (Friday). Slots 12:15⭐ · 14:00 · 17:30 · 20:30.
# Already in Buffer (owner-approved): 12:30 Edition masks carousel (takes 12:15), 13:00 Sealine story, 21:00 Ride the Wind story.
# Ours: 14:15 974 Playing Cards (25, 2 for 40) + story 15:15 · 17:30 F26 sunglasses 4 colours (319) + story 18:30
#       20:30 Whoop soft fabric 11 colours (from 89) + story 22:00 · poll bg 20:00 (silver vs gold buckle).
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
R='/home/claude/974-social/'
F=R+'reels/2026-11/nov-deals/assets/fonts/'
G.FONTS=G.FONTS.replace(G.SP+'/aw/fonts/cairo-SLXVc1nY6HkvangtZmpQdkhzfH5lkSscQyyS8p4_RHH1.woff2',F+'cairo-ar.woff2').replace(G.SP+'/aw/fonts/cairo-SLXVc1nY6HkvangtZmpQdkhzfH5lkSscRiyS8p4_RA.woff2',F+'cairo-lat.woff2')
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
S=D+'/src/'
SG=R+'posts/2026-11/sunglasses/cut/'
SF=R+'products/whoop5-soft-fabric/cut/'
SFG=R+'products/whoop5-soft-fabric/gold/cut-unified/'
CSS=G.CTA_CSS+'''.h{direction:rtl;font-weight:900;line-height:1.16}
.kick{font-family:Poppins;font-weight:700;letter-spacing:6px;font-size:20px;direction:ltr}
.price{display:inline-flex;align-items:baseline;gap:10px;direction:rtl;font-weight:900;font-size:34px}
.price b{font-family:Poppins;font-weight:900;font-size:88px;line-height:1}
.lab{font-family:Poppins;font-weight:700;font-size:17px;letter-spacing:4px}
.chip{display:flex;flex-direction:column;align-items:center;gap:8px}
.chip i{font-style:normal;font-family:Poppins;font-weight:700;font-size:13px;letter-spacing:1.5px;white-space:nowrap}'''

# ---------- 14:15 Playing Cards: box big + fan behind, maroon/white/gold brand moment, soft glow ----------
def pc_post():
    G.STORY=False
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(48% 40% at 50% 58%,#A3245F 0%,#720842 48%,#3E0424 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:50px;top:66px;color:#E2C17A">974 · PLAYING CARDS</div>
<div class="abs h" style="right:56px;top:112px;font-size:100px;color:#fff">ورق اللعب <span class="en">974</span></div>
<div class="abs h" style="right:56px;left:56px;top:250px;font-size:32px;font-weight:700;color:#F3DDE8">52 ورقة + 2 جوكر · مقاس البوكر <span class="en">63×88</span> ملم · علبة عنابي وأبيض</div>
<img class="abs" src="file://{S}cards-fan.png" style="left:500px;top:345px;height:560px;filter:drop-shadow(0 30px 30px rgba(20,0,10,.45));z-index:1">
<img class="abs" src="file://{S}cards-box.png" style="left:110px;top:360px;height:640px;filter:drop-shadow(0 34px 34px rgba(20,0,10,.5));z-index:2">
<div class="abs" style="left:56px;right:56px;top:1090px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <div class="price" style="color:#fff"><b>25</b> ر.ق</div>
 <div class="cta" style="background:#E2C17A;color:#3E0424">2 بـ <span class="en">40</span> ر.ق</div></div>'''
    return G.doc('#720842','#fff',body,pf_ink='#fff',extra=CSS+'.pf{bottom:16px!important}')

# ---------- 15:15 Playing Cards story: price card 1 deck vs 2 decks, cream with the fan ----------
def pc_story():
    G.STORY=True
    card=lambda n,p,note,hi:f'''<div style="flex:1;border-radius:36px;padding:26px 16px 24px;text-align:center;background:{'#720842' if hi else '#fff'};box-shadow:0 20px 40px rgba(114,8,66,.16)">
<div class="h" style="font-size:36px;color:{'#fff' if hi else '#720842'}">{n}</div>
<div class="price" style="color:{'#fff' if hi else '#2A0617'};margin-top:6px"><b style="font-size:86px">{p}</b> ر.ق</div>
<div class="h" style="font-size:24px;font-weight:700;color:{'#E2C17A' if hi else '#8C5A72'};margin-top:6px">{note}</div></div>'''
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(60% 40% at 50% 38%,#FFFFFF 0%,#F6ECEF 50%,#E9D6DD 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs h" style="left:0;right:0;text-align:center;top:92px;font-size:84px;color:#2A0617">ورق اللعب <span class="en" style="color:#720842">974</span></div>
<img class="abs" src="file://{S}cards-fan.png" style="left:50%;transform:translateX(-50%);top:235px;height:560px;filter:drop-shadow(0 30px 30px rgba(114,8,66,.28))">
<div class="abs" style="left:120px;right:120px;top:835px;display:flex;gap:30px;direction:rtl">
 {card('علبة وحدة','25','52 ورقة + 2 جوكر',False)}{card('علبتين','40','الخصم ينزل في السلة',True)}</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:1125px;font-size:34px;color:#2A0617">اطلبه من <span class="en">974group.net</span></div>'''
    return G.doc('#F6ECEF','#2A0617',body,extra=CSS)

# ---------- 17:30 F26 sunglasses: 4 colours stacked as rows with name + coordinate, cool smoke studio ----------
SUN=[('lusail','LUSAIL','25.42° N','#4D5566'),('halul','HALUL','25.67° N','#2149A6'),('ruwais','AL RUWAIS','26.14° N','#9E1F25'),('doha','DOHA','25.28° N','#B9507E')]
def sun_post():
    G.STORY=False
    rows=''
    for i,(k,n,c,col) in enumerate(SUN):
        y=335+i*158; x=70 if i%2==0 else 150
        rows+=f'''<img class="abs" src="file://{SG}{k}-hero.png" style="left:{x}px;top:{y}px;width:440px;filter:drop-shadow(0 18px 16px rgba(30,40,60,.22))">
<div class="abs" style="right:70px;top:{y+70}px;text-align:right;direction:ltr"><div class="en" style="font-weight:900;font-size:40px;color:{col};letter-spacing:2px">{n}</div><div class="lab" style="color:#6A7386;margin-top:2px">{c}</div></div>'''
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(45% 35% at 30% 55%,#FFFFFF 0%,rgba(255,255,255,0) 100%),radial-gradient(70% 55% at 55% 50%,#EEF1F6 0%,#DDE3EC 60%,#C9D1DE 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:50px;top:66px;color:#4D5566">974 SUNGLASSES · F26</div>
<div class="abs h" style="right:56px;top:112px;font-size:96px;color:#1B2233">نظارة <span class="en">F26</span> الشمسية</div>
<div class="abs h" style="right:56px;left:56px;top:250px;font-size:32px;font-weight:700;color:#4A5366">4 ألوان · 33 جرام · بدون إطار · ضد الصدمات</div>
{rows}
<div class="abs" style="left:56px;right:56px;top:1118px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <div class="price" style="color:#1B2233"><b>319</b> ر.ق</div>{G.cta('اختار لونك','#1B2233','#fff')}</div>'''
    return G.doc('#DDE3EC','#1B2233',body,extra=CSS+'.pf{bottom:16px!important}')

# ---------- 18:30 sunglasses story: photochromic clear -> dark (LUSAIL), bright sky-to-dusk ----------
def sun_story():
    G.STORY=True
    body=f'''<div class="abs" style="inset:0;background:linear-gradient(180deg,#F2F5FA 0%,#DCE4F0 40%,#7D8AA3 75%,#3A4255 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs h" style="left:0;right:0;text-align:center;top:92px;font-size:80px;color:#1B2233">عدسة تغمق مع الشمس</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:205px;font-size:32px;font-weight:700;color:#4A5366">فوتوكروميك في <span class="en">LUSAIL · HALUL · AL RUWAIS</span></div>
<div class="abs" style="left:140px;top:300px;width:800px;height:330px;border-radius:40px;background:rgba(255,255,255,.75);box-shadow:0 24px 50px rgba(30,40,60,.15)">
 <img src="file://{SG}lusail-clear.png" style="position:absolute;width:560px;left:120px;top:16px"></div>
<div class="abs h" style="left:0;right:0;text-align:center;top:645px;font-size:34px;color:#1B2233">بالظل</div>
<div class="abs en" style="left:0;right:0;text-align:center;top:690px;font-size:46px;color:#1B2233;font-weight:900">↓</div>
<div class="abs" style="left:140px;top:760px;width:800px;height:330px;border-radius:40px;background:rgba(20,24,34,.55);box-shadow:0 24px 50px rgba(0,0,0,.25)">
 <img src="file://{SG}lusail-dark.png" style="position:absolute;width:560px;left:120px;top:16px"></div>
<div class="abs h" style="left:0;right:0;text-align:center;top:1105px;font-size:34px;color:#fff">بالشمس</div>
<div class="abs" style="left:0;right:0;top:1185px;display:flex;justify-content:center;align-items:center;gap:26px;direction:rtl">
 <div class="h" style="font-size:32px;color:#fff">اطلبها من <span class="en">974group.net</span></div><div class="price" style="color:#fff"><b style="font-size:70px">319</b> ر.ق</div></div>'''
    return G.doc('#7D8AA3','#fff',body,pf_ink='#fff',extra=CSS)

# ---------- 20:30 Whoop soft fabric: two bands + buckle price list, warm sand studio ----------
C11=[('cloud','CLOUD'),('desert','DESERT'),('dune','DUNE'),('forest','FOREST'),('granite','GRANITE'),('onyx','ONYX'),
     ('orange','ORANGE'),('phoenix','PHOENIX'),('pink','PINK'),('sky','SKY'),('twilight','TWILIGHT')]
def sf_post():
    G.STORY=False
    sh='filter:drop-shadow(0 28px 24px rgba(70,55,30,.30))'
    bk=[('قفل فضي مطفي','89'),('قفل أسود مطفي','99'),('قفل فضي لمّاع','109'),('القفل الذهبي','119')]
    lst=''.join(f'<div style="display:flex;justify-content:space-between;align-items:baseline;direction:rtl;padding:12px 0;border-bottom:1px solid rgba(60,45,20,.14)"><span class="h" style="font-size:30px;font-weight:800;color:#3A2E1A">{a}</span><span class="price" style="font-size:24px;color:#3A2E1A"><b style="font-size:44px">{p}</b> ر.ق</span></div>' for a,p in bk)
    chips=''.join(f'<div class="chip"><img src="file://{SF}{k}.png" style="height:70px;filter:drop-shadow(0 6px 6px rgba(60,45,20,.22))"><i style="color:#6B5A3A;font-size:11px">{n}</i></div>' for k,n in C11)
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(45% 38% at 30% 52%,#FFFBF2 0%,rgba(255,251,242,0) 100%),radial-gradient(75% 55% at 50% 50%,#F4ECDD 0%,#E8DCC5 60%,#D8C8AA 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:50px;top:66px;color:#8A6A2E">WHOOP 5.0 · MG · SOFT FABRIC</div>
<div class="abs h" style="right:56px;top:112px;font-size:80px;color:#2B2316;white-space:nowrap">سير <span class="en">Whoop</span> قماش ناعم<br><span style="color:#9A7A3A">11 لون</span></div>
<div class="abs h" style="right:56px;left:56px;top:362px;font-size:31px;font-weight:700;color:#5C4E38">لـ <span class="en">Whoop 5.0</span> و <span class="en">MG</span> · 4 أقفال · سير فقط بدون الجهاز</div>
<img class="abs" src="file://{SF}desert.png" style="left:30px;top:460px;height:410px;{sh};z-index:1">
<img class="abs" src="file://{SFG}forest.png" style="left:220px;top:500px;height:410px;{sh};z-index:2">
<div class="abs" style="left:660px;right:56px;top:500px;z-index:3">{lst}</div>
<div class="abs" style="left:36px;right:36px;top:960px;display:flex;justify-content:space-between;direction:ltr">{chips}</div>
<div class="abs" style="left:56px;right:56px;top:1100px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <div class="price" style="color:#2B2316"><span style="font-size:34px">من</span> <b>89</b> ر.ق</div>{G.cta('اختار لونك','#2B2316','#F4ECDD')}</div>'''
    return G.doc('#E8DCC5','#2B2316',body,extra=CSS+'.pf{bottom:16px!important}')

# ---------- 22:00 soft fabric story: all 11 colours in a grid with names, deep espresso ----------
def sf_story():
    G.STORY=True
    cells=''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:6px"><img src="file://{SF}{k}.png" style="height:190px;filter:drop-shadow(0 14px 14px rgba(0,0,0,.4))"><i class="lab" style="font-style:normal;color:#E9D9B8;font-size:16px;letter-spacing:3px">{n}</i></div>' for k,n in C11)
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(60% 40% at 50% 45%,#4A3A28 0%,#2A2016 60%,#17110B 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs h" style="left:0;right:0;text-align:center;top:92px;font-size:80px;color:#fff">شنو لونك؟</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:200px;font-size:32px;font-weight:700;color:#E9D9B8">سير <span class="en">Whoop</span> قماش ناعم · 11 لون</div>
<div class="abs" style="left:70px;right:70px;top:285px;display:flex;flex-wrap:wrap;justify-content:center;gap:22px 34px;direction:ltr">{cells}</div>
<div class="abs" style="left:0;right:0;top:1140px;display:flex;justify-content:center;align-items:center;gap:26px;direction:rtl">
 <div class="h" style="font-size:34px;color:#fff">اطلبه من <span class="en">974group.net</span></div><div class="price" style="color:#fff"><span style="font-size:30px">من</span> <b style="font-size:74px;color:#E2C17A">89</b> ر.ق</div></div>'''
    return G.doc('#2A2016','#fff',body,pf_ink='#fff',extra=CSS)

# ---------- 20:00 poll background: silver vs gold buckle (Forest), empty middle for the sticker ----------
def poll():
    return '''<!doctype html><html><head><meta charset="utf-8"><style>'''+G.FONTS+CSS+'''
body{width:1080px;height:1920px;background:#E8DCC5}</style></head><body>
<div class="abs" style="inset:0;background:radial-gradient(50% 30% at 25% 38%,#EEF0F2 0%,rgba(238,240,242,0) 100%),radial-gradient(50% 30% at 78% 38%,#F7E6B8 0%,rgba(247,230,184,0) 100%),linear-gradient(180deg,#FBF6EC 0%,#E3D4B8 100%)"></div>
<img class="abs" src="file://'''+G.LB+'''" style="left:50%;transform:translateX(-50%);top:250px;height:48px">
<div class="abs h" style="left:0;right:0;text-align:center;top:320px;font-size:92px;color:#2B2316">أي قفل تختار؟</div>
<div class="abs" style="left:80px;top:500px;width:440px;height:500px;border-radius:40px;background:#fff;overflow:hidden;box-shadow:0 24px 50px rgba(60,70,90,.14)"><img src="file://'''+SF+'''forest.png" style="position:absolute;height:430px;left:50%;transform:translateX(-50%);top:35px"></div>
<div class="abs" style="left:560px;top:500px;width:440px;height:500px;border-radius:40px;background:#fff;overflow:hidden;box-shadow:0 24px 50px rgba(110,90,40,.14)"><img src="file://'''+SFG+'''forest.png" style="position:absolute;height:430px;left:50%;transform:translateX(-50%);top:35px"></div>
<div class="abs h" style="left:80px;width:440px;text-align:center;top:1020px;font-size:46px;color:#5E6670">الفضي</div>
<div class="abs h" style="left:560px;width:440px;text-align:center;top:1020px;font-size:46px;color:#A9852F">الذهبي</div>
<div class="abs kick" style="left:0;right:0;top:1540px;text-align:center;color:#8A7A60;font-size:19px">WHOOP 5.0 · MG · SOFT FABRIC</div>
</body></html>'''

# ===== v2 (owner 1 Jan 12:05: no sunglasses and no cards today, new designs) =====
CQ10=[('wine-red','MAROON','#7A1730'),('black','BLACK','#1E1E1E'),('white','WHITE','#BDBDBD'),('starlight','BEIGE','#CDBB9A'),('grey','GREY','#8C8C8C'),
      ('dark-blue','NAVY','#22345C'),('pink','PINK','#D9A9B4'),('orange','ORANGE','#E2742C'),('lime','LIME','#B8CC2E'),('army-green','ARMY GREEN','#6E7A55')]
# ---------- 14:15 CIRQA magnetic: maroon hero big, black + army green behind, colour list on the right; soft blush-stone studio ----------
def cq_post():
    G.STORY=False
    sh='filter:drop-shadow(0 30px 26px rgba(80,20,35,.30))'
    lst=''.join(f'<div style="display:flex;align-items:center;gap:14px;direction:ltr;justify-content:flex-end"><i class="lab" style="font-style:normal;color:#4A2A32;font-size:16px;letter-spacing:3px">{n}</i><span style="width:26px;height:26px;border-radius:13px;background:{c};box-shadow:inset 0 0 0 2px rgba(0,0,0,.08)"></span></div>' for k,n,c in CQ10)
    body=f"""<div class="abs" style="inset:0;background:radial-gradient(45% 40% at 38% 55%,#FFF6F4 0%,rgba(255,246,244,0) 100%),radial-gradient(80% 60% at 50% 50%,#F1E4E2 0%,#E4D1CF 60%,#D2BBB9 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:50px;top:66px;color:#7A1730">GARMIN CIRQA · MAGNETIC</div>
<div class="abs h" style="right:56px;top:112px;font-size:96px;color:#2A1016">سير <span class="en">CIRQA</span><br><span style="color:#7A1730">المغناطيسي</span></div>
<div class="abs h" style="right:56px;left:56px;top:372px;font-size:30px;font-weight:700;color:#5A3A42">بدون قفل · يتسكر بالمغناطيس · 10 ألوان · سير فقط بدون الجهاز</div>
<img class="abs" src="file://{S}cq-army-green.png" style="left:370px;top:480px;height:400px;{sh};z-index:1">
<img class="abs" src="file://{S}cq-black.png" style="left:40px;top:500px;height:400px;{sh};z-index:1">
<img class="abs" src="file://{S}cq-wine-red.png" style="left:170px;top:460px;height:580px;{sh};z-index:2">
<div class="abs" style="right:60px;top:480px;display:flex;flex-direction:column;gap:15px;z-index:3">{lst}</div>
<div class="abs" style="left:56px;right:56px;top:1100px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <div class="price" style="color:#2A1016"><b>99</b> ر.ق</div>{G.cta('اختار لونك','#7A1730','#fff')}</div>"""
    return G.doc('#E4D1CF','#2A1016',body,extra=CSS+'.pf{bottom:16px!important}')

# ---------- 15:15 CIRQA story: 10 bands in a ring around the price, deep wine glow ----------
def cq_story():
    G.STORY=True
    import math
    ring=''
    for i,(k,n,c) in enumerate(CQ10):
        a=-math.pi/2+i*2*math.pi/10; x=540+330*math.cos(a)-65; y=690+330*math.sin(a)-86
        ring+=f'<img class="abs" src="file://{S}cq-{k}.png" style="left:{x:.0f}px;top:{y:.0f}px;height:172px;filter:drop-shadow(0 12px 12px rgba(0,0,0,.45))">'
    body=f"""<div class="abs" style="inset:0;background:radial-gradient(55% 35% at 50% 45%,#5A1A2C 0%,#33101B 60%,#1C080E 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs h" style="left:0;right:0;text-align:center;top:92px;font-size:82px;color:#fff">10 ألوان</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:205px;font-size:32px;font-weight:700;color:#F0C9D2">سير <span class="en">Garmin CIRQA</span> المغناطيسي</div>
{ring}
<div class="abs" style="left:0;right:0;top:640px;text-align:center"><div class="price" style="color:#fff;margin-top:20px"><b style="font-size:110px">99</b> ر.ق</div></div>
<div class="abs h" style="left:0;right:0;text-align:center;top:1130px;font-size:34px;color:#fff">اطلبه من <span class="en">974group.net</span></div>"""
    return G.doc('#33101B','#fff',body,pf_ink='#fff',extra=CSS)

# ---------- 17:30 Whoop waterproof: black hero with the 974 buckle + orange, grey, blue behind; cool slate-to-aqua studio ----------
def wp_post():
    G.STORY=False
    sh='filter:drop-shadow(0 30px 26px rgba(10,30,45,.40))'
    body=f"""<div class="abs" style="inset:0;background:radial-gradient(45% 38% at 45% 55%,#5E8A9C 0%,rgba(94,138,156,0) 100%),radial-gradient(85% 65% at 50% 50%,#2E4A58 0%,#1B2E38 60%,#101C23 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:50px;top:66px;color:#8FD3E8">WHOOP 5.0 · MG · WATERPROOF</div>
<div class="abs h" style="right:56px;top:112px;font-size:96px;color:#fff">سير <span class="en">Whoop</span><br><span style="color:#8FD3E8">مقاوم للماي</span></div>
<div class="abs h" style="right:56px;left:56px;top:372px;font-size:30px;font-weight:700;color:#C4DCE5">للتمرين والعرق والأيام الحارة · قفل معدن · سير فقط بدون الجهاز</div>
<img class="abs" src="file://{S}wp-orange.png" style="left:50px;top:500px;width:300px;{sh};z-index:1">
<img class="abs" src="file://{S}wp-blue.png" style="left:730px;top:500px;width:300px;{sh};z-index:1">
<img class="abs" src="file://{S}wp-grey.png" style="left:590px;top:590px;width:320px;{sh};z-index:2">
<img class="abs" src="file://{S}wp-black.png" style="left:290px;top:480px;width:440px;{sh};z-index:3">
<div class="abs" style="left:0;right:0;top:1030px;display:flex;justify-content:center;gap:60px;direction:ltr">
 <span class="lab" style="color:#E2742C">ORANGE</span><span class="lab" style="color:#fff">BLACK</span><span class="lab" style="color:#C9CED2">GREY</span><span class="lab" style="color:#6F97E8">BLUE</span></div>
<div class="abs" style="left:56px;right:56px;top:1100px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <div class="price" style="color:#fff"><span style="font-size:34px">من</span> <b>99</b> ر.ق</div>{G.cta('اختار لونك','#8FD3E8','#101C23')}</div>"""
    return G.doc('#1B2E38','#fff',body,pf_ink='#fff',extra=CSS+'.pf{bottom:16px!important}')

# ---------- 18:30 waterproof story: big orange band + 3 numbered uses, light aqua ----------
def wp_story():
    G.STORY=True
    it=lambda n,t:f'<div style="display:flex;align-items:center;gap:22px;direction:rtl"><div style="width:58px;height:58px;border-radius:29px;display:flex;align-items:center;justify-content:center;font-family:Poppins;font-weight:900;font-size:28px;background:#E2742C;color:#fff;flex:none">{n}</div><div class="h" style="font-size:40px;font-weight:800;color:#13262F">{t}</div></div>'
    body=f"""<div class="abs" style="inset:0;background:radial-gradient(60% 40% at 50% 40%,#FFFFFF 0%,#E3F1F5 50%,#C6DFE7 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs h" style="left:0;right:0;text-align:center;top:92px;font-size:82px;color:#13262F">مقاوم للماي</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:205px;font-size:32px;font-weight:700;color:#3F5A66">سير <span class="en">Whoop 5.0</span> و <span class="en">MG</span></div>
<img class="abs" src="file://{S}wp-orange.png" style="left:50%;transform:translateX(-50%);top:290px;width:470px;filter:drop-shadow(0 30px 30px rgba(20,60,80,.30))">
<div class="abs" style="left:250px;right:150px;top:880px;display:flex;flex-direction:column;gap:22px">
 {it('1','للتمرين')}{it('2','للعرق')}{it('3','للأيام الحارة')}</div>
<div class="abs" style="left:0;right:0;top:1130px;display:flex;justify-content:center;align-items:center;gap:26px;direction:rtl">
 <div class="h" style="font-size:34px;color:#13262F">اطلبه من <span class="en">974group.net</span></div><div class="price" style="color:#13262F"><span style="font-size:30px">من</span> <b style="font-size:74px;color:#E2742C">99</b> ر.ق</div></div>"""
    return G.doc('#E3F1F5','#13262F',body,extra=CSS)

if __name__=='__main__':
    J={'1415-post-cirqa-magnetic':(cq_post,1350),'1515-story-cirqa-magnetic':(cq_story,1920),
       '1730-post-whoop-waterproof':(wp_post,1350),'1830-story-whoop-waterproof':(wp_story,1920),
       '2000-poll-background-buckle':(poll,1920),
       '2030-post-whoop-soft-fabric':(sf_post,1350),'2200-story-whoop-soft-fabric':(sf_story,1920)}
    for k in (sys.argv[1:] or J):
        G.shot(k,J[k][0](),J[k][1])
