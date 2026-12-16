# One Instagram feed post (1080x1350) per Whoop band collection, each with its own 3D 974 box.
# 16 Dec 2026. In-stock colours only (Shopify totalInventory > ~10). Full prices.
import sys, os
sys.path.insert(0, '/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D = os.path.dirname(os.path.abspath(__file__)); G.OUT = D + '/out'; os.makedirs(G.OUT, exist_ok=True)
R = '/home/claude/974-social/'
SF = R + 'products/whoop5-soft-fabric/cut/'; SL = R + 'posts/2026-11/whoop5-silicone-all/cut/'
F4 = R + 'posts/2026-12/fabric-4colours/cut/'; NB = R + 'posts/2026-12/new-bands/cut/'; WF = R + 'products/whoop5-fabric/cut/'
RX = R + 'posts/2026-11/rolex-3d/src/'; WP = R + 'reels/2026-11/waterproof-src/cut/'

CSS = '''
.h1{font-weight:900;line-height:1.1;direction:rtl;text-align:right}
.sub{font-weight:700;direction:rtl;text-align:right}
.tag{font-family:Poppins;font-weight:700;letter-spacing:5px;font-size:19px;direction:ltr}
.grid{display:grid;direction:ltr;justify-content:start}
.tile{text-align:center}
.tile img{display:block;margin:0 auto;object-fit:contain}
.tile span{display:block;font-family:Poppins;font-weight:700;font-size:16px;letter-spacing:1.5px;margin-top:6px;white-space:nowrap}
.price{display:inline-flex;align-items:baseline;gap:10px;border-radius:46px;padding:6px 34px 10px;direction:rtl}
.price b{font-family:Poppins;font-weight:800;font-size:56px;line-height:1} .price span{font-weight:800;font-size:29px}
.chip{border-radius:40px;padding:6px 24px 10px;font-weight:800;font-size:25px;white-space:nowrap;direction:rtl}
'''

def bdi(t): return f'<bdi dir="ltr" class="en" style="font-weight:800">{t}</bdi>'

# key, EN tag, headline, sub, price label, bg, ink, accent, ink-on-accent, box, cols, tile w/h, bands [(file, name)]
C = [
 ('soft', 'SOFT FABRIC', 'نعومة.. تحسها طول اليوم', 'سير قماش ناعم يتنفس · لـ ' + bdi('Whoop 5.0') + ' و ' + bdi('MG'), ('', '89'),
  'linear-gradient(160deg,#F5EEE6 0%,#E6D9CA 100%)', '#2A1F17', '#E0204A', '#fff', 'soft', 3, (192, 176),
  [(SF + k + '.png', n) for k, n in [('phoenix', 'Phoenix'), ('onyx', 'Onyx'), ('cloud', 'Cloud'), ('sky', 'Sky'), ('desert', 'Desert'),
                                    ('forest', 'Forest'), ('pink', 'Pink'), ('twilight', 'Twilight'), ('orange', 'Orange')]]),
 ('silicone', 'SILICONE', 'عرق وتمرين.. ولا يتأثر', 'سيليكون ناعم ومقاوم للماء · لـ ' + bdi('Whoop 5.0') + ' و ' + bdi('MG'), ('', '99'),
  'linear-gradient(160deg,#EEF4F9 0%,#D9E5F0 100%)', '#0D1B3E', '#F2E14B', '#0D1B3E', 'sil', 3, (192, 176),
  [(SL + k + '.png', n) for k, n in [('splash', 'Splash'), ('yellownavy', 'Yellow & Navy'), ('iceblue', 'Ice Blue'), ('pink', 'Pink'), ('black-ed', 'Black Edition'),
                                    ('turquoise', 'Turquoise'), ('darkgrey', 'Dark Grey'), ('navyyellow', 'Navy & Yellow'), ('creamyblue', 'Creamy & Blue')]]),
 ('fabric', 'FABRIC', 'ألوان تتنفّس معك', 'سير قماش خفيف بإبزيم معدن · لـ ' + bdi('Whoop 5.0') + ' و ' + bdi('MG'), ('', '99'),
  'linear-gradient(160deg,#E9F6F5 0%,#CFE9E7 100%)', '#0B3B3A', '#F0426E', '#fff', 'fab', 3, (192, 176),
  [(F4 + 'aqua.png', 'Aqua'), (F4 + 'hot-pink.png', 'Hot Pink'), (F4 + 'lime.png', 'Lime'), (F4 + 'dusty-rose.png', 'Dusty Rose'),
   (NB + 'black-glow-whoop5-fabric-1.png', 'Black Glow'), (NB + 'red-glow-whoop5-fabric-1.png', 'Red Glow'),
   (WF + 'purple.png', 'Purple'), (WF + 'pine-green.png', 'Pine Green'), (WF + 'dark-grey.png', 'Dark Grey')]),
 ('rolex', 'ROLEX · 3D PRINT', 'طباعة 3D.. تحسها بإيدك', 'سير قماش ناعم بطباعة بارزة · لـ ' + bdi('Whoop 5.0') + ' و ' + bdi('MG'), ('', '159'),
  'linear-gradient(160deg,#FFFFFF 0%,#E4ECF7 100%)', '#0B2A5B', '#0B2A5B', '#fff', 'rolex', 2, (262, 300),
  [(RX + k + '-cut.png', n) for k, n in [('white-blue', 'White · Blue'), ('black-white', 'Black · White'), ('white-pink', 'White · Pink'), ('green-white', 'Green · White')]]),
 ('waterproof', 'WATERPROOF', 'سباحة؟ عرق؟ ولا يهمه', 'مقاوم للماء ويجف بسرعة · لـ ' + bdi('Whoop 5.0') + ' و ' + bdi('MG'), ('من', '99'),
  'linear-gradient(160deg,#F3EDEE 0%,#E3D3D6 100%)', '#3A0A12', '#8C1C24', '#fff', 'wp', 3, (192, 176),
  [(WP + k + '.png', n) for k, n in [('maroon', 'Maroon'), ('black', 'Black'), ('grey', 'Grey'), ('ice', 'Ice'), ('lime', 'Lime'),
                                    ('orange', 'Orange'), ('blue', 'Blue'), ('rust', 'Rust')]]),
]

def post(c):
    k, tag, h, sub, (pre, pr), bg, ink, ac, onac, box, cols, (tw, th), bands = c
    tiles = ''.join(f'<div class="tile"><img src="file://{f}" style="width:{tw}px;height:{th}px;filter:drop-shadow(0 12px 12px rgba(0,0,0,.20))"><span style="color:{ink}">{n.upper()}</span></div>' for f, n in bands)
    gap = '26px 14px' if cols == 3 else '26px 30px'
    pre_h = f'<span>{pre}</span>' if pre else ''
    body = f'''<div class="abs" style="inset:0;background:{bg}"></div>
<div class="abs" style="right:-120px;top:260px;width:720px;height:820px;border-radius:50%;background:radial-gradient(closest-side,{ac}30,{ac}00)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:52px;top:52px;height:46px">
<div class="abs tag" style="right:54px;top:64px;color:{ink}">{tag}</div>
<div class="abs h1" style="right:54px;top:118px;width:980px;font-size:74px;color:{ink}">{h}</div>
<div class="abs sub" style="right:54px;top:222px;width:980px;font-size:28px;color:{ink};opacity:.78">{sub}</div>
<div class="abs grid" style="left:40px;top:316px;grid-template-columns:repeat({cols},{tw}px);gap:{gap}">{tiles}</div>
<img class="abs" src="file://{D}/box/{box}-3d.png" style="right:44px;top:300px;height:720px;filter:drop-shadow(0 30px 34px rgba(0,0,0,.35))">
<div class="abs" style="left:54px;right:54px;top:1062px;display:flex;align-items:center;justify-content:space-between">
 <div class="price" style="background:{ac};color:{onac}">{pre_h}<b>{pr}</b><span>ر.ق</span></div>
 <div class="chip" style="background:rgba(0,0,0,.07);color:{ink}">{bdi(len(bands))} ألوان متوفرة · مع علبة <span class="en" style="font-weight:800">974</span></div></div>'''
    return G.doc('#fff', ink, body, ink, G.CTA_CSS + CSS)

if __name__ == '__main__':
    G.STORY = False
    for c in C:
        if len(sys.argv) > 1 and c[0] not in sys.argv[1:]: continue
        G.shot(f'974-collection-{c[0]}', post(c))
