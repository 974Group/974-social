# Daily plan 28 Dec 2026 (Monday): waterproof Whoop 5.0 bands (10:00 + story 11:00), Garmin CIRQA magnetic (19:00 + story 20:30),
# poll background 20:00 (CIRQA Lime vs Orange), Who Cares 3D print (21:00 + story 22:00).
# Already in Buffer: 12:30 mask story, 13:30 Black Edition ski post (replaces the 14:00 slot), 19:30 lens story, 21:00 mask story.
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
R='/home/claude/974-social/'
F=R+'reels/2026-11/nov-deals/assets/fonts/'
G.FONTS=G.FONTS.replace(G.SP+'/aw/fonts/cairo-SLXVc1nY6HkvangtZmpQdkhzfH5lkSscQyyS8p4_RHH1.woff2',F+'cairo-ar.woff2').replace(G.SP+'/aw/fonts/cairo-SLXVc1nY6HkvangtZmpQdkhzfH5lkSscRiyS8p4_RA.woff2',F+'cairo-lat.woff2')
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
WP=R+'products/waterproof-logo/'
PB=R+'products/waterproof-w5-pink-blue/'
CQ=R+'products/garmin-cirqa-magnetic/src/'
WC=R+'posts/2026-11/rolex-3d/src/'
CSS=G.CTA_CSS+'''.h{direction:rtl;font-weight:900;line-height:1.16}
.kick{font-family:Poppins;font-weight:700;letter-spacing:6px;font-size:20px;direction:ltr}
.price{display:inline-flex;align-items:baseline;gap:10px;direction:rtl;font-weight:900;font-size:34px}
.price b{font-family:Poppins;font-weight:900;font-size:88px;line-height:1}
.chip{border-radius:40px;padding:6px 26px 10px;font-weight:800;font-size:27px;white-space:nowrap}'''

