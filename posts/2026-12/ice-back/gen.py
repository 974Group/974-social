# White (ice) waterproof Whoop 5.0 band, back in stock post + story, 5 Dec 2026. Sales -> payfoot.
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
P=D+'/print-w.png'; E=D+'/engraved-w.png'
M='#720842'; DK='#51022D'; BG='linear-gradient(160deg,#F4F7F9 0%,#E4EBF0 100%)'
CSS=G.CTA_CSS+'.chip{display:inline-flex;align-items:center;gap:10px;background:#fff;border-radius:18px;padding:10px 22px 12px;font-weight:800;font-size:27px;color:'+DK+';box-shadow:0 8px 22px rgba(81,2,45,.08)} .mul{mix-blend-mode:multiply}'
def post():
    body=f'''<div class="abs" style="inset:0;background:{BG}"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:48px;top:46px;height:46px">
<div class="abs" style="right:48px;top:40px;background:{M};color:#fff;border-radius:30px;padding:4px 24px 8px;font-weight:900;font-size:26px">رجع توفر ✅</div>
<div class="abs ar" style="left:48px;right:48px;top:120px;color:{DK}">
  <div style="font-weight:900;font-size:92px;line-height:1.05">الأبيض رجع 🤍</div>
  <div style="font-weight:700;font-size:32px;margin-top:6px;opacity:.85">سير ووتر بروف لـ <span class="en">Whoop 5.0</span> و <span class="en">MG</span></div>
</div>
<img class="abs mul" src="file://{P}" style="left:-10px;top:330px;width:700px">
<div class="abs ar" style="right:48px;top:470px;display:flex;flex-direction:column;align-items:flex-end;gap:16px">
  <span class="chip">💧 ضد الماي والعرق</span>
  <span class="chip">حديدة ستيل عليها <bdi dir="ltr" class="en" style="font-weight:900">974</bdi></span>
  <span class="chip">يناسب <span class="en">5.0</span> و <span class="en">MG</span></span>
</div>
<div class="abs" style="left:48px;right:48px;top:1060px;display:flex;align-items:center;justify-content:space-between;direction:rtl;color:{DK}">
  <div style="font-weight:900;font-size:32px"><bdi dir="ltr" class="en" style="font-size:84px">109</bdi> ر.ق</div>
  {G.cta('اطلبه الحين',M,'#fff')}
</div>'''
    return G.doc('#E9EEF2',DK,body,extra=CSS)
def story():
    body=f'''<div class="abs" style="inset:0;background:{BG}"></div>
<div class="abs" style="left:0;right:0;top:0;height:calc(var(--o) + 430px);background:{DK};border-radius:0 0 80px 80px"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:30px;height:44px">
<div class="abs" style="left:0;right:0;top:110px;text-align:center;color:#fff">
  <div class="en" style="font-weight:700;font-size:18px;letter-spacing:6px;color:#C9A24B">BACK IN STOCK</div>
  <div style="font-weight:900;font-size:100px;line-height:1.05;margin-top:6px">رجع توفر</div>
  <div style="font-weight:700;font-size:34px;opacity:.9">السير الأبيض الووتر بروف 🤍</div>
</div>
<img class="abs mul" src="file://{E}" style="left:160px;top:400px;width:760px">
<div class="abs" style="left:0;right:0;top:1165px;display:flex;flex-direction:column;align-items:center;gap:18px;color:{DK}">
  <div style="font-weight:700;font-size:30px">لـ <span class="en">Whoop 5.0</span> و <span class="en">MG</span> · ضد الماي</div>
  <div style="display:flex;align-items:center;gap:30px;direction:rtl">
    <div style="font-weight:900;font-size:32px"><bdi dir="ltr" class="en" style="font-size:84px">109</bdi> ر.ق</div>
    {G.cta('اطلبه الحين',M,'#fff')}
  </div>
</div>'''
    return G.doc('#E9EEF2',DK,body,extra=CSS)
G.STORY=False; G.shot('974-white-waterproof-back-post',post())
G.STORY=True; G.shot('974-white-waterproof-back-story',story(),1920)
