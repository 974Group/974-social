import os,subprocess
D=os.path.dirname(os.path.abspath(__file__)); F='/home/claude/fonts'
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Nas;src:url(file://{F}/NotoNastaliqUrdu.ttf);font-weight:400 700}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:url(file://{D}/paper.jpg);position:relative;overflow:hidden;color:#720842}}
.fl{{position:absolute;width:2300px;left:-560px;top:330px;transform:rotate(-8deg);opacity:.16;mix-blend-mode:multiply;filter:blur(.6px) saturate(.9)}}
.fl2{{position:absolute;width:1700px;left:-250px;top:1150px;transform:rotate(6deg) scaleX(-1);opacity:.07;mix-blend-mode:multiply;filter:blur(2px)}}
.ar{{direction:rtl;text-align:center;position:absolute;left:0;right:0;font-family:Nas;mix-blend-mode:multiply}}
.nd{{top:580px;font-size:96px;font-weight:700;line-height:2}}
.date{{top:800px;font-size:46px;font-weight:600;color:#5a0634;line-height:2}}
.date bdi{{font-family:Nas;}}
.q{{top:940px;font-size:150px;font-weight:700;line-height:2.1}}
.by{{top:1270px;font-size:56px;font-weight:500;color:#5a0634;line-height:2}}
.dot{{position:absolute;left:50%;transform:translateX(-50%) rotate(45deg);width:14px;height:14px;background:#C9A24B}}
.logo{{position:absolute;top:1590px;left:50%;transform:translateX(-50%);width:120px;opacity:.9;mix-blend-mode:multiply}}
</style></head><body>
<img class="fl" src="file://{D}/flag.png">
<div class="ar nd">اليوم الوطني</div>
<div class="ar date"><bdi dir="ltr" style="margin-left:18px;font-family:Poppins;font-weight:600;font-size:40px">18</bdi><span>ديسمبر</span></div>
<div class="dot" style="top:945px"></div>
<div class="ar q">أنتم ذخر الوطن</div>
<div class="ar by">حمد بن خليفة</div>
<img class="logo" src="file://{D}/logo-maroon.png">
</body></html>'''
p=D+'/story2.html'; open(p,'w').write(html)
js=f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const pg=await b.newPage({{viewport:{{width:1080,height:1920}}}});await pg.goto('file://{p}');await pg.waitForTimeout(900);await pg.screenshot({{path:'{D}/974-national-day-story-v2.png'}});await b.close();}})()"
subprocess.run(['node','-e',js],check=True,env={**os.environ,'PLAYWRIGHT_BROWSERS_PATH':'/opt/pw-browsers','NODE_PATH':subprocess.check_output(['npm','root','-g']).decode().strip()})
