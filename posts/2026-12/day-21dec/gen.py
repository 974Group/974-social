# Daily plan 21 Dec 2026: 4 feed posts (1080x1350) + 4 follow-up stories + 20:00 quiz story background.
# 10:00 Fitbit Air magnetic woven 89 | 13:30 974 Guards Yellow/Pink 209 (was 249) | 19:30 Plain face mask reel 39 | 21:30 Alpine Loop 79 (was 99)
import sys, os, subprocess
sys.path.insert(0,'/home/claude/974-social/templates'); import payfoot
R='/home/claude/974-social/'
D=os.path.dirname(os.path.abspath(__file__)); OUT=D+'/out'; os.makedirs(OUT,exist_ok=True)
SP='/tmp/claude-0/-home-claude-974-social/3dac38ed-b8e3-523e-b4f4-41cb3d02f5eb/scratchpad/fonts/package/files/'
LW=R+'posts/2026-11/pilates-socks/src/logo-white.png'
LB=R+'posts/2026-11/pilates-socks/src/logo-black.png'
FA=R+'products/fitbit-air-magnetic/'
GG=R+'posts/2026-11/summer-goggles/cut/'
MK=R+'posts/2026-11/face-mask/src/cut/'
AL=R+'products/apple-loops/cut/'
FONTS=f'''@font-face{{font-family:'Cairo';font-weight:200 1000;src:url(file://{SP}cairo-arabic-wght-normal.woff2);unicode-range:U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF,U+200C-200E}}
@font-face{{font-family:'Cairo';font-weight:200 1000;src:url(file://{SP}cairo-latin-wght-normal.woff2);unicode-range:U+0000-00FF,U+2000-206F}}
@font-face{{font-family:'Poppins';font-weight:500;src:url(file:///usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf)}}
@font-face{{font-family:'Poppins';font-weight:700;src:url(file:///usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf)}}
@font-face{{font-family:'Poppins';font-weight:900;src:url(file:///usr/share/fonts/truetype/google-fonts/Poppins-Black.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}} .abs{{position:absolute}} .en{{font-family:Poppins;direction:ltr;unicode-bidi:isolate}}
.ar{{direction:rtl}} .c{{left:0;right:0;text-align:center}}
body{{width:1080px;font-family:Cairo;position:relative;overflow:hidden}}
.pf{{position:absolute;left:28px;right:28px;bottom:30px}}
.kick{{font-family:Poppins;font-weight:700;letter-spacing:6px;font-size:20px}}
.pr{{display:inline-flex;align-items:baseline;gap:10px;direction:rtl;border-radius:60px;font-weight:900}}
.old{{font-family:Poppins;font-weight:700;text-decoration:line-through;opacity:.6}}
.dm{{display:inline-block;border-radius:24px;padding:14px 34px 20px;font-weight:900;direction:rtl}}'''
def doc(bg,ink,body,H,pf_ink=None,extra='',foot=True):
    pf=f'<div class="pf" style="{"bottom:250px" if H==1920 else ""}">{payfoot.html()}</div>' if foot else ''
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}
body{{height:{H}px;background:{bg};color:{ink}}}
{payfoot.css(1.0,text=pf_ink or ink,label=pf_ink or ink)}
{extra}</style></head><body>{body}{pf}</body></html>'''
def shot(name,html,H):
    p=os.path.join(OUT,name+'.html'); open(p,'w').write(html)
    js=f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const pg=await b.newPage({{viewport:{{width:1080,height:{H}}}}});await pg.goto('file://{p}');await pg.waitForTimeout(700);await pg.screenshot({{path:'{OUT}/{name}.png'}});await b.close();}})()"
    subprocess.run(['node','-e',js],check=True)

# ---------- 1. Fitbit Air magnetic woven (10:00 / 11:00) ----------
FA_COLS=[('black','Black'),('dark-blue','Navy'),('wine-red','Maroon'),('green','Green'),('dark-gray','Dark Gray'),('light-gray','Light Gray'),('starlight','Beige'),('white','White')]
def fa_post():
    ink='#1E2A2A'
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(90% 70% at 50% 55%,#F3F1EC 0%,#E3DFD6 70%,#D3CEC2 100%)"></div>
<img class="abs" src="file://{LB}" style="left:56px;top:56px;height:42px">
<div class="abs kick" style="right:56px;top:66px;color:#6B675C">FITBIT AIR · MAGNETIC</div>
<div class="abs ar" style="right:56px;top:120px;font-weight:900;font-size:96px;line-height:1.08;color:{ink}">بدون قفل..<br><span style="color:#8A2433">يتسكر بالمغناطيس</span></div>
<div class="abs ar" style="right:58px;top:350px;font-weight:700;font-size:32px;color:#4D4A42">منسوج مطاطي خفيف، يتضبط على أي معصم بثانية</div>
<img class="abs" src="file://{FA}green-cut.png" style="left:70px;top:470px;height:560px;transform:rotate(-14deg);filter:drop-shadow(0 26px 26px rgba(0,0,0,.25))">
<img class="abs" src="file://{FA}black-cut.png" style="left:370px;top:430px;height:620px;filter:drop-shadow(0 30px 30px rgba(0,0,0,.3))">
<img class="abs" src="file://{FA}wine-red-cut.png" style="left:600px;top:470px;height:560px;transform:rotate(14deg);filter:drop-shadow(0 26px 26px rgba(0,0,0,.25))">
<div class="abs" style="right:56px;top:1095px"><div class="pr" style="background:{ink};color:#F3F1EC;padding:10px 34px 16px;font-size:34px"><span class="en" style="font-size:52px">89</span> ر.ق</div></div>
<div class="abs ar" style="left:56px;top:1112px;font-weight:800;font-size:30px;color:{ink}"><span class="en">8</span> ألوان · سير فقط بدون الجهاز</div>'''
    return doc('#E3DFD6',ink,body,1350)
