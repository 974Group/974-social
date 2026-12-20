# Daily plan 20 Dec 2026: 4 posts + 4 stories + interactive story image.
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
R='/home/claude/974-social/'
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
FT=R+'posts/2026-11/ig-ads-best-sellers/fitbit-trim/'
NY=R+'products/fitbit-air-nylon-v2/'
CQ=R+'products/garmin-cirqa-magnetic/src/'
WC=R+'posts/2026-12/who-cares/cut/'
SH='filter:drop-shadow(0 16px 16px rgba(20,20,20,.22))'
def lw(): return f'<img class="abs" src="file://{G.LW}" style="left:48px;top:46px;height:46px">'
def lb(): return f'<img class="abs" src="file://{G.LB}" style="left:48px;top:46px;height:46px">'
def kick(t,c): return f'<div class="abs en" style="right:48px;top:58px;font-weight:700;font-size:16px;letter-spacing:5px;color:{c}">{t}</div>'
def price(v,ink,pre='',cta='اطلبه الحين',cbg=None,cfg='#fff',top=1090):
    return f'''<div class="abs" style="right:48px;left:48px;top:{top}px;display:flex;align-items:center;justify-content:space-between;direction:rtl;color:{ink}">
<div style="font-weight:900;font-size:32px">{pre}<span class="en" style="font-size:84px">{v}</span> ر.ق</div>{G.cta(cta,cbg or ink,cfg)}</div>'''

# ---------- 1. Fitbit fabric: «لون لكل يوم» ----------
FIT=[('black-L','Black'),('navy','Navy'),('blue','Blue'),('fog','Fog'),('olive','Olive green'),('lime','Lime green'),('beige','Beige'),('blush','Blush Pink'),('pinky-red','Pinky Red'),('purple','Purple')]
DAYS=['الأحد','الاثنين','الثلاثاء','الأربعاء','الخميس','الجمعة','السبت']
WEEK=['lime','blush','navy','fog','pinky-red','olive','black-L']
def fit_post():
    cells=''.join(f'<div class="d"><img src="file://{FT}{c}.png"><b>{d}</b></div>' for c,d in zip(WEEK,DAYS))
    body=f'''<div class="abs" style="inset:0;background:linear-gradient(180deg,#F6F3EE 0%,#E9E4DC 100%)"></div><!--/bk-->
{lb()}{kick('FITBIT AIR · FABRIC','#6B5E4E')}
<div class="abs ar" style="left:48px;right:48px;top:120px;color:#22201C">
<div style="font-weight:900;font-size:104px;line-height:1.05">لون لكل يوم</div>
<div style="font-weight:700;font-size:30px;opacity:.75;margin-top:10px">سيور قماش لـ <span class="en">Fitbit Air</span> · خفيفة وتتنفّس · تتسكر باللزقة</div></div>
<div class="abs" style="left:40px;right:40px;top:370px;display:flex;flex-wrap:wrap;flex-direction:row-reverse;justify-content:center;row-gap:10px;column-gap:20px">{cells}</div>
<div class="abs ar" style="left:48px;right:48px;top:1020px;text-align:center;font-weight:800;font-size:28px;color:#22201C;opacity:.8">غيّر لونك على مزاجك · سير فقط بدون الجهاز</div>
{price(74,'#22201C',pre='من ')}'''
    ex=G.CTA_CSS+'.d{display:flex;flex-direction:column;align-items:center;width:225px}.d img{height:270px;width:225px;object-fit:contain;'+SH+'}.d b{font-size:26px;font-weight:800;color:#22201C;margin-top:2px}'
    return G.doc('#EFEBE4','#22201C',body,extra=ex)
