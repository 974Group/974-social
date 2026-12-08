# Brown Edition Goggles (974 Guards), new post + story, 8 Dec 2026. Sales -> payfoot. 319, full price.
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
CH='#2E2019'; SAND='#E8D3AE'; MID='#7A5A45'
CSS=G.CTA_CSS+'''.ghost{font-family:Poppins;font-weight:900;color:transparent;-webkit-text-stroke:2px rgba(232,211,174,.22);letter-spacing:-4px;line-height:.85}
.ft{display:flex;flex-direction:column;align-items:center;gap:6px;color:#fff;text-align:center}
.ft b{font-family:Poppins;font-weight:900;font-size:40px;color:#E8D3AE;line-height:1}
.ft span{font-family:Cairo;font-weight:700;font-size:24px;line-height:1.25}'''
GOG=f'file://{D}/cut.png'
def feats(gap):
    f=['عدستين مغناطيس للنهار والليل','ضد الضباب','تحمي من الغبار والرمل']
    return f'<div style="display:flex;justify-content:center;flex-wrap:wrap;direction:rtl;gap:{gap}px">'+''.join(f'<span style="border:2px solid rgba(232,211,174,.5);color:#E8D3AE;border-radius:40px;padding:6px 22px 9px;font-family:Cairo;font-weight:700;font-size:25px">{x}</span>' for x in f)+'</div>'
def post():
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(80% 55% at 50% 45%,#4A3326 0%,{CH} 75%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:56px;top:48px;height:44px">
<div class="abs en" style="right:56px;top:58px;font-weight:700;font-size:18px;letter-spacing:5px;color:{SAND}">974 GUARDS · BROWN EDITION</div>
<div class="abs ghost" style="left:0;right:0;top:250px;text-align:center;font-size:300px">BROWN</div>
<img class="abs" src="{GOG}" style="left:150px;top:200px;width:780px;filter:drop-shadow(0 40px 40px rgba(0,0,0,.55));transform:rotate(-6deg)">
<div class="abs" style="left:56px;right:56px;top:770px;text-align:center;direction:rtl;color:#fff">
  <div style="font-weight:900;font-size:76px;line-height:1.05">نهارك وليلك.. <span style="color:{SAND}">بنظارة وحدة</span></div>
</div>
<div class="abs" style="left:56px;right:56px;top:885px">{feats(12)}</div>
<div class="abs" style="left:56px;right:56px;top:1080px;display:flex;align-items:center;justify-content:space-between;direction:rtl;color:#fff">
  <div><span class="en" style="font-weight:900;font-size:80px;color:{SAND}">319</span><span style="font-weight:900;font-size:30px"> ر.ق</span></div>
  {G.cta('اطلبها الحين',SAND,CH)}
</div>'''
    return G.doc(CH,'#fff',body,pf_ink='#fff',extra=CSS)
def story():
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(90% 50% at 50% 42%,#4A3326 0%,{CH} 75%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:10px;height:44px">
<div class="abs" style="left:0;right:0;top:80px;text-align:center;direction:rtl;color:#fff">
  <div class="en" style="font-weight:700;font-size:18px;letter-spacing:5px;color:{SAND}">974 GUARDS · BROWN EDITION</div>
  <div style="font-weight:900;font-size:86px;line-height:1.05;margin-top:8px">نهارك وليلك..<br><span style="color:{SAND}">بنظارة وحدة</span></div>
</div>
<div class="abs ghost" style="left:0;right:0;top:470px;text-align:center;font-size:300px">BROWN</div>
<img class="abs" src="{GOG}" style="left:100px;top:400px;width:880px;filter:drop-shadow(0 40px 40px rgba(0,0,0,.55));transform:rotate(-8deg)">
<div class="abs" style="left:56px;right:56px;top:1030px">{feats(12)}</div>
<div class="abs" style="left:56px;right:56px;top:1200px;display:flex;align-items:center;justify-content:center;gap:40px;direction:rtl;color:#fff">
  <div><span class="en" style="font-weight:900;font-size:84px;color:{SAND}">319</span><span style="font-weight:900;font-size:30px"> ر.ق</span></div>
  {G.cta('اطلبها الحين',SAND,CH)}
</div>'''
    return G.doc(CH,'#fff',body,pf_ink='#fff',extra=CSS)
G.STORY=False; G.shot('974-brown-goggles-post',post())
G.STORY=True; G.shot('974-brown-goggles-story',story(),1920)
