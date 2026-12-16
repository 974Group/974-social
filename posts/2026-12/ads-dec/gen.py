# Instagram ad refresh, 16 Dec 2026: top sellers of the last 14 days (ShopifyQL net sales 2-16 Dec).
# 1 Summer Edition Goggles (#1 net sales) 2 Plain face mask (#1 units) 3 Fitbit Air fabric 4 LUSAIL (#1 sunglasses)
# 5 Rolex Whoop fabric 6 Garmin CIRQA magnetic. Maroon silicone + FUWAIRIT already have fresh designs (16 / 14 Dec).
# Only in-stock colours are shown. Post 1080x1350 + story 1080x1920 each, every one a new headline/layout.
import sys, os
sys.path.insert(0, '/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D = os.path.dirname(os.path.abspath(__file__)); G.OUT = D + '/out'; os.makedirs(G.OUT, exist_ok=True)
R = '/home/claude/974-social/'
F = lambda p: 'file://' + (p if p.startswith('/') else R + p)
SG = 'posts/2026-11/summer-goggles/cut/'; MK = 'posts/2026-11/face-mask/src/cut/'; FB = 'posts/2026-11/ig-ads-best-sellers/fitbit-trim/'
SU = 'posts/2026-11/sunglasses/cut/'; RX = 'posts/2026-11/rolex-3d/src/'; CQ = 'products/garmin-cirqa-magnetic/src/'
LM = F('posts/2026-12/maroon-box/logo-maroon.png')

CSS = G.CTA_CSS + '''
.h1{font-weight:900;line-height:1.08;direction:rtl}
.sub{font-weight:700;direction:rtl}
.trk{font-family:Poppins;font-weight:700;letter-spacing:6px;direction:ltr;font-size:19px}
.chips{display:flex;gap:10px;direction:rtl;flex-wrap:wrap}
.chip{border-radius:40px;padding:5px 22px 9px;font-weight:800;font-size:25px;white-space:nowrap}
.price{display:inline-flex;align-items:baseline;gap:10px;border-radius:46px;padding:6px 34px 10px;direction:rtl}
.price b{font-family:Poppins;font-weight:800;font-size:58px;line-height:1} .price span{font-weight:800;font-size:30px}
.price i{font-style:normal;font-weight:800;font-size:26px}
.rank{display:inline-flex;align-items:center;gap:10px;border-radius:40px;padding:4px 20px 8px;font-weight:900;font-size:24px;direction:rtl}
.en{font-family:Poppins} img.c{position:absolute;object-fit:contain}
'''
def chips(items, bg, fg): return '<div class="chips">' + ''.join(f'<span class="chip" style="background:{bg};color:{fg}">{t}</span>' for t in items) + '</div>'
def price(n, bg, fg, frm=False): return f'<div class="price" style="background:{bg};color:{fg}">{"<i>من</i>" if frm else ""}<b>{n}</b><span>ر.ق</span></div>'
def en(t, w=700): return f'<span class="en" style="font-weight:{w}">{t}</span>'
def logo(white=True, x=54, y=48, h=50): return f'<img class="abs" src="{F(G.LW) if white else LM}" style="left:{x}px;top:{y}px;height:{h}px">'

# ---------- 1. Summer Edition Goggles ----------
GOG = [('yellow', 'Yellow', 209), ('black', 'Black', 249), ('grey', 'Grey', 249), ('pink', 'Pink', 209)]
def goggles(story):
    ink = '#2B1700'; bg = 'linear-gradient(160deg,#FFD84A 0%,#F7B52C 55%,#EE8A1E 100%)'
    sw = ''.join(f'<div style="text-align:center;width:205px"><img src="{F(SG + k + ".png")}" style="width:205px;height:130px;object-fit:contain;filter:drop-shadow(0 8px 10px rgba(80,40,0,.25))"><div class="en" style="font-size:17px;font-weight:700;letter-spacing:3px;color:{ink}">{n.upper()}</div></div>' for k, n, _ in GOG)
    if not story:
        body = f'''<div class="abs" style="inset:0;background:{bg}"></div>
<div class="abs en" style="right:-40px;top:300px;font-size:430px;font-weight:900;color:rgba(255,255,255,.22);line-height:1">#1</div><!--/bk-->
{logo(False)}<div class="abs trk" style="right:54px;top:62px;color:{ink}">SUMMER EDITION · 2 IN 1</div>
<div class="abs" style="right:54px;top:118px"><span class="rank" style="background:{ink};color:#FFD84A">الأكثر مبيعاً آخر أسبوعين</span></div>
<div class="abs h1" style="right:54px;top:178px;font-size:92px;color:{ink};text-align:right">رقم <span class="en" style="font-weight:800">1</span> عندنا</div>
<div class="abs sub" style="right:56px;top:292px;font-size:30px;color:{ink};text-align:right">قوقلز بالستراب.. وتتحوّل نظارة شمسية بالذراعين</div>
<img class="c" src="{F(SG + 'yellow.png')}" style="left:30px;top:350px;width:1020px;height:560px;filter:drop-shadow(0 30px 30px rgba(90,40,0,.35))">
<div class="abs" style="left:40px;right:40px;top:905px;display:flex;justify-content:space-between">{sw}</div>
<div class="abs" style="left:54px;right:54px;top:1090px;display:flex;align-items:center;justify-content:space-between">{price(209, ink, '#FFD84A', True)}{chips(['بولرايز + UV', 'عدستين بالعلبة', 'TR90 خفيفة'], 'rgba(255,255,255,.55)', ink)}</div>'''
    else:
        body = f'''<div class="abs" style="inset:0;background:{bg}"></div><!--/bk-->
{logo(False)}<div class="abs trk" style="right:54px;top:62px;color:{ink}">SUMMER EDITION</div>
<div class="abs h1" style="right:54px;top:120px;font-size:100px;color:{ink};text-align:right">الكل يطلبها..<br>وانت؟</div>
<div class="abs" style="right:54px;top:355px"><span class="rank" style="background:{ink};color:#FFD84A">الأكثر مبيعاً آخر أسبوعين</span></div>
<img class="c" src="{F(SG + 'black.png')}" style="left:20px;top:415px;width:860px;height:375px;transform:rotate(-4deg);filter:drop-shadow(0 26px 26px rgba(90,40,0,.35))">
<img class="c" src="{F(SG + 'yellow.png')}" style="left:200px;top:800px;width:860px;height:375px;transform:rotate(4deg);filter:drop-shadow(0 26px 26px rgba(90,40,0,.35))">
<div class="abs sub" style="right:56px;top:1195px;font-size:30px;color:{ink};text-align:right">قوقلز ونظارة شمسية بنفس الوقت · <span class="en" style="font-weight:700">4</span> ألوان</div>
<div class="abs" style="left:54px;right:54px;top:1255px;display:flex;align-items:center;justify-content:space-between">{price(209, ink, '#FFD84A', True)}{chips(['بولرايز + UV', 'عدستين'], 'rgba(255,255,255,.55)', ink)}</div>'''
    return G.doc('#F7B52C', ink, body, ink, CSS)

# ---------- 2. Plain face mask ----------
MASKS = ['white', 'red', 'orange', 'grey', 'green', 'skyblue', 'royalblue', 'pink', 'lightgreen', 'navy', 'armygreen', 'lightpurple',
         'darkgrey', 'brightred', 'purple', 'cream', 'brown', 'khaki', 'beige', 'babyblue', 'lilac', 'hotpink']   # black is sold out
def mask(story):
    ink = '#F4F1F2'; bg = '#17171B'
    if not story:
        grid = ''.join(f'<div style="height:150px;display:flex;align-items:center;justify-content:center"><img src="{F(MK + k + ".png")}" style="height:142px;width:150px;object-fit:contain;filter:drop-shadow(0 8px 10px rgba(0,0,0,.45))"></div>' for k in MASKS[:18])
        body = f'''<div class="abs" style="inset:0;background:radial-gradient(90% 70% at 50% 55%,#2A2A30,{bg})"></div><!--/bk-->
{logo()}<div class="abs trk" style="right:54px;top:62px;color:{ink}">974 GUARDS · FACE MASK</div>
<div class="abs h1" style="right:54px;top:120px;font-size:84px;color:#fff;text-align:right">لون لكل طلعة</div>
<div class="abs sub" style="right:56px;top:222px;font-size:30px;color:{ink};opacity:.85;text-align:right">ماسك وجه ورقبة · <span class="en" style="font-weight:700">22</span> لون · يتنفّس وخفيف</div>
<div class="abs" style="left:40px;right:40px;top:300px;display:grid;grid-template-columns:repeat(6,1fr);gap:14px 4px">{grid}</div>
<div class="abs" style="right:54px;top:1112px;direction:rtl"><span class="rank" style="background:#fff;color:{bg}">رقم <span class="en" style="font-weight:800">1</span> بالقطع آخر أسبوعين</span></div>
<div class="abs" style="left:54px;top:1090px">{price(39, '#fff', bg)}</div>'''
    else:
        big = ['red', 'navy', 'khaki']; small = [k for k in MASKS if k not in big][:12]
        row = ''.join(f'<img src="{F(MK + k + ".png")}" style="width:150px;height:128px;object-fit:contain;filter:drop-shadow(0 6px 8px rgba(0,0,0,.45))">' for k in small)
        body = f'''<div class="abs" style="inset:0;background:radial-gradient(90% 60% at 50% 45%,#2A2A30,{bg})"></div><!--/bk-->
{logo()}<div class="abs trk" style="right:54px;top:62px;color:{ink}">FACE MASK</div>
<div class="abs h1" style="right:54px;top:120px;font-size:104px;color:#fff;text-align:right">غطِّ وجهك<br>بلونك</div>
<img class="c" src="{F(MK + 'navy.png')}" style="left:25px;top:430px;width:330px;height:420px;filter:drop-shadow(0 20px 20px rgba(0,0,0,.5))">
<img class="c" src="{F(MK + 'red.png')}" style="left:375px;top:400px;width:330px;height:450px;filter:drop-shadow(0 20px 20px rgba(0,0,0,.5))">
<img class="c" src="{F(MK + 'khaki.png')}" style="left:725px;top:430px;width:330px;height:420px;filter:drop-shadow(0 20px 20px rgba(0,0,0,.5))">
<div class="abs" style="left:30px;right:30px;top:875px;display:grid;grid-template-columns:repeat(6,1fr);gap:4px">{row}</div>
<div class="abs sub" style="right:56px;top:1225px;font-size:31px;color:{ink};text-align:right"><span class="en" style="font-weight:700">22</span> لون · للشمس والغبار والهوا</div>
<div class="abs" style="left:54px;top:1205px">{price(39, '#fff', bg)}</div>'''
    return G.doc(bg, ink, body, ink, CSS)

# ---------- 3. Fitbit Air fabric ----------
FIT = ['blush', 'fog', 'lime', 'pinky-red', 'blue', 'navy', 'black', 'beige', 'olive', 'purple']   # light pink 0, grey 3: left out
def fitbit(story):
    ink = '#4A1F2B'; bg = 'linear-gradient(170deg,#FBEFF2 0%,#F2D3DB 100%)'
    if not story:
        row = ''.join(f'<img src="{F(FB + k + ".png")}" style="width:96px;height:150px;object-fit:contain;filter:drop-shadow(0 6px 8px rgba(74,31,43,.2))">' for k in FIT[1:])
        body = f'''<div class="abs" style="inset:0;background:{bg}"></div>
<div class="abs" style="left:110px;top:330px;width:620px;height:620px;border-radius:50%;background:#fff;opacity:.7"></div><!--/bk-->
{logo(False)}<div class="abs trk" style="right:54px;top:62px;color:{ink}">FITBIT AIR · FABRIC</div>
<div class="abs h1" style="right:54px;top:118px;font-size:90px;color:{ink};text-align:right">ناعم.. ولا تحس فيه</div>
<div class="abs sub" style="right:56px;top:225px;font-size:30px;color:{ink};opacity:.8;text-align:right">سير قماش مطاطي لـ <span class="en" style="font-weight:700">Fitbit Air</span> · سير فقط بدون الجهاز</div>
<img class="c" src="{F(FB + 'blush.png')}" style="left:170px;top:310px;width:500px;height:690px;filter:drop-shadow(0 26px 26px rgba(74,31,43,.28))">
<div class="abs" style="right:54px;top:420px;width:300px;display:flex;flex-direction:column;gap:16px;direction:rtl;text-align:right;color:{ink}">
 <div><div style="font-weight:900;font-size:34px">يتنفّس</div><div style="font-weight:600;font-size:22px;opacity:.75">ما يعرّق يدك</div></div>
 <div><div style="font-weight:900;font-size:34px">خفيف</div><div style="font-weight:600;font-size:22px;opacity:.75">تنساه طول اليوم</div></div>
 <div><div style="font-weight:900;font-size:34px">يتعدّل</div><div style="font-weight:600;font-size:22px;opacity:.75">على مقاس معصمك</div></div></div>
<div class="abs" style="left:40px;right:40px;top:985px;display:flex;justify-content:space-between">{row}</div>
<div class="abs" style="left:54px;right:54px;top:1145px;display:flex;align-items:center;justify-content:space-between">{price(74, ink, '#fff', True)}<div class="sub" style="font-size:28px;color:{ink}"><span class="en" style="font-weight:700">16</span> لون متوفر</div></div>'''
    else:
        ks = ['lime', 'blue', 'pinky-red', 'blush', 'navy', 'fog', 'olive']
        fan = ''.join(f'<img class="c" src="{F(FB + k + ".png")}" style="left:{40 + i * 250}px;top:450px;width:240px;height:350px;filter:drop-shadow(0 14px 14px rgba(74,31,43,.25))">' for i, k in enumerate(ks[:4]))
        fan += ''.join(f'<img class="c" src="{F(FB + k + ".png")}" style="left:{165 + i * 250}px;top:820px;width:240px;height:350px;filter:drop-shadow(0 14px 14px rgba(74,31,43,.25))">' for i, k in enumerate(ks[4:]))
        body = f'''<div class="abs" style="inset:0;background:{bg}"></div><!--/bk-->
{logo(False)}<div class="abs trk" style="right:54px;top:62px;color:{ink}">FITBIT AIR</div>
<div class="abs h1" style="right:54px;top:120px;font-size:100px;color:{ink};text-align:right">خفيف على يدك<br>طول اليوم</div>
<div class="abs sub" style="right:56px;top:360px;font-size:31px;color:{ink};opacity:.8;text-align:right">سير قماش لـ <span class="en" style="font-weight:700">Fitbit Air</span> · يتنفّس · يتعدّل</div>
{fan}
<div class="abs" style="left:54px;right:54px;top:1190px;display:flex;align-items:center;justify-content:space-between">{price(74, ink, '#fff', True)}<div class="sub" style="font-size:30px;color:{ink}"><span class="en" style="font-weight:700">16</span> لون · اختار مزاجك</div></div>'''
    return G.doc('#F2D3DB', ink, body, ink, CSS)

# ---------- 4. LUSAIL sunglasses ----------
def lusail(story):
    ink = '#0E1620'; bg = 'linear-gradient(165deg,#EEF1F4 0%,#C9D0D8 60%,#9EA8B3 100%)'
    if not story:
        body = f'''<div class="abs" style="inset:0;background:{bg}"></div>
<div class="abs en" style="left:0;right:0;top:330px;text-align:center;font-size:250px;font-weight:900;color:rgba(255,255,255,.55);letter-spacing:-6px;line-height:1">25.42°N</div><!--/bk-->
{logo(False)}<div class="abs trk" style="right:54px;top:62px;color:{ink}">LUSAIL · MADE TO LEAD</div>
<div class="abs" style="right:54px;top:118px"><span class="rank" style="background:{ink};color:#fff">أكثر نظارة انطلبت آخر أسبوعين</span></div>
<div class="abs h1" style="right:54px;top:180px;font-size:94px;color:{ink};text-align:right">لوسيل.. قدّام الكل</div>
<img class="c" src="{F(SU + 'lusail-hero.png')}" style="left:40px;top:420px;width:1000px;height:600px;filter:drop-shadow(0 30px 30px rgba(14,22,32,.35))">
<div class="abs" style="left:54px;right:54px;top:1080px;display:flex;align-items:center;justify-content:space-between">{price(319, ink, '#fff')}{chips([en('33', 800) + ' جرام', 'ضد الصدمات', 'عدسة وحدة بدون إطار'], 'rgba(255,255,255,.7)', ink)}</div>'''
    else:
        body = f'''<div class="abs" style="inset:0;background:linear-gradient(180deg,#0E1620 0%,#1C2A38 55%,#3A4A5A 100%)"></div><!--/bk-->
{logo()}<div class="abs trk" style="right:54px;top:62px;color:#fff;opacity:.8">LUSAIL</div>
<div class="abs en" style="right:54px;top:120px;font-size:150px;font-weight:900;color:#fff;line-height:1;letter-spacing:-4px">25.42°N</div>
<div class="abs h1" style="right:54px;top:290px;font-size:78px;color:#fff;text-align:right">على عيونك</div>
<img class="c" src="{F(SU + 'lusail-hero.png')}" style="left:20px;top:470px;width:1040px;height:640px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.5))">
<div class="abs" style="right:54px;top:1110px"><span class="rank" style="background:#fff;color:{ink}">أكثر نظارة انطلبت آخر أسبوعين</span></div>
<div class="abs" style="left:54px;right:54px;top:1190px;display:flex;align-items:center;justify-content:space-between">{price(319, '#fff', ink)}{chips([en('33', 800) + ' جرام', 'ضد الصدمات'], 'rgba(255,255,255,.14)', '#fff')}</div>'''
    return G.doc('#C9D0D8', ink if not story else '#fff', body, ink if not story else '#fff', CSS)

# ---------- 5. Rolex Whoop fabric ----------
RXC = [('white-blue', 'White · Blue'), ('black-white', 'Black · White'), ('white-pink', 'White · Pink')]
def rolex(story):
    ink = '#0B2A5B'; bg = 'linear-gradient(180deg,#FFFFFF 0%,#EAF0F8 100%)'
    if not story:
        trio = ''.join(f'<div style="text-align:center;width:320px"><img src="{F(RX + k + "-cut.png")}" style="width:320px;height:420px;object-fit:contain;filter:drop-shadow(0 22px 20px rgba(11,42,91,.22))"><div class="en" style="margin-top:8px;font-size:19px;font-weight:700;letter-spacing:3px;color:{ink}">{n.upper()}</div></div>' for k, n in RXC)
        body = f'''<div class="abs" style="inset:0;background:{bg}"></div><!--/bk-->
{logo(False)}<div class="abs trk" style="right:54px;top:62px;color:{ink}">WHOOP 5.0 · MG</div>
<div class="abs h1" style="right:54px;top:120px;font-size:96px;color:{ink};text-align:right">الوقت على سيرك</div>
<div class="abs sub" style="right:56px;top:232px;font-size:30px;color:{ink};opacity:.8;text-align:right">سير <span class="en" style="font-weight:700">Rolex</span> قماش ناعم لـ <span class="en" style="font-weight:700">Whoop 5.0</span> و <span class="en" style="font-weight:700">MG</span> · طباعة <span class="en" style="font-weight:700">3D</span></div>
<div class="abs" style="left:40px;right:40px;top:380px;display:flex;justify-content:space-between">{trio}</div>
<div class="abs" style="left:54px;right:54px;top:930px;direction:rtl;text-align:right;color:{ink};font-size:27px;font-weight:700;opacity:.85">سير فقط بدون الجهاز · يتعدّل على المعصم</div>
<div class="abs" style="left:54px;right:54px;top:1060px;display:flex;align-items:center;justify-content:space-between">{price(159, ink, '#fff')}<div class="sub" style="font-size:32px;font-weight:900;color:{ink}">من الأكثر مبيعاً عندنا</div></div>'''
    else:
        body = f'''<div class="abs" style="inset:0;background:linear-gradient(180deg,#0B2A5B 0%,#081D40 100%)"></div><!--/bk-->
{logo()}<div class="abs trk" style="right:54px;top:62px;color:#fff;opacity:.8">ROLEX · 3D PRINT</div>
<div class="abs h1" style="right:54px;top:120px;font-size:100px;color:#fff;text-align:right">تأخرت؟<br>خلّ السير يتكلم</div>
<img class="c" src="{F(RX + 'black-white-cut.png')}" style="left:25px;top:470px;width:330px;height:560px;filter:drop-shadow(0 24px 24px rgba(0,0,0,.45))">
<img class="c" src="{F(RX + 'white-blue-cut.png')}" style="left:375px;top:450px;width:330px;height:600px;filter:drop-shadow(0 24px 24px rgba(0,0,0,.45))">
<img class="c" src="{F(RX + 'white-pink-cut.png')}" style="left:725px;top:470px;width:330px;height:560px;filter:drop-shadow(0 24px 24px rgba(0,0,0,.45))">
<div class="abs sub" style="right:56px;top:1105px;font-size:30px;color:#fff;opacity:.9;text-align:right">لـ <span class="en" style="font-weight:700">Whoop 5.0</span> و <span class="en" style="font-weight:700">MG</span> · قماش ناعم</div>
<div class="abs" style="left:54px;top:1180px">{price(159, '#fff', ink)}</div>'''
    return G.doc('#EAF0F8', ink if not story else '#fff', body, ink if not story else '#fff', CSS)

# ---------- 6. Garmin CIRQA magnetic ----------
CQC = [('black', 'Black'), ('lime', 'Lime'), ('orange', 'Orange'), ('pink', 'Pink'), ('dark-blue', 'Dark Blue'), ('wine-red', 'Wine Red'), ('army-green', 'Army Green'), ('starlight', 'Starlight'), ('white', 'White'), ('grey', 'Grey')]
def cirqa(story):
    ink = '#fff'; acc = '#C6F432'; bg = '#0F1012'
    if not story:
        row = ''.join(f'<img src="{F(CQ + k + "-cut.png")}" style="width:96px;height:150px;object-fit:contain;filter:drop-shadow(0 6px 8px rgba(0,0,0,.5))">' for k, _ in CQC[1:])
        body = f'''<div class="abs" style="inset:0;background:radial-gradient(80% 60% at 40% 50%,#24272B,{bg})"></div><!--/bk-->
{logo()}<div class="abs trk" style="right:54px;top:62px;color:{acc}">GARMIN CIRQA · MAGNETIC</div>
<div class="abs h1" style="right:54px;top:118px;font-size:110px;color:#fff;text-align:right">تِك.. ويسكّر</div>
<div class="abs sub" style="right:56px;top:250px;font-size:30px;color:#fff;opacity:.85;text-align:right">سير سيليكون بقفل مغناطيسي لـ <span class="en" style="font-weight:700">Garmin CIRQA</span></div>
<img class="c" src="{F(CQ + 'lime-cut.png')}" style="left:60px;top:330px;width:520px;height:640px;filter:drop-shadow(0 26px 26px rgba(0,0,0,.6))">
<div class="abs" style="right:54px;top:430px;width:380px;display:flex;flex-direction:column;gap:22px;direction:rtl;text-align:right">
 <div><div style="font-weight:900;font-size:36px;color:{acc}">يلبس بثانية</div><div style="font-weight:600;font-size:23px;color:#fff;opacity:.75">بدون إبزيم ولا فتحات</div></div>
 <div><div style="font-weight:900;font-size:36px;color:{acc}">ثابت بالتمرين</div><div style="font-weight:600;font-size:23px;color:#fff;opacity:.75">المغناطيس يمسك</div></div>
 <div><div style="font-weight:900;font-size:36px;color:{acc}">سيليكون</div><div style="font-weight:600;font-size:23px;color:#fff;opacity:.75">ما يتأثر بالعرق والماي</div></div></div>
<div class="abs" style="left:40px;right:40px;top:985px;display:flex;justify-content:space-between">{row}</div>
<div class="abs" style="left:54px;right:54px;top:1150px;display:flex;align-items:center;justify-content:space-between">{price(99, acc, bg)}<div class="sub" style="font-size:28px;color:#fff"><span class="en" style="font-weight:700">10</span> ألوان · سير فقط بدون الجهاز</div></div>'''
    else:
        grid = ''.join(f'<img src="{F(CQ + k + "-cut.png")}" style="width:190px;height:260px;object-fit:contain;filter:drop-shadow(0 10px 12px rgba(0,0,0,.55))">' for k, _ in CQC)
        body = f'''<div class="abs" style="inset:0;background:radial-gradient(80% 50% at 50% 55%,#24272B,{bg})"></div><!--/bk-->
{logo()}<div class="abs trk" style="right:54px;top:62px;color:{acc}">GARMIN CIRQA</div>
<div class="abs h1" style="right:54px;top:120px;font-size:96px;color:#fff;text-align:right">مغناطيس يمسك..<br>وما يفك</div>
<div class="abs sub" style="right:56px;top:355px;font-size:31px;color:#fff;opacity:.85;text-align:right">سير سيليكون مغناطيسي · <span class="en" style="font-weight:700">10</span> ألوان</div>
<div class="abs" style="left:40px;right:40px;top:450px;display:grid;grid-template-columns:repeat(5,1fr);gap:20px 0;justify-items:center">{grid}</div>
<div class="abs" style="left:54px;right:54px;top:1170px;display:flex;align-items:center;justify-content:space-between">{price(99, acc, bg)}<div class="sub" style="font-size:30px;color:{acc};font-weight:900">يلبس بثانية</div></div>'''
    return G.doc(bg, ink, body, ink, CSS)

ALL = {'goggles': goggles, 'mask': mask, 'fitbit': fitbit, 'lusail': lusail, 'rolex': rolex, 'cirqa': cirqa}
if __name__ == '__main__':
    for k in (sys.argv[1:] or ALL):
        G.STORY = False; G.shot(f'974-ad-dec-{k}-post', ALL[k](False))
        G.STORY = True; G.shot(f'974-ad-dec-{k}-story', ALL[k](True), 1920)
