# Whoop 5.0 / MG silicone: all 24 colours in stock (8 Dec 2026), post + story. Sales -> payfoot. Price 99.
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
C='/home/claude/974-social/posts/2026-11/whoop5-silicone-all/cut/'
MR='/home/claude/974-social/posts/2026-11/maroon-qatar/cut/p49m-50.png'
B=[('black','Black'),('black-ed','Black Edition'),('greyblack','Grey & Black'),('darkgrey','Dark Grey'),('whitegrey','White & Grey'),('creamy','Creamy'),
   ('creamyblue','Creamy & Blue'),('iceblue','Ice Blue'),('babyblue','Baby Blue'),('blue','Blue'),('drenched','Drenched Blue'),('navyyellow','Navy & Yellow'),
   ('turquoise','Turquoise'),('drenched-green','Drenched Green'),('greenarmy','Green Army'),('yellow','Yellow'),('yellownavy','Yellow & Navy'),('orange','Orange'),
   ('drenched-orange','Drenched Orange'),('scarlet','Scarlet'),('red','Red'),('pink','Pink'),('maroon','Maroon'),('splash','Splash')]
src=lambda k: MR if k=='maroon' else f'{C}{k}.png'
BG='#151214'; GO='#C9A24B'
CSS=G.CTA_CSS+'''.cell{display:flex;flex-direction:column;align-items:center;justify-content:flex-end}
.cell img{object-fit:contain;filter:drop-shadow(0 14px 14px rgba(0,0,0,.55))}
.nm{font-family:Poppins;font-weight:600;color:#BDB6BA;letter-spacing:.5px;white-space:nowrap}'''
def grid(cols,cw,ch,iw,fs):
    return ''.join(f'<div class="cell" style="width:{cw}px;height:{ch}px"><img src="file://{src(k)}" style="width:{iw}px;height:{iw}px"><div class="nm" style="font-size:{fs}px;margin-top:4px">{n}</div></div>' for k,n in B)
def head(top,big,sub):
    return f'''<div class="abs" style="left:60px;right:60px;top:{top}px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
  <div style="display:flex;align-items:center;gap:22px;direction:rtl">
    <div class="en" style="font-weight:900;font-size:{big}px;line-height:.9;color:{GO}">24</div>
    <div><div style="font-weight:900;font-size:{sub}px;line-height:1.1;color:#fff">لون سيليكون متوفر</div>
    <div class="en" style="font-weight:600;font-size:{int(sub*.45)}px;color:#BDB6BA;letter-spacing:3px">WHOOP 5.0 · MG</div></div>
  </div></div>'''
def price(top,sub=True):
    return f'''<div class="abs" style="left:60px;right:60px;top:{top}px;display:flex;align-items:center;justify-content:space-between;direction:rtl;color:#fff">
  <div><span class="en" style="font-weight:900;font-size:76px">99</span><span style="font-weight:900;font-size:30px"> ر.ق</span>
  {'<div style="font-weight:700;font-size:22px;color:#BDB6BA">كل الألوان بنفس السعر · سير فقط بدون الجهاز</div>' if sub else ''}</div>
  {G.cta('اختار لونك','#720842','#fff')}</div>'''
def post():
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(90% 60% at 50% 45%,#2A2226 0%,{BG} 70%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:60px;top:48px;height:44px">
{head(120,120,44)}
<div class="abs" style="left:30px;right:30px;top:290px;display:grid;grid-template-columns:repeat(6,170px);row-gap:6px;justify-content:center">{grid(6,170,182,150,15)}</div>
{price(1060)}'''
    return G.doc(BG,'#fff',body,pf_ink='#fff',extra=CSS)
def story():
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(90% 60% at 50% 45%,#2A2226 0%,{BG} 70%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50%;transform:translateX(-50%);top:10px;height:44px">
{head(80,130,46)}
<div class="abs" style="left:20px;right:20px;top:235px;display:grid;grid-template-columns:repeat(4,250px);row-gap:2px;justify-content:center">{grid(4,250,162,136,17)}</div>
{price(1200,False)}'''
    return G.doc(BG,'#fff',body,pf_ink='#fff',extra=CSS)
G.STORY=False; G.shot('974-w5-silicone-24-post',post())
G.STORY=True; G.shot('974-w5-silicone-24-story',story(),1920)
