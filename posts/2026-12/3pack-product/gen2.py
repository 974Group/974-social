# 3 Pack Socks launch v2 (owner: v1 "looks like PowerPoint"). Full-bleed campaign photos (Higgsfield, refs = owner's
# card mock + front photo; logo checked), big type. Post = pedestal shot, story = flying socks. 89 QAR, payfoot.
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
MD='#51022D'; LT='#F4F1F2'; GOLD='#C9A24B'
CSS=G.CTA_CSS+f'''
*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1080px;overflow:hidden;font-family:Cairo;position:relative}}
.abs{{position:absolute}} .p{{font-family:Poppins;font-weight:900;line-height:.86;letter-spacing:-4px}}
.out{{color:transparent;-webkit-text-stroke:3px {LT}}}
.tag{{display:inline-block;background:{GOLD};color:{MD};font-family:Poppins;font-weight:900;font-size:22px;letter-spacing:4px;border-radius:30px;padding:6px 20px 8px}}'''
def page(H,bg,parts,pfb,shade,img_style=None):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{G.FONTS}{G.payfoot.css(1.0,text='#fff',label='#fff')}{CSS}
body{{height:{H}px;background:#4E0529}} .pf{{bottom:{pfb}px!important}}</style></head><body>
<img class="abs" src="file://{D}/{bg}" style="{img_style or f'left:0;top:0;width:1080px;height:{H}px;object-fit:cover'}">
{shade}{parts}<div class="pf">{G.payfoot.html()}</div></body></html>'''
def price(top,align='right'):
    return f'''<div class="abs" style="{align}:56px;top:{top}px;display:flex;align-items:center;gap:26px;direction:rtl;color:#fff">
  <div><span style="font-family:Poppins;font-weight:900;font-size:86px;color:#fff"><bdi dir="ltr">89</bdi></span><span style="font-weight:900;font-size:30px"> ر.ق</span></div>
  {G.cta('اطلبها الحين',GOLD,MD)}
</div>'''
def post():
    shade=f'''<div class="abs" style="left:0;right:0;top:0;height:520px;background:linear-gradient(180deg,rgba(40,0,20,.55),rgba(40,0,20,0))"></div>
<div class="abs" style="left:0;right:0;bottom:0;height:470px;background:linear-gradient(0deg,{MD} 40%,rgba(81,2,45,0))"></div>'''
    parts=f'''<img class="abs" src="file://{G.LW}" style="left:56px;top:48px;height:42px">
<div class="abs" style="left:56px;top:118px"><span class="tag">NEW DROP</span></div>
<div class="abs p" style="left:52px;top:182px;font-size:150px;color:#fff">3 PACK</div>
<div class="abs p out" style="left:52px;top:312px;font-size:150px">SOCKS</div>
<div class="abs" style="right:56px;left:56px;top:1000px;text-align:right;direction:rtl;color:#fff;font-weight:900;font-size:46px;line-height:1.1">ثلاث أزواج.. <span style="color:{GOLD}">لكل طلعة</span>
  <div style="font-weight:700;font-size:24px;opacity:.85;margin-top:6px"><bdi dir="ltr">3</bdi> أزواج · فري سايز · سبورت وكاجوال</div></div>
{price(1100,'left')}'''
    return page(1350,'ai-block.png',parts,26,shade,'left:0;top:-120px;width:1080px;height:1350px')
def story():
    shade=f'''<div class="abs" style="left:0;right:0;top:0;height:560px;background:linear-gradient(180deg,rgba(40,0,20,.6),rgba(40,0,20,0))"></div>
<div class="abs" style="left:0;right:0;bottom:0;height:640px;background:linear-gradient(0deg,rgba(40,0,20,.95) 45%,rgba(40,0,20,0))"></div>'''
    parts=f'''<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:120px;height:44px">
<div class="abs" style="left:0;right:0;top:186px;text-align:center"><span class="tag">NEW DROP</span></div>
<div class="abs p" style="left:0;right:0;top:250px;text-align:center;font-size:132px;color:#fff">3 PACK <span class="out">SOCKS</span></div>
<div class="abs" style="left:56px;right:56px;top:1392px;text-align:center;direction:rtl;color:#fff;font-weight:900;font-size:50px;line-height:1.1">ثلاث أزواج.. <span style="color:{GOLD}">لكل طلعة</span>
  <div style="font-weight:700;font-size:26px;opacity:.85;margin-top:6px"><bdi dir="ltr">3</bdi> أزواج · فري سايز · سبورت وكاجوال</div></div>
<div class="abs" style="left:0;right:0;top:1486px;display:flex;justify-content:center;align-items:center;gap:26px;direction:rtl;color:#fff">
  <div><span style="font-family:Poppins;font-weight:900;font-size:80px"><bdi dir="ltr">89</bdi></span><span style="font-weight:900;font-size:30px"> ر.ق</span></div>
  {G.cta('اطلبها الحين',GOLD,MD)}</div>'''
    return page(1920,'ai-fly-story.png',parts,250,shade,'left:149px;top:280px;width:782px;height:1390px;-webkit-mask-image:radial-gradient(closest-side,#000 78%,transparent 100%);-webkit-mask-size:100% 100%')
if __name__=='__main__':
    G.shot('974-3pack-socks-v2-post',post(),1350); G.shot('974-3pack-socks-v2-story',story(),1920)
