# Pink + Light blue waterproof Whoop 5.0 bands, new colours post + story, 5 Dec 2026. Sales -> payfoot.
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
DK='#51022D'; M='#720842'; PK='#FBE4EE'; BL='#E2EEFB'; PKD='#D6457F'; BLD='#2F7FD8'
CSS=G.CTA_CSS+'.mul{mix-blend-mode:multiply} .nm{font-family:Poppins;font-weight:900;font-size:30px;letter-spacing:1px}'
def post():
    body=f'''<div class="abs" style="left:0;top:0;bottom:0;width:540px;background:{BL}"></div>
<div class="abs" style="right:0;top:0;bottom:0;width:540px;background:{PK}"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:48px;top:46px;height:46px">
<div class="abs" style="right:48px;top:40px;background:{M};color:#fff;border-radius:30px;padding:4px 24px 8px;font-weight:900;font-size:26px">جديد ✨</div>
<div class="abs" style="left:0;right:0;top:118px;text-align:center;color:{DK}">
  <div style="font-weight:900;font-size:84px;line-height:1.05">لونين جداد</div>
  <div style="font-weight:700;font-size:30px;margin-top:4px;opacity:.85;direction:rtl">سيور ووتر بروف لـ <span class="en">Whoop 5.0</span> و <span class="en">MG</span></div>
</div>
<img class="abs mul" src="file://{D}/blue-p.png" style="left:20px;top:330px;width:500px">
<img class="abs mul" src="file://{D}/pink-p.png" style="left:560px;top:330px;width:500px">
<div class="abs nm" style="left:0;width:540px;top:840px;text-align:center;color:{BLD}">LIGHT BLUE</div>
<div class="abs nm" style="left:540px;width:540px;top:840px;text-align:center;color:{PKD}">PINK</div>
<div class="abs" style="left:48px;right:48px;top:950px;text-align:center;direction:rtl;color:{DK};font-weight:700;font-size:28px">ضد الماي والعرق · حديدة ستيل عليها <bdi dir="ltr" class="en" style="font-weight:900">974</bdi></div>
<div class="abs" style="left:48px;right:48px;top:1040px;display:flex;align-items:center;justify-content:center;gap:40px;direction:rtl;color:{DK}">
  <div style="font-weight:900;font-size:32px"><bdi dir="ltr" class="en" style="font-size:84px">109</bdi> ر.ق</div>
  {G.cta('اطلبه الحين',M,'#fff')}
</div>'''
    return G.doc('#fff',DK,body,extra=CSS)
def story():
    body=f'''<div class="abs" style="left:0;right:0;top:0;height:50%;background:{PK}"></div>
<div class="abs" style="left:0;right:0;bottom:0;height:50%;background:{BL}"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:48px;top:30px;height:44px">
<div class="abs ar" style="right:48px;top:20px;color:{DK}">
  <div style="font-weight:900;font-size:76px;line-height:1.05">ألوان جديدة</div>
  <div style="font-weight:700;font-size:28px;opacity:.85">ووتر بروف لـ <span class="en">Whoop 5.0</span> و <span class="en">MG</span></div>
</div>
<img class="abs mul" src="file://{D}/pink-e.png" style="left:-10px;top:150px;width:560px">
<div class="abs ar" style="right:60px;top:360px;color:{PKD}"><div class="nm" style="font-size:54px">PINK</div><div style="font-weight:800;font-size:28px;color:{DK}">حديدة ستيل محفور عليها <bdi dir="ltr" class="en">974</bdi></div></div>
<img class="abs mul" src="file://{D}/blue-e.png" style="left:540px;top:680px;width:520px">
<div class="abs" style="left:60px;top:880px;color:{BLD};text-align:left"><div class="nm" style="font-size:54px">LIGHT BLUE</div><div class="ar" style="font-weight:800;font-size:28px;color:{DK};text-align:left">ضد الماي والعرق 💧</div></div>
<div class="abs" style="left:48px;right:48px;top:1225px;display:flex;align-items:center;justify-content:center;gap:40px;direction:rtl;color:{DK}">
  <div style="font-weight:900;font-size:32px"><bdi dir="ltr" class="en" style="font-size:84px">109</bdi> ر.ق</div>
  {G.cta('اطلبه الحين',M,'#fff')}
</div>'''
    return G.doc('#fff',DK,body,extra=CSS)
G.STORY=False; G.shot('974-pink-blue-waterproof-post',post())
G.STORY=True; G.shot('974-pink-blue-waterproof-story',story(),1920)
