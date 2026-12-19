import sys, os, math
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
A='file:///home/claude/974-social/posts/2026-12/fabric-4colours/cut/dusty-rose.png'
B='file:///home/claude/974-social/posts/2026-12/fabric-4colours/cut/dusty-rose-b.png'
INK='#4A2A26'
def rosette(cx,cy,R,n=11):
    p=''
    for layer,(r,op,col) in enumerate([(R,0.55,'#E9C6BB'),(R*0.78,0.6,'#DDB0A3'),(R*0.55,0.65,'#CF9C8E')]):
        for i in range(n):
            a=360/n*i+layer*14
            p+=f'<ellipse cx="{cx}" cy="{cy-r*0.48}" rx="{r*0.2}" ry="{r*0.5}" fill="{col}" opacity="{op}" transform="rotate({a} {cx} {cy}) skewX(-8)"/>'
    return p
CSS='''.abs{position:absolute}
.bgx{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,#F4E3DC 0,#E9CFC5 50%,#D7B1A4 100%)}
.kick{font-family:Poppins;font-weight:700;letter-spacing:7px;font-size:22px;color:#9A6A60}
.h{direction:rtl;font-weight:900;line-height:1.08;color:#4A2A26}
.band{position:absolute;filter:drop-shadow(0 34px 34px rgba(74,42,38,.32))}
.chip{position:absolute;display:flex;align-items:center;gap:12px;background:#4A2A26;color:#F4E3DC;border-radius:60px;font-weight:800;direction:rtl}
.chip bdi{font-family:Poppins;font-weight:700}
.dune{position:absolute;left:0;right:0}'''
def dunes(y,h):
    return f'''<svg class="dune" style="top:{y}px" width="1080" height="{h}" viewBox="0 0 1080 {h}" preserveAspectRatio="none">
<path d="M0 {h*0.55} C 220 {h*0.15}, 420 {h*0.75}, 640 {h*0.35} S 980 {h*0.2}, 1080 {h*0.45} L1080 {h} L0 {h}Z" fill="#CFA394" opacity=".55"/>
<path d="M0 {h*0.8} C 260 {h*0.45}, 520 {h*0.95}, 760 {h*0.6} S 1000 {h*0.55}, 1080 {h*0.7} L1080 {h} L0 {h}Z" fill="#C2907F" opacity=".55"/></svg>'''
def post():
    body=f'''<div class="bgx"></div>{dunes(900,450)}<svg class="abs" style="left:0;top:0" width="1080" height="1350">{rosette(560,700,360)}</svg><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:60px;top:60px;height:42px;filter:brightness(0) saturate(100%) invert(16%) sepia(20%) saturate(1500%) hue-rotate(320deg)">
<div class="abs kick" style="right:60px;top:70px">NEW · DUSTY ROSE</div>
<div class="abs h" style="right:60px;top:125px;font-size:98px">لون الرمل..<br>بروح الورد</div>
<div class="abs h" style="right:62px;top:345px;font-size:32px;font-weight:700;color:#7A5049">سير قماش ناعم لـ Whoop 5.0 و MG</div>
<img class="band" src="{A}" style="left:230px;top:430px;width:560px">
<div class="chip" style="left:60px;top:1080px;padding:14px 32px 18px;font-size:34px"><bdi>99</bdi> ر.ق</div>
<div class="abs h" style="right:60px;top:1090px;font-size:30px;font-weight:800;color:#4A2A26">لون يمشي مع كل شي</div>'''
    return G.doc('#E9CFC5',INK,body,pf_ink=INK,extra=CSS)
def story():
    body=f'''<div class="bgx"></div>{dunes(1250,670)}<svg class="abs" style="left:0;top:0" width="1080" height="1920">{rosette(540,820,400)}</svg><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:30px;height:40px;filter:brightness(0) saturate(100%) invert(16%) sepia(20%) saturate(1500%) hue-rotate(320deg)">
<div class="abs kick" style="left:0;right:0;text-align:center;top:95px">NEW COLOUR · DUSTY ROSE</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:140px;font-size:92px">لون الرمل.. بروح الورد</div>
<img class="band" src="{A}" style="left:230px;top:300px;width:620px">
<div class="abs h" style="left:0;right:0;text-align:center;top:1030px;font-size:34px;font-weight:700;color:#7A5049">سير قماش ناعم لـ Whoop 5.0 و MG</div>
<div class="abs" style="left:0;right:0;top:1100px;display:flex;justify-content:center"><div class="chip" style="position:static;padding:14px 40px 18px;font-size:40px"><bdi>99</bdi> ر.ق</div></div>'''
    return G.doc('#E9CFC5',INK,body,pf_ink=INK,extra=CSS)
if __name__=='__main__':
    G.STORY=False; G.shot('974-dusty-rose-post',post(),1350)
    G.STORY=True; G.shot('974-dusty-rose-story',story(),1920)
