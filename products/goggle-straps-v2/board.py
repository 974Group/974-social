import os,subprocess
D=os.path.dirname(os.path.abspath(__file__))
ROWS=[('grey','Grey','الرصاصي',[('g1','Dune Lines','خطوط كثبان رملية بدرجات الرصاصي، ناعمة ومب مزحومة'),('g2','Silver Line','نفس الخطوط المتدرجة الحالية + خط فضي عاكس بالنص يلمع بالليل'),('g3','Checker Fade','مربعات سباق تتلاشى من عند الشعار للنص')]),
      ('black','Black','الأسود',[('b1','Ghost 974','شعار 974 مكرر بلون أسود لامع ما يبين إلا مع الضو + حواف فضية عاكسة'),('b2','Zigzag','خط أبيض رفيع مسنن يمشي على طول السير'),('b3','Static','خطوط رمادية متقطعة مثل تشويش الشاشة')]),
      ('red','Red','الأحمر',[('r1','Heat Fade','أحمر يتدرج لبرتقالي عند الأطراف، نفس ألوان العدسة'),('r2','Pit Lane','خطوط مايلة أبيض وأسود جنب الشعار مثل حلبات السباق'),('r3','Halftone','نقاط داكنة تتلاشى من الأطراف للنص')])]
rows=''
for k,en,ar,opts in ROWS:
    cards=''.join(f'''<div class="op"><div class="hd"><b>{i+1}</b> {n}</div><img class="st" src="file://{D}/strap_{c}.png"><div class="ar">{d}</div></div>''' for i,(c,n,d) in enumerate(opts))
    rows+=f'''<div class="row"><div class="gog"><img src="file://{D}/{k}_700.jpg"><div class="lbl">{en} · {ar}</div></div><div class="ops">{cards}</div></div>'''
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Cairo;src:url(file:///home/claude/fonts/Cairo.ttf);font-weight:200 1000}}
@font-face{{font-family:Poppins;src:url(file:///usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf);font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{width:2000px;background:#F2F0EE;font-family:Cairo;padding:56px}}
h1{{direction:rtl;color:#720842;font-weight:900;font-size:56px}}
.sub{{direction:rtl;color:#51022D;font-size:24px;opacity:.8;margin-top:4px}}
.row{{display:flex;gap:30px;background:#fff;border-radius:26px;padding:24px;margin-top:30px;align-items:center}}
.gog{{width:380px;flex:none;text-align:center}} .gog img{{width:360px;height:360px;object-fit:contain}}
.lbl{{font-family:Poppins;font-weight:700;font-size:22px;color:#333}}
.ops{{flex:1;display:flex;flex-direction:column;gap:22px}}
.hd{{font-family:Poppins;font-weight:700;font-size:22px;color:#111;margin-bottom:6px}} .hd b{{color:#720842;margin-right:6px}}
.st{{width:100%;display:block;border-radius:6px;box-shadow:0 6px 14px rgba(0,0,0,.12)}}
.ar{{direction:rtl;text-align:right;color:#555;font-size:20px;margin-top:6px}}
</style></head><body>
<h1>سترابات النظارات: <bdi dir="ltr" style="font-family:Poppins">3</bdi> أفكار لكل لون</h1>
<div class="sub">نفس الألوان (رصاصي، أسود، أحمر) ونفس شعار 974 على الطرف، بس كل ستراب فيه لمسة تعطيه حياة</div>
{rows}</body></html>'''
p=D+'/board.html'; open(p,'w').write(html)
js=f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const pg=await b.newPage({{viewport:{{width:2000,height:1200}}}});await pg.goto('file://{p}');await pg.waitForTimeout(900);await pg.screenshot({{path:'{D}/974-goggle-straps-9-ideas.png',fullPage:true}});await b.close();}})()"
subprocess.run(['node','-e',js],check=True,env={**os.environ,'PLAYWRIGHT_BROWSERS_PATH':'/opt/pw-browsers','NODE_PATH':subprocess.check_output(['npm','root','-g']).decode().strip()})
from PIL import Image; Image.open(D+'/974-goggle-straps-9-ideas.png').convert('RGB').save(D+'/974-goggle-straps-9-ideas.jpg',quality=90)
