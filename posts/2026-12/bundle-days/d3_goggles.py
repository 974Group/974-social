# 15 Dec: buy 2 Guards goggles (from 299) + 2 face masks free. Night/snow look.
import sys, random; from common import *
GG=R+'products/goggles/'; MK=R+'posts/2026-11/face-mask/src/cut/'
g1=cc(GG+'black-edition-render.png'); g2=cc(GG+'maroon-edition-render.png'); m1=cc(MK+'black.png'); m2=cc(MK+'beige.png')
BG='#0E1116'
def snow(n,seed,anim=False):
    random.seed(seed); out=''
    for _ in range(n):
        s=random.randint(4,11); x=random.randint(0,1080); y=random.randint(-1900,1900) if anim else random.randint(0,1350)
        a=f'animation:fall {random.uniform(6,11):.1f}s linear {-random.uniform(0,10):.1f}s infinite;' if anim else ''
        out+=f'<i style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:50%;background:#fff;opacity:{random.uniform(.25,.8):.2f};{a}"></i>'
    return out
CSS=G.CTA_CSS+ANIM+'''
@keyframes fall{from{transform:translateY(0)}to{transform:translateY(1950px)}}
.cardw{position:absolute;border-radius:34px;background:rgba(255,255,255,.05);border:2px solid rgba(255,255,255,.12)}
'''
def post_html():
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(ellipse at 70% 20%,#2A3140 0%,{BG} 65%)"></div><div class="abs" style="inset:0">{snow(70,3)}</div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50px;top:52px;height:44px">
<div class="abs en" style="right:50px;top:62px;font-weight:700;font-size:18px;letter-spacing:7px;color:{GO}">BUNDLE · 2+2</div>
<div class="abs" style="right:50px;left:50px;top:118px;direction:rtl;text-align:right;color:#fff">
 <div style="font-weight:900;font-size:62px;line-height:1.1">نظارتين للبر.. <span style="color:{GO}">والماسكين علينا</span></div>
 <div style="font-weight:700;font-size:28px;opacity:.8;margin-top:6px">أي نظارتين من نظارات <span class="en">974 Guards</span> · النظارة من {P(299)}</div>
</div>
<div class="cardw" style="right:50px;top:340px;width:560px;height:700px"></div>
<img class="abs" src="file://{g1}" style="right:95px;top:380px;width:470px;filter:drop-shadow(0 20px 22px rgba(0,0,0,.6))">
<img class="abs" src="file://{g2}" style="right:95px;top:720px;width:470px;filter:drop-shadow(0 20px 22px rgba(0,0,0,.6))">
<div class="abs en" style="left:400px;top:640px;width:90px;height:90px;border-radius:50%;background:{GO};color:{BG};font-weight:900;font-size:72px;line-height:84px;text-align:center">+</div>
<div class="cardw" style="left:50px;top:340px;width:330px;height:700px;border:3px dashed {GO};background:rgba(201,162,75,.08)"></div>
<div class="abs en" style="left:140px;top:318px;background:{GO};color:{BG};font-weight:900;font-size:30px;border-radius:30px;padding:2px 24px">FREE ×2</div>
<img class="abs" src="file://{m1}" style="left:95px;top:400px;width:240px;filter:drop-shadow(0 16px 18px rgba(0,0,0,.55))">
<img class="abs" src="file://{m2}" style="left:95px;top:730px;width:240px;filter:drop-shadow(0 16px 18px rgba(0,0,0,.55))">
<div class="abs" style="left:50px;right:50px;top:1080px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <span style="background:#fff;color:{BG};border-radius:30px;padding:2px 22px 6px;font-weight:800;font-size:24px">العرض متوفر في الموقع بس</span>{G.cta('اختار نظارتك',GO,BG)}
</div>'''
    return G.doc(BG,'#fff',body,pf_ink='#fff',extra=CSS)
def story_html():
    body=f'''<div class="abs" style="inset:0;background:linear-gradient(180deg,#1C2230 0%,{BG} 70%)"></div><div class="abs" style="inset:0;overflow:hidden">{snow(90,5,True)}</div><!--/bk-->
<img class="abs" data-up src="file://{G.LW}" style="left:0;right:0;margin:auto;top:30px;height:44px">
<div class="abs" data-up style="left:0;right:0;top:80px;text-align:center;color:#fff;direction:rtl;animation-delay:.3s">
 <div style="font-weight:800;font-size:34px;color:{GO}">عرض اليوم من <span class="en">BUNDLES</span></div>
 <div style="font-weight:900;font-size:92px;line-height:1.05;margin-top:4px">جاهز للبر؟</div>
 <div style="font-weight:700;font-size:28px;opacity:.85;margin-top:6px">العرض متوفر في الموقع بس</div>
</div>
<img class="abs" src="file://{g1}" style="left:60px;top:300px;width:480px;animation:slideR 1s cubic-bezier(.2,.9,.3,1.1) .9s both;filter:drop-shadow(0 24px 24px rgba(0,0,0,.6))">
<img class="abs" src="file://{g2}" style="left:540px;top:590px;width:480px;animation:slideL 1s cubic-bezier(.2,.9,.3,1.1) 1.5s both;filter:drop-shadow(0 24px 24px rgba(0,0,0,.6))">
<div class="abs" data-pop style="left:0;right:0;margin:auto;width:fit-content;top:950px;background:#fff;color:{BG};font-weight:900;font-size:38px;border-radius:30px;padding:2px 28px 6px;direction:rtl;animation-delay:2.3s">نظارتين · من {P(299)} للحبة</div>
<div class="abs en" data-pop style="left:0;right:0;margin:auto;width:70px;height:70px;top:1025px;border-radius:50%;background:{GO};color:{BG};font-weight:900;font-size:56px;line-height:64px;text-align:center;animation-delay:2.8s">+</div>
<img class="abs" src="file://{m1}" style="left:205px;top:1095px;width:190px;animation:rise .9s cubic-bezier(.2,.9,.3,1.2) 3.2s both;filter:drop-shadow(0 18px 18px rgba(0,0,0,.55))">
<img class="abs" src="file://{m2}" style="left:685px;top:1095px;width:190px;animation:rise .9s cubic-bezier(.2,.9,.3,1.2) 3.5s both;filter:drop-shadow(0 18px 18px rgba(0,0,0,.55))">
<div class="abs en" data-stamp style="left:405px;top:1150px;background:{GO};color:{BG};font-weight:900;font-size:44px;border-radius:36px;padding:0 28px 4px;animation-delay:4.3s;border:4px solid #fff">FREE ×2</div>
'''
    extra=CSS+'''@keyframes slideR{from{opacity:0;transform:translateX(-900px)}to{opacity:1;transform:none}}
@keyframes slideL{from{opacity:0;transform:translateX(900px)}to{opacity:1;transform:none}}
@keyframes rise{from{opacity:0;transform:translateY(300px)}to{opacity:1;transform:none}}'''
    return G.doc(BG,'#fff',body,pf_ink='#fff',extra=extra)
if __name__=='__main__':
    post('974-bundle-goggles',post_html())
    G.STORY=True; (story if 'full' in sys.argv else still)('974-bundle-goggles',story_html(),9)
