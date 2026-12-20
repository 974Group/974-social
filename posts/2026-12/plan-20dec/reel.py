# Garmin CIRQA magnetic reel (20 Dec 2026): 10 colours cut to the beat, 1080x1920.
import sys, os, subprocess
import importlib.util as U
_s=U.spec_from_file_location('plan20',os.path.dirname(os.path.abspath(__file__))+'/gen.py'); P=U.module_from_spec(_s); _s.loader.exec_module(P)
G=P.G; CQ=P.CQ
D=os.path.dirname(os.path.abspath(__file__)); F=D+'/reel'; os.makedirs(F,exist_ok=True); G.OUT=F
BG={'black':'#D9DCE2','white':'#2B2F38','starlight':'#6B5A45','grey':'#F0EEE9','dark-blue':'#E6D7B8','wine-red':'#F3E3D6','pink':'#3A2230','orange':'#14324A','lime':'#26301A','army-green':'#EDE6D3'}
DARK={'white','starlight','pink','orange','lime'}
CSS='body{font-family:Cairo}'
def frame(k,name,intro=False,end=False):
    bg=BG[k]; ink='#fff' if k in DARK else '#111'
    top=('ثانية وحدة..<br>ويتسكر 🧲' if intro else ('اطلبه من<br><span class="en">974group.net</span>' if end else 'يتسكر بالمغناطيس'))
    fs=118 if (intro or end) else 84
    body=f'''<div class="abs" style="inset:0;background:{bg}"></div><!--/bk-->
<img class="abs" src="file://{G.LW if ink=='#fff' else G.LB}" style="left:50%;transform:translateX(-50%);top:-150px;height:46px">
<div class="abs ar" style="left:40px;right:40px;top:-40px;text-align:center;color:{ink};font-weight:900;font-size:{fs}px;line-height:1.1">{top}</div>
<img class="abs" src="file://{CQ}{k}-cut.png" style="left:{150 if (intro or end) else 90}px;top:{320 if (intro or end) else 220}px;width:{780 if (intro or end) else 900}px;filter:drop-shadow(0 40px 40px rgba(0,0,0,.35))">
<div class="abs en" style="left:0;right:0;top:1130px;text-align:center;color:{ink};font-weight:900;font-size:{40 if not end else 34}px;letter-spacing:6px;text-transform:uppercase">{'GARMIN CIRQA · MAGNETIC' if (intro or end) else name}</div>
<div class="abs" style="left:0;right:0;top:1200px;text-align:center;color:{ink};direction:rtl"><span class="en" style="font-weight:900;font-size:110px">99</span><span style="font-weight:900;font-size:40px"> ر.ق</span></div>'''
    return G.doc(bg,ink,body,pf_ink=ink,extra=CSS+('' if end else '.pf{display:none}'))
G.STORY=True
seq=[('black','',1)]+[(k,n,0) for k,n in P.CQC]+[('black','',2)]
names=[]
for i,(k,n,t) in enumerate(seq):
    nm=f'f{i:02d}'; G.shot(nm,frame(k,n,intro=t==1,end=t==2),1920); names.append(nm)
# durations: intro 1.6s, colours 0.6s each, end 2.4s
lst=F+'/list.txt'
with open(lst,'w') as f:
    for i,nm in enumerate(names):
        d=1.6 if i==0 else (2.4 if i==len(names)-1 else 0.6)
        f.write(f"file '{F}/{nm}.png'\nduration {d}\n")
    f.write(f"file '{F}/{names[-1]}.png'\n")
out=D+'/out/974-20dec-cirqa-reel.mp4'
subprocess.run(['ffmpeg','-y','-f','concat','-safe','0','-i',lst,'-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-shortest','-vf','scale=1080:1920,fps=30,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','128k','-movflags','+faststart',out],check=True,capture_output=True)
subprocess.run(['cp',F+'/f00.png',D+'/out/974-20dec-cirqa-reel-cover.png'])
print(out)
