# One ad (post + story) per 974 sunglasses model in stock, 16 Dec 2026. All 319 QAR.
# Owner's studio photos (uploads 974_GUARDS_*) where they exist; DUKHAN/KHOR/PEARL photos (102-141) added 16 Dec.
# LUSAIL: owner photos 1-14, 129-132 (sent 16 Dec). ZUBARAH is at 0 stock.
import sys, os, glob
sys.path.insert(0, '/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D = os.path.dirname(os.path.abspath(__file__)); G.OUT = D + '/out'; os.makedirs(G.OUT, exist_ok=True)
U = '/mnt/user-data/uploads/'; CUT = '/home/claude/974-social/posts/2026-11/sunglasses/cut/'
def GP(n): return 'file://' + glob.glob(f'{U}*974_GUARDS_{n}.jpeg')[0]
LM = 'file:///home/claude/974-social/posts/2026-12/maroon-box/logo-maroon.png'

CSS = G.CTA_CSS + '''
.h1{font-weight:900;line-height:1.08;direction:rtl;text-align:right}
.nm{font-family:Poppins;font-weight:800;letter-spacing:-1px;line-height:.95;direction:ltr}
.co{font-family:Poppins;font-weight:700;letter-spacing:5px;direction:ltr}
.chips{display:flex;gap:10px;direction:rtl;flex-wrap:wrap}
.chip{border-radius:40px;padding:5px 22px 9px;font-weight:800;font-size:25px;white-space:nowrap}
.price{display:inline-flex;align-items:baseline;gap:10px;border-radius:46px;padding:6px 34px 10px;direction:rtl}
.price b{font-family:Poppins;font-weight:800;font-size:58px;line-height:1} .price span{font-weight:800;font-size:30px}
.en{font-family:Poppins}
'''
def en(t, w=700): return f'<span class="en" style="font-weight:{w}">{t}</span>'
def chips(items, bg, fg): return '<div class="chips">' + ''.join(f'<span class="chip" style="background:{bg};color:{fg}">{t}</span>' for t in items) + '</div>'
def price(bg, fg): return f'<div class="price" style="background:{bg};color:{fg}"><b>319</b><span>ر.ق</span></div>'
F26 = [en('33', 800) + ' جرام', 'ضد الصدمات', 'عدسة وحدة بدون إطار']
G21 = [en('21', 800) + ' جرام', en('TR90'), en('UV400'), 'تغمق مع الشمس']

# key, NAME, coord, tagline, dark, accent, light-ink-on-accent, post headline, story line, chips, post photo / cutout, story photo
M = [
 ('halul', 'HALUL', '25.67° N', 'MADE TO EXPLORE', '#0C1B45', '#2E6BFF', '#fff', 'هدوء أزرق.. وحماية كاملة', 'عدسة تتلوّن مع الشمس', F26[:2] + ['تغمق مع الشمس'], ('p', 145), 147),
 ('ruwais', 'AL RUWAIS', '26.14° N', 'MADE TO DEFY', '#2A0707', '#E0301E', '#fff', 'أحمر.. ما يمر مرور الكرام', 'تحدّى الشمس بالأحمر', F26, ('p', 151), 40),
 ('fuwairit', 'FUWAIRIT', '26.04° N', 'MADE TO BRAVE', '#120A1E', '#FF5A3C', '#fff', 'نار بالشمس.. صافية بالظل', 'خفيفة.. وتبيّن من بعيد', G21[:3] + [G21[3]], ('p', 125), 124),
 ('sealine', 'SEALINE', '24.85° N', 'MADE TO WANDER', '#1C1410', '#F26A1B', '#fff', 'برتقالي يشد العين', 'من الظل للشمس.. تتلوّن', G21, ('p', 88), ('band', 123)),
 ('doha', 'DOHA', '25.28° N', 'MADE TO FOCUS', '#521A37', '#F3C6DA', '#521A37', 'وردي.. بكل ثقة', 'خفيفة على وجهك', F26[:2] + ['عدسة وردية'], ('p', 143), 142),
 ('lusail', 'LUSAIL', '25.42° N', 'MADE TO LEAD', '#111214', '#E4D84A', '#111214', 'رمادي هادي.. وحماية بلا حدود', 'جرّبها تحت الشمس', F26, ('p', 131), ('band', 8)),
 ('dukhan', 'DUKHAN', '25.42° N', 'MADE TO ENDURE', '#0A332C', '#3FD8A6', '#0A332C', 'أخضر نعناعي.. خفيف على عينك', 'صافية بالظل.. تغمق بالشمس', G21, ('p', 138), 141),
 ('khor', 'KHOR AL ADAID', '24.63° N', 'MADE TO DISCOVER', '#2A1446', '#C58BF0', '#2A1446', 'بنفسجي.. للي يحب يتميّز', 'لون ما يتكرر', G21, ('p', 137), 133),
 ('pearl', 'THE PEARL', '25.37° N', 'MADE TO PROTECT', '#06142E', '#E3F23A', '#06142E', 'أصفر وأزرق.. طاقة على وجهك', 'عدستها تغمق بالشمس', G21, ('p', 118), 115),
]

SHIFT = {'khor': 80}   # story photo nudged down so the lens clears the coordinate

def post(m):
    k, NAME, co, tag, dk, ac, onac, h, _, ch, src, _s = m
    G.STORY = False
    nsz = 118 if len(NAME) <= 8 else 86
    if src[0] == 'p':
        top = f'''<div class="abs" style="left:0;top:40px;width:1080px;height:720px;background:url({GP(src[1])}) center/100% 100%"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:140px;background:linear-gradient(180deg,{dk},{dk}00)"></div>
<div class="abs" style="left:0;top:600px;width:1080px;height:200px;background:linear-gradient(180deg,{dk}00,{dk})"></div>'''
    else:
        top = f'''<div class="abs" style="left:0;top:0;width:1080px;height:860px;background:radial-gradient(70% 70% at 50% 50%,{ac}55,{dk} 75%)"></div>
<img class="abs" src="file://{CUT}{src[1]}.png" style="left:70px;top:190px;width:940px;height:560px;object-fit:contain;filter:drop-shadow(0 30px 30px rgba(0,0,0,.45))">'''
    body = f'''<div class="abs" style="inset:0;background:{dk}"></div>{top}<!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50px;top:44px;height:48px;filter:drop-shadow(0 2px 6px rgba(0,0,0,.4))">
<div class="abs co" style="right:50px;top:58px;font-size:18px;color:#fff;text-shadow:0 2px 6px rgba(0,0,0,.4)">974 GUARDS</div>
<div class="abs" style="left:54px;top:790px;width:972px;color:#fff">
  <div class="nm" style="font-size:{nsz}px">{NAME}</div>
  <div class="co" style="font-size:20px;color:{ac};margin-top:10px">{co} · {tag}</div></div>
<div class="abs h1" style="right:54px;top:980px;width:972px;font-size:52px;color:#fff">{h}</div>
<div class="abs" style="left:54px;right:54px;top:1075px;display:flex;align-items:center;justify-content:space-between">{price(ac, onac)}{chips(ch, 'rgba(255,255,255,.12)', '#fff')}</div>'''
    return G.doc(dk, '#fff', body, '#fff', CSS)

def story(m):
    k, NAME, co, tag, dk, ac, onac, _, line, ch, src, sp = m
    G.STORY = True
    nsz = 150 if len(NAME) <= 8 else 104
    if isinstance(sp, tuple):   # landscape photo as a full-width band, nothing cropped
        bk = f'''<div class="abs" style="inset:0;background:{dk}"></div>
<div class="abs" style="left:0;top:560px;width:1080px;height:720px;background:url({GP(sp[1])}) center/100% 100%"></div>
<div class="abs" style="left:0;top:540px;width:1080px;height:120px;background:linear-gradient(180deg,{dk},{dk}00)"></div>
<div class="abs" style="left:0;top:1180px;width:1080px;height:120px;background:linear-gradient(180deg,{dk}00,{dk})"></div>'''
        hero = ''
    elif sp:
        dy = SHIFT.get(k, 0)
        bk = f'''<div class="abs" style="inset:0;background:{dk}"></div><div class="abs" style="left:0;right:0;top:{dy}px;height:1920px;background:url({GP(sp)}) center/cover"></div>
<div class="abs" style="left:0;right:0;top:0;height:520px;background:linear-gradient(180deg,{dk}E6,{dk}00)"></div>
<div class="abs" style="left:0;right:0;bottom:0;height:900px;background:linear-gradient(180deg,{dk}00,{dk}F2 45%)"></div>'''
        hero = ''
    else:
        bk = f'''<div class="abs" style="inset:0;background:radial-gradient(80% 45% at 50% 48%,{ac}66,{dk} 72%)"></div>'''
        hero = f'<img class="abs" src="file://{CUT}{src[1]}.png" style="left:20px;top:390px;width:1040px;height:620px;object-fit:contain;filter:drop-shadow(0 34px 34px rgba(0,0,0,.5))">'
    body = f'''{bk}<!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50px;top:20px;height:48px">
<div class="abs" style="left:54px;right:54px;top:90px;color:#fff">
  <div class="co" style="font-size:22px;color:{ac}">{tag}</div>
  <div class="nm" style="font-size:{nsz}px;margin-top:10px">{co.replace(" ", "")}</div></div>
{hero}
<div class="abs" style="left:54px;right:54px;top:1030px;color:#fff">
  <div class="nm" style="font-size:64px">{NAME}</div></div>
<div class="abs h1" style="right:54px;top:1110px;width:972px;font-size:54px;color:#fff">{line}</div>
<div class="abs" style="left:54px;right:54px;top:1205px;display:flex;align-items:center;justify-content:space-between">{price(ac, onac)}{chips(ch[:2], 'rgba(255,255,255,.14)', '#fff')}</div>'''
    return G.doc(dk, '#fff', body, '#fff', CSS)

if __name__ == '__main__':
    for m in M:
        if len(sys.argv) > 1 and m[0] not in sys.argv[1:]: continue
        G.shot(f'974-ad-sun-{m[0]}-post', post(m))
        G.shot(f'974-ad-sun-{m[0]}-story', story(m), 1920)
