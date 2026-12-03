# New bands added 3 Dec 2026: post + story for each group.
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); C=D+'/cut/'
G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
P='/home/claude/974-social/products/'
from PIL import Image as _I
def hh(f):
    w,h=_I.open(f).size; return h/w
def img(f,style): return f'<img class="abs" src="file://{f}" style="{style}">'
def eb(t,col,side='right'): return f'<div class="abs en" style="{side}:48px;top:58px;font-weight:700;font-size:16px;letter-spacing:5px;color:{col}">{t}</div>'

# 1) Glow
def glow(story):
    s='-2' if story else ''
    b1=C+('black-glow-2.png' if story else 'black-glow-whoop5-fabric-1.png'); b2=C+('red-glow-2.png' if story else 'red-glow-whoop5-fabric-1.png')
    if not story:
        hero=f'''<div class="abs" style="left:120px;top:360px;width:840px;height:560px;background:radial-gradient(closest-side,rgba(255,255,255,.16),rgba(255,255,255,0));filter:blur(10px)"></div>
{img(b1,'left:70px;top:390px;width:440px;filter:drop-shadow(0 0 30px rgba(255,255,255,.18)) drop-shadow(0 30px 30px rgba(0,0,0,.6))')}
{img(b2,'left:560px;top:390px;width:440px;filter:drop-shadow(0 0 30px rgba(255,60,60,.25)) drop-shadow(0 30px 30px rgba(0,0,0,.6))')}
'''
    else:
        hero=f'''<div class="abs" style="left:200px;top:330px;width:680px;height:620px;background:radial-gradient(closest-side,rgba(255,255,255,.16),rgba(255,255,255,0));filter:blur(10px)"></div>
{img(b1,'left:50px;top:310px;width:450px;filter:drop-shadow(0 0 30px rgba(255,255,255,.18)) drop-shadow(0 30px 30px rgba(0,0,0,.6))')}
{img(b2,'left:580px;top:420px;width:450px;filter:drop-shadow(0 0 30px rgba(255,60,60,.25)) drop-shadow(0 30px 30px rgba(0,0,0,.6))')}'''
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(120% 70% at 50% 45%,#1B1D24 0%,#0B0C10 70%)"></div>
<div class="abs" style="inset:0;opacity:.25;background-image:radial-gradient(rgba(255,255,255,.5) 1px,transparent 1.3px);background-size:9px 9px"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:48px;top:46px;height:46px">
{eb('GLOW IN THE DARK','#C9C9D0')}
<div class="abs ar" style="left:48px;right:48px;top:{125 if not story else 120}px;color:#fff">
  <div style="font-weight:900;font-size:78px;line-height:1.08">سير <span style="color:#fff;text-shadow:0 0 22px rgba(255,255,255,.75)">يولّع</span> في الظلام</div>
  <div style="font-weight:700;font-size:28px;opacity:.78;margin-top:8px">طباعة رصاصية تلمع بالليل · قماش لـ <span class="en">Whoop 5.0</span> و <span class="en">MG</span></div>
</div>
{hero}
<div class="abs ar" style="right:48px;left:48px;top:{940 if not story else 980}px;display:flex;gap:12px;direction:rtl">
  <span class="tg">تبين في الظلام</span><span class="tg">ماسك ستيل عليه <span class="en">974</span></span><span class="tg">سير فقط بدون الجهاز</span>
</div>
<div class="abs" style="right:48px;left:48px;top:{1030 if not story else 1075}px;display:flex;align-items:center;justify-content:space-between;direction:rtl;color:#fff">
  <div style="font-weight:900;font-size:30px"><span class="en" style="font-size:80px;font-weight:900">99</span> ر.ق</div>
  {G.cta('اطلبه الحين','#fff','#0B0C10')}
</div>'''
    ex=G.CTA_CSS+'.tg{border:1.5px solid rgba(255,255,255,.35);border-radius:30px;padding:4px 18px 7px;font-weight:800;font-size:22px;color:#fff} .nm{font-weight:700;font-size:16px;letter-spacing:6px;color:#9A9AA6}'
    return G.doc('#0B0C10','#fff',body,pf_ink='#fff',extra=ex)

# 2) Aqua / Hot pink / Lime
def trio(story):
    cols=[('aqua','Aqua','#2EC9B8'),('hot-pink','Hot pink','#F0508F'),('lime','Lime','#7DDB2E')]
    if not story:
        row=''.join(f'<div class="c"><div class="blob" style="background:{h}"></div><img src="file://{C}{k}.png"><i class="en">{n}</i></div>' for k,n,h in cols)
        hero=f'<div class="abs" style="left:30px;right:30px;top:420px;display:flex;justify-content:space-between">{row}</div>'
    else:
        hero=''.join(f'''<div class="abs" style="left:{x+15}px;top:{y+20}px;width:300px;height:300px;border-radius:50%;background:{h};opacity:.22"></div>
{img(C+k+'-2.png',f'left:{x}px;top:{y}px;width:330px;filter:drop-shadow(0 22px 22px rgba(40,10,30,.25))')}
<div class="abs en" style="left:{x}px;width:330px;top:{y+int(330*hh(C+k+'-2.png'))+14}px;text-align:center;font-weight:700;font-size:16px;letter-spacing:5px;color:#51022D;text-transform:uppercase">{n}</div>''' for (k,n,h),(x,y) in zip(cols,[(30,360),(375,450),(720,540)]))
    body=f'''<div class="abs" style="inset:0;background:#F4F1F2"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:48px;top:46px;height:46px">
{eb('NEW · WHOOP 5.0 & MG','#720842')}
<div class="abs ar" style="left:48px;right:48px;top:125px;color:#2A0618">
  <div style="font-weight:900;font-size:80px;line-height:1.08">3 ألوان جديدة..<br><span style="color:#720842">كلها تلفت</span></div>
  <div style="font-weight:700;font-size:28px;opacity:.75;margin-top:8px">سيور قماش لـ <span class="en">Whoop 5.0</span> و <span class="en">MG</span> · ماسك ستيل عليه <span class="en">974</span></div>
</div>
{hero}
<div class="abs" style="right:48px;left:48px;top:{1080 if not story else 1090}px;display:flex;align-items:center;justify-content:space-between;direction:rtl;color:#2A0618">
  <div style="font-weight:900;font-size:34px">نزلت الحين على الموقع</div>
  {G.cta('اختار لونك','#720842','#fff')}
</div>'''
    ex=G.CTA_CSS+'''.c{width:330px;position:relative;display:flex;flex-direction:column;align-items:center}
.c .blob{position:absolute;top:40px;width:300px;height:300px;border-radius:50%;opacity:.22}
.c img{position:relative;width:320px;filter:drop-shadow(0 22px 22px rgba(40,10,30,.25))}
.c i{font-style:normal;font-weight:700;font-size:16px;letter-spacing:5px;text-transform:uppercase;color:#51022D;margin-top:22px}'''
    return G.doc('#F4F1F2','#2A0618',body,extra=ex)

# 3) Fitbit fabric new colours (light bg, bigger bands, white stands out)
def fitbit(story):
    cols=[('white','White'),('cream','Cream'),('indigo','Indigo'),('plum','Burgundy')]
    SH='filter:drop-shadow(0 26px 24px rgba(28,31,85,.28)) drop-shadow(0 4px 6px rgba(28,31,85,.18))'
    def band(k,n,x,y,w,hero=False):
        h=int(w*hh(C+f'fb-{k}.png'))
        d=int(min(w*1.12,h*0.95)); spot=f'<div class="abs" style="left:{x+w//2-d//2}px;top:{y+h//2-d//2}px;width:{d}px;height:{d}px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#4A4FA6 0%,#2B2F7E 70%);box-shadow:0 30px 60px rgba(28,31,85,.35)"></div>' if False else ''
        return spot+img(C+f'fb-{k}.png',f'left:{x}px;top:{y}px;width:{w}px;{SH}')+f'<div class="abs en nm" style="left:{x}px;width:{w}px;top:{y+h+8}px">{n}</div>'
    if not story:
        pos=[(730,300,290),(400,300,290),(730,760,240),(400,760,240)]
        pos=[(740,280,275),(400,280,275),(740,735,275),(400,735,275)]
        pos=[(x,y,w) for x,y,w in pos]
        hero=''.join(band(k,n,x,y,w,hero=(k=='white')) for (k,n),(x,y,w) in zip(cols,pos))
        side=f'''<div class="abs" style="left:48px;top:470px;width:330px;color:#1C1F55;direction:rtl;text-align:center">
  <div class="en" style="font-weight:900;font-size:170px;line-height:1;letter-spacing:-5px">74</div>
  <div style="font-weight:900;font-size:40px;margin-top:-4px">ريال بس</div>
  <div style="font-weight:700;font-size:24px;opacity:.7;margin-top:14px">سير فقط بدون الجهاز</div>
  <div style="margin-top:30px">{G.cta('اختار لونك','#1C1F55','#fff')}</div></div>'''
        bottom=''
    else:
        hero=band('white','White',320,285,440,hero=True)+''.join(band(k,n,x,870,210) for (k,n),x in zip(cols[1:],[790,435,80]))
        side=''
        bottom=f'''<div class="abs" style="right:48px;left:48px;top:1185px;display:flex;align-items:center;justify-content:space-between;direction:rtl;color:#1C1F55">
  <div style="font-weight:900;font-size:30px"><span class="en" style="font-size:76px">74</span> ر.ق</div>
  {G.cta('اختار لونك','#1C1F55','#fff')}</div>'''
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(120% 80% at 60% 35%,#F7F7FC 0%,#E6E8F5 55%,#D6D9EE 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:48px;top:46px;height:46px">
{eb('FITBIT AIR · FABRIC','#3A3F8F')}
<div class="abs ar" style="left:48px;right:48px;top:125px;color:#1C1F55">
  <div style="font-weight:900;font-size:72px;line-height:1.1">4 ألوان جديدة لـ <span class="en">Fitbit Air</span></div>
  <div style="font-weight:700;font-size:28px;opacity:.72;margin-top:8px">قماش ناعم · يتنفّس · خفيف على اليد</div>
</div>
{hero}{side}{bottom}'''
    ex=G.CTA_CSS+'.nm{text-align:center;font-weight:700;font-size:15px;letter-spacing:5px;text-transform:uppercase;color:#3A3F8F}'
    return G.doc('#E6E8F5','#1C1F55',body,extra=ex)

# 4) Mesh
def mesh(story):
    cols=[('silver','Silver'),('black','Black'),('gold','Gold'),('rose-gold','Rose gold')]
    if not story:
        row=''.join(f'<div class="m"><img src="file://{C}mesh-{k}.png"><i class="en">{n}</i></div>' for k,n in cols)
        hero=f'<div class="abs" style="left:24px;right:24px;top:440px;display:flex;justify-content:space-between">{row}</div>'
    else:
        hero=''.join(f'''{img(C+f'mesh-{k}-mg.png',f'left:{x}px;top:{y}px;width:440px;filter:drop-shadow(0 26px 26px rgba(0,0,0,.55))')}
<div class="abs en" style="left:{x}px;width:440px;top:{y+470}px;text-align:center;font-weight:700;font-size:15px;letter-spacing:5px;color:#C9A24B;text-transform:uppercase">{n}</div>''' for (k,n),(x,y) in zip(cols,[(70,320),(570,320),(70,840-170),(570,840-170)])) if False else \
        ''.join(f'''{img(C+f'mesh-{k}-mg.png',f'left:{x}px;top:{y}px;width:{w}px;filter:drop-shadow(0 26px 26px rgba(0,0,0,.55))')}''' for (k,n),(x,y,w) in zip(cols,[(200,300,310),(570,300,310),(200,665,310),(570,665,310)]))
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(110% 70% at 50% 40%,#2A2622 0%,#121110 70%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:48px;top:46px;height:46px">
{eb('MESH · LASER ENGRAVED','#C9A24B')}
<div class="abs ar" style="left:48px;right:48px;top:125px;color:#fff">
  <div style="font-weight:900;font-size:78px;line-height:1.08">ستيل.. <span style="color:#C9A24B">وعليه توقيعنا</span></div>
  <div style="font-weight:700;font-size:28px;opacity:.78;margin-top:8px">سير ميش لـ <span class="en">Whoop 5.0</span> و <span class="en">MG</span> · شعار <span class="en">974</span> محفور ليزر</div>
</div>
{hero}
<div class="abs ar" style="right:48px;left:48px;top:960px;display:{'none' if story else 'flex'};gap:12px;direction:rtl">
  <span class="tg">فضي</span><span class="tg">أسود</span><span class="tg">ذهبي</span><span class="tg">روز قولد</span>
</div>
<div class="abs" style="right:48px;left:48px;top:{1045 if not story else 1075}px;display:flex;align-items:center;justify-content:space-between;direction:rtl;color:#fff">
  <div style="font-weight:900;font-size:30px">من <span class="en" style="font-size:78px;color:#C9A24B">279</span> ر.ق</div>
  {G.cta('اطلبه الحين','#C9A24B','#121110')}
</div>'''
    ex=G.CTA_CSS+'''.m{width:255px;display:flex;flex-direction:column;align-items:center}.m img{width:250px;filter:drop-shadow(0 24px 24px rgba(0,0,0,.55))}
.m i{font-style:normal;font-weight:700;font-size:14px;letter-spacing:4px;text-transform:uppercase;color:#C9A24B;margin-top:26px}
.tg{border:1.5px solid rgba(201,162,75,.6);border-radius:30px;padding:4px 20px 7px;font-weight:800;font-size:22px;color:#fff}'''
    return G.doc('#121110','#fff',body,pf_ink='#fff',extra=ex)

if __name__=='__main__':
    F={'glow':glow,'trio':trio,'fitbit':fitbit,'mesh':mesh}
    for k in (sys.argv[1:] or F):
        G.STORY=False; G.shot(f'974-new-{k}-post',F[k](False))
        G.STORY=True; G.shot(f'974-new-{k}-story',F[k](True),1920)
