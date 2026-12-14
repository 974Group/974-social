# FUWAIRIT 26.04° N photochromic sport sunglasses (319 QAR). Owner's own photos (14 Dec).
# Post = 3-slide carousel (hero / features / case). Story = 10s animated "best seller" (silent).
# Sales check 14 Dec: #2 sunglasses last 7 & 14 days (after LUSAIL), #3 last 30 days -> wording "من الأكثر مبيعاً".
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-12/bundle-days'); from common import *
D2=os.path.dirname(os.path.abspath(__file__)); G.OUT=D2+'/out'; os.makedirs(G.OUT,exist_ok=True)
S=lambda k:f'file://{D2}/src/{k}.jpg'
NV='#0C1330'; NV2='#1A2350'; OR='#FF5A3C'
STRIPES=f'repeating-linear-gradient(120deg,{NV} 0 70px,#121A3E 70px 140px)'
CSS=G.CTA_CSS+ANIM+f'''
.card{{position:absolute;border-radius:28px;overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.45)}}
.card img{{width:100%;height:100%;object-fit:cover;display:block}}
.badge{{display:inline-block;background:{GO};color:{NV};border-radius:40px;padding:2px 26px 6px;font-weight:900}}
.ft{{background:rgba(255,255,255,.07);border:1.5px solid rgba(255,255,255,.14);border-radius:22px;padding:18px 24px;direction:rtl;text-align:right}}
.ft b{{display:block;font-family:Poppins;font-weight:800;font-size:40px;color:{OR};direction:ltr;text-align:right;line-height:1.1}}
.ft span{{font-weight:700;font-size:24px;color:#fff;opacity:.9}}
.chip{{display:inline-block;margin:0 8px;border:2px solid {OR};color:#fff;border-radius:40px;padding:4px 24px 8px;font-family:Poppins;font-weight:700;font-size:28px}}
'''
NAME='<span class="en" style="font-weight:700;letter-spacing:5px">FUWAIRIT 26.04° N</span>'

def slide1():
    body=f'''<img class="abs" src="{S('angle')}" style="inset:0;width:1080px;height:1350px;object-fit:cover">
<div class="abs" style="left:0;right:0;top:0;height:420px;background:linear-gradient({NV}F0,{NV}00)"></div>
<div class="abs" style="left:0;right:0;bottom:0;height:330px;background:linear-gradient({NV}00,{NV}F5 55%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50px;top:52px;height:44px">
<div class="abs" style="left:50px;top:110px;color:#fff;font-size:20px">{NAME}</div>
<div class="abs" style="right:50px;top:46px;direction:rtl;text-align:right;color:#fff">
 <div class="badge" style="font-size:24px">من الأكثر مبيعاً هالفترة</div>
 <div style="font-weight:900;font-size:64px;line-height:1.15;margin-top:10px">صافية الصبح..<br><span style="color:{OR}">غامقة الظهر</span></div>
</div>
<div class="abs" style="left:50px;right:50px;top:1110px;display:flex;align-items:center;justify-content:space-between;direction:rtl;color:#fff">
 <div><div style="font-weight:700;font-size:26px;opacity:.9">عدسة فوتوكروميك تتغيّر مع الضو</div>
 <div style="font-weight:900;font-size:48px">{P(319)}</div></div>{G.cta('اطلبها الحين',OR,'#fff')}
</div>'''
    return G.doc(NV,'#fff',body,pf_ink='#fff',extra=CSS)

def slide2():
    fts=[('Photochromic','تتغيّر مع الضو'),('21g','خفيفة.. ما تحس فيها'),('UV400','حماية كاملة لعيونك'),('TR90','إطار مرن يتحمّل')]
    grid=''.join(f'<div class="ft"><b>{a}</b><span>{b}</span></div>' for a,b in fts)
    body=f'''<div class="abs" style="inset:0;background:{STRIPES}"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50px;top:52px;height:44px">
<div class="abs" style="right:50px;top:40px;direction:rtl;text-align:right;color:#fff;font-weight:900;font-size:54px">ليش الكل يطلبها؟</div>
<div class="card" style="left:40px;right:40px;top:150px;height:600px"><img src="{S('front')}" style="object-position:50% 55%"></div>
<div class="abs" style="left:40px;right:40px;top:790px;display:grid;grid-template-columns:1fr 1fr;gap:18px;direction:rtl">{grid}</div>
<div class="abs" style="left:50px;right:50px;top:1130px;display:flex;align-items:center;justify-content:space-between;direction:rtl;color:#fff">
 <div style="font-weight:700;font-size:24px;opacity:.85">للجري · السيكل · الهايكنج</div>{G.cta(f'{P(319)}',OR,'#fff')}
</div>'''
    return G.doc(NV,'#fff',body,pf_ink='#fff',extra=CSS)

