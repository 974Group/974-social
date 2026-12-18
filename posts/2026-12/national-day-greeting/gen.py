import os,subprocess
D=os.path.dirname(os.path.abspath(__file__)); R='/home/claude/974-social/'
LOGO=R+'brand/logo-white/974-logo-white-transparent.png'
FONT="""@font-face{font-family:Cairo;src:url(file:///home/claude/fonts/Cairo.ttf);font-weight:200 1000}
@font-face{font-family:Poppins;src:url(file:///usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf);font-weight:700}
@font-face{font-family:Poppins;src:url(file:///usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf);font-weight:500}"""
def teeth_v(h,w,n=9,col='#fff'):   # vertical serrated hoist, teeth point right
    p=['0,0']
    for i in range(n): p+=[f'{w*0.6},{i*h/n}',f'{w},{i*h/n+h/n/2}']
    p+=[f'{w*0.6},{h}','0,'+str(h)]
    return f'<svg width="{w}" height="{h}" style="display:block"><polygon points="{" ".join(p)}" fill="{col}"/></svg>'
CSS="""*{margin:0;padding:0;box-sizing:border-box}
body{overflow:hidden;position:relative;font-family:Cairo;color:#fff;
 background:radial-gradient(ellipse at 70% 30%,#8c1556 0,#720842 45%,#4a0329 100%)}
.grain{position:absolute;inset:0;background:repeating-linear-gradient(120deg,rgba(255,255,255,.018) 0 2px,transparent 2px 9px)}
.hoist{position:absolute;top:0;left:0;opacity:.07}
.big{font-family:Poppins;font-weight:700;line-height:.8;letter-spacing:-20px;
 background:linear-gradient(170deg,#F2D98C 0%,#C9A24B 45%,#8E6A22 100%);-webkit-background-clip:text;color:transparent;
 filter:drop-shadow(0 30px 40px rgba(30,0,15,.45))}
.mon{font-family:Poppins;font-weight:700;color:#C9A24B;letter-spacing:22px}
.ar{direction:rtl;font-weight:900}
.ar b{color:#C9A24B;font-weight:900}
.sub{direction:rtl;font-weight:600;color:#F4F1F2;opacity:.8}
.line{height:2px;background:linear-gradient(90deg,transparent,#C9A24B,transparent)}"""
def shot(name,body,W,H):
    html=f'<!doctype html><html><head><meta charset="utf-8"><style>{FONT}{CSS} body{{width:{W}px;height:{H}px}}</style></head><body><div class="grain"></div>{body}</body></html>'
    p=f'{D}/{name}.html'; open(p,'w').write(html)
    js=f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const pg=await b.newPage({{viewport:{{width:{W},height:{H}}}}});await pg.goto('file://{p}');await pg.waitForTimeout(900);await pg.screenshot({{path:'{D}/{name}.png'}});await b.close();}})()"
    subprocess.run(['node','-e',js],check=True,env={**os.environ,'PLAYWRIGHT_BROWSERS_PATH':'/opt/pw-browsers','NODE_PATH':subprocess.check_output(['npm','root','-g']).decode().strip()})

# STORY
W,H=1080,1920
shot('974-national-day-story',f'''
<div class="hoist">{teeth_v(H,330)}</div>
<img src="file://{LOGO}" style="position:absolute;top:255px;left:50%;transform:translateX(-50%);width:110px">
<div class="big" style="position:absolute;top:420px;left:0;right:0;text-align:center;font-size:640px">18</div>
<div class="mon" style="position:absolute;top:1000px;left:0;right:0;text-align:center;font-size:44px;padding-left:22px">DECEMBER</div>
<div class="line" style="position:absolute;top:1100px;left:240px;right:240px"></div>
<div class="ar" style="position:absolute;top:1150px;left:0;right:0;text-align:center;font-size:104px;line-height:1.25">كل عام<br>و<b>قطر</b> بخير</div>
<div class="sub" style="position:absolute;top:1440px;left:0;right:0;text-align:center;font-size:40px">اليوم الوطني القطري</div>
''',W,H)
# POST
W,H=1080,1350
shot('974-national-day-post',f'''
<div class="hoist">{teeth_v(H,300)}</div>
<img src="file://{LOGO}" style="position:absolute;top:64px;right:70px;width:100px">
<div class="sub" style="position:absolute;top:80px;left:80px;font-size:30px;direction:ltr;font-family:Poppins;font-weight:700;color:#C9A24B;opacity:1;letter-spacing:6px">QATAR NATIONAL DAY</div>
<div class="ar" style="position:absolute;top:210px;right:70px;text-align:right;font-size:128px;line-height:1.2">كل عام<br>و<b>قطر</b> بخير</div>
<div class="sub" style="position:absolute;top:545px;right:74px;font-size:38px">اليوم الوطني القطري</div>
<div class="big" style="position:absolute;bottom:150px;left:60px;font-size:600px">18</div>
<div class="mon" style="position:absolute;bottom:205px;right:70px;font-size:40px;letter-spacing:16px">DEC</div>
<div class="line" style="position:absolute;bottom:180px;right:70px;width:230px"></div>
''',W,H)
print('ok')
