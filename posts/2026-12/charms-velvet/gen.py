# Whoop Enamel charms, second wave (12 Dec): black "jewellery display" look, photos fade into black (no cutouts). 69 QAR, 17 designs.
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
P='/home/claude/974-social/products/enamel-charms/'
F={n.split('-',1)[1][:-4]:P+n for n in os.listdir(P) if n[0].isdigit() and not n.startswith('00')}
BK='#0B0508'; GOLD='#C9A24B'; M='#720842'
CSS=G.CTA_CSS+f'''
.cx{{position:absolute;border-radius:50%;overflow:hidden;-webkit-mask-image:radial-gradient(circle at 50% 50%,#000 34%,transparent 60%);mask-image:radial-gradient(circle at 50% 50%,#000 34%,transparent 60%)}}
.cx img{{width:100%;height:100%;object-fit:cover;transform:scale(1.6)}}
.cxr{{position:absolute;border:1.5px solid rgba(201,162,75,.45);border-radius:50%}}
.cxn{{position:absolute;font-family:Poppins;font-weight:600;font-size:20px;letter-spacing:3px;color:{GOLD};text-transform:uppercase;text-align:center}}
'''
def ch(k,x,y,s,label=True,ring=True):
    r=f'<div class="cxr" style="left:{x+s*.12}px;top:{y+s*.12}px;width:{s*.76}px;height:{s*.76}px"></div>' if ring else ''
    n=f'<div class="cxn" style="left:{x-40}px;width:{s+80}px;top:{y+s*.86}px">{k.replace("-"," ")}</div>' if label else ''
    return f'{r}<div class="cx" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px"><img src="file://{F[k]}"></div>{n}'
def price(top,cta='اختار تشارمك'):
    return f'''<div class="abs" style="left:60px;right:60px;top:{top}px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
<div style="color:#fff;font-weight:800;font-size:28px"><bdi dir="ltr" class="en" style="font-size:84px;color:{GOLD}">69</bdi> ر.ق للحبة</div>{G.cta(cta,GOLD,BK)}</div>'''
def post():
    b=f'''<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 55%,#2A0C1A 0%,{BK} 62%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:60px;top:58px;height:44px">
<div class="abs en" style="right:60px;top:66px;font-weight:600;font-size:18px;letter-spacing:6px;color:{GOLD}">THE CHARM EDIT</div>
<div class="abs" style="left:0;right:0;top:140px;text-align:center;color:#fff;direction:rtl">
 <div style="font-weight:900;font-size:76px;line-height:1.1">كل تشارم.. <span style="color:{GOLD}">له قصة</span></div>
 <div style="font-weight:600;font-size:28px;opacity:.8;margin-top:8px"><bdi dir="ltr" class="en">17</bdi> تصميم لسير <span class="en">Whoop</span> · تركبه بثواني</div>
</div>
{ch('pink-car',335,330,410)}
{ch('matcha-cup',40,470,300)}{ch('cherry',740,470,300)}
{ch('padel',150,790,230,True,False)}{ch('horse',425,820,230,True,False)}{ch('sun',700,790,230,True,False)}
{price(1095)}'''
    return G.doc(BK,'#fff',b,extra=CSS)
def story():
    keys=['padel','tennis-ball','ladybug','airplane','bitcoin','snowflake','pink-flower','football']
    items=''; pts=[]
    for i,k in enumerate(keys):
        col=i%2; row=i//2; s=270; x=150+col*420; y=410+row*235
        items+=ch(k,x,y,s,label=False,ring=False); pts.append((x+s/2,y+s/2))
    path=' '.join(f'{"M" if i==0 else "L"}{px:.0f},{py:.0f}' for i,(px,py) in enumerate(pts))
    b=f'''<div class="abs" style="inset:0;background:linear-gradient(180deg,{BK} 0%,#22091A 55%,{BK} 100%)"></div>
<svg class="abs" style="left:0;top:0" width="1080" height="1920"><path d="{path}" fill="none" stroke="{GOLD}" stroke-width="2" stroke-dasharray="2 10" stroke-linecap="round" opacity=".7"/></svg>
{items}<!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:60px;top:-170px;height:44px">
<div class="abs" style="left:0;right:0;top:-80px;text-align:center;color:#fff;direction:rtl">
 <div class="en" style="font-weight:600;font-size:20px;letter-spacing:8px;color:{GOLD}">WHOOP ENAMEL CHARMS</div>
 <div style="font-weight:900;font-size:76px;line-height:1.15;margin-top:12px">علّقه.. وغيّره <span style="color:{GOLD}">متى ما تبي</span></div>
 <div style="font-weight:600;font-size:26px;opacity:.8;margin-top:6px"><bdi dir="ltr" class="en">17</bdi> تصميم · لسير <span class="en">Whoop</span></div>
</div>
{price(1215,'اطلبه الحين')}'''
    return G.doc(BK,'#fff',b,extra=CSS)
G.STORY=False; G.shot('974-charms-edit-post',post())
G.STORY=True; G.shot('974-charms-edit-story',story(),1920)
