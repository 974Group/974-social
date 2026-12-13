# 18 Dec (National Day): any 3 Grip socks (grey, maroon, red, blue) for 99 instead of 117.
import sys; from common import *
GR=R+'posts/2026-11/grip-socks/cut/'
K=['grey','maroon','red','blue']; S={k:cc(GR+k+'.png') for k in K}
NAME={'grey':'رمادي','maroon':'مارون','red':'أحمر','blue':'أزرق'}
BG=LT; INK=DK
CSS=G.CTA_CSS+ANIM+f'''
.gc{{position:relative;background:#fff;border-radius:28px;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;padding-bottom:14px;box-shadow:0 10px 24px rgba(81,2,45,.08)}}
.gc img{{height:300px;max-width:85%;object-fit:contain;filter:drop-shadow(0 14px 14px rgba(81,2,45,.2))}}
.gc b{{font-weight:800;font-size:24px;color:{INK};margin-top:8px}}
.tick{{position:absolute;top:-16px;right:-10px;width:56px;height:56px;border-radius:50%;background:{M};color:#fff;font-family:Poppins;font-weight:900;font-size:32px;display:flex;align-items:center;justify-content:center;border:4px solid {LT}}}
.slot{{position:absolute;border:4px dashed {GO};border-radius:30px;background:rgba(201,162,75,.08)}}
@keyframes drop{{0%{{opacity:0;transform:translateY(-700px) rotate(-15deg)}}70%{{opacity:1;transform:translateY(16px) rotate(3deg)}}100%{{opacity:1;transform:none}}}}
'''
def post_html():
    cards=''.join(f'<div class="gc" style="height:400px">{"<div class=tick>✓</div>" if i<3 else ""}<img src="file://{S[k]}"><b>{NAME[k]}</b></div>' for i,k in enumerate(K))
    body=f'''<div class="abs" style="inset:0;background:{BG}"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:50px;top:52px;height:44px">
<div class="abs" style="right:50px;top:52px;background:{M};color:#fff;border-radius:30px;padding:2px 20px 6px;font-weight:800;font-size:22px;direction:rtl">كل عام وقطر بخير</div>
<div class="abs" style="right:50px;left:50px;top:125px;direction:rtl;text-align:right;color:{INK}">
 <div style="font-weight:900;font-size:72px;line-height:1.1">اختار أي <bdi dir="ltr" class="en">3</bdi>.. <span style="color:{M}">بـ {N(99)}</span></div>
 <div style="font-weight:700;font-size:28px;opacity:.75;margin-top:6px">دلاغات <span class="en">Grip</span> للبادل والبيلاتيس والجيم · الحبة {P(39)}</div>
</div>
<div class="abs" style="left:50px;right:50px;top:360px;display:grid;grid-template-columns:repeat(4,1fr);gap:18px;direction:rtl">{cards}</div>
<div class="abs" style="left:50px;right:50px;top:810px;display:flex;align-items:center;justify-content:center;gap:30px;direction:rtl;color:{INK}">
 <div style="font-weight:900;font-size:40px"><bdi dir="ltr" class="en" style="font-size:150px;line-height:1;color:{M}">3 = 99</bdi> ر.ق</div>
</div>
<div class="abs" style="left:0;right:0;top:985px;text-align:center;direction:rtl;font-weight:800;font-size:30px;color:{INK};opacity:.75">بدال {P(117)}</div>
<div class="abs" style="left:50px;right:50px;top:1090px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <span style="background:{M};color:#fff;border-radius:30px;padding:2px 22px 6px;font-weight:800;font-size:24px">العرض متوفر في الموقع بس</span>{G.cta('اختار ألوانك',INK,'#fff')}
</div>'''
    return G.doc(BG,INK,body,extra=CSS)
def story_html():
    picks=['maroon','blue','grey']; xs=[690,390,90]
    slots=''.join(f'<div class="slot" style="left:{x}px;top:640px;width:300px;height:380px"></div>' for x in xs)
    socks=''.join(f'<img class="abs" src="file://{S[k]}" style="left:{x+30}px;top:660px;width:240px;height:340px;object-fit:contain;animation:drop .9s cubic-bezier(.3,.6,.3,1) {1.2+i*0.8:.1f}s both;filter:drop-shadow(0 18px 18px rgba(81,2,45,.25))">' for i,(k,x) in enumerate(zip(picks,xs)))
    cnt=''.join(f'<div class="abs en" style="left:0;right:0;top:1050px;text-align:center;font-weight:900;font-size:60px;color:{M};opacity:0;animation:flash .8s ease {1.7+i*0.8:.1f}s both">{i+1}/3</div>' for i in range(3))
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 30%,#fff 0%,{LT} 60%,#E8DCE1 100%)"></div><!--/bk-->
<img class="abs" data-up src="file://{G.LB}" style="left:0;right:0;margin:auto;top:20px;height:44px">
<div class="abs" data-up style="left:0;right:0;top:90px;text-align:center;color:{INK};direction:rtl;animation-delay:.2s">
 <div style="font-weight:800;font-size:32px;color:{M}">عرض اليوم من <span class="en">BUNDLES</span> · كل عام وقطر بخير</div>
 <div style="font-weight:900;font-size:84px;line-height:1.1">عبّي السلة <bdi dir="ltr" class="en">3</bdi> دلاغات</div>
 <div style="font-weight:700;font-size:30px;opacity:.75">رمادي، مارون، أحمر أو أزرق</div>
</div>
{slots}{socks}{cnt}
<div class="abs" style="left:0;right:0;top:1060px;text-align:center;direction:rtl;color:{INK}">
 <div data-pop style="animation-delay:4.2s"><bdi dir="ltr" class="en" style="font-weight:900;font-size:130px;line-height:1;color:{M}">99</bdi> <span style="font-weight:900;font-size:44px">ر.ق</span></div>
 <div data-up style="font-weight:800;font-size:30px;animation-delay:4.8s">بدال {P(117)} · العرض في الموقع بس</div>
</div>'''
    extra=CSS+'@keyframes flash{0%{opacity:0;transform:scale(.5)}30%{opacity:1;transform:scale(1.1)}70%{opacity:1}100%{opacity:0;transform:scale(1)}}'
    return G.doc(BG,INK,body,extra=extra)
if __name__=='__main__':
    post('974-bundle-grip',post_html())
    G.STORY=True; (story if 'full' in sys.argv else still)('974-bundle-grip',story_html(),8)
