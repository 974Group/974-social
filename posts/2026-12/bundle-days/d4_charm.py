# 16 Dec: any Whoop 5.0 band + enamel charm at half price (34.5 instead of 69). Blush look.
import sys, math; from common import *
CH=R+'posts/2026-11/enamel-charms/cut/'; S=R+'posts/2026-11/whoop5-silicone-all/cut/'
band=cc(S+'pink.png'); band2=cc(S+'black.png')
charms=['03-pink-car','09-cherry','18-padel','01-matcha-cup','13-sun','15-airplane','05-tennis-ball','08-pink-flower']
C={k:cc(CH+k+'.png') for k in charms}
BG='#F7E4EA'; INK='#4A0F2A'
CSS=G.CTA_CSS+ANIM+f'''
.cm{{position:absolute;display:flex;align-items:center;justify-content:center}}
.cm img{{max-width:100%;max-height:100%;object-fit:contain;filter:drop-shadow(0 10px 12px rgba(74,15,42,.25))}}
.old{{position:relative;display:inline-block}}
.old:after{{content:"";position:absolute;left:-6%;right:-6%;top:50%;height:6px;background:{M};transform:rotate(-12deg)}}
'''
def chx(k,x,y,w,h,extra=''): return f'<div class="cm" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}"><img src="file://{C[k]}"></div>'
def post_html():
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(ellipse at 30% 60%,#FFF4F7 0%,{BG} 60%,#EFCFD9 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:50px;top:52px;height:44px">
<div class="abs en" style="right:50px;top:62px;font-weight:700;font-size:18px;letter-spacing:7px;color:{M}">BUNDLE · -50%</div>
<div class="abs" style="right:50px;left:50px;top:118px;direction:rtl;text-align:right;color:{INK}">
 <div style="font-weight:900;font-size:70px;line-height:1.1">زيّن سيرك.. <span style="color:{M}">بنص السعر</span></div>
 <div style="font-weight:700;font-size:28px;opacity:.8;margin-top:6px">مع أي سير <span class="en">Whoop 5.0</span> من الموقع، التشارم الإينامل بالنص</div>
</div>
<img class="abs" src="file://{band}" style="right:80px;top:350px;height:560px;filter:drop-shadow(0 26px 30px rgba(74,15,42,.25))">
{chx('03-pink-car',60,380,380,200)}
<div class="abs" style="left:60px;top:610px;direction:rtl;text-align:center;width:380px;color:{INK}">
 <div style="font-weight:800;font-size:28px">التشارم</div>
 <div><span class="en" style="font-weight:900;font-size:130px;line-height:1;color:{M}">34.5</span></div>
 <div style="font-weight:800;font-size:30px">بدال <span class="old en" style="font-size:40px">69</span> ر.ق</div>
</div>
<div class="abs" style="left:50px;right:50px;top:945px;display:flex;justify-content:space-between">
 {''.join(f'<div class="cm" style="position:relative;width:150px;height:120px;background:#fff;border-radius:24px;padding:14px"><img src="file://{C[k]}"></div>' for k in ['09-cherry','18-padel','01-matcha-cup','13-sun','15-airplane','05-tennis-ball'])}
</div>
<div class="abs" style="left:50px;right:50px;top:1100px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <span style="background:{M};color:#fff;border-radius:30px;padding:2px 22px 6px;font-weight:800;font-size:24px">العرض متوفر في الموقع بس</span>{G.cta('اختار تشارمك',INK,'#fff')}
</div>'''
    return G.doc(BG,INK,body,extra=CSS)
def story_html():
    ring=''
    ks=['09-cherry','18-padel','01-matcha-cup','13-sun','15-airplane','05-tennis-ball','08-pink-flower','03-pink-car']
    for i,k in enumerate(ks):
        a=i*360/len(ks); r=310
        ring+=f'<div class="cm" style="left:{-90+r*math.cos(math.radians(a))}px;top:{-65+r*math.sin(math.radians(a))}px;width:180px;height:130px"><div style="width:100%;height:100%;display:flex;align-items:center;justify-content:center;animation:counter 12s linear infinite"><img src="file://{C[k]}" style="max-width:100%;max-height:100%;animation:pop .5s cubic-bezier(.2,.9,.3,1.4) {0.8+i*0.15:.2f}s both"></div></div>'
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(circle at 50% 45%,#FFF6F9 0%,{BG} 55%,#E9C3D0 100%)"></div><!--/bk-->
<img class="abs" data-up src="file://{G.LB}" style="left:0;right:0;margin:auto;top:20px;height:44px">
<div class="abs" data-up style="left:0;right:0;top:85px;text-align:center;color:{INK};direction:rtl;animation-delay:.3s">
 <div style="font-weight:800;font-size:32px;color:{M}">عرض اليوم من <span class="en">BUNDLES</span></div>
 <div style="font-weight:900;font-size:80px;line-height:1.1">سير + تشارم</div>
</div>
<div class="abs" style="left:540px;top:630px;width:0;height:0;animation:spin 12s linear infinite">{ring}</div>
<img class="abs" src="file://{band2}" style="left:0;right:0;margin:auto;top:470px;height:320px;animation:pop .7s cubic-bezier(.2,.9,.3,1.3) .4s both;filter:drop-shadow(0 22px 24px rgba(74,15,42,.3))">
<div class="abs" style="left:0;right:0;top:1030px;text-align:center;direction:rtl;color:{INK}">
 <div data-up style="font-weight:800;font-size:34px;animation-delay:2.4s">التشارم بدال <span class="old en" style="font-size:46px">69</span> ر.ق</div>
 <div data-pop style="animation-delay:3.2s"><span class="en" style="font-weight:900;font-size:150px;line-height:1.05;color:{M}">34.5</span> <span style="font-weight:900;font-size:44px">ر.ق</span></div>
 <div data-up style="font-weight:800;font-size:28px;margin-top:4px;animation-delay:4s">مع أي سير <span class="en">Whoop 5.0</span> · العرض في الموقع بس</div>
</div>'''
    extra=CSS+'''@keyframes spin{to{transform:rotate(360deg)}} @keyframes counter{to{transform:rotate(-360deg)}}'''
    return G.doc(BG,INK,body,extra=extra)
if __name__=='__main__':
    post('974-bundle-charm',post_html())
    G.STORY=True; (story if 'full' in sys.argv else still)('974-bundle-charm',story_html(),9)
