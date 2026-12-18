import sys, os, random
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
NIGHT='#0A1430'; DAY='#DDEFF8'; ICE='#5DB7E8'
CL=f'file://{D}/src/clear-cut.png'; IC=f'file://{D}/src/ice-cut.png'
random.seed(18)
def stars(w,h,n,y0=0):
    return ''.join(f'<i class="s" style="left:{random.randint(10,w-10)}px;top:{y0+random.randint(10,h-10)}px;width:{(r:=random.choice([2,2,3,4]))}px;height:{r}px;opacity:{random.uniform(.35,.95):.2f}"></i>' for _ in range(n))
CSS=f'''.abs{{position:absolute}} .s{{position:absolute;border-radius:50%;background:#fff}}
.night{{position:absolute;inset:0;background:radial-gradient(ellipse at 30% 20%,#1B2B5C 0,{NIGHT} 60%,#050A1C 100%)}}
.day{{position:absolute;inset:0;background:radial-gradient(ellipse at 75% 80%,#FFFFFF 0,{DAY} 55%,#BFE0F2 100%)}}
.moon{{position:absolute;width:90px;height:90px;border-radius:50%;box-shadow:-22px 10px 0 0 #F3EBD0}}
.gog{{position:absolute;filter:drop-shadow(0 26px 30px rgba(0,0,0,.35))}}
.kick{{font-family:Poppins;font-weight:700;letter-spacing:6px;font-size:22px}}
.h{{direction:rtl;font-weight:900;line-height:1}}
.lab{{direction:rtl;font-weight:800;font-size:34px;line-height:1.25}}
.en{{font-family:Poppins;font-weight:700;letter-spacing:3px;font-size:20px;direction:ltr}}
.pr{{direction:rtl;font-weight:900;font-size:44px}} .pr bdi{{font-family:Poppins}} .pr s{{font-size:28px;opacity:.55;font-weight:600;margin-right:10px}}
.tag{{display:inline-block;border-radius:30px;padding:4px 18px 8px;font-size:24px;font-weight:800}}'''
def post():
    bk=f'''<div class="day"></div><div class="night" >{stars(1080,1350,110)}<div class="moon" style="left:110px;top:230px"></div></div><!--/bk-->'''
    body=bk+f'''
<img class="abs" src="file://{G.LW}" style="left:60px;top:60px;height:44px">
<div class="abs kick" style="right:60px;top:70px;color:#9FC9E8">BACK IN STOCK</div>
<div class="abs h" style="right:60px;top:130px;color:#fff;font-size:150px">رجعت</div>
<div class="abs h" style="right:62px;top:300px;color:#C9D7EE;font-size:40px;font-weight:700">العدسة الشفافة.. بخيارين</div>
<div class="abs en" style="right:62px;top:362px;color:#9FC9E8">SILVER &amp; BLACK EDITION</div>
<img class="gog" src="{CL}" style="left:30px;top:440px;width:470px">
<div class="abs" style="left:60px;top:770px;color:#fff;text-align:left">
  <div class="en" style="color:#9FC9E8">CLEAR</div><div class="lab" style="direction:rtl">عدسة ليلية شفافة</div>
  <div class="pr" style="text-align:left"><bdi>379</bdi> ر.ق</div></div>
<img class="gog" src="{IC}" style="right:30px;top:700px;width:500px">
<div class="abs" style="right:60px;top:1045px;color:#fff;text-align:right">
  <div class="en" style="color:#7EC3EA">CLEAR · ICE BLUE</div><div class="lab">شفافة بانعكاس أزرق</div>
  <div class="pr"><bdi>319</bdi> ر.ق<s><bdi>379</bdi></s></div></div>'''
    return G.doc(NIGHT,'#fff',body,pf_ink='#fff',extra=CSS)
def story():
    bk=f'''<div class="day"></div><div class="night" >{stars(1080,1920,150)}<div class="moon" style="left:100px;top:470px"></div></div><!--/bk-->'''
    body=bk+f'''
<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:30px;height:40px">
<div class="abs kick" style="left:0;right:0;text-align:center;top:95px;color:#9FC9E8">SILVER &amp; BLACK EDITION · CLEAR LENS</div>
<img class="gog" src="{CL}" style="left:290px;top:360px;width:480px">
<div class="abs" style="left:0;right:0;top:690px;text-align:center;color:#fff">
  <div class="lab">عدسة ليلية شفافة · <bdi style="font-family:Poppins">379</bdi> ر.ق</div></div>
<div class="abs h" style="left:0;right:0;top:140px;text-align:center;font-size:130px;color:#fff">رجعت</div><div class="abs h" style="left:0;right:0;top:300px;text-align:center;font-size:34px;font-weight:700;color:#C9D7EE">العدسة الشفافة.. بخيارين</div>
<img class="gog" src="{IC}" style="left:260px;top:820px;width:560px">
<div class="abs" style="left:0;right:0;top:1215px;text-align:center;color:#fff">
  <div class="lab">شفافة بانعكاس أزرق · <bdi style="font-family:Poppins">319</bdi> ر.ق <s style="opacity:.5;font-size:26px"><bdi style="font-family:Poppins">379</bdi></s></div></div>'''
    return G.doc(NIGHT,'#fff',body,pf_ink='#fff',extra=CSS)
if __name__=='__main__':
    G.STORY=False; G.shot('974-silver-back-post',post(),1350)
    G.STORY=True; G.shot('974-silver-back-story',story(),1920)
