# Brown Edition Goggles, desert-epic movie-poster look (17 Dec 2026). Post 1080x1350 + story 1080x1920.
# Wide display font: Michroma (OFL), NOT the film's wordmark. Background: Higgsfield (no text), product: owner render cutout.
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
SAND='#EBD8B5'; CH='#1E140E'
CSS=f'''@font-face{{font-family:'Wide';src:url(file://{D}/Michroma-Regular.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1080px;overflow:hidden;font-family:Cairo;position:relative}}
.abs{{position:absolute}} .w{{font-family:Wide;color:{SAND};text-align:center;text-transform:uppercase}}
.grain{{background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/></filter><rect width='200' height='200' filter='url(%23n)' opacity='.5'/></svg>");mix-blend-mode:overlay;opacity:.35}}
.bill{{font-family:Wide;font-size:12px;letter-spacing:3px;line-height:1.9;color:{SAND};opacity:.78;text-align:center}}'''
def page(H,bg,bgpos,parts,pf_bottom):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{G.FONTS}{G.payfoot.css(1.0,text='#fff',label='#fff')}{CSS}
body{{height:{H}px;background:{CH}}} .pf{{bottom:{pf_bottom}px!important}}</style></head><body>
<div class="abs" style="inset:0;background:url(file://{D}/{bg}) {bgpos} no-repeat;filter:saturate(.85) contrast(1.05)"></div>
<div class="abs" style="left:0;right:0;top:0;height:{int(H*.22)}px;background:linear-gradient(180deg,rgba(20,13,9,.75),rgba(20,13,9,0))"></div>
<div class="abs" style="left:0;right:0;bottom:0;height:{int(H*.5)}px;background:linear-gradient(0deg,{CH} 22%,rgba(30,20,14,.85) 50%,rgba(30,20,14,0))"></div>
<div class="abs grain" style="inset:0"></div>
{parts}<div class="pf">{G.payfoot.html()}</div></body></html>'''
GOG='file:///home/claude/974-social/assets/brown-goggles/brown-edition-cut.png'  # owner master file, 17 Dec
def gog(top,width):
    return f'''<div class="abs" style="left:50%;top:{top+int(width*.62)}px;width:{int(width*.9)}px;height:60px;transform:translateX(-50%);background:radial-gradient(50% 50% at 50% 50%,rgba(0,0,0,.65),rgba(0,0,0,0))"></div>
<img class="abs" src="{GOG}" style="left:50%;top:{top}px;width:{width}px;transform:translateX(-50%);filter:drop-shadow(0 30px 30px rgba(0,0,0,.5)) sepia(.12)">'''
BILL='''MAGNETIC DAY &amp; NIGHT LENSES · ANTI-FOG · SAND &amp; DUST PROOF'''
def head(top):
    return f'''<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:{top}px;height:38px;opacity:.95">
<div class="abs w" style="left:0;right:0;top:{top+62}px;font-size:16px;letter-spacing:10px;opacity:.85">974 Group presents</div>'''
def title(top,size):
    return f'''<div class="abs w" style="left:0;right:0;top:{top}px;font-size:{size}px;letter-spacing:{int(size*.34)}px;padding-left:{int(size*.34)}px;line-height:1;text-shadow:0 4px 30px rgba(0,0,0,.35)">Brown</div>
<div class="abs w" style="left:0;right:0;top:{top+int(size*1.18)}px;font-size:{int(size*.26)}px;letter-spacing:{int(size*.2)}px;padding-left:{int(size*.2)}px;color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.6)">Edition</div>'''
def foot(top):
    return f'''<div class="abs w" style="left:0;right:0;top:{top+6}px;font-size:30px;letter-spacing:9px;padding-left:9px;line-height:1.1;color:#fff;text-shadow:0 2px 16px rgba(0,0,0,.5)">Made for the <span style="color:{SAND}">dunes</span></div>
<div class="abs bill" style="left:40px;right:40px;top:{top+64}px">{BILL}</div>
<div class="abs" style="left:0;right:0;top:{top+88}px;text-align:center;direction:rtl;color:#fff;font-weight:900;font-size:26px"><span style="font-family:Poppins;font-weight:900;font-size:56px;color:{SAND}"><bdi dir="ltr">319</bdi></span> ر.ق</div>'''
def post():
    p=head(36)+title(150,118)+gog(660,580)+foot(1068)
    return page(1350,'bg-post.png','center 30%/cover',p,26)
def story():
    p=head(140)+title(250,128)+gog(960,600)+foot(1392)
    return page(1920,'bg-story.png','center -230px/1210px 2150px',p,250)
if __name__=='__main__':
    G.shot('974-brown-dune-post',post(),1350)
    G.shot('974-brown-dune-story',story(),1920)
