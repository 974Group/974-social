# Qatar T100 Expo: announcement post + story (7 Dec) and 3 daily stories (10-12 Dec). Event, not sales -> no payfoot. Bilingual, no discounts.
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
U='/mnt/user-data/uploads/'; P=lambda k:f'file://{U}{k}-image.jpg'
I=lambda n:f'file://{D}/{n}'
C='/home/claude/974-social/posts/2026-11/full-range/cut/'
TL=D+'/t100-logo-white.png'
def lock(top,h=46,center=True):
    pos='left:50%;transform:translateX(-50%)' if center else 'left:60px'
    return f'<div class="abs" style="{pos};top:{top}px;display:flex;align-items:center;gap:26px"><img src="file://{G.LW}" style="height:{h}px"><div style="width:2px;height:{int(h*1.5)}px;background:rgba(255,255,255,.5)"></div><img src="file://{TL}" style="height:{int(h*1.7)}px"></div>'
def strip(top,h=170,files=('sun.png','w-wp.png','a-trail.png','g-fab3.png','s-run.png')):
    return f'<div class="abs" style="left:40px;right:40px;top:{top}px;height:{h}px;display:flex;justify-content:space-around;align-items:center">'+''.join(f'<img src="file://{C}{f}" style="max-height:{h}px;max-width:{int(h*1.3)}px;filter:drop-shadow(0 10px 18px rgba(0,0,0,.35))">' for f in files)+'</div>'
