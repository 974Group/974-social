# Bundles daily offer #1 (13 Dec 15:30): buy 5 bands, 6th free. Post = numbered 6-slot shelf; story = big "6 = 5" type with fanned bands.
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True); os.makedirs(D+'/crop',exist_ok=True)
S='/home/claude/974-social/posts/2026-11/whoop5-silicone-all/cut/'
def cc(k):
    o=f'{D}/crop/{k}.png'
    if not os.path.exists(o):
        a=Image.open(S+k+'.png').convert('RGBA'); a.crop(a.split()[3].point(lambda v:255 if v>20 else 0).getbbox()).save(o)
    return o
M='#720842'; DK='#51022D'; GO='#C9A24B'; LT='#F4F1F2'
PAID=['pink','iceblue','orange','black','creamy']; FREE='navyyellow'
CSS=G.CTA_CSS+f'''
[data-an]{{animation:pop .7s cubic-bezier(.2,.9,.3,1.25) both}}
@keyframes pop{{from{{opacity:0;transform:translateY(50px) scale(.92)}}to{{opacity:1;transform:none}}}}
@keyframes drop{{0%{{opacity:0;transform:translateY(-120px) scale(.7)}}60%{{opacity:1;transform:translateY(10px) scale(1.06)}}100%{{opacity:1;transform:none}}}}
.fp{{animation:pulse 1.2s ease-in-out 4s infinite}}
@keyframes pulse{{0%,100%{{transform:translateX(-50%) scale(1)}}50%{{transform:translateX(-50%) scale(1.15)}}}}
.sl{{position:relative;background:#fff;border-radius:30px;display:flex;align-items:center;justify-content:center;box-shadow:0 10px 24px rgba(81,2,45,.08)}}
.sl img{{max-width:78%;max-height:74%;object-fit:contain;filter:drop-shadow(0 14px 16px rgba(81,2,45,.20))}}
.sl i{{position:absolute;top:14px;right:18px;font-style:normal;font-family:Poppins;font-weight:900;font-size:30px;color:rgba(114,8,66,.25)}}
.fr{{background:{GO}22;border:4px dashed {GO};box-shadow:none}}
.fp{{position:absolute;top:-22px;left:50%;transform:translateX(-50%);background:{GO};color:{DK};font-family:Poppins;font-weight:900;font-size:30px;border-radius:30px;padding:2px 26px}}
.note{{display:inline-block;background:{M};color:#fff;border-radius:30px;padding:2px 22px 6px;font-weight:800;font-size:24px}}
'''
def post():
    slots=''.join(f'<div class="sl" style="height:330px"><i>{n}</i><img src="file://{cc(k)}"></div>' for n,k in enumerate(PAID,1))
    slots+=f'<div class="sl fr" style="height:330px"><div class="fp">FREE</div><img src="file://{cc(FREE)}"></div>'
    body=f'''<div class="abs" style="inset:0;background:{LT}"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:50px;top:52px;height:44px">
<div class="abs en" style="right:50px;top:62px;font-weight:700;font-size:18px;letter-spacing:7px;color:{GO}">BUNDLE · 5+1</div>
<div class="abs" style="left:50px;right:50px;top:118px;direction:rtl;text-align:right;color:{DK}">
 <div style="font-weight:900;font-size:76px;line-height:1.1">خذ <bdi dir="ltr" class="en">6</bdi> سيور.. <span style="color:{M}">وادفع حق <bdi dir="ltr" class="en">5</bdi></span></div>
 <div style="font-weight:700;font-size:28px;opacity:.75;margin-top:6px">أي سيور من الموقع لأي جهاز · المجاني يكون أرخص واحد فيهم</div>
</div>
<div class="abs" style="left:50px;right:50px;top:335px;display:grid;grid-template-columns:repeat(3,1fr);gap:26px 20px;direction:rtl">{slots}</div>
<div class="abs" style="left:50px;right:50px;top:1072px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <span class="note">العرض متوفر في الموقع بس</span>{G.cta('جمّع سيورك',M,'#fff')}
</div>'''
    return G.doc(LT,DK,body,extra=CSS)
def story():
    small=''.join(f'<img data-an="1" src="file://{cc(k)}" style="animation-delay:{1.4+i*.2:.1f}s;height:150px;max-width:170px;object-fit:contain;filter:drop-shadow(0 12px 12px rgba(0,0,0,.45))">' for i,k in enumerate(PAID))
    fan=f'''<div class="abs" style="left:40px;right:40px;top:720px;display:flex;justify-content:space-between;align-items:center;direction:rtl">{small}</div>
<div class="abs en" style="left:0;right:0;top:880px;text-align:center;color:{GO};font-weight:900;font-size:90px;line-height:1;animation-delay:2.6s" data-an="1">+</div>
<div class="abs" data-an="1" style="left:375px;top:985px;animation-delay:2.9s;animation-name:drop;width:330px;height:250px;border:4px dashed {GO};border-radius:34px;background:{GO}22;display:flex;align-items:center;justify-content:center">
<div class="fp" style="font-size:26px;top:-20px">FREE</div><img src="file://{cc(FREE)}" style="height:215px;object-fit:contain;filter:drop-shadow(0 14px 14px rgba(0,0,0,.45))"></div>'''
    body=f'''<div class="abs" style="inset:0;background:linear-gradient(180deg,{DK} 0%,#2E0119 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:60px;top:30px;height:44px">
<div class="abs" style="left:0;right:0;top:110px;text-align:center;color:#fff;direction:rtl;font-weight:900;font-size:52px;animation-delay:.2s" data-an="1">عرض اليوم من <span class="en" style="color:{GO}">BUNDLES</span></div>
<div class="abs en" style="left:0;right:0;top:200px;text-align:center;color:#fff;font-weight:900;font-size:300px;line-height:1;letter-spacing:-8px;animation-delay:.6s" data-an="1">6<span style="color:{GO};font-size:200px;vertical-align:40px;margin:0 20px">=</span>5</div>
<div class="abs" style="left:0;right:0;top:510px;text-align:center;color:#fff;direction:rtl;animation-delay:1s" data-an="1">
 <div style="font-weight:900;font-size:58px;line-height:1.15">سيور بسعر خمسة</div>
 <div style="font-weight:700;font-size:32px;opacity:.85;margin-top:8px">والسادس علينا · المجاني أرخص واحد</div>
</div>
{fan}
<div class="abs" style="left:0;right:0;top:1258px;text-align:center;direction:rtl;animation-delay:3.4s" data-an="1"><span style="background:{GO};color:{DK};border-radius:30px;padding:2px 28px 7px;font-weight:900;font-size:30px">العرض متوفر في الموقع بس</span></div>'''
    return G.doc(DK,'#fff',body,pf_ink='#fff',extra=CSS)
if __name__=='__main__':
    G.STORY=False; G.shot('974-bundle-5plus1-post',post())
    G.STORY=True; G.shot('974-bundle-5plus1-story',story(),1920)
