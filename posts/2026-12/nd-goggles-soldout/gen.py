# National Day Limited Edition goggles (399, numbered pieces) — SOLD OUT post + animated story. Not a sales post: no payfoot.
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-12/bundle-days'); from common import *
D2=os.path.dirname(os.path.abspath(__file__)); G.OUT=D2+'/out'; os.makedirs(G.OUT,exist_ok=True)
S='/home/claude/974-social/posts/2026-11/national-day-goggles/src/'
QM='#8A1538'
def teeth(x,h,w=60,n=9):
    step=h/n; pts=' '.join(f'0,{i*step:.0f} {w},{i*step+step/2:.0f}' for i in range(n))+f' 0,{h}'
    return f'<svg class="abs" style="left:{x}px;top:0" width="{w}" height="{h}"><polygon fill="#fff" points="0,0 {pts}"/></svg>'
CSS=G.CTA_CSS+ANIM+f'''
.card{{position:absolute;background:#fff;border-radius:36px;box-shadow:0 30px 60px rgba(0,0,0,.35);overflow:hidden}}
.card img{{position:absolute;object-fit:contain}}
.stamp{{position:absolute;border:8px solid {GO};color:{GO};border-radius:20px;text-align:center;background:rgba(81,2,45,.92);transform:rotate(-12deg);box-shadow:0 14px 30px rgba(0,0,0,.4)}}
.stamp b{{display:block;font-family:Poppins;font-weight:900;letter-spacing:6px;line-height:1}}
.stamp span{{display:block;font-weight:900;color:#fff}}
'''
def post_html(story=False):
    H=1920 if story else 1350
    body=f'''<div class="abs" style="inset:0;background:linear-gradient(160deg,{QM} 0%,#51022D 100%)"></div>
<div class="abs" style="left:0;top:0;width:110px;height:{H}px;background:#fff"></div>{teeth(110,H)}<!--/bk-->'''
    return body
def post():
    body=post_html()+f'''
<img class="abs" src="file://{G.LW}" style="right:50px;top:52px;height:44px">
<div class="abs en" style="left:200px;top:62px;font-weight:700;font-size:16px;letter-spacing:5px;color:{GO}">NATIONAL DAY · LIMITED EDITION</div>
<div class="abs" style="right:50px;left:200px;top:120px;direction:rtl;text-align:right;color:#fff">
 <div style="font-weight:900;font-size:70px;line-height:1.12">كل الأرقام.. <span style="color:{GO}">انباعت</span></div>
 <div style="font-weight:700;font-size:28px;opacity:.9;margin-top:8px">نظارة اليوم الوطني نفذت، وكل نسخة مرقّمة لقت صاحبها</div>
</div>
<div class="card" style="left:200px;right:50px;top:330px;height:600px"><img src="file://{S}hero.png" style="left:40px;right:40px;top:40px;bottom:40px;width:calc(100% - 80px);height:520px"></div>
<div class="stamp" style="left:560px;top:905px;width:420px;padding:14px 0 18px"><b style="font-size:58px">SOLD OUT</b><span style="font-size:40px;margin-top:6px">نفذت الكمية</span></div>
<div class="abs" style="right:50px;left:200px;top:1120px;direction:rtl;text-align:right;color:#fff">
 <div style="font-weight:800;font-size:32px">شكرا لكل من شرى رقمه 🤍</div>
 <div style="font-weight:700;font-size:24px;opacity:.8;margin-top:4px">وكل عام وقطر بخير</div>
</div>'''
    return G.doc('#51022D','#fff',body,extra=CSS+'.pf{display:none!important}')
def story():
    body=post_html(True)+f'''
<img class="abs" data-up src="file://{G.LW}" style="right:60px;top:20px;height:44px">
<div class="abs" data-up style="right:60px;left:200px;top:90px;direction:rtl;text-align:right;color:#fff;animation-delay:.3s">
 <div class="en" style="font-weight:700;font-size:22px;letter-spacing:6px;color:{GO}">NATIONAL DAY · LIMITED EDITION</div>
 <div style="font-weight:900;font-size:84px;line-height:1.1;margin-top:6px">خلصت!</div>
 <div style="font-weight:700;font-size:32px;opacity:.9">نظارة اليوم الوطني.. كل النسخ المرقّمة راحت</div>
</div>
<div class="card" style="left:200px;right:60px;top:400px;height:470px;animation:cardin 1s cubic-bezier(.2,.9,.3,1.1) .9s both"><img src="file://{S}hero.png" style="left:30px;top:25px;width:calc(100% - 60px);height:420px"></div>
<div class="card" style="left:200px;right:60px;top:1090px;height:290px;animation:cardin 1s cubic-bezier(.2,.9,.3,1.1) 1.5s both"><img src="file://{S}side.png" style="left:30px;top:20px;width:calc(100% - 60px);height:260px"></div>
<div class="stamp" style="left:330px;top:880px;width:520px;padding:18px 0 22px;animation:slam .55s cubic-bezier(.2,.9,.3,1.3) 2.8s both"><b style="font-size:74px">SOLD OUT</b><span style="font-size:48px;margin-top:8px">نفذت الكمية</span></div>
<div class="abs" data-up style="right:60px;left:200px;top:1420px;direction:rtl;text-align:right;color:#fff;animation-delay:3.8s">
 <div style="font-weight:800;font-size:36px">شكرا لكل من شرى رقمه 🤍</div>
</div>'''
    extra=CSS+'''@keyframes cardin{from{opacity:0;transform:translateX(700px)}to{opacity:1;transform:none}}
@keyframes slam{0%{opacity:0;transform:scale(3) rotate(-30deg)}100%{opacity:1;transform:rotate(-12deg)}}'''
    return G.doc('#51022D','#fff',body,extra=extra+'.pf{display:none!important}')
if __name__=='__main__':
    import common as CM
    G.STORY=False; G.shot('974-nd-goggles-soldout-post',post())
    G.STORY=True; (CM.story if 'full' in sys.argv else CM.still)('974-nd-goggles-soldout',story(),7)
