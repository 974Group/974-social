# Daily plan 23 Dec 2026: Garmin CIRQA fabric 3.0 (19:30 + story 20:30), poll image (20:00), LUSAIL (21:30 + story 22:30).
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
R='/home/claude/974-social/'
F=R+'reels/2026-11/nov-deals/assets/fonts/'
G.FONTS=G.FONTS.replace(G.SP+'/aw/fonts/cairo-SLXVc1nY6HkvangtZmpQdkhzfH5lkSscQyyS8p4_RHH1.woff2',F+'cairo-ar.woff2').replace(G.SP+'/aw/fonts/cairo-SLXVc1nY6HkvangtZmpQdkhzfH5lkSscRiyS8p4_RA.woff2',F+'cairo-lat.woff2')
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
C=R+'products/garmin-cirqa-fabric3/cut/'
P=D+'/src/'   # clean Photoroom cutouts, 23 Dec
L=P+'lusail.png'
CSS=G.CTA_CSS+'''.h{direction:rtl;font-weight:900;line-height:1.16}
.kick{font-family:Poppins;font-weight:700;letter-spacing:6px;font-size:20px;direction:ltr}
.price{display:inline-flex;align-items:baseline;gap:10px;direction:rtl;font-weight:900;font-size:34px}
.price b{font-family:Poppins;font-weight:900;font-size:88px;line-height:1}
.chip{border-radius:40px;padding:6px 26px 10px;font-weight:800;font-size:27px;white-space:nowrap}'''

# ---------- CIRQA post: bento colour cards ----------
def cq_post():
    G.STORY=False
    small=[('orange','ORANGE','#FFC9A6','#7A2A05'),('navy','NAVY','#B9C4E4','#1C2848'),('pink','PINK','#DDBFC2','#5B2F37'),('light-pink','LIGHT PINK','#F9DADF','#8A4653')]
    t=''.join(f'<div class="t" style="background:{b}"><img src="file://{P if k=='orange' else C}{k}.png"><i style="color:{c}">{n}</i></div>' for k,n,b,c in small)
    body=f'''<div class="abs" style="inset:0;background:#EFECFB"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:50px;top:66px;color:#6C5FC0">GARMIN CIRQA · FABRIC 3.0</div>
<div class="abs h" style="right:56px;top:112px;font-size:96px;color:#1D1B3A">غيّر اللون.. <span style="color:#6C5FC0">تغيّر المود</span></div>
<div class="abs h" style="right:56px;top:254px;font-size:31px;font-weight:700;color:#4B4870">سير قماش لـ <span class="en">Garmin CIRQA</span> · يتسكر باللزقة · سير فقط بدون الجهاز</div>
<div class="abs t" style="left:56px;top:345px;width:470px;height:690px;background:#CFC8F5"><img src="file://{P}purple.png" style="height:560px"><i style="color:#43389A;font-size:24px;bottom:26px">PURPLE</i></div>
<div class="abs" style="left:544px;top:345px;width:480px;display:grid;grid-template-columns:1fr 1fr;gap:18px">{t}</div>
<div class="abs" style="left:56px;right:56px;top:1072px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <div class="price" style="color:#1D1B3A"><b>109</b> ر.ق</div>{G.cta('اختار لونك','#1D1B3A','#fff')}</div>'''
    return G.doc('#EFECFB','#1D1B3A',body,extra=CSS+'''.t{border-radius:34px;height:336px;position:relative;display:flex;justify-content:center;align-items:center;padding-bottom:38px}
.t.abs{position:absolute}.t img{height:252px;filter:drop-shadow(0 16px 16px rgba(30,25,60,.22))}
.t i{position:absolute;bottom:14px;left:0;right:0;text-align:center;font-style:normal;font-family:Poppins;font-weight:700;letter-spacing:3px;font-size:17px}''')

