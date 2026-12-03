# Fitbit Air fabric Blush Pink — back in stock story, 3 Dec 2026.
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
B='/home/claude/974-social/posts/2026-11/ig-ads-best-sellers/fitbit-trim/blush.png'
INK='#5A1636'
def story():
    body=f'''<div class="abs" style="inset:0;background:linear-gradient(170deg,#FBE9F0 0%,#F4C9DA 55%,#E7A3BF 100%)"></div>
<div class="abs en" style="left:-30px;top:calc(var(--o) + 420px);font-weight:900;font-size:330px;line-height:.82;color:rgba(255,255,255,.55);letter-spacing:-10px">BACK</div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:48px;top:46px;height:46px">
<div class="abs en" style="right:48px;top:58px;font-weight:700;font-size:16px;letter-spacing:5px;color:{INK}">FITBIT AIR · FABRIC</div>
<div class="abs ar" style="left:48px;right:48px;top:125px;color:{INK}">
  <div style="font-weight:900;font-size:96px;line-height:1.02">رجع.. <span style="color:#C2185B">وأخيراً</span></div>
  <div style="font-weight:800;font-size:34px;margin-top:10px"><span class="en">Blush Pink</span> خلص فترة.. والحين متوفر من جديد</div>
</div>
<img class="abs" src="file://{B}" style="left:250px;top:390px;width:560px;filter:drop-shadow(0 34px 34px rgba(110,20,60,.30))">
<div class="abs" style="left:60px;top:860px;width:190px;height:190px;border-radius:50%;background:{INK};color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(-10deg);box-shadow:0 14px 26px rgba(90,22,54,.3)">
  <div style="font-weight:900;font-size:32px;line-height:1.1">متوفر</div><div style="font-weight:900;font-size:32px;line-height:1.1">الحين</div>
  <div class="en" style="font-weight:700;font-size:13px;letter-spacing:3px;margin-top:4px;opacity:.85">RESTOCKED</div></div>
<div class="abs" style="right:48px;left:48px;top:1190px;display:flex;align-items:center;justify-content:space-between;direction:rtl;color:{INK}">
  <div style="font-weight:900;font-size:32px"><span class="en" style="font-size:84px">74</span> ر.ق</div>
  {G.cta('الحق عليه','#C2185B','#fff')}
</div>'''
    return G.doc('#F4C9DA',INK,body,extra=G.CTA_CSS)
G.STORY=True; G.shot('974-blush-pink-back-story',story(),1920)
