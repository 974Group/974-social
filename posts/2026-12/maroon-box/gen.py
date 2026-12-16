# Maroon Whoop silicone + its Qatar Edition box (3D render from box3d.py). 16 Dec 2026, two days before National Day.
# Post: white flag band across the top (serrated), box + band on burnt maroon.  Story: white serrated "hoist" card holding the band, box on maroon.
import sys, os
sys.path.insert(0, '/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D = os.path.dirname(os.path.abspath(__file__)); G.OUT = D + '/out'; os.makedirs(G.OUT, exist_ok=True)
CUT = '/home/claude/974-social/posts/2026-11/maroon-qatar/cut/'
M, M2, M3, MB = '#420303', '#5A0707', '#2A0101', '#720842'
F = lambda p: 'file://' + p
LOGO_M = f'<div class="abs" style="{{pos}};background:{MB};-webkit-mask:url({F(G.LW)}) center/contain no-repeat;mask:url({F(G.LW)}) center/contain no-repeat"></div>'

def serr_h(w, h, n, depth, fill):  # band with n teeth pointing down
    step = w / n; pts = ['0,0', f'{w},0']
    for i in range(n, 0, -1):
        x1 = i * step; pts += [f'{x1:.1f},{h-depth}', f'{x1-step/2:.1f},{h}', f'{x1-step:.1f},{h-depth}']
    return f'<svg class="abs" style="left:0;top:0" width="{w}" height="{h}"><polygon points="{" ".join(pts)}" fill="{fill}"/></svg>'

def serr_v(w, h, n, depth, fill):  # card with n teeth pointing right
    step = h / n; pts = ['0,0']
    for i in range(n):
        y0 = i * step; pts += [f'{w-depth},{y0:.1f}', f'{w},{y0+step/2:.1f}']
    pts += [f'{w-depth},{h}', f'0,{h}']
    return f'<svg class="abs" style="left:0;top:0" width="{w}" height="{h}"><polygon points="{" ".join(pts)}" fill="{fill}"/></svg>'

CSS = G.CTA_CSS + f'''
.h1{{font-weight:900;line-height:1.05;direction:rtl;text-align:right}}
.trk{{font-family:Poppins;font-weight:700;letter-spacing:7px;direction:ltr}}
.price{{display:inline-flex;align-items:baseline;gap:10px;background:#fff;color:{M};border-radius:46px;padding:6px 34px 10px;direction:rtl}}
.price b{{font-family:Poppins;font-weight:800;font-size:58px;line-height:1}} .price span{{font-weight:800;font-size:30px}}
.tag{{display:inline-block;border:2px solid rgba(255,255,255,.55);color:#fff;border-radius:40px;padding:4px 24px 8px;font-weight:800;font-size:27px;direction:rtl}}
'''

FEATS = [('ti-droplet-off', 'ما يتأثر بالعرق', 'سيليكون خفيف للتمرين'), ('ti-contrast', 'عنابي برّا.. أبيض داخل', 'لونين بنفس السير'), ('ti-link', 'حديدة فضية', 'تقفل وتفتح بسهولة')]
def feat(ic, t, sub, dark=True):
    return (f'<div style="display:flex;align-items:center;gap:16px;direction:rtl;text-align:right">'
            f'<div style="flex:none;width:64px;height:64px;border-radius:50%;background:rgba(255,255,255,.12);border:1.5px solid rgba(255,255,255,.25);display:flex;align-items:center;justify-content:center">'
            f'<span style="font-family:Poppins;font-weight:800;font-size:28px;color:#fff">{ {"ti-droplet-off":"01","ti-contrast":"02","ti-link":"03"}[ic] }</span></div>'
            f'<div><div style="font-size:31px;font-weight:900;color:#fff;line-height:1.25">{t}</div><div style="font-size:23px;font-weight:600;color:#fff;opacity:.72">{sub}</div></div></div>')

def post():
    G.STORY = False
    body = f'''<div class="abs" style="inset:0;background:radial-gradient(110% 80% at 30% 55%,{M2} 0%,{M} 50%,{M3} 100%)"></div>
<div class="abs" style="left:60px;width:560px;top:1010px;height:60px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.55),rgba(0,0,0,0))"></div><!--/bk-->
<img class="abs" src="{F(G.LW)}" style="left:54px;top:50px;height:54px">
<div class="abs h1" style="right:54px;top:34px;font-size:96px;color:#fff">خلّ معصمك عنابي</div>
<div class="abs ar" style="right:56px;top:158px;font-size:31px;font-weight:700;color:#fff;opacity:.9">سير سيليكون لـ <span class="en" style="font-weight:700">Whoop 5.0</span> و <span class="en" style="font-weight:700">MG</span></div>
<img class="abs" src="{F(CUT + 'p49m-50.png')}" style="left:30px;top:300px;width:610px">
<div class="abs" style="right:54px;top:310px;width:400px;display:flex;flex-direction:column;gap:30px">{''.join(feat(*f) for f in FEATS)}</div>
<img class="abs" src="{F(D + '/boxA_c.png')}" style="right:150px;top:655px;height:360px">
<div class="abs ar" style="right:54px;top:1022px;width:400px;text-align:center;font-size:22px;font-weight:700;color:#fff;opacity:.85">يوصلك بعلبة <span class="en" style="font-weight:700">Qatar Edition</span></div>
<div class="abs" style="left:56px;right:56px;top:1095px;display:flex;align-items:center;justify-content:space-between">
  <div class="price"><b>99</b><span>ر.ق</span></div>
  <div class="ar" style="color:#fff;font-size:33px;font-weight:900">جاهز للبس قبل <span class="en" style="font-weight:800">18</span> ديسمبر</div>
</div>'''
    return G.doc(M3, '#fff', body, '#fff', CSS)

def story():
    G.STORY = True
    body = f'''<div class="abs" style="inset:0;background:radial-gradient(110% 70% at 40% 50%,{M2} 0%,{M} 52%,{M3} 100%)"></div>
<div class="abs" style="left:0;top:0;width:150px;height:1500px">{serr_v(150, 1500, 11, 46, '#fff')}</div>
<div class="abs" style="left:160px;width:560px;top:1270px;height:60px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.55),rgba(0,0,0,0))"></div><!--/bk-->
<img class="abs" src="{F(D + '/logo-maroon.png')}" style="left:22px;top:30px;height:34px">
<div class="abs trk" style="right:56px;top:40px;font-size:19px;color:#fff;opacity:.85">WHOOP 5.0 · MG</div>
<div class="abs h1" style="right:56px;top:100px;font-size:98px;color:#fff">اليوم الوطني..<br>بلون العنابي</div>
<div class="abs ar" style="right:58px;top:330px;font-size:31px;font-weight:700;color:#fff;opacity:.9">سير سيليكون عنابي · أبيض من داخل</div>
<img class="abs" src="{F(CUT + 'p49m-0.png')}" style="left:150px;top:420px;width:640px">
<img class="abs" src="{F(D + '/boxB_c.png')}" style="right:50px;top:640px;height:400px">
<div class="abs ar" style="right:30px;top:1050px;width:240px;text-align:center;font-size:21px;font-weight:700;color:#fff;opacity:.85;line-height:1.3">يوصلك بعلبة<br><span class="en" style="font-weight:700">Qatar Edition</span></div>
<div class="abs" style="left:190px;right:56px;top:1150px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
  <div class="tag">ما يتأثر بالعرق · حديدة فضية</div>
  <div class="price"><b>99</b><span>ر.ق</span></div>
</div>'''
    return G.doc(M3, '#fff', body, '#fff', CSS)

if __name__ == '__main__':
    G.shot('974-maroon-box-post', post())
    G.shot('974-maroon-box-story', story(), 1920)