def fit_story():
    cells=''.join(f'<div class="c"><img src="file://{FT}{c}.png"><i class="en">{n}</i></div>' for c,n in FIT)
    body=f'''<div class="abs" style="inset:0;background:#22201C"></div><!--/bk-->
{lw()}{kick('FITBIT AIR · FABRIC','#CFC6B8')}
<div class="abs ar" style="left:48px;right:48px;top:110px;text-align:center;color:#fff">
<div style="font-weight:900;font-size:84px;line-height:1.1">أي لون يعجبك؟</div></div>
<div class="abs" style="left:40px;right:40px;top:270px;display:grid;grid-template-columns:repeat(5,1fr);row-gap:22px;justify-items:center">{cells}</div>
<div class="abs ar" style="left:60px;right:60px;top:1000px;background:#F6F3EE;border-radius:34px;padding:22px 30px 28px;text-align:center;color:#22201C">
<div style="font-weight:900;font-size:46px;line-height:1.2">رد بكلمة لون 💬</div>
<div style="font-weight:700;font-size:30px;opacity:.8">ونرسل لك الصور في الخاص · من <span class="en">74</span> ر.ق</div></div>'''
    ex='.c{display:flex;flex-direction:column;align-items:center}.c img{height:300px;width:190px;object-fit:contain}.c i{font-style:normal;font-weight:700;font-size:16px;letter-spacing:1.5px;color:#CFC6B8;margin-top:6px;text-transform:uppercase}'
    return G.doc('#22201C','#fff',body,pf_ink='#fff',extra=ex)

