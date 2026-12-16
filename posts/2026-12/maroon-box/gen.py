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

def post():
    G.STORY = False
    body = f'''<div class="abs" style="inset:0;background:radial-gradient(120% 80% at 60% 55%,{M2} 0%,{M} 50%,{M3} 100%)"></div>
<div class="abs" style="left:0;top:0;width:1080px;height:330px">{serr_h(1080, 330, 9, 54, '#fff')}</div>
<div class="abs" style="left:120px;right:100px;top:1040px;height:60px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.5),rgba(0,0,0,0))"></div><!--/bk-->
<img class="abs" src="{F(D + '/logo-maroon.png')}" style="left:54px;top:50px;height:56px">
<div class="abs trk" style="left:54px;top:126px;font-size:20px;color:{MB}">QATAR EDITION</div>
<div class="abs h1" style="right:54px;top:40px;font-size:80px;color:{M}">العنابي صار له علبة</div>
<div class="abs ar" style="right:56px;top:150px;font-size:30px;font-weight:700;color:{MB}">سير سيليكون لـ <span class="en" style="font-weight:700">Whoop 5.0</span> و <span class="en" style="font-weight:700">MG</span> · علبة <span class="en" style="font-weight:700">Qatar Edition</span></div>
<img class="abs" src="{F(CUT + 'p49m-50.png')}" style="left:60px;top:500px;width:440px">
<img class="abs" src="{F(D + '/boxA_c.png')}" style="left:590px;top:300px;height:790px">
<div class="abs" style="left:56px;right:56px;top:1100px;display:flex;align-items:center;justify-content:space-between">
  <div class="price"><b>99</b><span>ر.ق</span></div>
  <div class="ar" style="color:#fff">
    <div style="font-size:34px;font-weight:900;line-height:1.3">جاهز للهدية قبل <span class="en" style="font-weight:800">18</span> ديسمبر</div>
    <div style="font-size:24px;font-weight:600;opacity:.8">عنابي برّا.. أبيض داخل · حديدة فضية</div></div>
</div>'''
    return G.doc(M3, '#fff', body, '#fff', CSS)

def story():
    G.STORY = True
    body = f'''<div class="abs" style="inset:0;background:radial-gradient(110% 70% at 70% 45%,{M2} 0%,{M} 52%,{M3} 100%)"></div>
<div class="abs" style="left:0;top:600px;width:520px;height:770px">{serr_v(520, 770, 6, 56, '#fff')}</div>
<div class="abs" style="left:590px;right:30px;top:1335px;height:60px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.55),rgba(0,0,0,0))"></div><!--/bk-->
<img class="abs" src="{F(G.LW)}" style="left:54px;top:40px;height:54px">
<div class="abs trk" style="right:56px;top:56px;font-size:20px;color:#fff;opacity:.85">QATAR EDITION</div>
<div class="abs h1" style="right:56px;top:105px;font-size:92px;color:#fff"><span class="en" style="font-weight:800">18</span> ديسمبر..<br>وهديتك جاهزة</div>
<div class="abs ar" style="right:58px;top:345px;font-size:31px;font-weight:700;color:#fff;opacity:.9">السير العنابي وصل بعلبته الجديدة</div>
<div class="abs trk" style="left:46px;top:405px;font-size:19px;color:{MB};writing-mode:vertical-rl;transform:rotate(180deg);height:520px;text-align:center">MAROON · SILICONE</div>
<img class="abs" src="{F(CUT + 'p49m-0.png')}" style="left:62px;top:500px;width:380px">
<img class="abs" src="{F(D + '/boxB_c.png')}" style="left:610px;top:405px;height:730px">
<div class="abs" style="left:56px;right:56px;top:1165px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
  <div class="tag">لـ <span class="en" style="font-weight:700">Whoop 5.0</span> و <span class="en" style="font-weight:700">MG</span></div>
  <div class="price"><b>99</b><span>ر.ق</span></div>
</div>'''
    return G.doc(M3, '#fff', body, '#fff', CSS)

if __name__ == '__main__':
    G.shot('974-maroon-box-post', post())
    G.shot('974-maroon-box-story', story(), 1920)
