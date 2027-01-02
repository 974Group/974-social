# Daily plan 2 Jan 2027 (Saturday). Slots 11:00 · 13:00⭐ · 18:30 · 20:30. Nothing in Buffer for today.
# 11:00 3 Pack Socks (89) + story 12:00 · 13:00 Brown Edition goggles, ski angle (319) + story 14:00
# 18:30 974 Crystal Band Plates (199) + story 19:30 · poll bg 20:00 (3 designs) · 20:30 Who Cares 3D print (159) + story 21:30
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
R='/home/claude/974-social/'
F=R+'reels/2026-11/nov-deals/assets/fonts/'
G.FONTS=G.FONTS.replace(G.SP+'/aw/fonts/cairo-SLXVc1nY6HkvangtZmpQdkhzfH5lkSscQyyS8p4_RHH1.woff2',F+'cairo-ar.woff2').replace(G.SP+'/aw/fonts/cairo-SLXVc1nY6HkvangtZmpQdkhzfH5lkSscRiyS8p4_RA.woff2',F+'cairo-lat.woff2')
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
SK=R+'posts/2026-12/3pack-product/'
BR=R+'assets/brown-goggles/brown-edition-cut.png'
CP=R+'products/crystal-plates/src/'
CP2=R+'posts/2026-12/daily-29dec/src/'
WC=R+'posts/2026-11/rolex-3d/src/'
CSS=G.CTA_CSS+'''.h{direction:rtl;font-weight:900;line-height:1.16}
.kick{font-family:Poppins;font-weight:700;letter-spacing:6px;font-size:20px;direction:ltr}
.price{display:inline-flex;align-items:baseline;gap:10px;direction:rtl;font-weight:900;font-size:34px}
.price b{font-family:Poppins;font-weight:900;font-size:88px;line-height:1}
.lab{font-family:Poppins;font-weight:700;font-size:17px;letter-spacing:4px}
.num{width:58px;height:58px;border-radius:29px;display:flex;align-items:center;justify-content:center;font-family:Poppins;font-weight:900;font-size:28px;flex:none}'''
fade='-webkit-mask-image:radial-gradient(closest-side,#000 72%,transparent 100%);mask-image:radial-gradient(closest-side,#000 72%,transparent 100%)'

