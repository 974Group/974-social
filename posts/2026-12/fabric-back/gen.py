import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
C=[('rose','Rose Pink','وردي','#F3C9C6','#D9636B'),('pistachio','Pistachio','فستقي','#CFEFDD','#3FAF86'),('berry','Berry','توتي','#E5D3F2','#A24BC9')]
CSS='''.abs{position:absolute}
.bgx{position:absolute;inset:0;background:#F6F3EF}
.kick{font-family:Poppins;font-weight:700;letter-spacing:6px;font-size:22px;color:#8B857D}
.h{direction:rtl;font-weight:900;line-height:1.05;color:#151515}
.scene{position:absolute;perspective:1400px}
.box{position:absolute;transform-style:preserve-3d;transform:rotateY(-24deg)}
.box .bf{position:absolute;left:0;top:0;box-shadow:0 0 0 1px rgba(0,0,0,.2)}
.box .bs{position:absolute;top:0;transform-origin:left center;transform:rotateY(90deg);filter:brightness(.82)}
.shadow{position:absolute;border-radius:50%;background:radial-gradient(ellipse,rgba(0,0,0,.28),transparent 70%)}
.band{position:absolute;filter:drop-shadow(0 18px 18px rgba(0,0,0,.25))}
.strip{position:absolute;left:40px;right:40px;border-radius:30px}
.en{font-family:Poppins;font-weight:700;letter-spacing:3px;font-size:22px}
.arn{direction:rtl;font-weight:900;font-size:46px;color:#151515;text-align:inherit}
.pr{direction:rtl;font-weight:900;color:#151515} .pr bdi{font-family:Poppins}
.tg{display:inline-block;border-radius:30px;padding:4px 18px 8px;font-weight:800;font-size:22px;color:#fff}'''
def box(c,x,y,w):
    h=w*2452/1066; sw=w*231/1066*1.15; w=w*0.8
    return f'''<div class="shadow" style="left:{x-10}px;top:{y+h-18}px;width:{w+sw+40}px;height:40px"></div>
<div class="scene" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><div class="box" style="width:{w}px;height:{h}px">
<img class="bf" src="file://{D}/src/box-front-{c}.png" style="width:{w}px;height:{h}px">
<img class="bs" src="file://{D}/src/box-side-{c}.png" style="left:{w}px;width:{sw}px;height:{h}px"></div></div>'''
def post():
    rows=''
    for i,(k,en,ar,bg,ac) in enumerate(C):
        y=300+i*300
        rows+=f'''<div class="strip" style="top:{y}px;height:280px;background:{bg}"></div>
{box(k,90,y+18,108)}
<img class="band" src="file://{D}/src/band-{k}.png" style="left:265px;top:{y+22}px;width:225px">
<div class="abs" style="right:80px;top:{y+50}px;text-align:right">
 <div class="en" style="color:{ac}">{en.upper()}</div>
 <div class="arn" style="margin-top:4px">{ar}</div>
 <div class="pr" style="font-size:40px;margin-top:10px"><bdi>99</bdi> ر.ق</div></div>'''
    body=f'''<div class="bgx"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:60px;top:58px;height:42px;filter:brightness(0)">
<div class="abs kick" style="right:60px;top:68px">WHOOP 5.0 · MG · FABRIC</div>
<div class="abs h" style="right:60px;top:120px;font-size:96px">رجعت.. وبعلبها</div>
<div class="abs h" style="right:62px;top:232px;font-size:32px;font-weight:700;color:#5C5750">سيور القماش اللي خلصت، رجعت مع علبة 974</div>
{rows}'''
    return G.doc('#F6F3EF','#151515',body,pf_ink='#151515',extra=CSS)
def story():
    sh=''
    for i,(k,en,ar,bg,ac) in enumerate(C):
        x=55+i*335
        sh+=f'''<div class="abs" style="left:{x}px;top:300px;width:310px;height:960px;border-radius:30px;background:{bg}"></div>
{box(k,x+70,340,150)}
<img class="band" src="file://{D}/src/band-{k}.png" style="left:{x+30}px;top:745px;width:250px">
<div class="abs" style="left:{x}px;width:310px;top:1050px;text-align:center"><div class="en" style="color:{ac}">{en.upper()}</div><div class="arn" style="font-size:40px">{ar}</div><div class="pr" style="font-size:36px;margin-top:6px"><bdi>99</bdi> ر.ق</div></div>'''
    body=f'''<div class="bgx"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:30px;height:40px;filter:brightness(0)">
<div class="abs kick" style="left:0;right:0;text-align:center;top:92px">WHOOP 5.0 · MG · FABRIC · BACK IN STOCK</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:135px;font-size:96px">رجعت.. وبعلبها</div>
{sh}'''
    return G.doc('#F6F3EF','#151515',body,pf_ink='#151515',extra=CSS)
if __name__=='__main__':
    G.STORY=False; G.shot('974-fabric-back-post',post(),1350)
    G.STORY=True; G.shot('974-fabric-back-story',story(),1920)
