# Daily plan 29 Dec 2026 (Tuesday). Slots 10:00 · 14:00 · 19:30⭐ · 21:30.
# Already in Buffer (owner-approved): 12:30 mask story Blend In, 13:30 ski post (replaces 14:00), 19:30 ski story, 21:00 mask story Night Ride.
# Ours: 10:00 Fitbit Air -> Whoop adapter (39) + story 11:00 · 19:30 Crystal Band Plates (199) + story 20:30 · poll bg 20:00 (gold vs silver)
#       21:30 Fitbit Air fabric bands (74) + story 22:30.
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
R='/home/claude/974-social/'
F=R+'reels/2026-11/nov-deals/assets/fonts/'
G.FONTS=G.FONTS.replace(G.SP+'/aw/fonts/cairo-SLXVc1nY6HkvangtZmpQdkhzfH5lkSscQyyS8p4_RHH1.woff2',F+'cairo-ar.woff2').replace(G.SP+'/aw/fonts/cairo-SLXVc1nY6HkvangtZmpQdkhzfH5lkSscRiyS8p4_RA.woff2',F+'cairo-lat.woff2')
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
SRC=D+'/src/'
AD=R+'site/products/fitbit-air-adapter-whoop5.jpg'
CP=R+'products/crystal-plates/src/'
FB=D+'/src/fb/'
NB=D+'/src/fb/'
CSS=G.CTA_CSS+'''.h{direction:rtl;font-weight:900;line-height:1.16}
.kick{font-family:Poppins;font-weight:700;letter-spacing:6px;font-size:20px;direction:ltr}
.price{display:inline-flex;align-items:baseline;gap:10px;direction:rtl;font-weight:900;font-size:34px}
.price b{font-family:Poppins;font-weight:900;font-size:88px;line-height:1}
.chip{border-radius:40px;padding:6px 26px 10px;font-weight:800;font-size:27px;white-space:nowrap}'''

