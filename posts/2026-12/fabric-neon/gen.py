import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
B=[('aqua','Aqua','رايق','#3FD3E0'),('hot-pink','Hot Pink','جريء','#FF4F8B'),('lime','Lime','نشيط','#5BF07A')]
CSS='''.abs{position:absolute}
.bgx{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 55%,#1A1A24 0,#0B0B10 70%)}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:54px 54px}
.kick{font-family:Poppins;font-weight:700;letter-spacing:6px;font-size:22px;color:#9A9AAE}
.h{direction:rtl;font-weight:900;line-height:1.05;color:#fff}
.neon{font-weight:900;direction:rtl;line-height:1}
.halo{position:absolute;border-radius:50%;filter:blur(60px);opacity:.55}
.band{position:absolute;filter:drop-shadow(0 20px 26px rgba(0,0,0,.6))}
.nm{font-family:Poppins;font-weight:700;letter-spacing:3px;font-size:20px}
.pr{font-weight:900;color:#fff;direction:rtl} .pr bdi{font-family:Poppins}'''
def neon(t,c,fs): return f'<span class="neon" style="font-size:{fs}px;color:#fff;text-shadow:0 0 6px {c},0 0 18px {c},0 0 40px {c},0 0 80px {c}">{t}</span>'
def post():
    cols=''
    for i,(k,en,mood,c) in enumerate(B):
        x=40+i*340; 
        cols+=f'''<div class="halo" style="left:{x+30}px;top:640px;width:260px;height:260px;background:{c}"></div>
<div class="abs" style="left:{x}px;width:320px;top:{455}px;text-align:center">{neon(mood,c,64)}</div>
<img class="band" src="file://{D}/src/{k}.png" style="left:{x+15}px;top:560px;width:290px">
<div class="abs nm" style="left:{x}px;width:320px;top:905px;text-align:center;color:{c}">{en.upper()}</div>'''
    body=f'''<div class="bgx"></div><div class="grid"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:60px;top:60px;height:42px">
<div class="abs kick" style="right:60px;top:70px">WHOOP 5.0 · MG · FABRIC</div>
<div class="abs h" style="right:60px;top:125px;font-size:110px">اختار مودك</div>
<div class="abs h" style="right:62px;top:265px;font-size:36px;font-weight:700;color:#C9C9D6">سيور قماش بألوان تفتح النفس</div>
<div class="abs" style="right:62px;top:330px;display:flex;gap:10px">{''.join(f'<i style="width:46px;height:8px;border-radius:4px;background:{c};box-shadow:0 0 14px {c}"></i>' for *_,c in B)}</div>
{cols}
<div class="abs pr" style="left:0;right:0;text-align:center;top:975px;font-size:46px">كل لون بـ <bdi>99</bdi> ر.ق</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:1048px;font-size:28px;font-weight:700;color:#9A9AAE">اطلبه من الموقع</div>'''
    return G.doc('#0B0B10','#fff',body,pf_ink='#fff',extra=CSS)
def story():
    rows=''
    for i,(k,en,mood,c) in enumerate(B):
        y=300+i*305; left=(i%2==0)
        bx=90 if left else 610; tx='right:90px;text-align:right' if left else 'left:90px;text-align:left'
        rows+=f'''<div class="halo" style="left:{bx+20}px;top:{y+40}px;width:260px;height:240px;background:{c}"></div>
<img class="band" src="file://{D}/src/{k}.png" style="left:{bx}px;top:{y}px;width:265px">
<div class="abs" style="{tx};top:{y+70}px;width:440px">{neon(mood,c,96)}<div class="nm" style="color:{c};margin-top:26px;direction:ltr;text-align:{'right' if left else 'left'}">{en.upper()}</div></div>'''
    body=f'''<div class="bgx"></div><div class="grid"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:30px;height:40px">
<div class="abs kick" style="left:0;right:0;text-align:center;top:95px">WHOOP 5.0 · MG · FABRIC</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:140px;font-size:104px">اختار مودك</div>
{rows}
<div class="abs pr" style="left:0;right:0;text-align:center;top:1255px;font-size:44px">كل لون بـ <bdi>99</bdi> ر.ق</div>'''
    return G.doc('#0B0B10','#fff',body,pf_ink='#fff',extra=CSS)
if __name__=='__main__':
    G.STORY=False; G.shot('974-fabric-mood-post',post(),1350)
    G.STORY=True; G.shot('974-fabric-mood-story',story(),1920)
