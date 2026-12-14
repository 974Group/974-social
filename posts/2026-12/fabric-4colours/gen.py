# Whoop 5 fabric bands: Lime, Hot pink, Aqua + NEW Dusty Rose (99). Owner photos 14 Dec. Post = 2x2 colour tiles, story = colour-wash carousel.
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-12/bundle-days'); from common import *
D2=os.path.dirname(os.path.abspath(__file__)); G.OUT=D2+'/out'; os.makedirs(G.OUT,exist_ok=True)
C=lambda k:f'file://{D2}/cut/{k}.png'
ORDER=['dusty-rose','lime','hot-pink','aqua']
NAME={'lime':'Lime','hot-pink':'Hot pink','aqua':'Aqua','dusty-rose':'Dusty Rose'}
COL={'lime':'#2FBF5A','hot-pink':'#E8436C','aqua':'#1FA3AE','dusty-rose':'#A9756B'}
TINT={'lime':'#DDF5E3','hot-pink':'#FCE0E7','aqua':'#D7F1F2','dusty-rose':'#F1E3DF'}
INK='#2A2326'; BG='#F7F4F2'
CSS=G.CTA_CSS+ANIM+'''
.tile{position:absolute;border-radius:30px;overflow:hidden}
.tile img{position:absolute;left:0;right:0;margin:auto;object-fit:contain;filter:drop-shadow(0 18px 18px rgba(0,0,0,.18))}
.tile .nm{position:absolute;left:0;right:0;text-align:center;font-family:Poppins;font-weight:700;letter-spacing:4px;text-transform:uppercase}
.new{position:absolute;background:#720842;color:#fff;font-family:Poppins;font-weight:800;letter-spacing:3px;border-radius:20px}
'''
EYEBROW='<span class="en">WHOOP 5.0 · MG · FABRIC</span>'

def post_html():
    pos=[(40,300),(550,300),(40,680),(550,680)]
    tiles=''
    for k,(x,y) in zip(ORDER,pos):
        new=f'<div class="new" style="left:22px;top:20px;font-size:18px;padding:4px 16px">NEW</div>' if k=='dusty-rose' else ''
        tiles+=f'''<div class="tile" style="left:{x}px;top:{y}px;width:490px;height:360px;background:{TINT[k]}">
 <img src="{C(k)}" style="top:22px;height:265px">{new}
 <div class="nm" style="top:302px;font-size:24px;color:{COL[k]}">{NAME[k]}</div></div>'''
    body=f'''<div class="abs" style="inset:0;background:{BG}"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:50px;top:52px;height:44px">
<div class="abs" style="left:50px;top:108px;font-weight:700;font-size:16px;letter-spacing:5px;color:#8a7f83">{EYEBROW}</div>
<div class="abs" style="right:50px;top:40px;direction:rtl;text-align:right;color:{INK}">
 <div style="font-weight:900;font-size:70px;line-height:1.12">لون لكل يوم..</div>
 <div style="font-weight:700;font-size:26px;opacity:.8;margin-top:6px">سيور قماش خفيفة وتتنفس · قفل فضي عليه <span class="en">974</span></div>
 <div style="font-weight:800;font-size:24px;color:#720842;margin-top:6px">ولون جديد: <span class="en">Dusty Rose</span></div>
</div>
{tiles}
<div class="abs" style="left:50px;right:50px;top:1075px;display:flex;align-items:center;justify-content:space-between;direction:rtl;color:{INK}">
 <div><div style="font-weight:900;font-size:50px">{P(99)}</div><div style="font-weight:700;font-size:20px;opacity:.7">سير فقط · جهاز <span class="en">Whoop</span> مب داخل</div></div>{G.cta('اختار لونك','#720842','#fff')}
</div>'''
    return G.doc(BG,INK,body,pf_ink=INK,extra=CSS)

