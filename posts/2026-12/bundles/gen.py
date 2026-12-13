# Bundles launch (13 Dec): general announcement of the new Bundles section. Post = 6-offer menu grid; story = big BUNDLES stack + "offer every day".
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
CR='/home/claude/974-social/site/bundles/cards/crop/_home_claude_974-social_posts_'
def c(p): return CR+p.replace('/','_')
M='#720842'; DK='#51022D'; GO='#C9A24B'; LT='#F4F1F2'
IMG={'bands':[c('2026-11/whoop5-silicone-all/cut/pink.png'),c('2026-11/whoop5-silicone-all/cut/navyyellow.png')],
 'goggles':[c('2026-12/brown-goggles/cut.png'),c('2026-11/face-mask/src/cut/black.png')],
 'nd':[c('2026-11/maroon-qatar/cut/p49m-0.png'),c('2026-11/grip-socks/cut/maroon.png')],
 'charm':[c('2026-11/whoop5-silicone-all/cut/black.png'),c('2026-11/enamel-charms/cut/03-pink-car.png')],
 'runner':[c('2026-11/runner-pro/cut/white.png'),c('2026-11/runner-pro/cut/blue.png')],
 'grip':[c('2026-11/grip-socks/cut/grey.png'),c('2026-11/grip-socks/cut/blue.png')]}
OFF=[('bands','5+1','السادس علينا'),('goggles','2+2','ماسكين ببلاش'),('nd','FREE','دلاغ مع العنابي'),
     ('charm','-50%','التشارم بالنص'),('runner','3 = 149','Runner Pro'),('grip','3 = 99','دلاغات Grip')]
CSS=G.CTA_CSS+f'''
.tl{{background:#fff;border-radius:28px;position:relative;overflow:hidden;display:flex;flex-direction:column;align-items:center;box-shadow:0 10px 24px rgba(81,2,45,.10)}}
.tl .im{{flex:1;min-height:0;width:100%;display:flex;align-items:center;justify-content:center;gap:4px;padding:12px 14px 0}}
.tl .im img{{height:100%;max-height:100%;max-width:48%;object-fit:contain;filter:drop-shadow(0 10px 12px rgba(81,2,45,.18))}}
.tl b{{font-family:Poppins;font-weight:900;color:{M};line-height:1;direction:ltr;white-space:nowrap}}
.tl span{{font-weight:800;color:{DK};direction:rtl;white-space:nowrap}}
.nd{{position:absolute;top:12px;left:12px;background:{GO};color:{DK};border-radius:20px;padding:0 12px 3px;font-weight:900;font-size:18px}}
'''
def tile(k,big,small,w,h,fb,fs,badge=False):
    imgs=''.join(f'<img src="file://{p}">' for p in IMG[k])
    bd='<div class="nd">لين <bdi dir="ltr" class="en">18</bdi> ديسمبر</div>' if badge else ''
    pt=' style="padding-top:50px"' if badge else ''
    return f'<div class="tl" style="width:{w}px;height:{h}px">{bd}<div class="im"{pt}>{imgs}</div><b style="font-size:{fb}px;margin-top:6px">{big}</b><span style="font-size:{fs}px;margin:2px 0 14px">{small}</span></div>'
def post():
    grid=''.join(tile(k,b,s,316,362,54,24,k=='nd') for k,b,s in OFF)
    body=f'''<div class="abs" style="inset:0;background:{LT}"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:50px;top:52px;height:44px">
<div class="abs en" style="right:50px;top:62px;font-weight:700;font-size:18px;letter-spacing:7px;color:{GO}">974 BUNDLES</div>
<div class="abs" style="left:50px;right:50px;top:110px;direction:rtl;text-align:right;color:{DK}">
 <div style="font-weight:900;font-size:72px;line-height:1.1">الباكج <span style="color:{M}">أوفر</span> من الحبة</div>
 <div style="font-weight:700;font-size:28px;opacity:.75;margin-top:4px"><bdi dir="ltr" class="en">6</bdi> عروض باكجات · الخصم ينزل في السلة بدون كود</div>
 <div style="display:inline-block;margin-top:12px;background:{M};color:#fff;border-radius:30px;padding:2px 22px 6px;font-weight:800;font-size:26px">العروض متوفرة في الموقع بس</div>
</div>
<div class="abs" style="left:40px;right:40px;top:348px;display:grid;grid-template-columns:repeat(3,316px);gap:20px;direction:rtl">{grid}</div>
<div class="abs" style="left:0;right:0;top:1130px;text-align:center">{G.cta('تسوّق من قسم Bundles',M,'#fff')}</div>'''
    return G.doc(LT,DK,body,extra=CSS)
def story():
    rows=[('bands','5+1'),('nd','FREE'),('charm','-50%'),('grip','3 = 99')]
    stack=''
    for i,(k,b) in enumerate(rows):
        y=420+i*182; flip=i%2
        imgs=''.join(f'<img src="file://{p}" style="height:140px;max-width:190px;object-fit:contain;filter:drop-shadow(0 12px 14px rgba(0,0,0,.35))">' for p in IMG[k])
        stack+=f'''<div class="abs" style="left:50px;right:50px;top:{y}px;height:165px;padding:0 40px;border-radius:40px;background:rgba(255,255,255,.08);border:2px solid rgba(201,162,75,.35);display:flex;align-items:center;justify-content:space-between;flex-direction:{'row-reverse' if flip else 'row'}">
<div style="display:flex;gap:10px">{imgs}</div><div class="en" style="font-weight:900;font-size:110px;color:{GO if k!='nd' else '#fff'};line-height:1">{b}</div></div>'''
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 40%,#8A1450 0%,{M} 40%,{DK} 80%)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:60px;top:30px;height:44px">
<div class="abs en" style="left:0;right:0;top:110px;text-align:center;font-weight:900;font-size:150px;letter-spacing:6px;color:#fff;line-height:1">BUNDLES</div>
<div class="abs" style="left:0;right:0;top:285px;text-align:center;color:#fff;direction:rtl">
 <div style="font-weight:900;font-size:56px;line-height:1.15">قسم جديد في الموقع.. <span style="color:{GO}">والعروض كثيرة</span></div>
</div>
{stack}
<div class="abs" style="left:0;right:0;top:1170px;text-align:center;color:#fff;direction:rtl;font-weight:800;font-size:34px">كل يوم بنكشف لكم عرض من العروض 👀</div>
<div class="abs" style="left:0;right:0;top:1238px;text-align:center;direction:rtl"><span style="background:{GO};color:{DK};border-radius:30px;padding:2px 26px 6px;font-weight:900;font-size:28px">العروض متوفرة في الموقع بس</span></div>'''
    return G.doc(DK,'#fff',body,pf_ink='#fff',extra=CSS)
if __name__=='__main__':
    G.STORY=False; G.shot('974-bundles-post',post())
    G.STORY=True; G.shot('974-bundles-story',story(),1920)
