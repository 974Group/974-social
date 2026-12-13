# Bundles daily offer #2 (14 Dec 15:30): National Day kit = maroon Whoop silicone band + free maroon Grip socks (till 18 Dec).
# Post: Higgsfield product photo (hf0.png, gpt_image_2_6) + text. Story: 10s animated (flag serration wipe, band slide, sock drop + FREE stamp, confetti).
import sys, os, random
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
CR='/home/claude/974-social/site/bundles/cards/crop/_home_claude_974-social_posts_'
BAND=CR+'2026-11_maroon-qatar_cut_p49m-0.png'; SOCK=CR+'2026-11_grip-socks_cut_maroon.png'
M='#720842'; DK='#51022D'; GO='#C9A24B'
CSS=G.CTA_CSS+f'''
.pill{{display:inline-block;border-radius:30px;font-weight:900;white-space:nowrap}}
'''
def post():
    body=f'''<div class="abs" style="inset:0;background:url(file://{D}/photo.jpg) center/cover"></div>
<div class="abs" style="left:0;right:0;top:0;height:470px;background:linear-gradient(180deg,rgba(46,1,25,.75) 0%,rgba(46,1,25,0) 100%)"></div>
<div class="abs" style="left:0;right:0;bottom:0;height:300px;background:linear-gradient(0deg,rgba(46,1,25,.85) 0%,rgba(46,1,25,0) 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="right:50px;top:52px;height:44px">
<div class="abs" style="right:50px;left:300px;top:120px;direction:rtl;text-align:right;color:#fff">
 <span class="pill" style="background:{GO};color:{DK};font-size:24px;padding:2px 20px 5px">طقم اليوم الوطني · لين <bdi dir="ltr" class="en">18</bdi> ديسمبر</span>
 <div style="font-weight:900;font-size:74px;line-height:1.1;margin-top:14px">عنابي على عنابي..<br><span style="color:{GO}">والدلاغ هدية</span></div>
 <div style="font-weight:700;font-size:27px;opacity:.9;margin-top:10px">اشتر سير <span class="en">Whoop</span> السيليكون العنابي بـ <bdi dir="ltr" class="en">99</bdi> ر.ق<br>وخذ دلاغ <span class="en">Grip</span> عنابي ببلاش</div>
</div>
<div class="abs en" style="left:560px;top:530px;background:{GO};color:{DK};font-weight:900;font-size:34px;border-radius:30px;padding:2px 22px;transform:rotate(-8deg)">FREE</div>
<div class="abs" style="left:150px;top:560px;background:#fff;color:{M};font-weight:900;font-size:32px;border-radius:30px;padding:0 22px 4px;direction:rtl;transform:rotate(6deg)"><bdi dir="ltr" class="en">99</bdi> ر.ق</div>
<div class="abs" style="left:50px;right:50px;top:1090px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <span class="pill" style="background:#fff;color:{M};font-size:24px;padding:3px 22px 6px">العرض متوفر في الموقع بس</span>{G.cta('خذ الطقم',GO,DK)}
</div>'''
    return G.doc(DK,'#fff',body,pf_ink='#fff',extra=CSS)
