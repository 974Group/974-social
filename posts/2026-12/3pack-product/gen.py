# 3 Pack Socks launch post + story (17 Dec 2026). New product, 89 QAR, sales -> payfoot. Owner photos only.
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
M='#720842'; MD='#51022D'; LT='#F4F1F2'; GOLD='#C9A24B'
CSS=G.CTA_CSS+f'''
.frame{{position:absolute;border-radius:34px;overflow:hidden;background:#E6E6E8;box-shadow:0 24px 50px rgba(0,0,0,.35)}}
.frame img{{width:100%;height:100%;object-fit:contain;display:block}}
.chip{{display:inline-block;border:2px solid rgba(244,241,242,.45);color:{LT};border-radius:40px;padding:5px 20px 8px;font-weight:700;font-size:24px}}
.new{{position:absolute;background:{GOLD};color:{MD};font-family:Poppins;font-weight:900;letter-spacing:3px;border-radius:30px}}'''
def chips(): return '<div style="display:flex;gap:10px;justify-content:center;direction:rtl;flex-wrap:wrap">'+''.join(f'<span class="chip">{t}</span>' for t in ['<bdi dir="ltr">3</bdi> أزواج','فري سايز','سبورت وكاجوال'])+'</div>'
def price_row(top):
    return f'''<div class="abs" style="left:56px;right:56px;top:{top}px;display:flex;align-items:center;justify-content:center;gap:34px;direction:rtl;color:#fff">
  <div><span style="font-family:Poppins;font-weight:900;font-size:80px;color:{LT}"><bdi dir="ltr">89</bdi></span><span style="font-weight:900;font-size:30px"> ر.ق</span></div>
  {G.cta('اطلبها الحين',GOLD,MD)}
</div>'''
def post():
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(90% 60% at 50% 35%,{M} 0%,{MD} 80%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:56px;top:46px;height:44px">
<div class="new" style="right:56px;top:46px;font-size:22px;padding:6px 22px 8px">NEW</div>
<div class="frame" style="left:56px;top:128px;width:600px;height:600px"><img src="file://{D}/card.jpg"></div>
<div class="frame" style="left:680px;top:128px;width:344px;height:600px"><img src="file://{D}/front.png" style="object-position:50% 40%"></div>
<div class="abs" style="left:56px;right:56px;top:760px;text-align:center;color:#fff">
  <div style="font-family:Poppins;font-weight:900;font-size:84px;letter-spacing:-1px;line-height:1">3 PACK SOCKS</div>
  <div style="font-weight:900;font-size:44px;direction:rtl;margin-top:14px;color:{LT}">ثلاث أزواج.. <span style="color:{GOLD}">لكل طلعة</span></div>
</div>
<div class="abs" style="left:56px;right:56px;top:960px">{chips()}</div>
{price_row(1040)}'''
    return G.doc(MD,'#fff',body,pf_ink='#fff',extra=CSS)
def story():
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(90% 55% at 50% 35%,{M} 0%,{MD} 80%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:-150px;height:44px">
<div class="new" style="left:50%;transform:translateX(-50%);top:-82px;font-size:22px;padding:6px 22px 8px">NEW</div>
<div class="frame" style="left:120px;top:-20px;width:840px;height:840px"><img src="file://{D}/card.jpg"></div>
<div class="abs" style="left:56px;right:56px;top:860px;text-align:center;color:#fff">
  <div style="font-family:Poppins;font-weight:900;font-size:92px;letter-spacing:-1px;line-height:1">3 PACK SOCKS</div>
  <div style="font-weight:900;font-size:48px;direction:rtl;margin-top:14px;color:{LT}">ثلاث أزواج.. <span style="color:{GOLD}">لكل طلعة</span></div>
</div>
<div class="abs" style="left:56px;right:56px;top:1080px">{chips()}</div>
{price_row(1160)}'''
    return G.doc(MD,'#fff',body,pf_ink='#fff',extra=CSS)
if __name__=='__main__':
    G.STORY=False; G.shot('974-3pack-socks-post',post(),1350)
    G.STORY=True; G.shot('974-3pack-socks-story',story(),1920)
