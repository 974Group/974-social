import os,subprocess
D=os.path.dirname(os.path.abspath(__file__)); R='/home/claude/974-social/'
C=R+'site/maroon/cut/'; LOGO=R+'brand/logo-white/974-logo-white-transparent.png'
FONT=f"""@font-face{{font-family:Cairo;src:url(file:///home/claude/fonts/Cairo.ttf);font-weight:200 1000}}
@font-face{{font-family:Poppins;src:url(file:///usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf);font-weight:700}}
@font-face{{font-family:Poppins;src:url(file:///usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf);font-weight:500}}"""
def teeth(n,w,h,vertical=False):
    # 9-point serrated edge as svg polygon (maroon side), horizontal: teeth point down
    p=[]
    for i in range(n):
        x0=i*w/n; p+= [f'{x0},0',f'{x0+w/n/2},{h}']
    p+= [f'{w},0']
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="display:block"><polygon points="0,0 {" ".join(p)} {w},0" fill="#720842"/></svg>'
BANDS=['sil','croc','fitbit','garmin','trail']
NAMES={'sil':'Whoop','croc':'Whoop','fitbit':'Fitbit','garmin':'Whoop','trail':'Apple Watch'}
def page(W,H,body,css):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{FONT}
*{{margin:0;padding:0;box-sizing:border-box}} body{{width:{W}px;height:{H}px;overflow:hidden;background:#F4F1F2;font-family:Cairo;position:relative}}
.top{{position:absolute;left:0;right:0;top:0;background:#720842;
 background-image:radial-gradient(circle at 80% 10%,#8a1554 0,transparent 55%),repeating-linear-gradient(135deg,rgba(255,255,255,.025) 0 2px,transparent 2px 14px)}}
.ar{{direction:rtl}} bdi{{font-family:Poppins}}
.kick{{font-family:Poppins;font-weight:700;letter-spacing:6px;color:#C9A24B;font-size:22px}}
.band{{position:absolute;filter:drop-shadow(0 22px 22px rgba(81,2,45,.22))}}
.cta{{position:absolute;background:#720842;color:#fff;border-radius:60px;font-weight:800;display:flex;align-items:center;gap:14px}}
.cta i{{font-style:normal;color:#C9A24B}}
.url{{position:absolute;font-family:Poppins;font-weight:500;color:#51022D;letter-spacing:1px}}
{css}</style></head><body>{body}</body></html>'''
def shot(name,html,W,H):
    p=f'{D}/{name}.html'; open(p,'w').write(html)
    js=f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const pg=await b.newPage({{viewport:{{width:{W},height:{H}}}}});await pg.goto('file://{p}');await pg.waitForTimeout(900);await pg.screenshot({{path:'{D}/{name}.png'}});await b.close();}})()"
    subprocess.run(['node','-e',js],check=True,env={**os.environ,'PLAYWRIGHT_BROWSERS_PATH':'/opt/pw-browsers','NODE_PATH':subprocess.check_output(['npm','root','-g']).decode().strip()})

# ---------- POST 1080x1350: maroon top with serrated edge, bands on the light part ----------
W,H=1080,1350; TH=560
b='<div style="position:absolute;left:40px;right:40px;top:750px;height:360px;display:flex;justify-content:space-between;align-items:center">'+''.join(f'<img class="band" style="position:static;width:{w}px" src="file://{C}{k}.png">' for k,w in [('sil',192),('croc',196),('fitbit',176),('garmin',172),('trail',186)])+'</div>'
body=f'''<div class="top" style="height:{TH}px"></div>
<div style="position:absolute;top:{TH}px;left:0">{teeth(9,W,70)}</div>
<img src="file://{LOGO}" style="position:absolute;top:56px;left:60px;width:96px">
<div class="kick" style="position:absolute;top:70px;right:60px">NATIONAL DAY · <bdi>18.12</bdi></div>
<div class="ar" style="position:absolute;top:150px;right:60px;left:60px;color:#fff;font-weight:900;font-size:118px;line-height:1.12">لون علمنا<br><span style="color:#C9A24B">على يدك</span></div>
<div class="ar" style="position:absolute;top:455px;right:62px;color:#F4F1F2;opacity:.85;font-size:30px;font-weight:600">كل سيورنا العنابية في صفحة وحدة · كل عام وقطر بخير</div>
<div class="kick" style="position:absolute;top:690px;left:60px;color:#720842;letter-spacing:5px">THE MAROON EDIT</div>
{b}
<div class="cta ar" style="right:60px;bottom:70px;padding:18px 40px;font-size:34px">تسوّق العنابي <i>←</i></div>
<div class="url" style="left:60px;bottom:88px;font-size:24px">974group.net/pages/maroon</div>'''
shot('974-nd-maroon-post',page(W,H,body,''),W,H)

# ---------- STORY 1080x1920: light top with bands on an arc, maroon bottom block rising in teeth ----------
W,H=1080,1920; MB=1170
row=lambda items,top,gap:f'<div style="position:absolute;left:0;right:0;top:{top}px;display:flex;justify-content:center;align-items:center;gap:{gap}px">'+''.join(f'<img class="band" style="position:static;width:{w}px" src="file://{C}{k}.png">' for k,w in items)+'</div>'
b=row([('trail',265),('croc',275),('sil',270)],430,45)+row([('fitbit',230),('garmin',228)],790,110)
body=f'''<img src="file://{LOGO}" style="position:absolute;top:250px;left:50%;transform:translateX(-50%);width:110px;filter:brightness(0) saturate(100%) invert(11%) sepia(62%) saturate(5000%) hue-rotate(312deg)">
<div class="kick" style="position:absolute;top:350px;left:0;right:0;text-align:center;color:#720842">THE MAROON EDIT</div>
{b}
<div style="position:absolute;top:{MB-70}px;left:0;transform:scaleY(-1)">{teeth(9,W,70)}</div>
<div class="top" style="top:{MB}px;bottom:0"></div>
<div class="kick" style="position:absolute;top:{MB+70}px;left:0;right:0;text-align:center">QATAR NATIONAL DAY · <bdi>18 DEC</bdi></div>
<div class="ar" style="position:absolute;top:{MB+110}px;left:40px;right:40px;text-align:center;color:#fff;font-weight:900;font-size:96px;line-height:1.2">كل عام و<span style="color:#C9A24B">قطر</span> بخير</div>
<div class="ar" style="position:absolute;top:{MB+250}px;left:0;right:0;text-align:center;color:#F4F1F2;opacity:.85;font-size:34px;font-weight:600">العنابي مب بس لون.. هويّة</div>
<div class="cta ar" style="left:50%;transform:translateX(-50%);top:{MB+335}px;padding:20px 50px;font-size:38px;background:#C9A24B;color:#51022D">تسوّق العنابي <i style="color:#51022D">←</i></div>'''
shot('974-nd-maroon-story',page(W,H,body,''),W,H)
print('ok')
