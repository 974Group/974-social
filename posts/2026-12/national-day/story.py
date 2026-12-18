import os,subprocess
D=os.path.dirname(os.path.abspath(__file__)); F='/home/claude/fonts'
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Ruqaa;src:url(file://{F}/ArefRuqaa-Bold.ttf)}}
@font-face{{font-family:RuqaaR;src:url(file://{F}/ArefRuqaa-Regular.ttf)}}
@font-face{{font-family:Amiri;src:url(file://{F}/Amiri-Bold.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:url(file://{D}/paper.jpg);position:relative;overflow:hidden;color:#720842}}
.logo{{position:absolute;top:1640px;left:50%;transform:translateX(-50%);width:120px;opacity:.9}}
.pole{{position:absolute;left:262px;top:330px;width:9px;height:640px;background:linear-gradient(90deg,#3d0523,#720842 45%,#4a0529);border-radius:4px}}
.pole:before{{content:'';position:absolute;top:-30px;left:-10px;width:29px;height:34px;background:#720842;clip-path:polygon(50% 0,100% 100%,0 100%)}}
.pole:after{{content:'';position:absolute;bottom:-14px;left:-26px;width:61px;height:16px;background:#5a0634;border-radius:8px 8px 3px 3px}}
.flag{{position:absolute;left:270px;top:262px;width:580px}}
.ar{{direction:rtl;text-align:center;position:absolute;left:0;right:0}}
.nd{{top:1040px;font-family:Ruqaa;font-size:92px;line-height:1}}
.date{{top:1160px;font-family:Amiri;font-size:44px;color:#5a0634}}
.q{{top:1270px;font-family:Ruqaa;font-size:178px;line-height:1.1;letter-spacing:-2px}}
.by{{top:1490px;font-family:RuqaaR;font-size:58px;color:#5a0634}}
.orn{{position:absolute;top:1235px;left:50%;transform:translateX(-50%);width:420px;height:2px;background:linear-gradient(90deg,transparent,#C9A24B,transparent)}}
</style></head><body>
<img class="logo" src="file://{D}/logo-maroon.png">
<div class="pole"></div><img class="flag" src="file://{D}/flag.png">
<div class="ar nd">اليوم الوطني</div>
<div class="ar date"><bdi dir="ltr">18</bdi> ديسمبر</div>
<div class="orn"></div>
<div class="ar q">أنتم ذخر الوطن</div>
<div class="ar by">حمد بن خليفة</div>
</body></html>'''
p=D+'/story.html'; open(p,'w').write(html)
js=f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const pg=await b.newPage({{viewport:{{width:1080,height:1920}}}});await pg.goto('file://{p}');await pg.waitForTimeout(800);await pg.screenshot({{path:'{D}/974-national-day-story.png'}});await b.close();}})()"
subprocess.run(['node','-e',js],check=True,env={**os.environ,'PLAYWRIGHT_BROWSERS_PATH':'/opt/pw-browsers','NODE_PATH':subprocess.check_output(['npm','root','-g']).decode().strip()})
