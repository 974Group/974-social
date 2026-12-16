# Reel: Qatar Edition box spinning 360° (seamless loop), silent, 1080x1920, 30 fps.
import sys, os, base64, asyncio, subprocess, shutil
sys.path.insert(0, '/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D = os.path.dirname(os.path.abspath(__file__))
M, M2, M3 = '#420303', '#5A0707', '#2A0101'
def b64(p): return 'data:image/png;base64,' + base64.b64encode(open(os.path.join(D, p), 'rb').read()).decode()
SEC, FPS = 7, 30; N = SEC * FPS
W, H, DP = 290, 909, 89          # box on screen (same proportions as the die: 524 x 1642 x 160)
TOP = 430                          # box top on screen

def face(img, w, h, tf, cls):
    return (f'<div class="fc {cls}" style="width:{w}px;height:{h}px;left:{(W-w)/2}px;top:{(H-h)/2}px;transform:{tf};'
            f'background:{img}"><i></i></div>')

def html():
    G.STORY = True
    css = G.CTA_CSS + f'''
.h1{{font-weight:900;line-height:1.05;direction:rtl;text-align:right}}
.trk{{font-family:Poppins;font-weight:700;letter-spacing:7px;direction:ltr}}
.price{{display:inline-flex;align-items:baseline;gap:10px;background:#fff;color:{M};border-radius:46px;padding:6px 34px 10px;direction:rtl}}
.price b{{font-family:Poppins;font-weight:800;font-size:58px;line-height:1}} .price span{{font-weight:800;font-size:30px}}
.scene{{position:absolute;left:0;top:0;width:1080px;height:1920px;perspective:2600px;perspective-origin:540px 300px}}
.box{{position:absolute;left:{540-W//2}px;top:{TOP}px;width:{W}px;height:{H}px;transform-style:preserve-3d}}
.fc{{position:absolute;backface-visibility:hidden;background-size:100% 100%!important}}
.fc i{{position:absolute;inset:0;background:#000;opacity:0}}
'''
    img = lambda p: f'url({b64(p)}) center/100% 100%'
    box = (face(img('front.png'), W, H, f'translateZ({DP/2}px)', 'f0')
           + face(img('side.png'), DP, H, f'rotateY(90deg) translateZ({W/2}px)', 'f1')
           + face(img('back.png'), W, H, f'rotateY(180deg) translateZ({DP/2}px)', 'f2')
           + face(img('side.png'), DP, H, f'rotateY(270deg) translateZ({W/2}px)', 'f3')
           + f'<div class="fc" style="width:{W}px;height:{DP}px;left:0;top:{(H-DP)/2}px;transform:rotateX(90deg) translateZ({H/2}px);background:#f7f2f4">'
             f'<img src="{b64("logo-maroon.png")}" style="position:absolute;left:50%;top:50%;width:150px;transform:translate(-50%,-50%)"></div>')
    bk = f'''<div class="abs" style="inset:0;background:radial-gradient(90% 60% at 50% 52%,{M2} 0%,{M} 50%,{M3} 100%)"></div>
<div id="sh" class="abs" style="left:290px;width:500px;top:{TOP+H-10}px;height:70px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.6),rgba(0,0,0,0))"></div>
<div class="scene"><div class="box" id="bx">{box}</div></div><!--/bk-->'''
    fg = f'''<img class="abs" src="file://{G.LW}" style="left:54px;top:20px;height:50px">
<div class="abs trk" style="right:56px;top:34px;font-size:19px;color:#fff;opacity:.85">QATAR EDITION</div>
<div class="abs h1" style="right:56px;top:70px;font-size:64px;color:#fff">العنابي.. بعلبته</div>
<div class="abs" style="left:56px;right:56px;top:1140px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
  <div class="ar" style="color:#fff"><div style="font-size:46px;font-weight:900;line-height:1.2">سير سيليكون عنابي</div>
  <div style="font-size:27px;font-weight:700;opacity:.85">لـ <span class="en" style="font-weight:700">Whoop 5.0</span> و <span class="en" style="font-weight:700">MG</span> · بعلبة <span class="en" style="font-weight:700">Qatar Edition</span></div></div>
  <div class="price"><b>99</b><span>ر.ق</span></div>
</div>
<script>
const W={W},DP={DP};
function setA(a){{ // a in degrees
  document.getElementById('bx').style.transform='rotateX(-11deg) rotateY('+a+'deg)';
  const L=-35, fa=[0,90,180,270];
  document.querySelectorAll('.box .fc i').forEach((el,k)=>{{const t=(fa[k]+a-L)*Math.PI/180; el.style.opacity=(0.04+0.36*(1-Math.cos(t))/2).toFixed(3);}});
  const r=a*Math.PI/180, w=Math.abs(W*Math.cos(r))+Math.abs(DP*Math.sin(r));
  const s=document.getElementById('sh'); s.style.width=(w*1.45)+'px'; s.style.left=(540-w*0.725)+'px';
}}
setA(-28);
</script>'''
    return G.doc(M3, '#fff', bk + fg, '#fff', css)

async def frames(path, outdir):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto('file://' + path); await pg.wait_for_timeout(1200)
        for i in range(N):
            await pg.evaluate(f'setA({-28 + 360 * i / N})')
            await pg.screenshot(path=f'{outdir}/f{i:04d}.jpg', type='jpeg', quality=92)
        await b.close()

if __name__ == '__main__':
    out = D + '/out'; os.makedirs(out, exist_ok=True)
    p = out + '/974-maroon-box-reel.html'; open(p, 'w').write(html())
    fd = '/tmp/box/frames'; shutil.rmtree(fd, ignore_errors=True); os.makedirs(fd)
    if len(sys.argv) > 1:          # stills only: python3 reel.py still
        N = 4
    asyncio.run(frames(p, fd))
    if len(sys.argv) == 1:
        tmp = out + '/974-maroon-box-reel.tmp.mp4'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', fd + '/f%04d.jpg',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', tmp], check=True)
        os.replace(tmp, out + '/974-maroon-box-reel.mp4')
