# Pink waterproof Whoop 5.0 / MG band: single-colour post + story, 9 Dec 2026. Sales -> payfoot.
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
DK='#51022D'; M='#720842'; P1='#F7C9DC'; P2='#E886AE'; PD='#C2346F'
CSS=G.CTA_CSS+'''
.ghost{font-family:Poppins;font-weight:900;color:#fff;opacity:.28;letter-spacing:-6px;line-height:.8;white-space:nowrap}
.pill{display:inline-block;background:#fff;color:%s;border-radius:40px;padding:8px 26px 12px;font-weight:800;font-size:27px;margin:6px 0;white-space:nowrap;box-shadow:0 6px 18px rgba(81,2,45,.12)}
.drop{position:absolute;border-radius:50%%;background:radial-gradient(circle at 35%% 30%%,#fff 0,rgba(255,255,255,.55) 30%%,rgba(255,255,255,.08) 70%%);}
.shadow{filter:drop-shadow(0 40px 40px rgba(81,2,45,.35))}
'''%DK
def drops(spots):
    return ''.join(f'<div class="drop" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px"></div>' for x,y,s in spots)
BG=f'<div class="abs" style="inset:0;background:linear-gradient(160deg,{P1} 0%,{P2} 100%)"></div>'
def post():
    body=f'''{BG}
<div class="abs ghost" style="left:-20px;top:430px;font-size:430px">PINK</div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:48px;top:46px;height:46px">
<div class="abs ar" style="right:48px;top:40px;color:{DK}">
  <div style="font-weight:900;font-size:82px;line-height:1.05">الوردي..<br>ولا يهمه الماي</div>
  <div style="font-weight:700;font-size:28px;margin-top:10px;opacity:.85">سير ووتر بروف لـ <span class="en">Whoop 5.0</span> و <span class="en">MG</span></div>
</div>
{drops([(90,360,46),(170,300,22),(960,620,34),(900,900,20),(120,960,28)])}
<img class="abs shadow" src="file://{D}/owner.png" style="left:330px;top:330px;width:560px">
<div class="abs ar" style="left:40px;top:430px;width:330px;text-align:right">
  <div class="pill">ضد الماي والعرق 💧</div><br>
  <div class="pill">للتمرين والبحر</div><br>
  <div class="pill">حديدة ستيل <bdi dir="ltr" class="en">974</bdi></div>
</div>
<div class="abs" style="left:48px;right:48px;top:1060px;display:flex;align-items:center;justify-content:center;gap:40px;direction:rtl;color:{DK}">
  <div style="font-weight:900;font-size:32px"><bdi dir="ltr" class="en" style="font-size:88px">109</bdi> ر.ق</div>
  {G.cta('اطلبه الحين',M,'#fff')}
</div>'''
    return G.doc(P1,DK,body,extra=CSS)
def story():
    body=f'''{BG}
<div class="abs ghost" style="left:-30px;top:560px;font-size:360px">PINK</div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:48px;top:20px;height:44px">
<div class="abs" style="left:0;right:0;top:80px;text-align:center;color:{DK};direction:rtl">
  <div style="font-weight:900;font-size:70px;line-height:1.1">بحر، شاور، تمرين..</div>
  <div style="font-weight:900;font-size:70px;line-height:1.1;color:{PD}">والسير على حاله</div>
</div>
{drops([(80,300,40),(940,330,26),(110,900,22),(900,860,44)])}
<img class="abs shadow" src="file://{D}/owner.png" style="left:200px;top:300px;width:620px">
<div class="abs" style="left:48px;right:48px;top:1030px;text-align:center;color:{DK}">
  <div class="nm" style="font-family:Poppins;font-weight:900;font-size:44px;letter-spacing:4px;color:{PD}">PINK · WATERPROOF</div>
  <div style="font-weight:700;font-size:28px;margin-top:6px;direction:rtl">لـ <span class="en">Whoop 5.0</span> و <span class="en">MG</span></div>
</div>
<div class="abs" style="left:48px;right:48px;top:1180px;display:flex;align-items:center;justify-content:center;gap:40px;direction:rtl;color:{DK}">
  <div style="font-weight:900;font-size:32px"><bdi dir="ltr" class="en" style="font-size:88px">109</bdi> ر.ق</div>
  {G.cta('اطلبه الحين',M,'#fff')}
</div>'''
    return G.doc(P1,DK,body,extra=CSS)
G.STORY=False; G.shot('974-pink-waterproof-post',post())
G.STORY=True; G.shot('974-pink-waterproof-story',story(),1920)
