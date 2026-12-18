import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
GR=f'file://{D}/src/r-grey-w.jpg'; CL=f'file://{D}/src/r-clear-w.jpg'; IC=f'file://{D}/src/r-ice-w.jpg'
INK='#16181C'
CSS='''.abs{position:absolute}
.bgx{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 32%,#FFFFFF 0,#ECEEF1 45%,#D5D9DF 100%)}
.kick{font-family:Poppins;font-weight:700;letter-spacing:6px;font-size:22px;color:#6B7078}
.h{direction:rtl;font-weight:900;line-height:1;color:#16181C}
.gog{position:absolute;mix-blend-mode:multiply}
.inc{direction:rtl;display:flex;align-items:center;gap:14px;background:#16181C;color:#fff;border-radius:60px;font-weight:800}
.inc b{color:#BFE3F5;font-weight:900}
.card{position:absolute;background:#fff;border-radius:28px;box-shadow:0 14px 34px rgba(20,24,30,.10);text-align:center}
.card img{display:block;margin:0 auto;mix-blend-mode:multiply}
.op{font-family:Poppins;font-weight:700;letter-spacing:3px;font-size:18px;color:#8A9099}
.ln{direction:rtl;font-weight:800;color:#16181C}
.pr{direction:rtl;font-weight:900;color:#16181C} .pr bdi{font-family:Poppins} .pr s{opacity:.45;font-weight:600;margin-right:8px}
.plus{position:absolute;font-family:Poppins;font-weight:700;color:#9AA0A8}'''
def post():
    body=f'''<div class="bgx"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:60px;top:58px;height:42px;filter:brightness(0)">
<div class="abs kick" style="right:60px;top:68px">SILVER &amp; BLACK EDITION</div>
<div class="abs h" style="right:60px;top:120px;font-size:120px">رجعت</div>
<div class="abs h" style="right:62px;top:258px;font-size:34px;font-weight:700;color:#4A4F57">نظارة وحدة.. وعدستين</div>
<img class="gog" src="{GR}" style="left:50px;top:200px;width:540px">
<div class="abs" style="left:70px;top:590px;direction:rtl;font-weight:800;font-size:26px;color:#4A4F57">العدسة الشمسية الرصاصية</div>
<div class="abs inc" style="right:60px;top:360px;padding:14px 30px 18px;font-size:28px">السعر <b>شامل العدستين</b><br></div>
<div class="abs" style="right:62px;top:440px;direction:rtl;font-size:26px;font-weight:600;color:#4A4F57;line-height:1.5">الشمسية للنهار<br>+ الشفافة لليل</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:665px;font-size:34px">واختار عدستك الشفافة</div>
<div class="card" style="left:60px;top:728px;width:460px;height:455px;padding-top:26px">
  <div class="op">OPTION 1 · CLEAR</div><img src="{CL}" style="width:300px;margin-top:14px">
  <div class="ln" style="font-size:28px;margin-top:10px">عدسة شفافة</div>
  <div class="pr" style="font-size:40px;margin-top:6px"><bdi>379</bdi> ر.ق</div></div>
<div class="card" style="right:60px;top:728px;width:460px;height:455px;padding-top:26px">
  <div class="op">OPTION 2 · ICE BLUE</div><img src="{IC}" style="width:300px;margin-top:14px">
  <div class="ln" style="font-size:28px;margin-top:10px">شفافة بانعكاس أزرق</div>
  <div class="pr" style="font-size:40px;margin-top:6px"><bdi>319</bdi> ر.ق<s style="font-size:26px"><bdi>379</bdi></s></div></div>'''
    return G.doc('#ECEEF1',INK,body,pf_ink=INK,extra=CSS)
def story():
    body=f'''<div class="bgx"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:30px;height:40px;filter:brightness(0)">
<div class="abs kick" style="left:0;right:0;text-align:center;top:92px">SILVER &amp; BLACK EDITION · BACK IN STOCK</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:135px;font-size:120px">رجعت</div>
<img class="gog" src="{GR}" style="left:260px;top:300px;width:560px">
<div class="abs" style="left:0;right:0;top:720px;display:flex;justify-content:center"><div class="inc" style="padding:14px 34px 18px;font-size:30px">السعر <b>شامل العدستين</b> الشمسية والشفافة</div></div>
<div class="abs h" style="left:0;right:0;text-align:center;top:835px;font-size:32px;font-weight:800;color:#4A4F57">واختار عدستك الشفافة</div>
<div class="card" style="left:60px;top:885px;width:460px;height:420px;padding-top:24px">
  <div class="op">CLEAR</div><img src="{CL}" style="width:290px;margin-top:12px">
  <div class="ln" style="font-size:28px;margin-top:10px">عدسة شفافة</div>
  <div class="pr" style="font-size:40px;margin-top:6px"><bdi>379</bdi> ر.ق</div></div>
<div class="card" style="right:60px;top:885px;width:460px;height:420px;padding-top:24px">
  <div class="op">ICE BLUE</div><img src="{IC}" style="width:290px;margin-top:12px">
  <div class="ln" style="font-size:28px;margin-top:10px">شفافة بانعكاس أزرق</div>
  <div class="pr" style="font-size:40px;margin-top:6px"><bdi>319</bdi> ر.ق<s style="font-size:26px"><bdi>379</bdi></s></div></div>'''
    return G.doc('#ECEEF1',INK,body,pf_ink=INK,extra=CSS)
if __name__=='__main__':
    G.STORY=False; G.shot('974-silver-2lens-post',post(),1350)
    G.STORY=True; G.shot('974-silver-2lens-story',story(),1920)
