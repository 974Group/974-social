# Back-in-stock winter goggles (17 Dec 2026): Gold, Orange, Colorful, Blue + Pink Edition (owner asked to add Pink), low quantities.
# Idea: a Hamad-airport style split-flap ARRIVALS board, each goggle "LANDED" with how many seats are left.
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
MD='#51022D'; M='#720842'; Y='#FFC531'; GOLD='#C9A24B'
ROWS=[('gold','GOLD','GLD','LIMITED','#E8C24A'),('orange','ORANGE','ORG','LIMITED','#FF6A2A'),
      ('colorful','COLORFUL','CLR','LAST 5','#7CD957'),('blue','BLUE','BLU','LAST 5','#3D7BFF'),('pink','PINK','PNK','LAST 4','#FF5CA8')]
def flap(txt,n,size,col=Y):
    txt=txt.ljust(n)[:n]
    return '<span class="fl">'+''.join(f'<i style="width:{size*.72:.0f}px;height:{size*1.28:.0f}px;font-size:{size}px;color:{col}">{c if c!=" " else "&nbsp;"}</i>' for c in txt)+'</span>'
CSS=f'''@font-face{{font-family:'Mono';src:url(file://{D}/SpaceMono-Bold.ttf)}}
.fl{{display:inline-flex;gap:3px;direction:ltr}}
.fl i{{font-style:normal;font-family:Mono;display:flex;align-items:center;justify-content:center;background:linear-gradient(180deg,#1d1d1f 0 49%,#0b0b0c 51% 100%);border-radius:5px;position:relative;line-height:1;box-shadow:inset 0 -1px 0 rgba(255,255,255,.06)}}
.fl i:after{{content:'';position:absolute;left:0;right:0;top:50%;height:2px;background:#000;opacity:.85}}
.fboard{{position:absolute;background:#0E0E10;border-radius:26px;box-shadow:0 30px 60px rgba(0,0,0,.45),inset 0 0 0 2px rgba(255,255,255,.05)}}
.brow{{position:absolute;left:0;right:0;display:flex;align-items:center}}
.gog{{position:absolute;object-fit:contain;filter:drop-shadow(0 12px 14px rgba(0,0,0,.6))}}
.blab{{font-family:Mono;font-size:15px;letter-spacing:3px;color:rgba(255,255,255,.45)}}'''
def board(top,rowh,s=1.0):
    head=f'''<div class="brow" style="top:22px;padding:0 30px;justify-content:space-between"><span class="blab">GOGGLE</span><span class="blab" style="position:absolute;left:290px">FLIGHT</span><span class="blab">STATUS</span></div>'''
    rows=''
    for i,(k,name,code,left,col) in enumerate(ROWS):
        y=64+i*rowh
        rows+=f'''<div style="position:absolute;left:20px;right:20px;top:{y-6}px;height:1px;background:rgba(255,255,255,.07)"></div>
<img class="gog" src="file://{D}/src/{k}-cut.png" style="left:20px;top:{y}px;width:{int(250*s)}px;height:{rowh-12}px">
<div style="position:absolute;left:{int(290*s)}px;top:{y+8}px">{flap(name,8,int(34*s))}<div style="margin-top:8px">{flap('974-'+code,7,int(22*s),'#fff')}</div></div>
<div style="position:absolute;right:28px;top:{y+8}px;text-align:right">{flap('LANDED',6,int(26*s),'#5BE37D')}<div style="margin-top:8px">{flap(left,7,int(26*s),Y if left!='LIMITED' else '#fff')}</div></div>'''
    return f'<div class="fboard" style="left:40px;right:40px;top:{top}px;height:{64+len(ROWS)*rowh+10}px">{head}{rows}</div>'
def header(top):
    return f'''<div class="abs" style="left:56px;right:56px;top:{top}px;display:flex;justify-content:space-between;align-items:center">
  <img src="file://{G.LW}" style="height:40px">
  <div style="font-family:Mono;color:{Y};font-size:22px;letter-spacing:4px;display:flex;align-items:center;gap:12px"><svg width="34" height="34" viewBox="0 0 24 24" fill="{Y}"><path d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z"/></svg>ARRIVALS · DOH</div>
</div>'''
def title(top,sz):
    return f'''<div class="abs" style="left:56px;right:56px;top:{top}px;text-align:right;direction:rtl;color:#fff">
  <div style="font-weight:900;font-size:{sz}px;line-height:1.05">رجعت توصل.. <span style="color:{Y}">بس المقاعد قليلة</span></div>
  <div style="font-weight:700;font-size:{int(sz*.45)}px;opacity:.85;margin-top:8px">نظارات 974 الشتوية · عدستين مغناطيس للنهار والليل · ضد الضباب</div>
</div>'''
def price(top):
    return f'''<div class="abs" style="left:56px;right:56px;top:{top}px;display:flex;justify-content:space-between;align-items:center;direction:rtl;color:#fff">
  <div><span style="font-family:Poppins;font-weight:900;font-size:76px"><bdi dir="ltr">349</bdi></span><span style="font-weight:900;font-size:28px"> ر.ق للنظارة</span></div>
  {G.cta('احجز مقعدك',Y,'#1a1a1a')}
</div>'''
def post():
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(90% 70% at 50% 40%,{M},{MD} 75%)"></div><!--/bk-->
{header(40)}{title(110,54)}{board(286,136)}{price(1066)}'''
    return G.doc(MD,'#fff',body,pf_ink='#fff',extra=G.CTA_CSS+CSS)
def story():
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(90% 70% at 50% 40%,{M},{MD} 75%)"></div><!--/bk-->
{header(-130)}{title(-40,60)}{board(170,180,1.08)}{price(1170)}'''
    return G.doc(MD,'#fff',body,pf_ink='#fff',extra=G.CTA_CSS+CSS)
if __name__=='__main__':
    G.STORY=False; G.shot('974-goggles-back-post',post(),1350)
    G.STORY=True; G.shot('974-goggles-back-story',story(),1920)