def fa_story():
    ink='#F3F1EC'
    tiles=''.join(f'<div class="t"><img src="file://{FA}{k}-cut.png"><i class="en">{n}</i></div>' for k,n in FA_COLS)
    body=f'''<div class="abs" style="inset:0;background:#1E2A2A"></div>
<img class="abs" src="file://{LW}" style="left:50%;transform:translateX(-50%);top:40px;height:40px">
<div class="abs kick c" style="top:250px;color:#9FB3AE">FITBIT AIR · MAGNETIC WOVEN</div>
<div class="abs ar c" style="top:290px;font-weight:900;font-size:84px;color:{ink}">أي لون يناسبك؟</div>
<div class="abs" style="left:60px;right:60px;top:450px;display:grid;grid-template-columns:repeat(4,1fr);gap:18px">{tiles}</div>
<div class="abs c" style="top:1290px"><div class="dm" style="background:#F3F1EC;color:#1E2A2A;font-size:40px">اطلبه من <span class="en">974group.net</span></div></div>
<div class="abs ar c" style="top:1400px;font-weight:800;font-size:34px;color:#C9D6D2"><span class="en">89</span> ر.ق · يتسكر بالمغناطيس</div>'''
    extra='.t{background:rgba(255,255,255,.06);border-radius:26px;height:380px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px}.t img{height:290px;filter:drop-shadow(0 12px 12px rgba(0,0,0,.4))}.t i{font-style:normal;font-weight:700;font-size:20px;color:#C9D6D2;letter-spacing:1px}'
    return doc('#1E2A2A',ink,body,1920,pf_ink=ink,extra=extra)

