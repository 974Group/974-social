# 17 Dec: any 3 Runner Pro socks for 149 (instead of 177). Running-track look.
import sys; from common import *
RP=R+'posts/2026-11/runner-pro/cut/'
S=[cc(RP+'white.png'),cc(RP+'blue.png'),cc(RP+'yellow.png')]
BG='#1A0710'
TRACK='#8E1F3A'
def lanes(h): return ''.join(f'<div style="position:absolute;left:0;right:0;top:{y}px;height:4px;background:rgba(255,255,255,.55)"></div>' for y in range(0,h,170))
CSS=G.CTA_CSS+ANIM+f'''
.sk{{position:absolute;display:flex;align-items:flex-end;justify-content:center}}
.sk img{{max-height:100%;max-width:100%;object-fit:contain;filter:drop-shadow(0 20px 22px rgba(0,0,0,.5))}}
.num{{position:absolute;font-family:Poppins;font-weight:900;color:rgba(255,255,255,.18);line-height:1}}
@keyframes run{{from{{opacity:0;transform:translateX(-1200px) skewX(-12deg)}}75%{{opacity:1;transform:translateX(30px) skewX(4deg)}}to{{opacity:1;transform:none}}}}
@keyframes streak{{0%{{opacity:0;transform:scaleX(0)}}30%{{opacity:.8;transform:scaleX(1)}}100%{{opacity:0;transform:scaleX(1) translateX(300px)}}}}
'''
def post_html():
    body=f'''<div class="abs" style="inset:0;background:{BG}"></div>
<div class="abs" style="left:-200px;right:-200px;top:330px;height:780px;background:{TRACK};transform:skewY(-6deg);overflow:hidden">{lanes(800)}</div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50px;top:52px;height:44px">
<div class="abs en" style="right:50px;top:62px;font-weight:700;font-size:18px;letter-spacing:7px;color:{GO}">RUNNER PRO · 3 FOR 149</div>
<div class="abs" style="right:50px;left:50px;top:118px;direction:rtl;text-align:right;color:#fff">
 <div style="font-weight:900;font-size:66px;line-height:1.1">ثلاث جوارب.. <span style="color:{GO}">لكل مشاويرك</span></div>
 <div style="font-weight:700;font-size:28px;opacity:.85;margin-top:6px">أي <bdi dir="ltr" class="en">3</bdi> من <span class="en">Runner Pro</span> (<span class="en">V1</span> و <span class="en">V2</span>) بـ {P(149)} بدال {N(177)}</div>
</div>
<div class="num" style="left:80px;top:360px;font-size:200px">1</div><div class="num" style="left:430px;top:360px;font-size:200px">2</div><div class="num" style="left:780px;top:360px;font-size:200px">3</div>
<div class="sk" style="left:60px;top:430px;width:300px;height:520px"><img src="file://{S[0]}"></div>
<div class="sk" style="left:390px;top:430px;width:300px;height:520px"><img src="file://{S[1]}"></div>
<div class="sk" style="left:720px;top:430px;width:300px;height:520px"><img src="file://{S[2]}"></div>
<div class="abs" style="left:50px;right:50px;top:985px;display:flex;align-items:center;justify-content:space-between;direction:rtl;color:#fff">
 <div style="font-weight:900;font-size:34px"><span class="en" style="font-size:90px;color:{GO}">149</span> ر.ق <span style="font-weight:700;font-size:26px;opacity:.7">للثلاث</span></div>
 {G.cta('جمّع الثلاث',GO,BG)}
</div>
<div class="abs" style="right:50px;top:1110px"><span style="background:#fff;color:{BG};border-radius:30px;padding:2px 22px 6px;font-weight:800;font-size:24px;direction:rtl;display:inline-block">العرض متوفر في الموقع بس</span></div>'''
    return G.doc(BG,'#fff',body,pf_ink='#fff',extra=CSS)
def story_html():
    rows=''
    for i,s in enumerate(S):
        y=330+i*250; d=1.0+i*0.7
        rows+=f'''<div class="abs" style="left:0;right:0;top:{y+150}px;height:6px;background:linear-gradient(90deg,transparent,{GO});transform-origin:left;animation:streak 1s ease-out {d:.1f}s both"></div>
<div class="abs en" style="left:70px;top:{y+30}px;font-weight:900;font-size:150px;color:rgba(255,255,255,.14);line-height:1;animation:pop .4s ease {d+.6:.1f}s both">{i+1}</div>
<div class="sk" style="left:380px;top:{y}px;width:330px;height:240px;animation:run .9s cubic-bezier(.2,.8,.3,1) {d:.1f}s both"><img src="file://{s}" style="transform:rotate(-90deg);max-height:380px;max-width:250px"></div>'''
    body=f'''<div class="abs" style="inset:0;background:linear-gradient(180deg,{BG} 0%,#3A0A1E 100%)"></div>
<div class="abs" style="left:0;right:0;top:0;bottom:0;overflow:hidden">{''.join(f'<div style="position:absolute;left:0;right:0;top:{560+i*250}px;height:3px;background:rgba(255,255,255,.12)"></div>' for i in range(4))}</div><!--/bk-->
<img class="abs" data-up src="file://{G.LW}" style="right:60px;top:20px;height:44px">
<div class="abs" data-up style="right:60px;left:60px;top:90px;text-align:right;color:#fff;direction:rtl;animation-delay:.2s">
 <div style="font-weight:800;font-size:32px;color:{GO}">عرض اليوم من <span class="en">BUNDLES</span></div>
 <div style="font-weight:900;font-size:84px;line-height:1.05"><bdi dir="ltr" class="en">3</bdi> <span class="en">Runner Pro</span></div>
</div>
{rows}
<div class="abs" style="left:0;right:0;top:1100px;text-align:center;direction:rtl;color:#fff">
 <div data-pop style="animation-delay:3.6s"><span class="en" style="font-weight:900;font-size:150px;line-height:1;color:{GO}">149</span> <span style="font-weight:900;font-size:44px">ر.ق</span></div>
 <div data-up style="font-weight:800;font-size:30px;animation-delay:4.2s">بدال {N(177)} · العرض في الموقع بس</div>
</div>'''
    return G.doc(BG,'#fff',body,pf_ink='#fff',extra=CSS)
if __name__=='__main__':
    post('974-bundle-runner',post_html())
    G.STORY=True; (story if 'full' in sys.argv else still)('974-bundle-runner',story_html(),8)