M='#720842'; DK='#51022D'; LT='#F4F1F2'; GO='#C9A24B'
def page(bg,body,H):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{G.FONTS}
body{{height:{H}px!important;background:{bg};color:#fff}} .en{{font-family:Poppins}} .lbl{{font-family:Poppins;font-weight:700;letter-spacing:5px}}
.pill{{display:inline-block;border-radius:40px;padding:6px 26px 10px;font-weight:800}}</style></head><body>{body}</body></html>'''
B=lambda a,e,sa=40,se=22:f'<div style="font-weight:900;font-size:{sa}px;line-height:1.15">{a}</div><div class="en" style="font-weight:600;font-size:{se}px;opacity:.85;margin-top:2px">{e}</div>'
PROD='<div style="font-weight:800;font-size:30px;direction:rtl;text-align:center">نظارات · سيور ساعات · دلاغات</div><div class="en" style="font-weight:600;font-size:20px;opacity:.85;text-align:center">Sunglasses · Smartwatch bands · Socks</div>'

def post():
    b=f'''<div class="abs" style="left:0;right:0;top:0;height:720px;background:url({I('lusail.png')}) center 40%/cover no-repeat"></div>
<div class="abs" style="left:0;right:0;top:0;height:260px;background:linear-gradient(180deg,rgba(42,6,24,.85),rgba(42,6,24,0))"></div>
<div class="abs" style="left:0;right:0;top:420px;height:302px;background:linear-gradient(180deg,rgba(81,2,45,0),{DK})"></div>
<div class="abs" style="left:0;right:0;top:720px;bottom:0;background:{DK}"></div>
{lock(40,44)}
<div class="abs" style="left:48px;right:48px;top:540px;text-align:center">
  <div class="lbl" style="font-size:20px;color:{GO}">SEE YOU AT THE EXPO</div>
  <div style="font-weight:900;font-size:76px;line-height:1.05;margin-top:8px;direction:rtl">نشوفكم في الإكسبو</div>
  <div class="en" dir="ltr" style="font-weight:800;font-size:36px;margin-top:6px">974 is joining the <span style="color:{GO}">Qatar T100 Expo</span></div>
</div>
<div class="abs" style="left:60px;right:60px;top:800px;display:flex;justify-content:space-between;text-align:center;direction:rtl">
  <div style="flex:1">{B('<bdi dir="ltr" class="en">10–12</bdi> ديسمبر','10–12 December',36,22)}</div>
  <div style="width:2px;background:rgba(255,255,255,.25)"></div>
  <div style="flex:1">{B('لوسيل بلازا','Lusail Plaza',36,22)}</div>
</div>
<div class="abs" style="left:48px;right:48px;top:990px;text-align:center">{PROD}</div>
<div class="abs" style="left:0;right:0;top:1130px;text-align:center"><span class="pill" style="background:{LT};color:{DK};font-size:24px">براند قطري · <span class="en" style="font-weight:800">A Qatari brand</span></span></div>'''
    return page(DK,b,1350)

def story():
    b=f'''<div class="abs" style="left:0;right:0;top:420px;height:640px;background:url({I('swim.png')}) 62% 60%/cover no-repeat"></div>
<div class="abs" style="left:0;right:0;top:0;height:700px;background:linear-gradient(180deg,{M} 66%,rgba(114,8,66,0))"></div>
<div class="abs" style="left:0;right:0;top:760px;height:300px;background:linear-gradient(180deg,rgba(114,8,66,0),{M})"></div>
<div class="abs" style="left:0;right:0;top:1060px;bottom:0;background:{M}"></div>
{lock(150,46)}
<div class="abs" style="left:0;right:0;top:270px;text-align:center">
  <div class="lbl" style="font-size:18px;color:{GO}">QATAR T100 EXPO · 10–12 DEC</div>
  <div style="font-weight:900;font-size:84px;line-height:1.05;margin-top:6px">موجودين في الإكسبو</div>
  <div class="en" dir="ltr" style="font-weight:800;font-size:38px;margin-top:22px">Find 974 at the <span style="color:{GO}">Expo</span></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1110px;text-align:center">
  <div style="display:flex;justify-content:center;gap:16px;direction:rtl">
    <span class="pill" style="background:{LT};color:{DK};font-size:28px"><bdi dir="ltr" class="en">10–12</bdi> ديسمبر · <span class="en">Dec</span></span>
    <span class="pill" style="background:{GO};color:{DK};font-size:28px">لوسيل بلازا · <span class="en">Lusail Plaza</span></span>
  </div>
  <div style="margin-top:34px">{PROD}</div>
  <div style="margin-top:34px"><span class="pill" style="background:{DK};color:#fff;font-size:26px">براند قطري · <span class="en" style="font-weight:800">A Qatari brand</span></span></div>
</div>'''
    return page(M,b,1920)

DAYS=[
 ('thu','الخميس','THURSDAY','10','DAY 1','<bdi dir="ltr" class="en">10:00</bdi> الصبح – <bdi dir="ltr" class="en">9:00</bdi> الليل','10 AM – 9 PM',
   [('Kick Off Run','<bdi dir="ltr">17:45</bdi>'),('Drone Show','<bdi dir="ltr">19:50</bdi>')],DK,'lusail.png'),
 ('fri','الجمعة','FRIDAY','11','DAY 2','<bdi dir="ltr" class="en">12:00</bdi> الظهر – <bdi dir="ltr" class="en">8:00</bdi> المسا','12 PM – 8 PM',
   [('Sprint Race','<bdi dir="ltr">06:45</bdi>'),('Pro Women Race','<bdi dir="ltr">12:05</bdi>')],M,'booth.jpg'),
 ('sat','السبت','SATURDAY','12','LAST DAY','<bdi dir="ltr" class="en">10:00</bdi> الصبح – <bdi dir="ltr" class="en">5:00</bdi> العصر','10 AM – 5 PM',
   [('T100','<bdi dir="ltr">07:00</bdi>'),('Men Pro Race','<bdi dir="ltr">13:05</bdi>')],'#2A0618','finish.png'),
]
def day(d):
    k,ar,en,num,tag,hrs,hrs_en,ev,bg,ph=d
    last='آخر يوم.. لا يفوتك' if k=='sat' else 'اليوم في الإكسبو'
    last_en="Last day, don't miss it" if k=='sat' else 'Today at the Expo'
    evs=''.join(f'<div style="display:flex;justify-content:space-between;padding:12px 0;border-top:1px solid rgba(255,255,255,.2)"><span class="en" style="font-weight:700;font-size:26px">{n}</span><span class="en" style="font-weight:800;font-size:26px;color:{GO}">{t}</span></div>' for n,t in ev)
    if ph=='booth.jpg': return booth_day(d,evs,last,last_en)
    b=f'''<div class="abs" style="left:0;right:0;top:0;height:860px;background:url({I(ph)}) center {'52%' if ph=='booth.jpg' else '35%'}/cover no-repeat"></div>
<div class="abs" style="left:0;right:0;top:0;height:860px;background:linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,.15) 30%,{bg} 100%)"></div>
{lock(150,40,False)}
<div class="abs" style="left:60px;right:60px;top:1180px"><div style="display:inline-block;border:2px solid rgba(255,255,255,.35);border-radius:28px;padding:22px 34px;width:100%;box-sizing:border-box;text-align:center"><div class="lbl" style="font-size:16px;color:{GO};margin-bottom:8px">AT OUR BOOTH · في البوث</div>{PROD}</div></div>
<div class="abs pill lbl" style="right:60px;top:146px;background:{GO};color:{DK};font-size:20px">{tag}</div>
<div class="abs" style="left:60px;right:60px;top:470px;direction:rtl;text-align:right">
  <div class="lbl" style="font-size:20px;color:{GO}">QATAR T100 EXPO · LUSAIL PLAZA</div>
  <div style="display:flex;align-items:flex-end;gap:24px;direction:rtl;margin-top:10px">
    <div class="en" style="font-weight:900;font-size:220px;line-height:.85">{num}</div>
    <div><div style="font-weight:900;font-size:64px;line-height:1">{ar}</div><div class="en" style="font-weight:700;font-size:28px;opacity:.85">{en} · DEC</div></div>
  </div>
  <div style="margin-top:34px;font-weight:900;font-size:48px">{last}</div>
  <div class="en" style="font-weight:600;font-size:24px;opacity:.85">{last_en}</div>
</div>
<div class="abs" style="left:60px;right:60px;top:1390px;direction:rtl">
  <div style="display:flex;justify-content:space-between;align-items:center;direction:rtl">
    <div><div style="font-weight:900;font-size:40px">{hrs}</div><div class="en" style="font-weight:600;font-size:22px;opacity:.85">Expo open {hrs_en}</div></div>
    <div style="text-align:left"><div style="font-weight:900;font-size:34px">لوسيل بلازا</div><div class="en" style="font-weight:600;font-size:22px;opacity:.85">Lusail Plaza</div></div>
  </div>
  <div style="margin-top:22px;direction:ltr">{evs}</div>
</div>'''
    return page(bg,b,1920)

def booth_day(d,evs,last,last_en):
    k,ar,en,num,tag,hrs,hrs_en,ev,bg,ph=d
    b=f'''<div class="abs" style="left:0;right:0;top:0;height:1080px;background:url({I(ph)}) center 58%/cover no-repeat"></div>
<div class="abs" style="left:0;right:0;top:0;height:1080px;background:linear-gradient(180deg,rgba(0,0,0,.45) 0%,rgba(0,0,0,0) 22%,rgba(0,0,0,0) 72%,{bg} 100%)"></div>
{lock(150,40,False)}
<div class="abs pill lbl" style="right:60px;top:146px;background:{GO};color:{DK};font-size:20px">{tag}</div>
<div class="abs" style="left:60px;right:60px;top:1040px;direction:rtl;text-align:right">
  <div class="lbl" style="font-size:20px;color:{GO}">QATAR T100 EXPO · LUSAIL PLAZA</div>
  <div style="display:flex;align-items:flex-end;justify-content:space-between;direction:rtl;margin-top:8px">
    <div style="display:flex;align-items:flex-end;gap:22px;direction:rtl">
      <div class="en" style="font-weight:900;font-size:170px;line-height:.85">{num}</div>
      <div><div style="font-weight:900;font-size:56px;line-height:1">{ar}</div><div class="en" style="font-weight:700;font-size:26px;opacity:.85">{en} · DEC</div></div>
    </div>
    <div style="text-align:left"><div style="font-weight:900;font-size:44px;line-height:1.1">تعال زورنا</div><div class="en" style="font-weight:600;font-size:22px;opacity:.85">Come see us</div></div>
  </div>
</div>
<div class="abs" style="left:60px;right:60px;top:1330px;direction:rtl">
  <div style="display:flex;justify-content:space-between;align-items:center;direction:rtl">
    <div><div style="font-weight:900;font-size:40px">{hrs}</div><div class="en" style="font-weight:600;font-size:22px;opacity:.85">Expo open {hrs_en}</div></div>
    <div style="text-align:left"><div style="font-weight:900;font-size:34px">لوسيل بلازا</div><div class="en" style="font-weight:600;font-size:22px;opacity:.85">Lusail Plaza</div></div>
  </div>
  <div style="margin-top:22px;direction:ltr">{evs}</div>
</div>
<div class="abs" style="left:60px;right:60px;top:1640px;text-align:center"><span style="font-weight:800;font-size:28px">نظارات · سيور ساعات · دلاغات</span><div class="en" style="font-weight:600;font-size:20px;opacity:.8;margin-top:4px">Sunglasses · Smartwatch bands · Socks</div></div>'''
    return page(bg,b,1920)

G.STORY=True
for d in DAYS:
    if d[0]!='sat': continue
    G.shot(f'974-t100-expo-day-{d[3]}-{d[0]}',day(d),1920)