# ---------- 2. 974 Guards Yellow / Pink (13:30 / 14:30) ----------
def gg_post():
    ink='#2B1A06'
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(120% 80% at 70% 30%,#FBF0D2 0%,#F1D79E 55%,#E2BC78 100%)"></div>
<div class="abs en" style="left:-30px;top:360px;font-weight:900;font-size:330px;line-height:.8;color:rgba(110,70,20,.09);letter-spacing:-12px">2 IN 1</div>
<img class="abs" src="file://{LB}" style="left:56px;top:56px;height:42px">
<div class="abs kick" style="right:56px;top:66px;color:#7A5418">2 IN 1 · YELLOW · PINK</div>
<div class="abs ar" style="right:56px;top:115px;font-weight:900;font-size:92px;line-height:1.08;color:{ink}">الأصفر يرجع<br><span style="color:#B06D0A">للموسم 🟡</span></div>
<img class="abs" src="file://{GG}yellow.png" style="left:60px;top:400px;width:860px;transform:rotate(-6deg);filter:drop-shadow(0 30px 30px rgba(90,55,10,.35))">
<img class="abs" src="file://{GG}pink.png" style="left:420px;top:700px;width:600px;transform:rotate(5deg);filter:drop-shadow(0 26px 26px rgba(90,55,10,.3))">
<div class="abs ar" style="right:56px;top:1030px;display:flex;gap:10px">
 <span class="tg">بولرايزد + حماية <span class="en">UV</span></span><span class="tg">عدستين بالعلبة</span><span class="tg">إطار <span class="en">TR90</span> خفيف</span></div>
<div class="abs" style="right:56px;top:1105px"><div class="pr" style="background:{ink};color:#FBF0D2;padding:8px 32px 14px;font-size:32px"><span class="en" style="font-size:52px">209</span> ر.ق <span class="old" style="font-size:30px">249</span></div></div>
<div class="abs en" style="left:56px;top:1125px;font-weight:700;font-size:26px;letter-spacing:3px;color:{ink}">YELLOW · PINK</div>'''
    extra='.tg{background:rgba(255,255,255,.7);border-radius:30px;padding:4px 18px 8px;font-weight:800;font-size:24px;color:#2B1A06}'
    return doc('#F1D79E',ink,body,1350,extra=extra)
def gg_story():
    ink='#FBF0D2'
    def card(k,n,bg):
        return f'''<div class="cd" style="background:{bg}"><img src="file://{GG}{k}.png"><div class="en nm">{n}</div>
<div class="pr" style="color:#2B1A06;font-size:30px"><span class="en" style="font-size:78px">209</span> ر.ق</div><div class="old" style="font-size:34px;color:#2B1A06">249</div></div>'''
    body=f'''<div class="abs" style="inset:0;background:#2B1A06"></div>
<img class="abs" src="file://{LW}" style="left:50%;transform:translateX(-50%);top:40px;height:40px">
<div class="abs kick c" style="top:250px;color:#E2BC78">2 IN 1 · YELLOW · PINK</div>
<div class="abs ar c" style="top:285px;font-weight:900;font-size:80px;color:{ink}">لونين بسعر أقل</div>
<div class="abs" style="left:50px;right:50px;top:440px;display:flex;gap:24px;direction:rtl">{card('yellow','YELLOW','#F6D774')}{card('pink','PINK','#F4BFCB')}</div>
<div class="abs c" style="top:1300px"><div class="dm" style="background:#F6D774;color:#2B1A06;font-size:40px">اطلبها من <span class="en">974group.net</span></div></div>
<div class="abs ar c" style="top:1410px;font-weight:700;font-size:30px;color:#E2BC78">باقي <span class="en">24</span> أصفر و <span class="en">9</span> وردي</div>'''
    extra='.cd{flex:1;border-radius:34px;height:800px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px}.cd img{width:440px;transform:rotate(-8deg);filter:drop-shadow(0 20px 20px rgba(60,30,0,.35));margin-bottom:30px}.nm{font-weight:700;letter-spacing:6px;font-size:24px;color:#2B1A06}'
    return doc('#2B1A06',ink,body,1920,pf_ink=ink,extra=extra)

# ---------- 3. Plain face mask (19:30 reel cover / 20:30 story) ----------
MASKS=['red','orange','skyblue','pink','green','royalblue','lilac','white','hotpink','khaki','purple','grey','cream','navy','lightgreen','brightred','beige','armygreen','babyblue','lightpurple','brown','darkgrey']  # 22 in stock, black is sold out
def mk_frame(k,H):
    t=(H-1350)//2
    body=f'''<div class="abs" style="inset:0;background:#141414"></div>
<img class="abs" src="file://{LW}" style="left:50%;transform:translateX(-50%);top:{t+50}px;height:40px">
<div class="abs ar c" style="top:{t+120}px;font-weight:900;font-size:86px;color:#fff">الماسك اللي الكل لابسه</div>
<img class="abs" src="file://{MK}{k}.png" style="left:50%;transform:translateX(-50%);top:{t+330}px;height:720px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.6))">
<div class="abs c" style="top:{t+1110}px"><div class="pr" style="background:#fff;color:#141414;padding:8px 34px 14px;font-size:32px"><span class="en" style="font-size:52px">39</span> ر.ق</div></div>
<div class="abs ar c" style="top:{t+1215}px;font-weight:800;font-size:30px;color:#bbb"><span class="en">22</span> لون · اطلبه من <span class="en">974group.net</span></div>'''
    return doc('#141414','#fff',body,H,foot=False)
def mk_story():
    tiles=''.join(f'<img src="file://{MK}{k}.png">' for k in MASKS[:20])
    body=f'''<div class="abs" style="inset:0;background:#F1EFEA"></div>
<img class="abs" src="file://{LB}" style="left:50%;transform:translateX(-50%);top:40px;height:40px">
<div class="abs ar c" style="top:240px;font-weight:900;font-size:78px;color:#141414">لون لكل تمرين 🎨</div>
<div class="abs ar c" style="top:350px;font-weight:700;font-size:32px;color:#555">الماسك · <span class="en">39</span> ر.ق · <span class="en">22</span> لون</div>
<div class="abs" style="left:50px;right:50px;top:440px;display:grid;grid-template-columns:repeat(5,1fr);gap:6px">{tiles}</div>
<div class="abs c" style="top:1300px"><div style="display:inline-block;border:4px dashed #999;border-radius:22px;padding:20px 60px;font-weight:800;font-size:30px;color:#888;direction:rtl">مكان ستيكر الرابط: اطلبه من الموقع</div></div>'''
    extra='.abs img{width:100%}'
    return doc('#F1EFEA','#141414',body,1920,extra=extra).replace('.abs img{width:100%}','.abs>img{width:auto} div[style*=grid] img{width:100%;height:180px;object-fit:contain;filter:drop-shadow(0 6px 6px rgba(0,0,0,.15))}')

# ---------- 4. Alpine Loop (21:30 / 22:30) ----------
def al_post():
    ink='#F2EDE2'
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(100% 80% at 50% 55%,#4A5240 0%,#2E3428 70%,#22271E 100%)"></div>
<img class="abs" src="file://{LW}" style="left:56px;top:56px;height:42px">
<div class="abs kick" style="right:56px;top:66px;color:#B9C2A2">ALPINE LOOP</div>
<div class="abs ar" style="right:56px;top:115px;font-weight:900;font-size:110px;line-height:1.05;color:{ink}"><span class="en">79</span> بس..<br><span style="color:#D9C58A;font-size:84px">وتغيّر ستايلك</span></div>
<div class="abs ar" style="right:58px;top:375px;font-weight:700;font-size:32px;color:#C9CDB8">سير <span class="en">Alpine Loop</span> لـ <span class="en">Apple Watch</span> · للشباب والبنات</div>
<img class="abs" src="file://{AL}alpine-starlight.png" style="left:40px;top:470px;width:560px;transform:rotate(-8deg);filter:drop-shadow(0 26px 26px rgba(0,0,0,.45))">
<img class="abs" src="file://{AL}alpine-black.png" style="left:470px;top:500px;width:560px;transform:rotate(8deg);filter:drop-shadow(0 26px 26px rgba(0,0,0,.45))">
<div class="abs" style="right:56px;top:1100px"><div class="pr" style="background:#D9C58A;color:#22271E;padding:8px 32px 14px;font-size:32px"><span class="en" style="font-size:52px">79</span> ر.ق <span class="old" style="font-size:30px">99</span></div></div>
<div class="abs ar" style="left:56px;top:1118px;font-weight:800;font-size:28px;color:{ink}">اطلبه من <span class="en">974group.net</span></div>'''
    return doc('#2E3428',ink,body,1350)
def al_story():
    ink='#22271E'
    body=f'''<div class="abs" style="inset:0;background:#E9E4D6"></div>
<img class="abs" src="file://{LB}" style="left:50%;transform:translateX(-50%);top:40px;height:40px">
<div class="abs kick c" style="top:250px;color:#6E7358">ALPINE LOOP · 79 QAR</div>
<div class="abs ar c" style="top:285px;font-weight:900;font-size:80px;color:{ink}">اختار مقاسك</div>
<div class="abs" style="left:60px;right:60px;top:420px;height:560px;overflow:hidden;border-radius:30px;background:#D8D2C0"><img src="file://{AL}alpine-black.png" style="width:1800px;margin-left:-80px;margin-top:-560px"></div>
<div class="abs" style="left:60px;right:60px;top:1020px;display:flex;gap:24px;direction:rtl">
 <div class="sz"><b>Large</b><span class="en">44 · 45 · 46 · 49 mm</span></div>
 <div class="sz"><b>Small</b><span class="en">38 · 40 · 41 · 42 mm</span></div></div>
<div class="abs ar c" style="top:1300px;font-weight:800;font-size:34px;color:{ink}"><span class="en">79</span> ر.ق بدال <span class="old">99</span></div>'''
    extra='.sz{flex:1;background:#22271E;color:#F2EDE2;border-radius:30px;padding:34px 20px;display:flex;flex-direction:column;align-items:center;gap:10px}.sz b{font-family:Poppins;font-size:56px}.sz span{font-size:26px;color:#C9CDB8}'
    return doc('#E9E4D6',ink,body,1920,extra=extra)

# ---------- 20:00 quiz background ----------
def quiz():
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(120% 70% at 50% 40%,#FBF0D2 0%,#F1D79E 60%,#E2BC78 100%)"></div>
<img class="abs" src="file://{LB}" style="left:50%;transform:translateX(-50%);top:60px;height:40px">
<div class="abs ar c" style="top:240px;font-weight:900;font-size:110px;color:#2B1A06">خمن السعر 👀</div>
<div class="abs kick c" style="top:440px;color:#7A5418">2 IN 1 · YELLOW</div>
<img class="abs" src="file://{GG}yellow.png" style="left:90px;top:540px;width:900px;transform:rotate(-6deg);filter:drop-shadow(0 30px 30px rgba(90,55,10,.35))">
<div class="abs c" style="top:1150px"><div style="display:inline-block;border:4px dashed rgba(43,26,6,.4);border-radius:30px;width:820px;height:420px;padding-top:170px;font-weight:800;font-size:30px;color:rgba(43,26,6,.5);direction:rtl">مكان ستيكر Quiz</div></div>'''
    return doc('#F1D79E','#2B1A06',body,1920,foot=False)

if __name__=='__main__':
    for n,f,H in [('1-fitbit-magnetic-post',fa_post,1350),('1-fitbit-magnetic-story',fa_story,1920),
                  ('2-guards-yellow-pink-post',gg_post,1350),('2-guards-yellow-pink-story',gg_story,1920),
                  ('3-mask-reel-cover',lambda:mk_frame('red',1920),1920),('3-mask-story',mk_story,1920),
                  ('4-alpine-post',al_post,1350),('4-alpine-story',al_story,1920),('5-quiz-2000-story',quiz,1920)]:
        if len(sys.argv)>1 and not any(a in n for a in sys.argv[1:]): continue
        shot(n,f(),H); print(n)