# ---------- 11:00 3 Pack Socks: real studio photo, light grey, big Latin name, black accent ----------
def sk_post():
    G.STORY=False
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(60% 50% at 40% 60%,#F1F0EE 0%,#E8E7E5 55%,#D9D8D5 100%)"></div><!--/bk-->
<img class="abs" src="file://{SK}front.png" style="left:-40px;top:250px;width:760px;{fade}">
<img class="abs" src="file://{G.LB}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:50px;top:66px;color:#6B6A66">974 SOCKS · 3 PACK</div>
<div class="abs" style="right:56px;top:150px;text-align:right;direction:ltr"><div class="en" style="font-family:Poppins;font-weight:900;font-size:110px;line-height:.95;color:#111">3 PACK</div><div class="en" style="font-family:Poppins;font-weight:900;font-size:110px;line-height:.95;color:transparent;-webkit-text-stroke:3px #111">SOCKS</div></div>
<div class="abs" style="right:56px;top:470px;width:380px;display:flex;flex-direction:column;gap:26px">
 <div class="h" style="font-size:46px;color:#111;text-align:right">3 أزواج<br><span style="font-size:30px;font-weight:700;color:#55534E">في الباكيت</span></div>
 <div class="h" style="font-size:46px;color:#111;text-align:right">فري سايز<br><span style="font-size:30px;font-weight:700;color:#55534E">مقاس واحد</span></div>
 <div class="h" style="font-size:46px;color:#111;text-align:right">قدم مبطّنة<br><span style="font-size:30px;font-weight:700;color:#55534E">بفتحات تهوية · ساق مضلّع</span></div></div>
<div class="abs" style="left:56px;right:56px;top:1090px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <div class="price" style="color:#111"><b>89</b> ر.ق</div>{G.cta('اطلبها الحين','#111','#fff')}</div>'''
    return G.doc('#E8E7E5','#111',body,extra=CSS+'.pf{bottom:16px!important}')

# ---------- 12:00 socks story: price card, burgundy brand moment with the pedestal photo in a soft card ----------
def sk_story():
    G.STORY=True
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(60% 40% at 50% 45%,#8E1550 0%,#720842 45%,#3E0424 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs h" style="left:0;right:0;text-align:center;top:92px;font-size:84px;color:#fff">3 أزواج</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:200px;font-size:32px;font-weight:700;color:#F3DDE8"><span class="en">3 Pack Socks</span> · فري سايز</div>
<div class="abs" style="left:170px;top:285px;width:740px;height:700px;border-radius:44px;overflow:hidden;box-shadow:0 30px 60px rgba(20,0,10,.45)"><img src="file://{SK}ai-block.png" style="position:absolute;width:820px;left:-40px;top:-150px"></div>
<div class="abs" style="left:0;right:0;top:1020px;display:flex;justify-content:center"><div class="price" style="color:#fff"><b style="font-size:130px">89</b> <span style="font-size:44px">ر.ق</span></div></div>
<div class="abs h" style="left:0;right:0;text-align:center;top:1190px;font-size:34px;color:#E2C17A">اطلبها من <span class="en">974group.net</span></div>'''
    return G.doc('#720842','#fff',body,pf_ink='#fff',extra=CSS)

# ---------- 13:00 Brown Edition: hero goggle, cold snow-white to sand studio, ski angle ----------
def br_post():
    G.STORY=False
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(55% 40% at 50% 58%,#FFFFFF 0%,rgba(255,255,255,0) 100%),linear-gradient(180deg,#EEF2F5 0%,#E9E4DC 55%,#D8C6AE 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:50px;top:66px;color:#7A5A3C">974 GUARDS · BROWN EDITION</div>
<div class="abs h" style="right:56px;top:118px;font-size:86px;color:#2E2118">نظارة <span class="en">Brown Edition</span><br><span style="color:#8A5E3B">للثلج والتزلج</span></div>
<div class="abs h" style="right:56px;left:56px;top:350px;font-size:31px;font-weight:700;color:#5A4A3C">عدستين مغناطيس · ضد الضباب · تحمي من الشمس والغبار والماي</div>
<img class="abs" src="file://{BR}" style="left:130px;top:440px;width:820px;filter:drop-shadow(0 40px 34px rgba(60,40,20,.35))">
<div class="abs" style="left:0;right:0;top:1035px;display:flex;justify-content:center;gap:50px;direction:rtl">
 <span class="h" style="font-size:28px;font-weight:800;color:#5A4A3C">للسكي</span><span class="h" style="font-size:28px;font-weight:800;color:#5A4A3C">للبر والدبابات</span><span class="h" style="font-size:28px;font-weight:800;color:#5A4A3C">للبقيات</span></div>
<div class="abs" style="left:56px;right:56px;top:1100px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <div class="price" style="color:#2E2118"><b>319</b> ر.ق</div>{G.cta('اطلبها الحين','#8A5E3B','#fff')}</div>'''
    return G.doc('#E9E4DC','#2E2118',body,extra=CSS+'.pf{bottom:16px!important}')

# ---------- 14:00 Brown story: strap/logo close-up + 3 numbered facts, deep espresso ----------
def br_story():
    G.STORY=True
    it=lambda n,t,s:f'<div style="display:flex;align-items:center;gap:22px;direction:rtl"><div class="num" style="background:#E8C98F;color:#2A1C12">{n}</div><div class="h" style="font-size:40px;font-weight:800;color:#fff">{t}<br><span style="font-size:27px;font-weight:700;color:#D9C3A3">{s}</span></div></div>'
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(60% 40% at 50% 35%,#5A4030 0%,#2F2118 55%,#1A120C 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs h" style="left:0;right:0;text-align:center;top:92px;font-size:80px;color:#fff">عدستين في العلبة</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:200px;font-size:32px;font-weight:700;color:#D9C3A3">نظارة <span class="en">Brown Edition</span> · <span class="en">974 Guards</span></div>
<img class="abs" src="file://{BR}" style="left:50%;transform:translateX(-50%);top:280px;width:780px;filter:drop-shadow(0 34px 30px rgba(0,0,0,.55))">
<div class="abs" style="left:170px;right:170px;top:850px;display:flex;flex-direction:column;gap:18px">
 {it('1','عدسة بنية','للشمس والنهار')}{it('2','عدسة فاتحة','لليل والغبار')}{it('3','تتبدل بالمغناطيس','بيدك في ثواني')}</div>
<div class="abs" style="left:0;right:0;top:1225px;display:flex;justify-content:center;align-items:center;gap:26px;direction:rtl">
 <div class="h" style="font-size:32px;color:#fff">اطلبها من <span class="en">974group.net</span></div><div class="price" style="color:#E8C98F"><b style="font-size:70px">319</b> ر.ق</div></div>'''
    return G.doc('#2F2118','#fff',body,pf_ink='#fff',extra=CSS)

# ---------- 18:30 Crystal plates: 3 design rows (gold + silver), champagne-ivory studio ----------
P3=[('crystal-wave','CRYSTAL WAVE'),('star-frame','STAR FRAME'),('star-lattice','STAR LATTICE')]
def cp_post():
    G.STORY=False
    rows=''
    for i,(k,n) in enumerate(P3):
        y=430+i*205
        rows+=f'''<div class="abs" style="left:56px;right:56px;top:{y}px;height:185px;border-radius:32px;background:rgba(255,255,255,.75);box-shadow:0 16px 36px rgba(110,85,40,.10)"></div>
<img class="abs" src="file://{CP}gold-{k}.jpg" style="left:80px;top:{y-8}px;height:200px;mix-blend-mode:multiply">
<img class="abs" src="file://{CP}silver-{k}.jpg" style="left:290px;top:{y-8}px;height:200px;mix-blend-mode:multiply">
<div class="abs" style="right:100px;top:{y+50}px;text-align:right"><div class="en" style="font-family:Poppins;font-weight:800;font-size:34px;letter-spacing:3px;color:#3A2A14;direction:ltr">{n}</div><div class="h" style="font-size:26px;font-weight:700;color:#8A6A2E">ذهبي · فضي</div></div>'''
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(55% 40% at 35% 55%,#FFFDF8 0%,rgba(255,253,248,0) 100%),radial-gradient(80% 60% at 50% 50%,#F6EFE2 0%,#EADFC9 60%,#D9C9A8 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:50px;top:66px;color:#9A7A3A">974 · CRYSTAL BAND PLATES</div>
<div class="abs h" style="right:56px;top:112px;font-size:96px;color:#2B2010">قطعة زيركون<br><span style="color:#A07C36">3 تصاميم</span></div>
<div class="abs h" style="right:56px;left:56px;top:362px;font-size:30px;font-weight:700;color:#5C4A2E">تركب على سير <span class="en">Whoop</span> فوق القفل · ذهبي أو فضي · القطعة فقط</div>
{rows}
<div class="abs" style="left:56px;right:56px;top:1090px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <div class="price" style="color:#2B2010"><b>199</b> ر.ق</div>{G.cta('اختار تصميمك','#A07C36','#fff')}</div>'''
    return G.doc('#EADFC9','#2B2010',body,extra=CSS+'.pf{bottom:16px!important}')

# ---------- 19:30 Crystal story: on the band, gold big, "above the clasp" ----------
def cp_story():
    G.STORY=True
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(60% 40% at 50% 45%,#FFFFFF 0%,#F4EEE3 50%,#E3D6BE 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs h" style="left:0;right:0;text-align:center;top:92px;font-size:82px;color:#2B2010">تركب فوق القفل</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:205px;font-size:32px;font-weight:700;color:#5C4A2E">على سيور <span class="en">Whoop</span> من <span class="en">974</span> · زيركون على قاعدة نحاس</div>
<div class="abs" style="left:120px;top:300px;width:840px;height:840px;border-radius:50px;background:#fff;overflow:hidden;box-shadow:0 30px 60px rgba(110,85,40,.16)"><img src="file://{CP2}gold-crystal-wave-on-band-lv.jpg" style="position:absolute;width:980px;left:-70px;top:-70px;mix-blend-mode:multiply"></div>
<div class="abs" style="left:0;right:0;top:1180px;display:flex;justify-content:center;align-items:center;gap:26px;direction:rtl">
 <div class="h" style="font-size:32px;color:#2B2010">اطلبها من <span class="en">974group.net</span></div><div class="price" style="color:#A07C36"><b style="font-size:74px">199</b> ر.ق</div></div>'''
    return G.doc('#F4EEE3','#2B2010',body,extra=CSS)

# ---------- 20:00 poll background: 3 gold designs, space for a poll sticker ----------
def poll():
    cells=''.join(f'''<div style="display:flex;flex-direction:column;align-items:center;gap:10px"><div style="width:290px;height:290px;border-radius:34px;background:#fff;position:relative;overflow:hidden;box-shadow:0 20px 40px rgba(110,85,40,.14)"><img src="file://{CP}gold-{k}.jpg" style="position:absolute;width:300px;left:-5px;top:-5px;mix-blend-mode:multiply"></div><i class="lab" style="font-style:normal;color:#8A6A2E;font-size:18px;letter-spacing:3px">{n}</i></div>''' for k,n in P3)
    return '''<!doctype html><html><head><meta charset="utf-8"><style>'''+G.FONTS+CSS+'''
body{width:1080px;height:1920px;font-family:Cairo;position:relative;overflow:hidden}.abs{position:absolute}.en{font-family:Poppins}</style></head><body>
<div class="abs" style="inset:0;background:radial-gradient(60% 35% at 50% 40%,#FFFDF8 0%,#F4EEE3 50%,#E3D6BE 100%)"></div>
<img class="abs" src="file://'''+G.LB+'''" style="left:50%;transform:translateX(-50%);top:250px;height:48px">
<div class="abs h" style="left:0;right:0;text-align:center;top:320px;font-size:92px;color:#2B2010">أي تصميم يعجبك؟</div>
<div class="abs" style="left:40px;right:40px;top:520px;display:flex;justify-content:space-between;direction:ltr">'''+cells+'''</div>
<div class="abs kick" style="left:0;right:0;top:1540px;text-align:center;color:#8A7A60;font-size:19px">974 · CRYSTAL BAND PLATES</div>
</body></html>'''

# ---------- 20:30 Who Cares: all 6 colours in a 3x2 grid with names, light pearl-blue studio ----------
WC6=[('black-white','BLACK'),('navy-white','NAVY'),('green-white','GREEN'),('pink-white','PINK'),('white-blue','WHITE · BLUE'),('white-pink','WHITE · PINK')]
def wc_post():
    G.STORY=False
    cells=''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:6px;width:300px"><img src="file://{WC}{k}-cut.png" style="height:245px;filter:drop-shadow(0 18px 16px rgba(30,40,70,.28))"><i class="lab" style="font-style:normal;color:#2E3A5C;font-size:16px;letter-spacing:3px">{n}</i></div>' for k,n in WC6)
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(55% 40% at 50% 55%,#FFFFFF 0%,rgba(255,255,255,0) 100%),radial-gradient(85% 65% at 50% 50%,#EEF1F7 0%,#DDE3EE 60%,#C8D0E0 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:50px;top:66px;color:#3B4F86">WHOOP 5.0 · MG · 3D PRINT</div>
<div class="abs h" style="right:56px;top:112px;font-size:96px;color:#17203A">سير <span class="en">Who Cares</span><br><span style="color:#3B4F86">6 ألوان</span></div>
<div class="abs h" style="right:56px;left:56px;top:362px;font-size:30px;font-weight:700;color:#4A5570">سير قماش ناعم بطباعة <span class="en">3D</span> · لـ <span class="en">Whoop 5.0</span> و <span class="en">MG</span> · السير فقط</div>
<div class="abs" style="left:40px;right:40px;top:450px;display:flex;flex-wrap:wrap;justify-content:space-between;row-gap:14px;direction:ltr">{cells}</div>
<div class="abs" style="left:56px;right:56px;top:1100px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <div class="price" style="color:#17203A"><b>159</b> ر.ق</div>{G.cta('اختار لونك','#17203A','#fff')}</div>'''
    return G.doc('#DDE3EE','#17203A',body,extra=CSS+'.pf{bottom:16px!important}')

# ---------- 21:30 Who Cares story: 3D print close-up on White · Pink, blush tone ----------
def wc_story():
    G.STORY=True
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(60% 40% at 50% 45%,#FFF6F8 0%,#F6DDE4 55%,#E7BFCB 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs h" style="left:0;right:0;text-align:center;top:92px;font-size:82px;color:#3A1624">طباعة <span class="en">3D</span> بارزة</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:205px;font-size:32px;font-weight:700;color:#6E3A4C">سير <span class="en">Who Cares</span> · <span class="en">White · Pink</span></div>
<div class="abs" style="left:120px;top:300px;width:840px;height:820px;border-radius:50px;background:rgba(255,255,255,.7);overflow:hidden;box-shadow:0 30px 60px rgba(120,40,70,.16)"><img src="file://{WC}white-pink-cut.png" style="position:absolute;height:1250px;left:-330px;top:-150px;filter:drop-shadow(0 20px 20px rgba(120,40,70,.2))"></div>
<div class="abs" style="left:0;right:0;top:1170px;display:flex;justify-content:center;align-items:center;gap:26px;direction:rtl">
 <div class="h" style="font-size:32px;color:#3A1624">اطلبه من <span class="en">974group.net</span></div><div class="price" style="color:#B23A6A"><b style="font-size:74px">159</b> ر.ق</div></div>'''
    return G.doc('#F6DDE4','#3A1624',body,extra=CSS)

if __name__=='__main__':
    J={'1100-post-3pack-socks':(sk_post,1350),'1200-story-3pack-socks':(sk_story,1920),
       '1300-post-brown-edition':(br_post,1350),'1400-story-brown-edition':(br_story,1920),
       '1830-post-crystal-plates':(cp_post,1350),'1930-story-crystal-plates':(cp_story,1920),
       '2000-poll-background-crystal':(poll,1920),
       '2030-post-who-cares':(wc_post,1350),'2130-story-who-cares':(wc_story,1920)}
    for k in (sys.argv[1:] or J):
        G.shot(k,J[k][0](),J[k][1])
