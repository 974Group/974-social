# Fitbit Air nylon loop bands: post + story, 4 Dec 2026.
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); C=D+'/cut/'; G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
ORDER=['black','navy','navy-black','army','plum','rose','seashell','ice-mint','silver','starlight-grey']
SH='filter:drop-shadow(0 16px 16px rgba(30,20,10,.22))'
INK='#2A1A10'; ACC='#E8731C'
def head(story):
    return f'''<img class="abs" src="file://{G.LB}" style="left:48px;top:46px;height:46px">
<div class="abs en" style="right:48px;top:58px;font-weight:700;font-size:16px;letter-spacing:5px;color:{ACC}">FITBIT AIR · NYLON LOOP</div>
<div class="abs ar" style="left:48px;right:48px;top:118px;color:{INK}">
  <div style="font-weight:900;font-size:76px;line-height:1.08">نايلون لـ <bdi dir="ltr">Fitbit Air</bdi>..<br><span style="color:{ACC}">بـ <bdi dir="ltr">10</bdi> ألوان</span></div>
  <div style="font-weight:700;font-size:28px;opacity:.75;margin-top:8px">منسوج خفيف · يتنفّس · يتسكر باللزقة ويناسب كل المقاسات</div></div>'''
def foot(top):
    return f'''<div class="abs" style="right:48px;left:48px;top:{top}px;display:flex;align-items:center;justify-content:space-between;direction:rtl;color:{INK}">
  <div style="font-weight:900;font-size:32px"><span class="en" style="font-size:84px">79</span> ر.ق</div>
  {G.cta('اختار لونك',INK,'#fff')}</div>'''
def post():
    cells=''.join(f'<img src="file://{C}{k}.png" style="width:184px;{SH}">' for k in ORDER)
    body=f'''<div class="abs" style="inset:0;background:linear-gradient(170deg,#FBF6EF 0%,#F1E6D6 100%)"></div><!--/bk-->
{head(False)}
<div class="abs" style="left:40px;right:40px;top:400px;display:grid;grid-template-columns:repeat(5,1fr);row-gap:26px;justify-items:center">{cells}</div>
{foot(1075)}'''
    return G.doc('#F1E6D6',INK,body,extra=G.CTA_CSS)
def story():
    big=['black','ice-mint','plum']
    rest=[k for k in ORDER if k not in big]
    hero=''.join(f'<img src="file://{C}{k}.png" style="width:300px;{SH}">' for k in big)
    row=''.join(f'<img src="file://{C}{k}.png" style="width:128px;{SH}">' for k in rest)
    body=f'''<div class="abs" style="inset:0;background:linear-gradient(180deg,#F1E6D6 0%,#FBF6EF 55%,#F1E6D6 100%)"></div>
<div class="abs" style="left:0;right:0;top:400px;height:420px;background:{ACC};opacity:.12"></div><!--/bk-->
{head(True)}
<div class="abs" style="left:30px;right:30px;top:390px;display:flex;justify-content:center;gap:24px">{hero}</div>
<div class="abs" style="left:30px;right:30px;top:860px;display:flex;justify-content:center;gap:16px">{row}</div>
<div class="abs ar" style="left:48px;right:48px;top:1050px;text-align:center;font-weight:800;font-size:28px;color:{INK};opacity:.75">سير فقط بدون الجهاز</div>
{foot(1130)}'''
    return G.doc('#F1E6D6',INK,body,extra=G.CTA_CSS)
G.STORY=False; G.shot('974-fitbit-nylon-post',post())
G.STORY=True; G.shot('974-fitbit-nylon-story',story(),1920)