def story_html():
    seg=1.9; t0=0.9; n=len(ORDER)
    washes=''; slides=''
    for i,k in enumerate(ORDER):
        d=t0+i*seg; last=i==n-1
        washes+=f'<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 45%,{TINT[k]} 0%,{TINT[k]} 40%,{BG} 100%);opacity:0;animation:wash {seg:.1f}s ease {d:.1f}s both"></div>'
        new=f'<div class="new" style="left:0;right:0;margin:auto;width:150px;text-align:center;top:-10px;font-size:26px;padding:6px 0">NEW</div>' if k=='dusty-rose' else ''
        slides+=f'''<div class="abs" style="left:0;right:0;top:320px;height:820px;opacity:0;animation:{'slide' if not last else 'slideout'} {seg+.1:.1f}s cubic-bezier(.3,.7,.3,1) {d:.1f}s both">{new}
 <img src="{C(k)}" style="position:absolute;left:0;right:0;margin:auto;top:60px;height:600px;filter:drop-shadow(0 30px 28px rgba(0,0,0,.2))">
 <div class="en" style="position:absolute;left:0;right:0;top:700px;text-align:center;font-weight:700;font-size:52px;letter-spacing:10px;text-transform:uppercase;color:{COL[k]}">{NAME[k]}</div></div>'''
    tf=t0+n*seg
    row=''.join(f'<img src="{C(k)}" style="height:260px;margin:0 4px;filter:drop-shadow(0 16px 14px rgba(0,0,0,.18))">' for k in ORDER)
    body=f'''<div class="abs" style="inset:0;background:{BG}"></div>{washes}<!--/bk-->
<img class="abs" data-up src="file://{G.LB}" style="left:0;right:0;margin:auto;top:20px;height:44px">
<div class="abs" data-up style="left:0;right:0;top:90px;text-align:center;direction:rtl;color:{INK};animation-delay:.2s">
 <div style="font-weight:700;font-size:22px;letter-spacing:6px;color:#8a7f83">{EYEBROW}</div>
 <div style="font-weight:900;font-size:80px;line-height:1.1">على أي لون مزاجك؟</div>
</div>
{slides}
<div class="abs" style="left:0;right:0;top:480px;display:flex;justify-content:center;opacity:0;animation:pop .6s cubic-bezier(.3,1.4,.5,1) {tf:.1f}s both">{row}</div>
<div class="abs" style="left:0;right:0;top:800px;text-align:center;direction:rtl;color:{INK};opacity:0;animation:up .6s ease {tf+.3:.1f}s both">
 <div class="en" style="font-weight:600;font-size:26px;letter-spacing:5px;color:#8a7f83">DUSTY ROSE · LIME · HOT PINK · AQUA</div>
 <div style="font-weight:900;font-size:72px;margin-top:10px">{P(99)}</div>
 <div style="font-weight:800;font-size:32px;color:#720842">اطلبه من الموقع</div>
</div>'''
    extra=CSS+'''@keyframes slide{0%{opacity:0;transform:translateX(520px) rotate(8deg)}16%{opacity:1;transform:none}84%{opacity:1;transform:none}100%{opacity:0;transform:translateX(-520px) rotate(-8deg)}}
@keyframes slideout{0%{opacity:0;transform:translateX(520px) rotate(8deg)}16%{opacity:1;transform:none}80%{opacity:1;transform:none}100%{opacity:0;transform:scale(.6)}}
@keyframes wash{0%{opacity:0}15%{opacity:1}85%{opacity:1}100%{opacity:0}}'''
    return G.doc(BG,INK,body,pf_ink=INK,extra=extra)

if __name__=='__main__':
    post('974-fabric-4',post_html())
    G.STORY=True; h=story_html()
    (story if 'full' in sys.argv else still)('974-fabric-4',h,10.5)

def story_still_html():
    k='dusty-rose'
    others=''.join(f'<div style="display:flex;flex-direction:column;align-items:center;margin:0 18px"><img src="{C(o)}" style="height:170px;filter:drop-shadow(0 12px 10px rgba(0,0,0,.15))"><span class="en" style="font-weight:700;font-size:18px;letter-spacing:3px;color:{COL[o]};margin-top:6px;text-transform:uppercase">{NAME[o]}</span></div>' for o in ['lime','hot-pink','aqua'])
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 38%,#F6E9E5 0%,#EAD6D0 55%,#D9BDB5 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:0;right:0;margin:auto;top:20px;height:44px">
<div class="abs" style="left:0;right:0;top:95px;text-align:center;direction:rtl;color:{INK}">
 <div class="new" style="position:static;display:inline-block;font-size:22px;padding:5px 22px">NEW COLOUR</div>
 <div class="en" style="font-weight:800;font-size:96px;line-height:1.05;color:{COL[k]};margin-top:14px">Dusty Rose</div>
 <div style="font-weight:800;font-size:34px">لون جديد لسيور القماش · <span class="en">Whoop 5.0</span> و <span class="en">MG</span></div>
</div>
<img class="abs" src="{C(k)}" style="left:0;right:0;margin:auto;top:360px;height:560px;filter:drop-shadow(0 30px 28px rgba(80,40,30,.28))">
<div class="abs" style="left:0;right:0;top:950px;text-align:center;direction:rtl;font-weight:700;font-size:24px;color:#6d5a5e">وبعد متوفر بـ</div>
<div class="abs" style="left:0;right:0;top:990px;display:flex;justify-content:center">{others}</div>
<div class="abs" style="left:0;right:0;top:1225px;text-align:center;direction:rtl;color:{INK}"><span style="font-weight:900;font-size:56px">{P(99)}</span> <span style="font-weight:800;font-size:30px;color:#720842">· اطلبه من الموقع</span></div>'''
    return G.doc(BG,INK,body,pf_ink=INK,extra=CSS)

if 'still-story' in sys.argv:
    G.STORY=True; G.shot('974-fabric-4-story-still',story_still_html(),1920)
