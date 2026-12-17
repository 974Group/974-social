# Concept board for the 974 MINI goggles (8 colourways), same spirit as the winter-masks board.
import os, subprocess, sys
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__))
C=[('onyx','Onyx','Black × Smoke mirror','أسود كامل وعدسة دخانية','الأسود رقم 1 عندنا: 245 ماسك أسود و90 نظارة Summer سودا'),
   ('lusail','Lusail Grey','Grey × Gunmetal mirror','رمادي، سير رصاصي وفضي مقسوم بخط ذهبي و LUSAIL كبيرة','الرمادي اللون الثاني: Summer رمادي 82 · LUSAIL أكثر نظارة شمسية'),
   ('dune','Dune Sadu','Brown × Bronze','بني وعدسة برونزية، سير بنقشة السدو','Brown Edition 71 حبة · الماسك البني 60'),
   ('maroon','Qatar Maroon','White × Maroon mirror','فريم أبيض وعدسة عنابي عاكسة، سير بحافة العلم','العنابي أكثر لون ينباع: 394 سير سيليكون عنابي'),
   ('pearl','Pearl','White × Ice-blue mirror','أبيض وعدسة آيس بلو','الأبيض: 153 ماسك · Ice blue سيليكون 161'),
   ('sealine','Sealine','Navy × Blue mirror','كحلي وعدسة زرقا، سير أسهم سبورت','ماسك Navy 52 و Baby blue 53'),
   ('rose','Rose Dune','Pink × Rose-gold','وردي وعدسة روز وخطوط متشققة','وردي: ماسك 49 · Fitbit Blush Pink 78'),
   ('night','Night Ride','Black × Clear-smoke','أسود وعدسة فاتحة لليل وشريط عاكس','الناس تبي عدسة لليل: MX Clear 104 · Photochromic 43')]
cards=''.join(f'''<div class="cd"><div class="no">{i+1:02d}</div>
<div class="mk"><img src="file://{D}/mock/{k}.png"></div>
<div class="st"><img src="file://{D}/strap/{k}.png"></div>
<div class="nm"><b>{n}</b> · {en}</div><div class="ar">{ar}</div><div class="why"><span>ليش؟</span> {why}</div></div>''' for i,(k,n,en,ar,why) in enumerate(C))
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>{G.FONTS}
*{{margin:0;padding:0;box-sizing:border-box}} body{{width:2000px;background:#F2F0EE;font-family:Cairo;padding:60px}}
h1{{direction:rtl;text-align:right;color:#720842;font-weight:900;font-size:62px;line-height:1.1}}
.sub{{font-family:Poppins;font-weight:700;color:#720842;letter-spacing:5px;font-size:19px;margin-top:10px}}
.note{{direction:rtl;text-align:right;color:#51022D;font-size:22px;margin-top:6px;opacity:.8}}
.g{{display:grid;grid-template-columns:repeat(4,1fr);gap:26px;margin-top:40px}}
.cd{{background:#fff;border-radius:26px;padding:22px 24px 24px;box-shadow:0 8px 24px rgba(0,0,0,.05)}}
.no{{font-family:Poppins;font-weight:700;color:#720842;font-size:30px}}
.mk{{height:230px;display:flex;align-items:center;justify-content:center}} .mk img{{max-width:100%;max-height:220px;object-fit:contain;filter:drop-shadow(0 14px 14px rgba(0,0,0,.18))}}
.st{{border-radius:8px;overflow:hidden;height:46px;margin-top:6px}} .st img{{width:200%;height:100%;object-fit:cover;object-position:left}}
.nm{{font-family:Poppins;font-size:19px;color:#333;margin-top:14px}} .nm b{{color:#111}}
.ar{{direction:rtl;text-align:right;color:#666;font-size:19px;margin-top:2px}}
.why{{direction:rtl;text-align:right;font-size:16px;color:#51022D;background:#F7EEF2;border-radius:10px;padding:6px 10px;margin-top:10px}} .why span{{font-weight:900}}
</style></head><body>
<h1>نظارة 974 MINI: <bdi dir="ltr">8</bdi> تصاميم للاختيار</h1>
<div class="sub">MINI DESERT &amp; ATV GOGGLES 26/27 · CONCEPTS (MOCKUP + STRAP PRINT)</div>
<div class="note">الألوان مبنية على أكثر الألوان اللي تنباع عندنا آخر 120 يوم (نظارات، ماسكات، سيور)</div>
<div class="g">{cards}</div></body></html>'''
p=D+'/board.html'; open(p,'w').write(html)
js=f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const pg=await b.newPage({{viewport:{{width:2000,height:1200}}}});await pg.goto('file://{p}');await pg.waitForTimeout(900);await pg.screenshot({{path:'{D}/974-mini-goggles-8-concepts.png',fullPage:true}});await b.close();}})()"
subprocess.run(['node','-e',js],check=True,env={**os.environ,'PLAYWRIGHT_BROWSERS_PATH':'/opt/pw-browsers','NODE_PATH':subprocess.check_output(['npm','root','-g']).decode().strip()})
from PIL import Image; Image.open(D+'/974-mini-goggles-8-concepts.png').convert('RGB').save(D+'/974-mini-goggles-8-concepts.jpg',quality=90)
print('ok')
