# 974 at THE EDITION COLLECTIVE (Doha) — "from tomorrow" story, 2 Dec 2026.
# Monochrome editorial look borrowed from The Edition's identity (charcoal, steel, serif), 974 maroon as the only accent.
import sys, os
sys.path.insert(0, '/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D = os.path.dirname(os.path.abspath(__file__)); G.OUT = D + '/out'; os.makedirs(G.OUT, exist_ok=True)
R = '/home/claude/974-social/'
M = '#720842'
P = [(R+'products/goggles/silver-edition-render.png', 'Goggles & Glasses', 'قوقلز ونظارات'),
     (R+'posts/2026-11/face-mask/src/cut/black.png', 'Face Masks', 'ماسكات')]
CSS = G.CTA_CSS + '''.pf{display:none!important}
.eb{font-family:Poppins;font-weight:600;letter-spacing:7px;font-size:22px;color:#9DA1A6}
.sr{font-family:Lora,serif;color:#EDEDE8}
.ar{font-family:Cairo;direction:rtl}
.mono{font-family:"DejaVu Sans Mono",monospace;color:#8C9096;font-size:22px;letter-spacing:2px}
.pr{position:relative;width:380px;height:250px;display:flex;align-items:flex-end;justify-content:center}
.pr img{max-width:340px;max-height:220px;filter:drop-shadow(0 24px 22px rgba(0,0,0,.6))}
.lb{text-align:center;margin-top:30px}
'''
def page():
    prods = ''.join(f'<div><div class="pr"><img src="file://{f}"></div><div class="lb"><div class="sr" style="font-size:30px">{en}</div><div class="ar" style="font-weight:700;font-size:26px;color:#A9ADB2;margin-top:2px;text-align:center">{ar}</div></div></div>' for f, en, ar in P)
    body = f'''<div class="abs" style="inset:0;background:radial-gradient(120% 80% at 50% 20%,#24262A 0%,#141517 55%,#0C0D0E 100%)"></div>
<div class="abs" style="inset:0;opacity:.18;background-image:radial-gradient(rgba(255,255,255,.35) 1px,transparent 1.2px);background-size:7px 7px"></div><!--/bk-->
<div class="abs eb" style="left:90px;top:0">974 &nbsp;×&nbsp; THE EDITION</div>
<img class="abs" src="file://{D}/edition-logo.png" style="left:84px;top:60px;width:330px;mix-blend-mode:lighten">
<img class="abs" src="file://{G.LW}" style="left:90px;top:250px;height:150px;opacity:.72">
<div class="abs sr" style="left:90px;right:90px;top:445px;font-size:84px;line-height:1.08">Now open,<br>find us at The Edition.</div>
<div class="abs ar" style="left:90px;right:90px;top:660px;text-align:right;color:#EDEDE8;font-weight:800;font-size:42px;line-height:1.45">من اليوم.. منتجاتنا معروضة في <bdi dir="ltr" style="font-family:Lora;font-weight:400;white-space:nowrap">THE EDITION</bdi></div>
<div class="abs" style="left:60px;right:60px;top:800px;display:flex;justify-content:space-around">{prods}</div>
<div class="abs" style="left:60px;right:60px;top:1048px;height:16px;border-radius:3px;background:linear-gradient(180deg,#E6E8EA 0%,#9EA3A8 45%,#5E6368 100%);box-shadow:0 18px 30px rgba(0,0,0,.55)"></div>
<div class="abs" style="left:90px;right:90px;top:1180px;display:flex;align-items:center;gap:22px;direction:rtl">
  <svg width="54" height="70" viewBox="0 0 24 31"><path d="M12 0C5.4 0 0 5.3 0 11.8 0 20.6 12 31 12 31s12-10.4 12-19.2C24 5.3 18.6 0 12 0z" fill="{M}"/><circle cx="12" cy="11.6" r="4.6" fill="#EDEDE8"/></svg>
  <div><div class="ar" style="color:#EDEDE8;font-weight:900;font-size:44px;line-height:1.2">سيلين · قبل طعس التوقيع</div>
  <div class="eb" style="font-size:20px;letter-spacing:5px;direction:ltr;text-align:right;margin-top:6px">THE EDITION · SEALINE</div></div></div>
<div class="abs" style="left:90px;right:90px;top:1318px;display:flex;align-items:center;gap:22px;direction:rtl">
  <svg width="54" height="54" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10.5" fill="none" stroke="{M}" stroke-width="2.6"/><path d="M12 6.5V12l3.8 2.6" fill="none" stroke="#EDEDE8" stroke-width="2.4" stroke-linecap="round"/></svg>
  <div class="ar" style="color:#EDEDE8;font-weight:800;font-size:38px;line-height:1.2">من <bdi dir="ltr" style="font-family:Poppins;font-weight:700">5</bdi> المسا لين <bdi dir="ltr" style="font-family:Poppins;font-weight:700">2</bdi> الفجر</div></div>
<div class="abs" style="left:90px;right:90px;top:1420px;height:2px;background:#4A4D52"></div>
<div class="abs" style="left:90px;right:90px;top:1444px;display:flex;justify-content:space-between;align-items:center">
  <span style="font-family:Poppins;font-weight:600;font-size:24px;color:#C9CCD0">Follow 974 · @974.group</span><span class="mono">03 / 12</span></div>'''
    return G.doc('#141517', '#fff', body, pf_ink='#fff', extra=CSS)
G.STORY = True; G.shot('974-at-the-edition-story', page(), 1920); print('ok')
