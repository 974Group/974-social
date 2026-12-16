# 3D mockup of the Qatar Edition box (CSS 3D in Chrome), transparent PNG
import sys, asyncio, base64
from playwright.async_api import async_playwright
D='/home/claude/974-social/posts/2026-12/maroon-box/'
def b64(p): return 'data:image/png;base64,'+base64.b64encode(open(D+p,'rb').read()).decode()
def html(ry, rx, W=524, H=1642, DP=160):
    return f'''<html><body style="margin:0;background:transparent">
<div style="width:1400px;height:2200px;perspective:3200px;perspective-origin:50% 30%;position:relative">
 <div style="position:absolute;left:50%;top:1735px;width:760px;height:100px;margin-left:-400px;border-radius:50%;
   background:radial-gradient(closest-side,rgba(0,0,0,.45),rgba(0,0,0,.18) 55%,rgba(0,0,0,0));filter:blur(14px)"></div>
 <div style="position:absolute;left:50%;top:170px;width:{W}px;height:{H}px;margin-left:-{W//2}px;transform-style:preserve-3d;transform:rotateX({rx}deg) rotateY({ry}deg)">
  <div style="position:absolute;width:{W}px;height:{H}px;background:url({b64('front.png')}) center/100% 100%;transform:translateZ({DP/2}px)">
    <div style="position:absolute;inset:0;background:linear-gradient(115deg,rgba(255,255,255,.10),rgba(255,255,255,0) 35%,rgba(0,0,0,.10))"></div></div>
  <div style="position:absolute;width:{DP}px;height:{H}px;left:{(W-DP)/2}px;background:url({b64('side.png')}) center/100% 100%;transform:rotateY({90 if ry<0 else -90}deg) translateZ({W/2}px)">
    <div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.16),rgba(0,0,0,.30))"></div></div>
  <div style="position:absolute;width:{W}px;height:{DP}px;top:{(H-DP)/2}px;background:#fbf8f9;transform:rotateX(90deg) translateZ({H/2}px)"></div>
 </div></div></body></html>'''
async def main(ry, rx, out):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width':1400,'height':2200}, device_scale_factor=1)
        await pg.set_content(html(ry, rx)); await pg.wait_for_timeout(600)
        await pg.screenshot(path=out, omit_background=True); await b.close()
asyncio.run(main(float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]))