# ---------- 2. Fitbit Air nylon: «الكل يسأل عنه» ----------
NYC=[('deep-black','Deep Black'),('deep-sea-blue','Deep Sea Blue'),('royal-blue','Royal Blue'),('army-green','Army Green'),('light-plum','Light Plum'),('seashell','Seashell'),('starlight','Starlight'),('ice-mint','Ice Mint'),('phantom-silver','Phantom Silver')]
def ny_post():
    hero=''.join(f'<img src="file://{NY}{k}-cut.png" style="height:430px;{SH};margin:0 -20px">' for k in ['army-green','deep-sea-blue','seashell'])
    OC='/home/claude/974-social/posts/2026-12/fitbit-nylon/cut/'
    row=''.join(f'<div class="s"><img src="file://{p}"></div>' for p in [NY+'deep-black-cut.png',NY+'royal-blue-cut.png',OC+'plum.png',NY+'starlight-cut.png',OC+'ice-mint.png',OC+'silver.png'])
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(90% 60% at 50% 45%,#FFE9D2 0%,#F4C9A0 70%,#E9B283 100%)"></div><!--/bk-->
{lb()}<div class="abs" style="right:48px;top:44px;background:#2A1A10;color:#fff;border-radius:30px;padding:4px 22px 8px;font-weight:900;font-size:26px">الأكثر طلب هالأسبوع 🔥</div>
<div class="abs ar" style="left:48px;right:48px;top:120px;color:#2A1A10">
<div style="font-weight:900;font-size:96px;line-height:1.05">الكل يسأل عنه</div>
<div style="font-weight:700;font-size:30px;opacity:.8;margin-top:8px">سير نايلون لـ <span class="en">Fitbit Air</span> · منسوج يتنفّس · يتسكر باللزقة</div></div>
<div class="abs" style="left:0;right:0;top:350px;display:flex;justify-content:center">{hero}</div>
<div class="abs" style="left:40px;right:40px;top:800px;display:flex;justify-content:center;gap:4px">{row}</div>
<div class="abs ar" style="left:48px;right:48px;top:1010px;text-align:center;font-weight:800;font-size:28px;color:#2A1A10;opacity:.8"><span class="en">9</span> ألوان · يناسب كل المقاسات</div>
{price(79,'#2A1A10',cta='اختار لونك')}'''
    ex=G.CTA_CSS+'.s{width:160px;height:190px;display:flex;align-items:center;justify-content:center}.s img{max-height:190px;max-width:160px;'+SH+'}'
    return G.doc('#F4C9A0','#2A1A10',body,extra=ex)
def ny_story():
    ph=NY+'deep-sea-blue.jpg'
    body=f'''<div class="abs" style="inset:0;background:url(file://{ph}) 92% 62%/330% no-repeat"></div>
<div class="abs" style="left:0;right:0;bottom:0;height:1250px;background:linear-gradient(180deg,rgba(10,20,40,0) 0%,rgba(10,20,40,.92) 35%,#0A1428 100%)"></div><!--/bk-->
{lw()}
<div class="abs" style="right:48px;top:44px;background:#fff;color:#0A1428;border-radius:30px;padding:4px 22px 8px;font-weight:900;font-size:28px">جديد في الموقع ✨</div>
<div class="abs ar" style="left:48px;right:48px;top:760px;color:#fff">
<div style="font-weight:900;font-size:80px;line-height:1.1">قرّب.. وشوف النسيج</div>
<div style="font-weight:700;font-size:32px;opacity:.85;margin-top:10px">نايلون منسوج لـ <span class="en">Fitbit Air</span> · خفيف ويتنفّس</div>
<div style="font-weight:700;font-size:30px;opacity:.85">اللون: <span class="en">Deep Sea Blue</span> · و<span class="en">8</span> ألوان ثانية</div></div>
{price(79,'#fff',cta='اطلبه من 974group.net',cbg='#fff',cfg='#0A1428',top=1060)}'''
    return G.doc('#0A1428','#fff',body,pf_ink='#fff',extra=G.CTA_CSS)

# ---------- 3. CIRQA magnetic: story price card (reel built separately) ----------
CQC=[('black','Black'),('white','White'),('starlight','Beige'),('grey','Grey'),('dark-blue','Navy'),('wine-red','Maroon'),('pink','Pink'),('orange','Orange'),('lime','Lime'),('army-green','Army Green')]
def cq_story():
    cells=''.join(f'<div class="c"><img src="file://{CQ}{k}-cut.png"><i class="en">{n}</i></div>' for k,n in CQC)
    body=f'''<div class="abs" style="inset:0;background:#0F1115"></div><!--/bk-->
{lw()}{kick('GARMIN CIRQA · MAGNETIC','#9AA3B5')}
<div class="abs ar" style="left:48px;right:48px;top:110px;text-align:center;color:#fff">
<div style="font-weight:900;font-size:44px;opacity:.85">سيليكون مطفي · يتسكر بالمغناطيس 🧲</div>
<div style="direction:rtl;margin-top:6px"><span class="en" style="font-weight:900;font-size:230px;line-height:1;color:#C9A24B">99</span><span style="font-weight:900;font-size:56px"> ر.ق</span></div>
<div style="font-weight:800;font-size:34px">لأي لون من <span class="en">10</span> ألوان</div></div>
<div class="abs" style="left:30px;right:30px;top:560px;display:grid;grid-template-columns:repeat(5,1fr);row-gap:18px;justify-items:center">{cells}</div>
<div class="abs" style="left:0;right:0;top:1150px;text-align:center">{G.cta('اطلبه من 974group.net','#C9A24B','#0F1115')}</div>'''
    ex=G.CTA_CSS+'.c{display:flex;flex-direction:column;align-items:center}.c img{width:200px;height:250px;object-fit:contain}.c i{font-style:normal;font-weight:700;font-size:16px;letter-spacing:1.5px;color:#9AA3B5;text-transform:uppercase}'
    return G.doc('#0F1115','#fff',body,pf_ink='#fff',extra=ex)

# ---------- 4. Who Cares ----------
def wc_post():
    imgs=[('black',-14,60,430),('navy',-4,300,470),('white-blue',6,560,430)]
    hero=''.join(f'<img class="abs" src="file://{WC}{k}.png" style="left:{x}px;top:{t}px;width:420px;transform:rotate({r}deg);{SH}">' for k,r,x,t in imgs)
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(100% 70% at 50% 55%,#2A2622 0%,#141210 100%)"></div><!--/bk-->
{lw()}{kick('WHO CARES · WHOOP','#C9A24B')}
<div class="abs ar" style="left:48px;right:48px;top:120px;color:#fff">
<div style="font-weight:900;font-size:90px;line-height:1.08">متأخر؟ <span style="color:#C9A24B">عادي..</span></div>
<div style="font-weight:800;font-size:34px;opacity:.9;margin-top:6px">سيرك يقولها عنك: <span class="en" style="font-style:italic;font-weight:700">Who cares, I'm already late</span></div></div>
<div class="abs" style="left:0;right:0;top:0;height:1000px">{hero}</div>
<div class="abs ar" style="left:48px;right:48px;top:1000px;color:#fff;font-weight:700;font-size:28px;opacity:.8">قماش ناعم لـ <span class="en">Whoop 5.0</span> و <span class="en">MG</span> · طباعة <span class="en">3D</span> · سير فقط بدون الجهاز</div>
{price(159,'#fff',cta='اطلبه الحين',cbg='#C9A24B',cfg='#141210',top=1080)}'''
    return G.doc('#141210','#fff',body,pf_ink='#fff',extra=G.CTA_CSS)
def wc_story():
    body=f'''<div class="abs" style="inset:0;background:#141210"></div>
<div class="abs" style="left:-260px;top:150px;width:1500px;height:1700px;background:url(file://{WC}black.png) 0 0/1500px auto no-repeat"></div>
<div class="abs" style="left:0;right:0;top:1150px;bottom:0;background:linear-gradient(180deg,rgba(20,18,16,0) 0%,#141210 35%)"></div><!--/bk-->
{lw()}
<div class="abs ar" style="left:48px;right:48px;top:110px;color:#fff">
<div style="font-weight:900;font-size:62px;line-height:1.1">التفاصيل <span style="color:#C9A24B">بارزة</span></div></div>
<div class="abs ar" style="left:48px;right:48px;top:960px;color:#fff">
<div style="font-weight:800;font-size:34px;opacity:.9">طباعة <span class="en">3D</span> على قماش ناعم لـ <span class="en">Whoop</span></div>
<div style="font-weight:800;font-size:30px;opacity:.75"><span class="en">Black · Navy · White–Blue · Pink–White</span></div></div>
{price(159,'#fff',cta='اطلبه من 974group.net',cbg='#C9A24B',cfg='#141210',top=1080)}'''
    return G.doc('#141210','#fff',body,pf_ink='#fff',extra=G.CTA_CSS)

# ---------- Interactive 20:00: poll background ----------
def poll():
    body=f'''<div class="abs" style="left:0;top:0;width:540px;height:1920px;background:#DCEFA8"></div>
<div class="abs" style="left:540px;top:0;width:540px;height:1920px;background:#F7D4D2"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:50%;transform:translateX(-50%);top:40px;height:44px">
<div class="abs ar" style="left:0;right:0;top:110px;text-align:center;color:#22201C;font-weight:900;font-size:78px">أي لون تختار؟</div>
<img class="abs" src="file://{FT}lime.png" style="left:95px;top:250px;height:600px;{SH}">
<img class="abs" src="file://{FT}blush.png" style="left:635px;top:250px;height:600px;{SH}">
<div class="abs en" style="left:0;width:540px;top:870px;text-align:center;font-weight:900;font-size:38px;color:#3A4A10">LIME GREEN</div>
<div class="abs en" style="left:540px;width:540px;top:870px;text-align:center;font-weight:900;font-size:38px;color:#7A2A30">BLUSH PINK</div>'''
    return G.doc('#fff','#22201C',body,extra='.pf{display:none}')

if __name__=='__main__':
    F={'fit':(fit_post,fit_story),'ny':(ny_post,ny_story),'cq':(None,cq_story),'wc':(wc_post,wc_story),'poll':(None,poll)}
    for k in (sys.argv[1:] or F):
        p,s=F[k]
        if p: G.STORY=False; G.shot(f'974-20dec-{k}-post',p())
        G.STORY=True; G.shot(f'974-20dec-{k}-story',s(),1920)
