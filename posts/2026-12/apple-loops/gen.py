# Apple Watch loops — new colours (PI 20261110), 3 posts, 3 Dec 2026.
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); C=D+'/cut/'; G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
SH='filter:drop-shadow(0 22px 22px rgba(0,0,0,.28))'
def cell(f,name,w,col):
    return f'<div style="display:flex;flex-direction:column;align-items:center"><img src="file://{C}{f}.png" style="width:{w}px;{SH}"><div class="en nm" style="color:{col}">{name}</div></div>'
def head(ink,acc,eb,t1,t2,sub,logo):
    return f'''<img class="abs" src="file://{logo}" style="left:48px;top:46px;height:46px">
<div class="abs en" style="right:48px;top:58px;font-weight:700;font-size:16px;letter-spacing:5px;color:{acc}">{eb}</div>
<div class="abs ar" style="left:48px;right:48px;top:118px;color:{ink}">
  <div style="font-weight:900;font-size:70px;line-height:1.08">{t1} <span style="color:{acc}">{t2}</span></div>
  <div style="font-weight:700;font-size:26px;opacity:.78;margin-top:8px">{sub}</div></div>'''
def foot(ink,price,was,ctabg,ctaink,top=1085):
    return f'''<div class="abs" style="right:48px;left:48px;top:{top}px;display:flex;align-items:center;justify-content:space-between;direction:rtl;color:{ink}">
  <div style="font-weight:900;font-size:30px"><span class="en" style="font-size:80px">{price}</span> ر.ق <s class="en" style="font-size:30px;opacity:.5;margin-right:8px">{was}</s></div>
  {G.cta('اختار لونك',ctabg,ctaink)}</div>'''
EX=G.CTA_CSS+'.nm{font-weight:700;font-size:15px;letter-spacing:4px;text-transform:uppercase;margin-top:12px}'

def alpine():
    ink='#3B2A1A'; acc='#9A5B2E'
    g=''.join(cell(f'alpine-{k}',n,300,acc) for k,n in [('light-blue','Light blue'),('burgundy','Burgundy'),('desert','Desert'),('dark-olive','Dark olive')])
    body=f'''<div class="abs" style="inset:0;background:linear-gradient(165deg,#F6EEE2 0%,#EAD9BF 60%,#DCC29C 100%)"></div><!--/bk-->
{head(ink,acc,'ALPINE LOOP · NEW','ألوان Alpine','الجديدة','4 ألوان · ماسك ستيل أو أسود · مقاس 44/45/46/49mm',G.LB)}
<div class="abs" style="left:150px;right:150px;top:285px;display:grid;grid-template-columns:1fr 1fr;row-gap:22px;justify-items:center">{g}</div>
{foot(ink,'79','99','#3B2A1A','#fff',1105)}'''
    return G.doc('#EAD9BF',ink,body,extra=EX)