# ---------- 10:00 adapter: one large hero (layout 1), warm stone light studio + slate ----------
def ad_post():
    G.STORY=False
    chip=lambda t:f'<span class="chip" style="background:#fff;color:#2F3E41;box-shadow:0 6px 14px rgba(40,50,50,.08)">{t}</span>'
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(60% 45% at 50% 52%,#FFFFFF 0%,#EEEBE5 55%,#DDD8CE 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:50px;top:66px;color:#5C7377">FITBIT AIR × WHOOP 5.0</div>
<div class="abs h" style="right:56px;top:112px;font-size:90px;color:#1F2A2C">أدابتر <span class="en">Fitbit Air</span><br><span style="color:#4F6B70">لسيور <span class="en">Whoop</span></span></div>
<div class="abs h" style="right:56px;left:56px;top:345px;font-size:31px;font-weight:700;color:#4A5759">تلبس جهاز <span class="en">Fitbit Air</span> على أي سير <span class="en">Whoop 5.0</span></div>
<div class="abs" style="left:300px;top:925px;width:480px;height:60px;border-radius:50%;background:radial-gradient(50% 50% at 50% 50%,rgba(40,50,50,.28) 0%,rgba(40,50,50,0) 100%)"></div>
<img class="abs" src="file://{AD}" style="left:250px;top:385px;width:580px;mix-blend-mode:multiply;transform:rotate(-14deg)">
<div class="abs" style="left:56px;right:56px;top:1010px;display:flex;justify-content:center;gap:14px;direction:rtl">{chip('تثبيت قوي')}{chip('تركيبها سهل')}{chip('القطعة فقط')}</div>
<div class="abs" style="left:56px;right:56px;top:1100px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <div class="price" style="color:#1F2A2C"><b>39</b> ر.ق</div>{G.cta('اطلبه الحين','#2F3E41','#fff')}</div>'''
    return G.doc('#EEEBE5','#1F2A2C',body,extra=CSS+'.pf{bottom:20px!important}')

# ---------- 11:00 adapter story: price card, slate dark ----------
def ad_story():
    G.STORY=True
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(60% 40% at 50% 45%,#4A5E62 0%,#2A3639 60%,#1A2224 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs h" style="left:0;right:0;text-align:center;top:92px;font-size:76px;color:#fff">عندك <span class="en">Fitbit Air</span>؟<br><span style="color:#B9D3D6">البسه على سير <span class="en">Whoop</span></span></div>
<div class="abs" style="left:240px;top:340px;width:600px;height:600px;border-radius:300px;background:#F4F2EE;box-shadow:0 30px 60px rgba(0,0,0,.35);overflow:hidden">
 <img src="file://{AD}" style="position:absolute;width:560px;left:20px;top:20px;mix-blend-mode:multiply;transform:rotate(-14deg)"></div>
<div class="abs" style="left:0;right:0;top:975px;display:flex;justify-content:center;align-items:center;gap:22px;direction:rtl">
 <div class="h" style="font-size:34px;color:#fff">أدابتر <span class="en">Fitbit Air</span> لـ <span class="en">Whoop 5.0</span></div><div class="price" style="color:#fff"><b style="font-size:80px">39</b> ر.ق</div></div>
<div class="abs h" style="left:0;right:0;text-align:center;top:1080px;font-size:30px;font-weight:800;color:#B9D3D6">اطلبه من <span class="en">974group.net</span></div>'''
    return G.doc('#2A3639','#fff',body,pf_ink='#fff',extra=CSS)

# ---------- 19:30 Crystal Band Plates: two heroes on band + 6 designs strip, champagne blush light ----------
P6=[('gold-crystal-wave','Crystal Wave'),('gold-star-frame','Star Frame'),('gold-star-lattice','Star Lattice'),('silver-crystal-wave','Crystal Wave'),('silver-star-frame','Star Frame'),('silver-star-lattice','Star Lattice')]
def cp_post():
    G.STORY=False
    strip=''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:4px"><img src="file://{CP}{k}.jpg" style="width:132px;mix-blend-mode:multiply"><i class="en" style="font-style:normal;font-weight:700;font-size:12px;letter-spacing:1.5px;color:#8A6A44">{n.upper()}</i></div>' for k,n in P6)
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(55% 40% at 50% 48%,#FFFBF7 0%,#F4E6DC 55%,#E6CFC0 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:50px;top:66px;color:#A27C48">974 · CRYSTAL BAND PLATES</div>
<div class="abs h" style="right:56px;top:112px;font-size:90px;color:#2B1F1A">قطعة زيركون<br><span style="color:#A27C48">لسير <span class="en">Whoop</span></span></div>
<div class="abs h" style="right:56px;left:56px;top:345px;font-size:30px;font-weight:700;color:#6B564A">تركب فوق القفل · ذهبي أو فضي · 3 تصاميم</div>
<img class="abs" src="file://{SRC}silver-crystal-wave-on-band-lv.jpg" style="left:470px;top:395px;width:560px;mix-blend-mode:multiply">
<img class="abs" src="file://{SRC}gold-crystal-wave-on-band-lv.jpg" style="left:50px;top:395px;width:560px;mix-blend-mode:multiply">
<div class="abs" style="left:56px;right:56px;top:912px;height:170px;border-radius:30px;background:#fff;display:flex;justify-content:space-around;align-items:center;box-shadow:0 10px 24px rgba(90,60,40,.08)">{strip}</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:1094px;font-size:22px;font-weight:700;color:#8A7363">القطعة فقط · بدون السير والجهاز</div>
<div class="abs" style="left:56px;right:56px;top:1150px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <div class="price" style="color:#2B1F1A"><b style="font-size:76px">199</b> ر.ق</div>{G.cta('اختار تصميمك','#A27C48','#fff')}</div>'''
    return G.doc('#F4E6DC','#2B1F1A',body,extra=CSS+'.pf{bottom:14px!important;transform:scale(.92);transform-origin:bottom center}')

# ---------- 20:30 Crystal story: close-up of the zircon detail, deep cocoa + gold ----------
def cp_story():
    G.STORY=True
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(60% 40% at 50% 45%,#5A3F2E 0%,#2E1F17 60%,#1C130E 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs h" style="left:0;right:0;text-align:center;top:92px;font-size:84px;color:#fff">زيركون<br><span style="color:#E2C08A">على قاعدة نحاس</span></div>
<div class="abs" style="left:110px;top:345px;width:860px;height:620px;border-radius:44px;overflow:hidden;background:#fff;box-shadow:0 30px 60px rgba(0,0,0,.4)">
 <img src="file://{CP}gold-crystal-wave.jpg" style="position:absolute;width:1300px;left:-253px;top:-356px"></div>
<div class="abs en" style="left:0;right:0;text-align:center;top:990px;font-weight:700;font-size:22px;letter-spacing:5px;color:#E2C08A">GOLD · CRYSTAL WAVE</div>
<div class="abs" style="left:0;right:0;top:1050px;display:flex;justify-content:center;align-items:center;gap:26px;direction:rtl">
 <div class="h" style="font-size:34px;color:#fff">اطلبها من <span class="en">974group.net</span></div><div class="price" style="color:#fff"><b style="font-size:74px;color:#E2C08A">199</b> ر.ق</div></div>'''
    return G.doc('#2E1F17','#fff',body,pf_ink='#fff',extra=CSS)

# ---------- 20:00 poll background: gold vs silver on band, empty middle for the sticker ----------
def poll():
    card=lambda f,l:f'<div class="abs" style="left:{l}px;top:520px;width:440px;height:520px;border-radius:40px;background:#fff;overflow:hidden;box-shadow:0 24px 50px rgba(90,60,40,.14)"><img src="file://{SRC}{f}" style="position:absolute;width:560px;left:-60px;top:-20px;mix-blend-mode:multiply"></div>'
    return '''<!doctype html><html><head><meta charset="utf-8"><style>'''+G.FONTS+CSS+'''
body{width:1080px;height:1920px;background:#F1E4DA}</style></head><body>
<div class="abs" style="inset:0;background:radial-gradient(55% 40% at 22% 40%,#F3D9A8 0%,rgba(243,217,168,0) 100%),radial-gradient(55% 40% at 80% 40%,#DCDDE3 0%,rgba(220,221,227,0) 100%),linear-gradient(180deg,#F8EFE8 0%,#EAD8CB 100%)"></div>
<img class="abs" src="file://'''+G.LB+'''" style="left:50%;transform:translateX(-50%);top:250px;height:48px">
<div class="abs h" style="left:0;right:0;text-align:center;top:320px;font-size:100px;color:#2B1F1A">ذهبي ولا فضي؟</div>
'''+card('gold-crystal-wave-on-band-lv.jpg',80)+card('silver-crystal-wave-on-band-lv.jpg',560)+'''
<div class="abs en" style="left:80px;width:440px;text-align:center;top:1065px;font-weight:900;font-size:56px;color:#A27C48;letter-spacing:4px">GOLD</div>
<div class="abs en" style="left:560px;width:440px;text-align:center;top:1065px;font-weight:900;font-size:56px;color:#7D828E;letter-spacing:4px">SILVER</div>
<div class="abs kick" style="left:0;right:0;top:1540px;text-align:center;color:#8A7363;font-size:19px">974 · CRYSTAL BAND PLATES</div>
</body></html>'''

# ---------- 21:30 Fitbit Air fabric: overlapping line-up of 15 in-stock colours (layout 2), soft lilac ----------
FB15=[(FB+'black-cut.png','Black'),(FB+'navy-cut.png','Navy'),(NB+'fb-indigo.png','Indigo'),(FB+'blue-cut.png','Blue'),(FB+'fog-cut.png','Fog'),
      (NB+'fb-white-t.png','White'),(FB+'beige-cut.png','Beige'),(FB+'brown-cut.png','Brown'),
      (FB+'olive-cut.png','Olive'),(FB+'lime-cut.png','Lime'),(FB+'orange-cut.png','Orange'),(FB+'pinky-red-cut.png','Pinky Red'),
      (D+'/src/fb/burgundy.png','Burgundy'),(FB+'purple-cut.png','Purple'),(FB+'blush-cut.png','Blush Pink')]
def fb_row(items,top,h,step,left,z0=0):
    return ''.join(f'<img class="abs" src="file://{f}" style="left:{left+i*step}px;top:{top}px;height:{h}px;z-index:{z0+i};filter:drop-shadow(-10px 14px 12px rgba(50,40,80,.28))">' for i,(f,n) in enumerate(items))
def fb_post():
    G.STORY=False
    names=' · '.join(n for _,n in FB15)
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(70% 50% at 50% 55%,#FBFAFE 0%,#ECE8F4 55%,#DAD3EA 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:50px;top:66px;color:#5D579A">FITBIT AIR · FABRIC</div>
<div class="abs h" style="right:56px;top:112px;font-size:92px;color:#221E38">سير قماش<br><span style="color:#5D579A">لـ <span class="en">Fitbit Air</span></span></div>
<div class="abs h" style="right:56px;left:56px;top:345px;font-size:30px;font-weight:700;color:#4E4A66">خفيف ويتنفّس · 16 لون · سير فقط بدون الجهاز</div>
{fb_row(FB15[:8],425,250,122,40)}
{fb_row(FB15[8:],680,250,128,95,20)}
<div class="abs en" style="left:56px;right:56px;top:985px;text-align:center;font-weight:700;font-size:16px;letter-spacing:1.5px;color:#5D579A;line-height:1.6">{names.upper()} · TAUPE</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:1048px;font-size:24px;font-weight:700;color:#4E4A66">كل الألوان بـ <span class="en">74</span> ر.ق · <span class="en">Brown</span> بـ <span class="en">99</span> ر.ق</div>
<div class="abs" style="left:56px;right:56px;top:1100px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <div class="price" style="color:#221E38"><b>74</b> ر.ق</div>{G.cta('اختار لونك','#5D579A','#fff')}</div>'''
    return G.doc('#ECE8F4','#221E38',body,extra=CSS+'.pf{bottom:16px!important}')

# ---------- 22:30 fabric story: price card with 3 colours, warm blush ----------
def fb_story():
    G.STORY=True
    b3=[(FB+'fog-cut.png','FOG'),(FB+'lime-cut.png','LIME'),(FB+'blush-cut.png','BLUSH PINK')]
    imgs=''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:6px"><img src="file://{f}" style="height:300px;filter:drop-shadow(0 18px 16px rgba(80,40,50,.25))"><i class="en" style="font-style:normal;font-weight:700;font-size:19px;letter-spacing:3px;color:#9A4F62">{n}</i></div>' for f,n in b3)
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(60% 40% at 50% 50%,#FFF6F4 0%,#F6DCDC 65%,#EBC6C9 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs h" style="left:0;right:0;text-align:center;top:92px;font-size:80px;color:#3A1E26">سير قماش لـ <span class="en">Fitbit Air</span></div>
<div class="abs" style="left:0;right:0;top:225px;text-align:center;direction:rtl"><span class="price" style="color:#9A4F62;font-size:60px"><b style="font-size:250px">74</b> ر.ق</span></div>
<div class="abs" style="left:60px;right:60px;top:560px;display:flex;justify-content:space-around">{imgs}</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:965px;font-size:32px;font-weight:700;color:#5A3A42">16 لون · سير فقط بدون الجهاز</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:1040px;font-size:32px;font-weight:800;color:#9A4F62">اطلبه من <span class="en">974group.net</span></div>'''
    return G.doc('#F6DCDC','#3A1E26',body,extra=CSS)

if __name__=='__main__':
    J={'1000-post-fitbit-air-adapter':(ad_post,1350),'1100-story-fitbit-air-adapter':(ad_story,1920),
       '1930-post-crystal-plates':(cp_post,1350),'2000-poll-background-crystal':(poll,1920),'2030-story-crystal-plates':(cp_story,1920),
       '2130-post-fitbit-fabric':(fb_post,1350),'2230-story-fitbit-fabric':(fb_story,1920)}
    for k in (sys.argv[1:] or J):
        G.shot(k,J[k][0](),J[k][1])