def slide3():
    BG='#EDEDEB'
    body=f'''<div class="abs" style="inset:0;background:{BG}"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:50px;top:52px;height:44px">
<div class="abs" style="right:50px;top:40px;direction:rtl;text-align:right;color:{NV}">
 <div style="font-weight:900;font-size:60px;line-height:1.15">تجيك مع علبتها</div>
 <div style="font-weight:700;font-size:26px;opacity:.75">علبة <span class="en">974</span> بسحّاب وكلّاب.. تعلّقها بشنطتك</div>
</div>
<div class="card" style="left:40px;right:40px;top:250px;height:720px;box-shadow:0 24px 50px rgba(0,0,0,.18)"><img src="{S('case')}" style="object-position:50% 50%"></div>
<div class="abs" style="left:50px;right:50px;top:1020px;display:flex;align-items:center;justify-content:space-between;direction:rtl;color:{NV}">
 <div><div style="font-size:20px">{NAME}</div><div style="font-weight:900;font-size:52px">{P(319)}</div></div>{G.cta('اطلبها الحين',NV,'#fff')}
</div>'''
    return G.doc(BG,NV,body,pf_ink=NV,extra=CSS)

def story_html():
    body=f'''<div class="abs" style="inset:0;background:{STRIPES}"></div>
<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 45%,{NV2}00 0%,{NV}CC 75%)"></div><!--/bk-->
<img class="abs" data-up src="file://{G.LW}" style="left:0;right:0;margin:auto;top:10px;height:44px">
<div class="abs" style="left:0;right:0;top:80px;text-align:center"><div class="badge" data-stamp style="font-size:30px;animation-delay:.3s">BEST SELLER</div></div>
<div class="abs" data-up style="left:0;right:0;top:150px;text-align:center;color:#fff;animation-delay:.6s">
 <div style="font-weight:900;font-size:84px;line-height:1.1">الكل قاعد يطلبها</div>
 <div style="font-weight:700;font-size:32px;opacity:.85">من الأكثر مبيعاً هالفترة</div>
</div>
<div class="card" data-pop style="left:60px;right:60px;top:350px;height:680px;animation-delay:1.1s">
 <img src="{S('front')}" style="object-position:50% 55%;animation:kb 9s linear 1.1s both">
 <img src="{S('case3')}" style="position:absolute;inset:0;object-position:50% 50%;animation:fadein .8s ease 6s both">
 <div style="position:absolute;right:24px;bottom:22px;direction:rtl;background:{NV}E6;color:#fff;border-radius:30px;padding:4px 22px 8px;font-weight:800;font-size:28px;animation:fadein .6s ease 6.3s both">تجيك مع علبتها</div>
</div>
<div class="abs" style="left:0;right:0;top:1060px;text-align:center">
 <span class="chip" data-pop style="animation-delay:2.8s">Photochromic</span><span class="chip" data-pop style="animation-delay:3.4s">21g</span><span class="chip" data-pop style="animation-delay:4.0s">UV400</span>
</div>
<div class="abs" data-up style="left:0;right:0;top:1150px;text-align:center;color:#fff;animation-delay:7.4s">
 <div style="font-size:24px">{NAME}</div>
 <div style="direction:rtl;font-weight:900;font-size:58px">{P(319)} <span style="font-size:30px;color:{OR}">· اطلبها من الموقع</span></div>
</div>'''
    extra=CSS+'''@keyframes kb{from{transform:scale(1)}to{transform:scale(1.18)}}
@keyframes fadein{from{opacity:0}to{opacity:1}}'''
    return G.doc(NV,'#fff',body,pf_ink='#fff',extra=extra)

if __name__=='__main__':
    for i,f in enumerate([slide1,slide2,slide3],1): post(f'974-fuwairit-{i}',f())
    G.STORY=True; h=story_html()
    (story if 'full' in sys.argv else still)('974-fuwairit',h,10)