def story():
    random.seed(4)
    conf=''.join(f'<i class="cf" style="left:{random.randint(0,1060)}px;top:{random.randint(-1600,-40)}px;width:{random.randint(8,16)}px;height:{random.randint(14,26)}px;animation-delay:{random.uniform(0,6):.2f}s;animation-duration:{random.uniform(5,8):.2f}s;transform:rotate({random.randint(0,180)}deg)"></i>' for _ in range(46))
    teeth=''.join(f'<polygon points="0,{i*96} 70,{i*96+48} 0,{i*96+96}"/>' for i in range(21))
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(ellipse at 60% 40%,#8A1450 0%,{M} 45%,#2E0119 100%)"></div>
<div class="abs wipe" style="left:0;top:0;width:230px;height:1920px;-webkit-mask-image:linear-gradient(180deg,#000 70%,transparent 80%);mask-image:linear-gradient(180deg,#000 70%,transparent 80%)"><div style="position:absolute;inset:0 70px 0 0;background:#fff"></div><svg style="position:absolute;left:160px;top:0" width="70" height="1920"><g fill="#fff">{teeth}</g></svg></div>
<div class="abs" style="inset:0;overflow:hidden;pointer-events:none">{conf}</div><!--/bk-->
<img class="abs a1" src="file://{G.LW}" style="right:60px;top:30px;height:44px">
<div class="abs a1" style="right:60px;left:270px;top:110px;direction:rtl;text-align:right;color:#fff;animation-delay:.9s">
 <div style="font-weight:800;font-size:36px;color:{GO}">عرض اليوم من <span class="en">BUNDLES</span></div>
 <div style="font-weight:900;font-size:96px;line-height:1.05;margin-top:6px">طقم<br>اليوم الوطني</div>
</div>
<img class="abs band" src="file://{BAND}" style="left:330px;top:450px;height:340px">
<div class="abs pop" style="left:110px;top:540px;background:#fff;color:{M};font-weight:900;font-size:44px;border-radius:36px;padding:0 26px 6px;border:5px solid {GO};direction:rtl;animation-delay:2.9s"><bdi dir="ltr" class="en">99</bdi> ر.ق</div>
<div class="abs en pop" style="left:0;right:0;margin:auto;width:100px;top:810px;height:100px;border-radius:50%;background:{GO};color:{DK};font-weight:900;font-size:80px;line-height:92px;text-align:center;animation-delay:3.2s">+</div>
<img class="abs sock" src="file://{SOCK}" style="left:450px;top:930px;height:280px">
<div class="abs en stamp" style="left:640px;top:945px;background:#fff;color:{M};font-weight:900;font-size:54px;border-radius:40px;padding:0 30px 4px;border:5px solid {GO}">FREE</div>
<div class="abs" style="left:0;right:0;top:1245px;text-align:center;direction:rtl"><span class="pill pop" style="background:{GO};color:{DK};font-size:30px;padding:4px 28px 8px;animation-delay:5.4s">لين <bdi dir="ltr" class="en">18</bdi> ديسمبر · العرض في الموقع بس</span></div>'''
    extra=CSS+f'''
.wipe{{animation:wipe 1s cubic-bezier(.7,0,.2,1) both}}
@keyframes wipe{{from{{transform:translateX(-240px)}}to{{transform:none}}}}
.a1{{animation:up .8s cubic-bezier(.2,.9,.3,1.2) both}}
@keyframes up{{from{{opacity:0;transform:translateY(60px)}}to{{opacity:1;transform:none}}}}
.band{{animation:bandin 1.2s cubic-bezier(.2,.9,.3,1.1) 1.8s both;filter:drop-shadow(0 30px 30px rgba(0,0,0,.5))}}
@keyframes bandin{{from{{opacity:0;transform:translateX(700px) rotate(35deg)}}to{{opacity:1;transform:none}}}}
.pop{{animation:pop .6s cubic-bezier(.2,.9,.3,1.4) both}}
@keyframes pop{{from{{opacity:0;transform:scale(.2)}}to{{opacity:1;transform:none}}}}
.sock{{animation:drop 1s cubic-bezier(.3,.6,.3,1) 3.8s both;filter:drop-shadow(0 26px 26px rgba(0,0,0,.5))}}
@keyframes drop{{0%{{opacity:0;transform:translateY(-900px) rotate(-20deg)}}70%{{opacity:1;transform:translateY(20px) rotate(4deg)}}85%{{transform:translateY(-12px)}}100%{{opacity:1;transform:none}}}}
.stamp{{animation:stamp .5s cubic-bezier(.2,.9,.3,1.3) 4.8s both}}
@keyframes stamp{{0%{{opacity:0;transform:scale(2.6) rotate(-30deg)}}100%{{opacity:1;transform:rotate(-10deg)}}}}
.cf{{position:absolute;background:{GO};border-radius:2px;animation:fall linear infinite;opacity:.8}}
@keyframes fall{{from{{transform:translateY(0) rotate(0)}}to{{transform:translateY(3600px) rotate(720deg)}}}}
'''
    return G.doc(DK,'#fff',body,pf_ink='#fff',extra=extra)
if __name__=='__main__':
    G.STORY=False; G.shot('974-bundle-national-post',post())
    G.STORY=True; open(G.OUT+'/974-bundle-national-story.html','w').write(story())

def story2():
    body=f'''<div class="abs" style="inset:0;background:#3A0120"></div>
<div class="abs" style="left:0;right:0;top:120px;height:1350px;overflow:hidden"><img class="kb" src="file://{D}/photo.jpg" style="width:1080px;height:1350px;display:block"></div>
<div class="abs" style="left:0;right:0;top:120px;height:200px;background:linear-gradient(180deg,#3A0120 0%,rgba(58,1,32,0) 100%)"></div>
<div class="abs" style="left:0;right:0;top:1270px;height:200px;background:linear-gradient(0deg,#3A0120 0%,rgba(58,1,32,0) 100%)"></div><!--/bk-->
<img class="abs a1" src="file://{G.LW}" style="left:0;right:0;margin:auto;top:30px;height:44px">
<div class="abs a1" style="left:0;right:0;top:110px;text-align:center;color:#fff;direction:rtl;animation-delay:.4s">
 <div style="font-weight:900;font-size:66px;line-height:1.1">هدية اليوم الوطني <span style="color:{GO}">من 974</span></div>
 <div style="font-weight:700;font-size:32px;opacity:.9;margin-top:8px">سير <span class="en">Whoop</span> السيليكون العنابي بـ <bdi dir="ltr" class="en">99</bdi> ر.ق + دلاغ <span class="en">Grip</span> عنابي ببلاش</div>
</div>
<div class="abs a1" style="left:130px;top:395px;background:#fff;color:{M};font-weight:900;font-size:40px;border-radius:34px;padding:0 24px 5px;border:4px solid {GO};direction:rtl;animation-delay:1s"><bdi dir="ltr" class="en">99</bdi> ر.ق</div>
<div class="abs a1 en" style="left:700px;top:290px;background:{GO};color:{DK};font-weight:900;font-size:40px;border-radius:34px;padding:0 24px 3px;animation-delay:1.2s">FREE</div>
<div class="abs a1" style="left:0;right:0;top:1175px;text-align:center;direction:rtl;animation-delay:1.4s">
 <span class="pill" style="background:{GO};color:{DK};font-size:34px;padding:6px 32px 10px">آخر يوم <bdi dir="ltr" class="en">18</bdi> ديسمبر</span>
 <div style="color:#fff;font-weight:800;font-size:28px;margin-top:16px">العرض متوفر في الموقع بس</div>
</div>'''
    extra=CSS+'''
.kb{animation:kb 9s linear both;transform-origin:50% 60%}
@keyframes kb{from{transform:scale(1)}to{transform:scale(1.06)}}
.a1{animation:up .9s cubic-bezier(.2,.9,.3,1.2) both}
@keyframes up{from{opacity:0;transform:translateY(50px)}to{opacity:1;transform:none}}'''
    return G.doc('#3A0120','#fff',body,pf_ink='#fff',extra=extra)
if __name__=='__main__':
    G.STORY=True; open(G.OUT+'/974-bundle-national-story2.html','w').write(story2())