def ocean():
    ink='#fff'; acc='#9FD3DE'
    def pair(c,cn,x,y,lx):
        return f'''<div class="abs" style="left:{x}px;top:{y}px;display:flex;gap:20px">{cell(f'ocean-{c}-nat','Steel',300,acc)}{cell(f'ocean-{c}-blk','Black',300,acc)}</div>
<div class="abs ar" style="left:{lx}px;top:{y+130}px;width:330px;color:#fff;text-align:center"><div style="font-weight:900;font-size:44px">{cn}</div><div class="en" style="font-weight:700;font-size:15px;letter-spacing:4px;color:{acc};margin-top:4px">STEEL / BLACK BUCKLE</div></div>'''
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(120% 80% at 50% 20%,#2F4A55 0%,#16252C 60%,#0D171C 100%)"></div><!--/bk-->
{head(ink,acc,'OCEAN LOOP · NEW','<bdi dir="ltr">Ocean</bdi> شفاف..','بلونين جديدة','أسود شفاف ورمادي شفاف · ماسك ستيل أو أسود · اسبح فيه',G.LW)}
{pair('grey','رمادي شفاف',420,280,48)}
{pair('black','أسود شفاف',40,660,700)}
{foot(ink,'59','79','#9FD3DE','#0D171C',1085)}'''
    ex=EX+'.tg{border:1.5px solid rgba(159,211,222,.5);border-radius:30px;padding:4px 18px 7px;font-weight:800;font-size:22px;color:#fff}'
    return G.doc('#16252C',ink,body,pf_ink='#fff',extra=ex)

def trail():
    ink='#2A0618'; acc='#720842'
    cols=[('charcoal','Black charcoal'),('burgundy','Burgundy'),('sand','Sand')]
    def row(sfx): return ''.join(f'<img src="file://{C}trail-{k}-{sfx}.png" style="width:290px;{SH}">' for k,n in cols)
    names=''.join(f'<div class="en nm" style="color:{acc};width:290px;text-align:center">{n}</div>' for k,n in cols)
    body=f'''<div class="abs" style="inset:0;background:#F4F1F2"></div>
<div class="abs" style="left:0;right:0;top:300px;height:380px;background:#EADCE3"></div><!--/bk-->
{head(ink,acc,'TRAIL LOOP · NEW','<bdi dir="ltr">Trail Loop</bdi> بـ','<bdi dir="ltr">3</bdi> ألوان جديدة','موصل ستيل أو أسود · مقاس 44/45/46/49mm',G.LB)}
<div class="abs ar" style="right:48px;top:300px;font-weight:800;font-size:20px;color:{acc}">موصل ستيل</div>
<div class="abs" style="left:40px;right:40px;top:330px;display:flex;justify-content:space-between">{row('nat')}</div>
<div class="abs ar" style="right:48px;top:690px;font-weight:800;font-size:20px;color:{acc}">موصل أسود</div>
<div class="abs" style="left:40px;right:40px;top:720px;display:flex;justify-content:space-between">{row('blk')}</div>
<div class="abs" style="left:40px;right:40px;top:1060px;display:flex;justify-content:space-between">{names}</div>
{foot(ink,'79','99','#720842','#fff',1110)}'''
    return G.doc('#F4F1F2',ink,body,extra=EX)

if __name__=='__main__' and not os.environ.get('STORIES'):
    F={'alpine':alpine,'ocean':ocean,'trail':trail}
    for k in ([a for a in sys.argv[1:] if a!='stories'] or ([] if 'stories' in sys.argv else F)):
        G.STORY=False; G.shot(f'974-apple-{k}-post',F[k]())

# ---- stories (different layouts from the posts)
def hh(f):
    from PIL import Image; w,h=Image.open(C+f+'.png').size; return h/w
def pimg(f,x,y,w,label,col):
    h=int(w*hh(f))
    return f'<img class="abs" src="file://{C}{f}.png" style="left:{x}px;top:{y}px;width:{w}px;{SH}"><div class="abs en nm" style="left:{x}px;top:{y+h}px;width:{w}px;text-align:center;color:{col}">{label}</div>'
def alpine_s():
    ink='#3B2A1A'; acc='#9A5B2E'
    hero=pimg('alpine-light-blue',310,270,460,'Light blue',acc)
    small=''.join(pimg(f'alpine-{k}',x,845,230,n,acc) for (k,n),x in zip([('burgundy','Burgundy'),('desert','Desert'),('dark-olive','Dark olive')],[805,425,45]))
    body=f'''<div class="abs" style="inset:0;background:linear-gradient(165deg,#F6EEE2 0%,#EAD9BF 60%,#DCC29C 100%)"></div><!--/bk-->
{head(ink,acc,'ALPINE LOOP · NEW','ألوان Alpine','الجديدة','4 ألوان · ماسك ستيل أو أسود · مقاس 44/45/46/49mm',G.LB)}
{hero}{small}{foot(ink,'79','99','#3B2A1A','#fff',1165)}'''
    return G.doc('#EAD9BF',ink,body,extra=EX)
def ocean_s():
    ink='#fff'; acc='#9FD3DE'
    g=''
    for (c,cn),y in zip([('black','أسود شفاف'),('grey','رمادي شفاف')],[290,720]):
        g+=f'<div class="abs ar" style="right:48px;top:{y-10}px;font-weight:900;font-size:34px;color:#fff">{cn}</div>'
        g+=pimg(f'ocean-{c}-nat',170,y+40,320,'Steel buckle',acc)+pimg(f'ocean-{c}-blk',590,y+40,320,'Black buckle',acc)
    body=f'''<div class="abs" style="inset:0;background:linear-gradient(180deg,#2F4A55 0%,#16252C 55%,#0D171C 100%)"></div><!--/bk-->
{head(ink,acc,'OCEAN LOOP · NEW','<bdi dir="ltr">Ocean</bdi> شفاف..','بلونين جديدة','ماسك ستيل أو أسود · اسبح فيه · <span class="en">44/45/46/49mm</span>',G.LW)}
{g}{foot(ink,'59','79','#9FD3DE','#0D171C',1165)}'''
    return G.doc('#16252C',ink,body,pf_ink='#fff',extra=EX)
def trail_s():
    ink='#2A0618'; acc='#720842'
    cas=''.join(pimg(f'trail-{k}-nat',x,y,300,n,acc) for (k,n),(x,y) in zip([('sand','Sand'),('burgundy','Burgundy'),('charcoal','Black charcoal')],[(740,300),(390,500),(40,700)]))
    body=f'''<div class="abs" style="inset:0;background:linear-gradient(200deg,#F4F1F2 0%,#EADCE3 100%)"></div>
<div class="abs en" style="right:-20px;top:calc(var(--o) + 760px);font-weight:900;font-size:250px;line-height:.85;color:rgba(114,8,66,.07);text-align:right">TRAIL</div><!--/bk-->
{head(ink,acc,'TRAIL LOOP · NEW','<bdi dir="ltr">Trail Loop</bdi> بـ','<bdi dir="ltr">3</bdi> ألوان جديدة','كل لون بموصل ستيل أو أسود · مقاس 44/45/46/49mm',G.LB)}
{cas}{foot(ink,'79','99','#720842','#fff',1165)}'''
    return G.doc('#F4F1F2',ink,body,extra=EX)
if __name__=='__main__' and 'stories' in sys.argv:
    for k,f in {'alpine':alpine_s,'ocean':ocean_s,'trail':trail_s}.items():
        G.STORY=True; G.shot(f'974-apple-{k}-story',f(),1920)

# ---------- stories: flat straps, inverted palettes ----------
def straps(items,h,gap,ink,acc,top=300):
    cells=''.join(f'<div style="display:flex;flex-direction:column;align-items:center"><img src="file://{C}s-{k}.png" style="height:{h}px;filter:drop-shadow(0 18px 18px rgba(0,0,0,.30))"><div class="en nm" style="color:{acc};text-align:center;line-height:1.5">{n}</div></div>' for k,n in items)
    return f'<div class="abs" style="left:30px;right:30px;top:{top}px;display:flex;justify-content:center;gap:{gap}px;direction:ltr">{cells}</div>'
def alpine_s():
    ink='#F6EEE2'; acc='#DCC29C'
    body=f'''<div class="abs" style="inset:0;background:linear-gradient(170deg,#4A3624 0%,#2E2116 60%,#1E150D 100%)"></div><!--/bk-->
{head(ink,acc,'ALPINE LOOP · NEW','ألوان','<bdi dir="ltr">Alpine</bdi> الجديدة','4 ألوان · ماسك ستيل أو أسود',G.LW)}
{straps([('alpine-light-blue','Light<br>blue'),('alpine-burgundy','Burgundy'),('alpine-desert','Desert'),('alpine-dark-olive','Dark<br>olive')],720,70,ink,acc)}
{foot(ink,'79','99','#DCC29C','#1E150D',1170)}'''
    return G.doc('#2E2116',ink,body,pf_ink='#fff',extra=EX)
def ocean_s():
    ink='#0F2A33'; acc='#2B6F80'
    body=f'''<div class="abs" style="inset:0;background:linear-gradient(175deg,#EAF6F8 0%,#CFE9EE 55%,#A9D6DF 100%)"></div><!--/bk-->
{head(ink,acc,'OCEAN LOOP · NEW','<bdi dir="ltr">Ocean</bdi> شفاف..','اسبح فيه','لونين جديدة · ماسك ستيل أو أسود',G.LB)}
<div class="abs ar" style="left:48px;width:470px;top:300px;text-align:center;font-weight:900;font-size:36px;color:{ink}">أسود شفاف</div>
<div class="abs ar" style="right:48px;width:470px;top:300px;text-align:center;font-weight:900;font-size:36px;color:{ink}">رمادي شفاف</div>
{straps([('ocean-black-blk','Black'),('ocean-black-nat','Steel'),('ocean-grey-blk','Black'),('ocean-grey-nat','Steel')],700,55,ink,acc,370)}
{foot(ink,'59','79','#0F2A33','#fff',1170)}'''
    return G.doc('#CFE9EE',ink,body,extra=EX)
def trail_s():
    ink='#F4F1F2'; acc='#E7B9CF'
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(120% 80% at 50% 25%,#7A0D48 0%,#51022D 60%,#33011C 100%)"></div><!--/bk-->
{head(ink,acc,'TRAIL LOOP · NEW','<bdi dir="ltr">Trail Loop</bdi> بـ','<bdi dir="ltr">3</bdi> ألوان جديدة','موصل ستيل أو أسود',G.LW)}
<div class="abs en" style="left:30px;right:30px;top:300px;display:flex;justify-content:center;gap:40px;direction:ltr;color:#fff;font-weight:700;font-size:15px;letter-spacing:4px">
 <div style="width:280px;text-align:center">BLACK CHARCOAL</div><div style="width:280px;text-align:center">BURGUNDY</div><div style="width:280px;text-align:center">SAND</div></div>
{straps([('trail-charcoal-blk','Black'),('trail-charcoal-nat','Steel'),('trail-burgundy-blk','Black'),('trail-burgundy-nat','Steel'),('trail-sand-blk','Black'),('trail-sand-nat','Steel')],640,26,ink,acc,345)}
{foot(ink,'79','99','#F4F1F2','#51022D',1170)}'''
    return G.doc('#51022D',ink,body,pf_ink='#fff',extra=EX)
if __name__=='__main__' and os.environ.get('STORIES'):
    for k,f in {'alpine':alpine_s,'ocean':ocean_s,'trail':trail_s}.items():
        G.STORY=True; G.shot(f'974-apple-{k}-story',f(),1920)
