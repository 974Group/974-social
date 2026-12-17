# 17 Dec 2026. Movie-trend posters (no film logos/fonts/characters):
#  green  - Green Edition Goggles (owner render; was DUKHAN by mistake) in a doomsday-blockbuster look. Display font Anton (OFL), chrome-green.
#  duo    - "DUNESDAY": Brown Edition goggles + Green Edition goggles together (the day both films release). Michroma + Anton.
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
BROWN='file:///home/claude/974-social/assets/brown-goggles/brown-edition-cut.png'
GREEN='file:///home/claude/974-social/assets/green-goggles/green-edition-cut.png'  # owner render, Green Edition Goggles
SAND='#EBD8B5'; MINT='#3FD8A6'
CSS=f'''@font-face{{font-family:'Wide';src:url(file://{D}/../brown-dune/Michroma-Regular.ttf)}}
@font-face{{font-family:'Anton';src:url(file://{D}/Anton-Regular.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1080px;overflow:hidden;font-family:Cairo;position:relative}}
.abs{{position:absolute}} .w{{font-family:Wide;text-align:center;text-transform:uppercase}}
.chrome{{font-family:Anton;text-align:center;text-transform:uppercase;background:linear-gradient(180deg,#ffffff 0%,#d9f7ec 38%,#7fe9c6 52%,#1f8f6e 62%,#c9fbe9 80%,#ffffff 100%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 0 18px rgba(63,216,166,.55)) drop-shadow(0 6px 0 rgba(0,0,0,.6))}}
.grain{{background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/></filter><rect width='200' height='200' filter='url(%23n)' opacity='.5'/></svg>");mix-blend-mode:overlay;opacity:.3}}
.bill{{font-family:Wide;text-transform:uppercase;font-size:12px;letter-spacing:3px;line-height:1.9;text-align:center}}'''
def page(H,bg,bgpos,parts,pf_bottom,base):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{G.FONTS}{G.payfoot.css(1.0,text='#fff',label='#fff')}{CSS}
body{{height:{H}px;background:{base}}} .pf{{bottom:{pf_bottom}px!important}}</style></head><body>
<div class="abs" style="inset:0;background:url(file://{D}/{bg}) {bgpos} no-repeat"></div>
<div class="abs" style="left:0;right:0;top:0;height:{int(H*.2)}px;background:linear-gradient(180deg,rgba(5,12,10,.8),rgba(5,12,10,0))"></div>
<div class="abs" style="left:0;right:0;bottom:0;height:{int(H*.5)}px;background:linear-gradient(0deg,{base} 22%,{base}d9 50%,{base}00)"></div>
<div class="abs grain" style="inset:0"></div>
{parts}<div class="pf">{G.payfoot.html()}</div></body></html>'''
def img(src,left,top,width,rot=0,glow='rgba(0,0,0,.55)'):
    return f'<img class="abs" src="{src}" style="left:{left}px;top:{top}px;width:{width}px;transform:rotate({rot}deg);filter:drop-shadow(0 28px 28px {glow})">'
def head(top,col):
    return f'''<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:{top}px;height:38px;opacity:.95">
<div class="abs w" style="left:0;right:0;top:{top+62}px;font-size:16px;letter-spacing:10px;color:{col};opacity:.9">974 Group presents</div>'''
def price(top,col,txt='319'):
    return f'<div class="abs" style="left:0;right:0;top:{top}px;text-align:center;direction:rtl;color:#fff;font-weight:900;font-size:26px"><span style="font-family:Poppins;font-weight:900;font-size:56px;color:{col}"><bdi dir="ltr">{txt}</bdi></span> ر.ق</div>'

# ---------- green: Green Edition Goggles, doomsday look ----------
def green_parts(t0,ttl,gtop,gw,ftop):
    return (head(t0,'#d9f7ec')+
f'''<div class="abs chrome" style="left:0;right:0;top:{ttl}px;font-size:210px;letter-spacing:8px;line-height:1">Green</div>
<div class="abs w" style="left:0;right:0;top:{ttl+222}px;font-size:30px;letter-spacing:16px;padding-left:16px;color:#fff;text-shadow:0 2px 6px rgba(0,0,0,.9),0 0 22px rgba(0,0,0,.8)">Edition</div>'''+
img(GREEN,(1080-gw)//2,gtop,gw,-4,'rgba(63,216,166,.30)')+
f'''<div class="abs w" style="left:0;right:0;top:{ftop}px;font-size:22px;letter-spacing:6px;padding-left:6px;color:#fff;text-shadow:0 0 16px rgba(63,216,166,.7)">Mirror by day · <span style="color:{MINT}">Clear by night</span></div>
<div class="abs bill" style="left:40px;right:40px;top:{ftop+60}px;color:#cdeee2;opacity:.8">Magnetic day &amp; night lenses · Anti-fog · Sand &amp; dust proof</div>'''+
price(ftop+84,MINT))
def green_post(): return page(1350,'bg-green-post.png','center 20%/cover',green_parts(36,150,610,600,1072),26,'#07140F')
def green_story(): return page(1920,'bg-green-story.png','center top/cover',green_parts(140,250,920,640,1412),250,'#07140F')

# ---------- duo: DUNESDAY ----------
def duo_parts(t0,ttl,gtop,ftop,bw,gw,story=False):
    return (head(t0,'#fff')+
f'''<div class="abs" style="left:0;right:0;top:{ttl}px;text-align:center;line-height:1;font-size:{150 if story else 138}px;filter:drop-shadow(0 6px 24px rgba(0,0,0,.55))"><span class="w" style="color:{SAND};letter-spacing:6px">Dunes</span><span class="chrome" style="letter-spacing:4px;font-size:1.12em">day</span></div>
<div class="abs w" style="left:0;right:0;top:{ttl+(190 if story else 172)}px;font-size:18px;letter-spacing:10px;padding-left:10px;color:#fff">Two worlds · One day · <bdi dir="ltr">18.12.2026</bdi></div>'''+
img(BROWN,24,gtop,bw,-6)+img(GREEN,1080-gw-24,gtop+30,gw,5,'rgba(63,216,166,.35)')+
f'''<div class="abs w" style="left:0;right:0;top:{ftop}px;font-size:26px;letter-spacing:7px;padding-left:7px;color:#fff"><span style="color:{SAND}">Brown Edition</span> &nbsp;×&nbsp; <span style="color:{MINT}">Green Edition</span></div>
<div class="abs bill" style="left:40px;right:40px;top:{ftop+56}px;color:#fff;opacity:.75">Pick your side · Two goggles · Magnetic day &amp; night lenses</div>'''+
price(ftop+86,'#fff','319').replace(' ر.ق</div>',' ر.ق <span style="font-weight:700;font-size:22px;opacity:.85">للحبة</span></div>'))
def duo_post(): return page(1350,'bg-duo-post.png','center 25%/cover',duo_parts(36,150,640,1068,500,490),26,'#120E0B')
def duo_story(): return page(1920,'bg-duo-story.png','center top/cover',duo_parts(140,250,1010,1392,470,460,True),250,'#120E0B')

if __name__=='__main__':
    which=sys.argv[1:] or ['green','duo']
    if 'green' in which:
        G.shot('974-green-doomsday-post',green_post(),1350); G.shot('974-green-doomsday-story',green_story(),1920)
    if 'duo' in which:
        G.shot('974-dunesday-post',duo_post(),1350); G.shot('974-dunesday-story',duo_story(),1920)