# ---------- 10:00 waterproof Whoop 5.0: grid of colour cards (layout 3), cool ice-blue light studio ----------
WP6=[(WP+'black.png','Black',0),(WP+'grey.png','Grey',0),(WP+'blue.png','Blue',0),(WP+'orange.png','Orange',0),(PB+'pink-engraved.jpg','Pink',1),(PB+'blue-engraved.jpg','Light blue',1)]
def wp_post():
    G.STORY=False
    cells=''.join(f'''<div class="c"><img src="file://{f}" style="{'mix-blend-mode:multiply' if j else 'filter:drop-shadow(0 12px 12px rgba(20,40,70,.22))'}"><i class="en">{n.upper()}</i></div>''' for f,n,j in WP6)
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(80% 55% at 50% 52%,#F4F8FC 0%,#DCE7F1 60%,#C8D8E8 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:50px;top:66px;color:#2F6FB0">WHOOP 5.0 · MG · WATERPROOF</div>
<div class="abs h" style="right:56px;top:112px;font-size:92px;color:#14263A">سير <span class="en">Whoop</span><br><span style="color:#2F6FB0">مقاوم للمويه</span></div>
<div class="abs h" style="right:56px;left:56px;top:345px;font-size:30px;font-weight:700;color:#3E5670">للتمرين والعرق والأيام الحارة · قفل معدن · سير فقط بدون الجهاز</div>
<div class="abs" style="left:56px;right:56px;top:415px;display:grid;grid-template-columns:repeat(3,1fr);gap:18px">{cells}</div>
<div class="abs" style="left:56px;right:56px;top:1088px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <div class="price" style="color:#14263A"><span style="font-size:32px">من</span> <b>99</b> ر.ق</div>{G.cta('اختار لونك','#2F6FB0','#fff')}</div>'''
    return G.doc('#DCE7F1','#14263A',body,extra=CSS+'''.c{background:#fff;border-radius:30px;height:300px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;box-shadow:0 10px 24px rgba(20,40,70,.08)}
.c img{height:236px}.c i{font-style:normal;font-weight:700;font-size:17px;letter-spacing:3px;color:#3E5670}.pf{bottom:22px!important}''')

# ---------- 11:00 waterproof story: the engraved 974 buckle up close, pink + light blue ----------
def wp_story():
    G.STORY=True
    panel=lambda f,l:f'<div class="abs" style="left:{l}px;top:330px;width:430px;height:640px;border-radius:40px;overflow:hidden;background:#fff;box-shadow:0 24px 50px rgba(60,50,90,.14)"><img src="file://{f}" style="position:absolute;width:1050px;left:-490px;top:-190px"></div>'
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(60% 40% at 25% 45%,#F7D9E6 0%,rgba(247,217,230,0) 100%),radial-gradient(60% 40% at 78% 50%,#D3E5F8 0%,rgba(211,229,248,0) 100%),#F3F1F6"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs h" style="left:0;right:0;text-align:center;top:92px;font-size:84px;color:#2A2238">القفل محفور عليه<br><span style="color:#C2557F">شعار <bdi class="en">974</bdi></span></div>
{panel(PB+'pink-engraved.jpg',90)}{panel(PB+'blue-engraved.jpg',560)}
<div class="abs en" style="left:90px;width:430px;text-align:center;top:990px;font-weight:700;font-size:22px;letter-spacing:4px;color:#C2557F">PINK</div>
<div class="abs en" style="left:560px;width:430px;text-align:center;top:990px;font-weight:700;font-size:22px;letter-spacing:4px;color:#3C78B8">LIGHT BLUE</div>
<div class="abs" style="left:0;right:0;top:1065px;display:flex;justify-content:center;align-items:center;gap:26px;direction:rtl">
 <div class="h" style="font-size:34px;color:#2A2238">سير <span class="en">Whoop 5.0</span> مقاوم للمويه</div><div class="price" style="color:#2A2238"><b style="font-size:74px">109</b> ر.ق</div></div>'''
    return G.doc('#F3F1F6','#2A2238',body,extra=CSS)

# ---------- 19:00 Garmin CIRQA magnetic: hero + numbered features (layout 7), charcoal with orange glow ----------
CQ10=[('black','Black'),('white','White'),('starlight','Beige'),('grey','Grey'),('dark-blue','Navy'),('wine-red','Maroon'),('pink','Pink'),('orange','Orange'),('lime','Lime'),('army-green','Army green')]
def cq_post():
    G.STORY=False
    feat=lambda n,t:f'<div style="display:flex;align-items:center;gap:18px;direction:rtl"><span class="en" style="width:64px;height:64px;border-radius:50%;background:#F08A2C;color:#1A1714;font-weight:900;font-size:32px;display:flex;align-items:center;justify-content:center;flex:none">{n}</span><span style="font-weight:800;font-size:34px;color:#fff;line-height:1.25">{t}</span></div>'
    row=''.join(f'<img src="file://{CQ}{k}-cut.png" style="width:92px;filter:drop-shadow(0 8px 8px rgba(0,0,0,.4))">' for k,_ in CQ10)
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(55% 45% at 30% 48%,#5A3A22 0%,#2B231D 55%,#1A1714 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:50px;top:66px;color:#F08A2C">GARMIN CIRQA · MAGNETIC</div>
<div class="abs h" style="right:56px;top:112px;font-size:88px;color:#fff">سير <span class="en">CIRQA</span><br><span style="color:#F08A2C">المغناطيسي</span></div>
<img class="abs" src="file://{CQ}orange-cut.png" style="left:10px;top:330px;width:540px;filter:drop-shadow(0 40px 34px rgba(0,0,0,.55))">
<div class="abs" style="right:56px;top:420px;width:470px;display:flex;flex-direction:column;gap:34px">{feat(1,'بدون قفل..<br>يتسكر بالمغناطيس')}{feat(2,'يتضبط على<br>أي معصم بثانية')}{feat(3,'ما يتأثر بالعرق<br>وتغسله بسهولة')}</div>
<div class="abs" style="left:40px;right:40px;top:910px;display:flex;justify-content:space-between">{row}</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:1012px;font-size:28px;font-weight:700;color:#CDBFB2">سيليكون ناعم · 10 ألوان · سير فقط بدون الجهاز</div>
<div class="abs" style="left:56px;right:56px;top:1080px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <div class="price" style="color:#fff"><b>99</b> ر.ق</div>{G.cta('اختار لونك','#F08A2C','#1A1714')}</div>'''
    return G.doc('#1A1714','#fff',body,pf_ink='#fff',extra=CSS+'.pf{bottom:22px!important}')

# ---------- 20:30 CIRQA story: all 10 colours with names, light ----------
def cq_story():
    G.STORY=True
    cells=''.join(f'<div class="c"><img src="file://{CQ}{k}-cut.png"><i class="en">{n.upper()}</i></div>' for k,n in CQ10)
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(75% 50% at 50% 50%,#FBF7F2 0%,#EEE6DC 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs h" style="left:0;right:0;text-align:center;top:92px;font-size:90px;color:#1E1A16">10 ألوان..<br><span style="color:#E2701F">نفس السعر</span></div>
<div class="abs" style="left:60px;right:60px;top:345px;display:grid;grid-template-columns:repeat(5,1fr);gap:14px">{cells}</div>
<div class="abs" style="left:0;right:0;top:1010px;display:flex;justify-content:center;align-items:center;gap:26px;direction:rtl">
 <div class="h" style="font-size:34px;color:#1E1A16">سير <span class="en">Garmin CIRQA</span> المغناطيسي</div><div class="price" style="color:#1E1A16"><b style="font-size:74px">99</b> ر.ق</div></div>
<div class="abs h" style="left:0;right:0;text-align:center;top:1110px;font-size:30px;font-weight:800;color:#8A6A4F">اطلبه من <span class="en">974group.net</span></div>'''
    return G.doc('#EEE6DC','#1E1A16',body,extra=CSS+'''.c{background:#fff;border-radius:26px;height:300px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;box-shadow:0 8px 18px rgba(40,30,20,.07)}
.c img{width:160px;filter:drop-shadow(0 10px 10px rgba(40,30,20,.22))}.c i{font-style:normal;font-weight:700;font-size:14px;letter-spacing:2px;color:#6B5A4B}''')

# ---------- 20:00 poll background: Lime vs Orange, soft blend, empty middle for the sticker ----------
def poll():
    return '''<!doctype html><html><head><meta charset="utf-8"><style>'''+G.FONTS+CSS+'''
body{width:1080px;height:1920px;background:#2A2620}</style></head><body>
<div class="abs" style="inset:0;background:radial-gradient(55% 45% at 15% 50%,#6E7A1E 0%,rgba(110,122,30,0) 100%),radial-gradient(55% 45% at 85% 50%,#8A4A16 0%,rgba(138,74,22,0) 100%),linear-gradient(180deg,#2E2B24 0%,#1C1A16 100%)"></div>
<img class="abs" src="file://'''+G.LW+'''" style="left:50%;transform:translateX(-50%);top:250px;height:48px">
<div class="abs h" style="left:0;right:0;text-align:center;top:318px;font-size:96px;color:#fff">أي لون تختار؟</div>
<img class="abs" src="file://'''+CQ+'''lime-cut.png" style="left:10px;top:500px;width:520px;filter:drop-shadow(0 30px 26px rgba(0,0,0,.5))">
<img class="abs" src="file://'''+CQ+'''orange-cut.png" style="left:550px;top:500px;width:520px;filter:drop-shadow(0 30px 26px rgba(0,0,0,.5))">
<div class="abs en" style="left:0;width:540px;text-align:center;top:1400px;font-weight:900;font-size:70px;color:#E3F04A;letter-spacing:4px">LIME</div>
<div class="abs en" style="left:540px;width:540px;text-align:center;top:1400px;font-weight:900;font-size:70px;color:#F59A3C;letter-spacing:4px">ORANGE</div>
<div class="abs kick" style="left:0;right:0;top:1510px;text-align:center;color:rgba(255,255,255,.75);font-size:19px">GARMIN CIRQA · MAGNETIC</div>
</body></html>'''

# ---------- 21:00 Who Cares 3D print: luxury dark navy + gold, two bands overlapping + colour row ----------
WC6=[('black-white','Black'),('navy-white','Navy'),('green-white','Green'),('pink-white','Pink'),('white-blue','White · Blue'),('white-pink','White · Pink')]
def wc_post():
    G.STORY=False
    row=''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px"><img src="file://{WC}{k}-cut.png" style="height:118px;filter:drop-shadow(0 8px 8px rgba(0,0,0,.4))"><i class="en" style="font-style:normal;font-weight:700;font-size:15px;letter-spacing:2px;color:#D9C69A">{n.upper()}</i></div>' for k,n in WC6)
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(65% 50% at 50% 50%,#1F2C4A 0%,#121A2E 60%,#0A0F1C 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:50px;top:66px;color:#D9B46A">WHOOP 5.0 · MG · 3D PRINT</div>
<div class="abs h" style="right:56px;top:112px;font-size:96px;color:#fff;direction:rtl">سير <span class="en">Who Cares</span><br><span style="color:#D9B46A">بطباعة <bdi class="en">3D</bdi> بارزة</span></div>
<img class="abs" src="file://{WC}white-blue-cut.png" style="left:120px;top:385px;height:470px;transform:rotate(-10deg);filter:drop-shadow(0 30px 26px rgba(0,0,0,.5))">
<img class="abs" src="file://{WC}navy-white-cut.png" style="left:470px;top:370px;height:520px;filter:drop-shadow(0 36px 30px rgba(0,0,0,.55))">
<div class="abs h" style="right:56px;left:56px;top:905px;font-size:29px;font-weight:700;color:#C9D2E4">سير قماش ناعم · الطباعة تحسها بإصبعك · سير فقط بدون الجهاز</div>
<div class="abs" style="left:60px;right:60px;top:960px;display:flex;justify-content:space-between">{row}</div>
<div class="abs" style="left:56px;right:56px;top:1135px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <div class="price" style="color:#fff"><b style="color:#D9B46A">159</b> ر.ق</div>{G.cta('اختار لونك','#D9B46A','#0A0F1C')}</div>'''
    return G.doc('#121A2E','#fff',body,pf_ink='#fff',extra=CSS+'.pf{bottom:18px!important}')

# ---------- 22:00 Who Cares story: the raised dial up close, cream ----------
def wc_story():
    G.STORY=True
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(70% 45% at 50% 45%,#FBF7EF 0%,#EFE6D4 70%,#E4D7BE 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs h" style="left:0;right:0;text-align:center;top:92px;font-size:90px;color:#1B2440">طباعة بارزة..<br><span style="color:#A9823C">تحسها بإصبعك</span></div>
<div class="abs" style="left:110px;top:350px;width:860px;height:620px;border-radius:44px;overflow:hidden;background:radial-gradient(70% 70% at 50% 50%,#2A3656 0%,#141C30 100%);box-shadow:0 30px 60px rgba(27,36,64,.25)">
 <img src="file://{WC}navy-white-cut.png" style="position:absolute;height:1150px;left:-220px;top:-90px"></div>
<div class="abs h" style="left:0;right:0;text-align:center;top:1000px;font-size:32px;font-weight:700;color:#4A4F63">سير <span class="en">Who Cares</span> لـ <span class="en">Whoop 5.0</span> و <span class="en">MG</span> · 6 ألوان</div>
<div class="abs" style="left:0;right:0;top:1070px;display:flex;justify-content:center;align-items:center;gap:26px;direction:rtl">
 <span class="chip en" style="background:#1B2440;color:#F3E9D2;font-weight:700">3D PRINT</span><div class="price" style="color:#1B2440"><b style="font-size:74px">159</b> ر.ق</div></div>'''
    return G.doc('#EFE6D4','#1B2440',body,extra=CSS)

if __name__=='__main__':
    J={'1000-post-whoop-waterproof':(wp_post,1350),'1100-story-whoop-waterproof':(wp_story,1920),
       '1900-post-cirqa-magnetic':(cq_post,1350),'2000-poll-background-cirqa':(poll,1920),'2030-story-cirqa-magnetic':(cq_story,1920),
       '2100-post-who-cares':(wc_post,1350),'2200-story-who-cares':(wc_story,1920)}
    for k in (sys.argv[1:] or J):
        G.shot(k,J[k][0](),J[k][1])
