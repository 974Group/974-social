# Fitbit Fabric bands: new White + Burgundy, post + story, 7 Dec 2026. Sales -> payfoot. Price 74.
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
C='/home/claude/974-social/posts/2026-12/new-bands/cut/'
WH=D+'/white.png'; BU=D+'/burgundy.png'
DKB='#3B0D27'; LT='#F3EFF0'; BUR='#5A1838'
SH='filter:drop-shadow(0 28px 26px rgba(0,0,0,.35)) drop-shadow(0 4px 6px rgba(0,0,0,.2))'
CSS=G.CTA_CSS+'.nm{font-family:Poppins;font-weight:800;letter-spacing:3px}'
def post():
    body=f'''<div class="abs" style="inset:0;background:{LT}"></div>
<div class="abs" style="inset:0;background:{DKB};clip-path:polygon(0 0,62% 0,38% 100%,0 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:48px;top:46px;height:46px">
<div class="abs nm" style="right:48px;top:56px;font-size:18px;color:{BUR}">FITBIT AIR · FABRIC</div>
<img class="abs" src="file://{WH}" style="left:60px;top:240px;width:400px;{SH};transform:rotate(-6deg)">
<img class="abs" src="file://{BU}" style="left:620px;top:250px;width:400px;{SH};transform:rotate(6deg)">
<div class="abs nm" style="left:40px;width:440px;top:800px;text-align:center;color:#fff;font-size:26px">WHITE</div>
<div class="abs nm" style="left:590px;width:460px;top:800px;text-align:center;color:{BUR};font-size:26px">BURGUNDY</div>
<div class="abs" style="right:48px;top:120px;direction:rtl;text-align:right;color:{DKB}">
  <div style="font-weight:900;font-size:66px;line-height:1.05">لونين جداد</div>
  <div style="font-weight:700;font-size:28px;opacity:.8">سيور <span class="en">Fitbit</span> الفابريك</div>
</div>
<div class="abs" style="left:48px;right:48px;top:960px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
  <div style="color:{DKB};direction:rtl"><span class="en" style="font-weight:900;font-size:84px">74</span><span style="font-weight:900;font-size:32px"> ر.ق</span>
  <div style="font-weight:700;font-size:22px;opacity:.7">سير فقط بدون الجهاز</div></div>
  {G.cta('اختار لونك',BUR,'#fff')}
</div>'''
    return G.doc(LT,DKB,body,extra=CSS)
def story():
    body=f'''<div class="abs" style="inset:0;background:{LT}"></div>
<div class="abs" style="inset:0;background:{DKB};clip-path:polygon(0 0,100% 0,100% 40%,0 52%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:20px;height:46px">
<div class="abs" style="left:0;right:0;top:100px;text-align:center;color:#fff">
  <div class="nm" style="font-size:18px;color:#E8B9CF">FITBIT AIR · FABRIC</div>
  <div style="font-weight:900;font-size:88px;line-height:1.05;margin-top:4px">لونين جداد</div>
</div>
<img class="abs" src="file://{WH}" style="left:110px;top:270px;width:370px;{SH};transform:rotate(-10deg)">
<div class="abs nm" style="left:580px;top:470px;color:#fff;font-size:44px">WHITE</div>
<img class="abs" src="file://{BU}" style="left:600px;top:690px;width:370px;{SH};transform:rotate(10deg)">
<div class="abs nm" style="left:130px;top:900px;color:{BUR};font-size:44px">BURGUNDY</div>
<div class="abs" style="left:48px;right:48px;top:1210px;display:flex;align-items:center;justify-content:center;gap:40px;direction:rtl;color:{DKB}">
  <div><span class="en" style="font-weight:900;font-size:84px">74</span><span style="font-weight:900;font-size:32px"> ر.ق</span></div>
  {G.cta('اختار لونك',BUR,'#fff')}
</div>'''
    return G.doc(LT,DKB,body,extra=CSS)
G.STORY=False; G.shot('974-fitbit-white-burgundy-post',post())
G.STORY=True; G.shot('974-fitbit-white-burgundy-story',story(),1920)
