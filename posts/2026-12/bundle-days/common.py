import sys, os, subprocess
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True); os.makedirs(D+'/crop',exist_ok=True)
R='/home/claude/974-social/'
M='#720842'; DK='#51022D'; GO='#C9A24B'; LT='#F4F1F2'
def cc(p):
    p=p if p.startswith('/') else R+p
    o=D+'/crop/'+p.replace(R,'').replace('/','_')
    if not os.path.exists(o):
        a=Image.open(p).convert('RGBA'); a.crop(a.split()[3].point(lambda v:255 if v>20 else 0).getbbox()).save(o)
    return o
def P(n): return f'<bdi dir="ltr" class="en">{n}</bdi> ر.ق'
def N(n): return f'<bdi dir="ltr" class="en">{n}</bdi>'
ANIM='''
[data-up]{animation:up .8s cubic-bezier(.2,.9,.3,1.2) both}
@keyframes up{from{opacity:0;transform:translateY(60px)}to{opacity:1;transform:none}}
[data-pop]{animation:pop .6s cubic-bezier(.2,.9,.3,1.4) both}
@keyframes pop{from{opacity:0;transform:scale(.2)}to{opacity:1;transform:none}}
[data-stamp]{animation:stamp .5s cubic-bezier(.2,.9,.3,1.3) both}
@keyframes stamp{0%{opacity:0;transform:scale(2.6) rotate(-30deg)}100%{opacity:1;transform:rotate(-8deg)}}
'''
def post(name,html): G.STORY=False; G.shot(name+'-post',html)
def story(name,html,secs):
    G.STORY=True; p=f'{G.OUT}/{name}-story.html'; open(p,'w').write(html)
    fd=f'{D}/frames-{name}'; os.makedirs(fd+'/frames',exist_ok=True)
    n=int(secs*30)
    env={**os.environ,'NODE_PATH':subprocess.check_output(['npm','root','-g']).decode().strip()}
    subprocess.run(['node',D+'/rec.js',p,str(n)],check=True,cwd=fd,env=env)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i',fd+'/frames/f%04d.jpg','-frames:v',str(n),'-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',f'{G.OUT}/tmp.mp4'],check=True)
    os.replace(f'{G.OUT}/tmp.mp4',f'{G.OUT}/{name}-story.mp4')
    Image.open(f'{fd}/frames/f{n-1:04d}.jpg').save(f'{G.OUT}/{name}-story-end.jpg')
def still(name,html,secs):
    """only last frame, for checking"""
    G.STORY=True; p=f'{G.OUT}/{name}-story.html'; open(p,'w').write(html)
    fd=f'{D}/frames-{name}'; os.makedirs(fd+'/frames',exist_ok=True); n=int(secs*30)
    env={**os.environ,'NODE_PATH':subprocess.check_output(['npm','root','-g']).decode().strip()}
    subprocess.run(['node',D+'/rec.js',p,str(n),f'{n//3},{n-1}'],check=True,cwd=fd,env=env)
    Image.open(f'{fd}/frames/f{n-1:04d}.jpg').save(f'{G.OUT}/{name}-story-end.jpg')
    Image.open(f'{fd}/frames/f{n//3:04d}.jpg').save(f'{G.OUT}/{name}-story-mid.jpg')