# ---------- CIRQA story: one hero, wrist or arm ----------
def cq_story():
    G.STORY=True
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(75% 48% at 50% 48%,#FF9A5C 0%,#F2702B 60%,#DE5512 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs h" style="left:0;right:0;text-align:center;top:92px;font-size:92px;color:#fff">على المعصم..<br><span style="color:#2A1206">أو على الذراع</span></div>
<img class="abs" src="file://{P}orange.png" style="left:50%;transform:translateX(-50%);top:345px;height:680px;filter:drop-shadow(0 40px 36px rgba(90,30,0,.42))">
<div class="abs h" style="left:0;right:0;text-align:center;top:1045px;font-size:36px;font-weight:800;color:#fff">سير قماش لـ <span class="en">Garmin CIRQA</span></div>
<div class="abs" style="left:0;right:0;top:1118px;display:flex;justify-content:center;align-items:center;gap:18px;direction:rtl">
 <span class="chip" style="background:#2A1206;color:#fff;font-size:42px;padding:8px 38px 14px"><span class="en" style="font-weight:900">109</span> ر.ق</span>
 <span class="chip en" style="background:rgba(255,255,255,.92);color:#2A1206;padding:12px 28px">S/M</span><span class="chip en" style="background:rgba(255,255,255,.92);color:#2A1206;padding:12px 28px">L/XL</span></div>'''
    return G.doc('#F2702B','#fff',body,pf_ink='#fff',extra=CSS)

# ---------- 20:00 poll background: top / bottom split, sticker space in the middle ----------
def poll():
    return '''<!doctype html><html><head><meta charset="utf-8"><style>'''+G.FONTS+CSS+'''
body{width:1080px;height:1920px;background:#fff}</style></head><body>
<div class="abs" style="left:0;top:0;width:1080px;height:960px;background:#CFC8F5"></div>
<div class="abs" style="left:0;top:960px;width:1080px;height:960px;background:#F2702B"></div>
<img class="abs" src="file://'''+G.LB+'''" style="left:50%;transform:translateX(-50%);top:250px;height:48px">
<div class="abs h" style="left:0;right:0;text-align:center;top:315px;font-size:92px;color:#1D1B3A">أي لون لك؟</div>
<img class="abs" src="file://'''+P+'''purple.png" style="left:110px;top:455px;height:400px;filter:drop-shadow(0 22px 20px rgba(30,25,60,.3))">
<div class="abs en" style="left:480px;top:620px;font-weight:900;font-size:86px;color:#43389A">PURPLE</div>
<img class="abs" src="file://'''+P+'''orange.png" style="left:665px;top:1130px;height:400px;filter:drop-shadow(0 22px 20px rgba(90,30,0,.4))">
<div class="abs en" style="left:110px;top:1280px;font-weight:900;font-size:86px;color:#fff">ORANGE</div>
<div class="abs kick" style="left:0;right:0;top:1550px;text-align:center;color:#fff;font-size:19px">GARMIN CIRQA · FABRIC 3.0</div>
</body></html>'''

# ---------- LUSAIL post: 33 g = 7 sheets of A4 ----------
def lu_post():
    G.STORY=False
    n=7
    sheets=''.join(f'<div class="sh" style="top:{(n-1-i)*13}px;transform:translateX({[0,7,-6,5,-8,4,0][i]}px) rotate({[0,.5,-.6,.4,-.3,.5,0][i]}deg)"></div>' for i in range(n))
    body=f'''<div class="abs" style="inset:0;background:linear-gradient(180deg,#8E9AB4 0%,#B4BED1 52%,#7F8BA6 100%)"></div>
<div class="abs en" style="left:0;right:0;top:335px;text-align:center;font-weight:900;font-size:470px;line-height:1;letter-spacing:-22px;color:rgba(255,255,255,.26)">33g</div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:56px;top:56px;height:44px">
<div class="abs kick" style="right:50px;top:66px;color:#1B2233">LUSAIL 25.42° N</div>
<div class="abs h" style="right:56px;top:112px;font-size:104px;color:#fff">وزنها؟ <span style="color:#1B2233">7 أوراق</span></div>
<div class="abs h" style="right:56px;top:262px;font-size:34px;font-weight:700;color:#1B2233">33 جرام بس.. مثل وزن 7 أوراق <span class="en">A4</span></div>
<div class="abs" style="left:130px;top:812px;width:820px;height:160px">{sheets}</div>
<div class="abs" style="left:250px;top:838px;width:560px;height:30px;border-radius:50%;background:rgba(27,34,51,.38);filter:blur(16px)"></div>
<img class="abs" src="file://{L}" style="left:165px;top:362px;width:750px">
<div class="abs" style="left:0;right:0;top:1012px;display:flex;justify-content:center;gap:14px;direction:rtl">
 <span class="chip" style="background:rgba(255,255,255,.9);color:#1B2233">بدون إطار</span><span class="chip" style="background:rgba(255,255,255,.9);color:#1B2233">تتعدّل بـ 4 وضعيات</span><span class="chip" style="background:rgba(255,255,255,.9);color:#1B2233">تغمق مع الشمس</span></div>
<div class="abs" style="left:56px;right:56px;top:1100px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <div class="price" style="color:#fff"><b>319</b> ر.ق</div>{G.cta('اطلبها الحين','#1B2233','#fff')}</div>'''
    return G.doc('#B4BED1','#1B2233',body,pf_ink='#fff',extra=CSS+'''.sh{position:absolute;left:0;width:820px;height:76px;background:linear-gradient(180deg,#fff 0%,#F7F8FB 93%,#AEB6C8 94%,#C5CBD8 100%);clip-path:polygon(11% 0,89% 0,100% 95%,100% 100%,0 100%,0 95%)}''')

# ---------- LUSAIL story: details with numbered points ----------
def lu_story():
    G.STORY=True
    dot=lambda n,x,y:f'<div class="abs dt" style="left:{x}px;top:{y}px">{n}</div>'
    row=lambda n,a,b:f'<div class="rw"><span class="dt">{n}</span><div><b>{a}</b><br><small>{b}</small></div></div>'
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(80% 45% at 50% 40%,#46536F 0%,#232B3D 60%,#171C29 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs h" style="left:0;right:0;text-align:center;top:92px;font-size:88px;color:#fff">تتعدّل على راسك..<br><span style="color:#B9C6E2">مب العكس</span></div>
<img class="abs" src="file://{L}" style="left:75px;top:350px;width:930px;filter:drop-shadow(0 40px 34px rgba(0,0,0,.45))">
<img class="abs" src="file://{L}" style="left:75px;top:350px;width:930px">
{dot(1,330,400)}{dot(2,640,790)}{dot(3,943,455)}
<div class="abs" style="left:110px;right:110px;top:985px;display:grid;gap:14px;direction:rtl">
{row(1,'أرجل بـ 4 وضعيات','تختار اللي يثبت عليك')}</div>'''
    body=body.replace('top:985px;display:grid;gap:14px','top:975px;display:flex;justify-content:space-between;gap:16px').replace(row(1,'أرجل بـ 4 وضعيات','تختار اللي يثبت عليك'),
      ''.join(f'<div class="cd"><span class="dt">{n}</span><b>{a}</b></div>' for n,a in [(1,'أرجل بـ 4 وضعيات'),(2,'عدسة وحدة بدون إطار'),(3,'أطراف معدن مرنة')])).replace('left:110px;right:110px','left:50px;right:50px')
    body+=f'''<div class="abs" style="left:0;right:0;top:1150px;display:flex;justify-content:center;align-items:center;gap:26px;direction:rtl">
 <div class="h" style="font-size:34px;color:#fff"><span class="en" style="letter-spacing:2px">LUSAIL</span></div><div class="price" style="color:#fff"><b style="font-size:76px">319</b> ر.ق</div></div>'''
    return G.doc('#232B3D','#fff',body,pf_ink='#fff',extra=CSS+'''.dt{width:54px;height:54px;border-radius:50%;background:#fff;color:#1B2233;font-family:Poppins;font-weight:900;font-size:26px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 9px rgba(255,255,255,.25);flex:none}
.cd{flex:1;background:rgba(255,255,255,.1);border-radius:26px;padding:20px 10px 18px;display:flex;flex-direction:column;align-items:center;gap:14px;font-size:27px;text-align:center;color:#fff}''')

# ---------- 14:30 Photochromic story: no spare lens needed, icy tones ----------
def ph_story():
    G.STORY=True
    A=R+'posts/2026-11/goggles-guide/cut/photochromic.png'
    snow=''.join(f'<div class="abs" style="left:{(i*197)%1060}px;top:{(i*311)%1500+60}px;width:{5+i%4*3}px;height:{5+i%4*3}px;border-radius:50%;background:#fff;opacity:{.45+i%3*.2}"></div>' for i in range(34))
    chip=lambda t:f'<span class="chip" style="background:#fff;color:#10202E">{t}</span>'
    body=f'''<div class="abs" style="inset:0;background:linear-gradient(180deg,#8FB6D3 0%,#C9DFEC 48%,#F3F8FB 74%,#DCE8F0 100%)"></div>{snow}<!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs kick" style="left:0;right:0;text-align:center;top:92px;color:#1F4A68">PHOTOCHROMIC EDITION</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:128px;font-size:98px;color:#10202E">لا تشيل<br><span style="color:#1F5F8B">عدسة ثانية</span></div>
<div class="abs" style="left:215px;top:958px;width:660px;height:46px;border-radius:50%;background:rgba(16,32,46,.35);filter:blur(22px)"></div>
<img class="abs" src="file://{A}" style="left:105px;top:405px;width:870px">
<div class="abs" style="left:0;right:0;top:1030px;display:flex;justify-content:center;gap:16px;direction:rtl">{chip('تغمق بروحها في الشمس')}{chip('ضد الضباب')}</div>
<div class="abs" style="left:0;right:0;top:1112px;display:flex;justify-content:center;align-items:center;gap:30px;direction:rtl">
 <div class="price" style="color:#10202E"><b>349</b> ر.ق</div>{G.cta('اطلبها من <span class="en">974group.net</span>','#10202E','#fff')}</div>'''
    return G.doc('#C9DFEC','#10202E',body,extra=CSS)

if __name__=='__main__':
    J={'1430-story-photochromic':(ph_story,1920),'1930-post-cirqa-fabric':(cq_post,1350),'2000-poll-background':(poll,1920),'2030-story-cirqa-fabric':(cq_story,1920),'2130-post-lusail':(lu_post,1350),'2230-story-lusail':(lu_story,1920)}
    for k in (sys.argv[1:] or J):
        G.shot(k,J[k][0](),J[k][1])
