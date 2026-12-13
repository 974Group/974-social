# Mesh Whoop bands (stainless steel, 974 laser-engraved): silver/black 279, gold/rose gold 299. Post: boutique shelf + logo zoom. Story: animated colour carousel with shine sweep.
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-12/bundle-days'); from common import *
D2=os.path.dirname(os.path.abspath(__file__)); G.OUT=D2+'/out'; os.makedirs(G.OUT,exist_ok=True)
C={k:f'{D2}/cut/{k}.png' for k in ['silver','black','gold','rose-gold']}
NAME={'silver':'Silver','black':'Black','gold':'Gold','rose-gold':'Rose gold'}
PR={'silver':279,'black':279,'gold':299,'rose-gold':299}
BG='#1B1A1D'; ST='#E9E6E1'
CSS=G.CTA_CSS+ANIM+f'''
.bx{{position:absolute;display:flex;flex-direction:column;align-items:center}}
.bx img{{object-fit:contain;filter:drop-shadow(0 22px 24px rgba(0,0,0,.55))}}
.bx i{{font-style:normal;font-family:Poppins;font-weight:600;font-size:18px;letter-spacing:3px;text-transform:uppercase;color:#cfc9c0;margin-top:10px}}
.bx b{{font-family:Poppins;font-weight:800;font-size:26px;color:#fff;direction:rtl}}
.zoom{{position:absolute;border-radius:50%;overflow:hidden;border:4px solid {GO};box-shadow:0 20px 40px rgba(0,0,0,.5)}}
.zoom img{{width:100%;height:100%;object-fit:cover}}
'''
def post_html():
    order=['silver','black','gold','rose-gold']; xs=[30,290,550,810]
    bands=''.join(f'<div class="bx" style="left:{x}px;top:600px;width:240px"><img src="file://{C[k]}" style="height:260px;max-width:240px"><i>{NAME[k]}</i><b>{N(PR[k])} <span style="font-family:Cairo;font-size:20px">ر.ق</span></b></div>' for k,x in zip(order,xs))
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 35%,#3A3740 0%,{BG} 60%,#0E0D10 100%)"></div>
<div class="abs" style="left:0;right:0;top:860px;height:4px;background:linear-gradient(90deg,transparent,rgba(201,162,75,.6),transparent)"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:50px;top:52px;height:44px">
<div class="abs en" style="right:50px;top:62px;font-weight:700;font-size:18px;letter-spacing:7px;color:{GO}">MESH · STAINLESS STEEL</div>
<div class="abs" style="right:50px;left:420px;top:130px;direction:rtl;text-align:right;color:#fff">
 <div style="font-weight:900;font-size:68px;line-height:1.12">ستيل يلمع..<br><span style="color:{GO}">من الدوام للعشا</span></div>
 <div style="font-weight:700;font-size:26px;opacity:.85;margin-top:12px">سير <span class="en">Mesh</span> ستانلس ستيل لـ <span class="en">Whoop 5.0</span> و <span class="en">MG</span><br>وشعار <span class="en">974</span> محفور بالليزر على القفل</div>
</div>
<div class="zoom" style="left:60px;top:130px;width:320px;height:320px"><img src="file://{D2}/zoom.jpg"></div>
<div class="abs en" style="left:60px;top:462px;width:320px;text-align:center;font-weight:600;font-size:16px;letter-spacing:4px;color:{GO}">LASER-ENGRAVED 974</div>
{bands}
<div class="abs" style="left:50px;right:50px;top:1070px;display:flex;align-items:center;justify-content:space-between;direction:rtl">
 <span style="color:#cfc9c0;font-weight:700;font-size:22px">سير فقط · جهاز <span class="en">Whoop</span> مب داخل</span>{G.cta('اختار لونك',GO,BG)}
</div>'''
    return G.doc(BG,'#fff',body,pf_ink='#fff',extra=CSS)
def story_html():
    order=['silver','black','gold','rose-gold']; n=len(order); seg=2.0
    slides=''
    for i,k in enumerate(order):
        d=0.8+i*seg
        slides+=f'''<div class="abs" style="left:0;right:0;top:330px;height:760px;opacity:0;animation:{'slide' if i<n-1 else 'slidein'} {seg+.1:.1f}s cubic-bezier(.3,.7,.3,1) {d:.1f}s both">
 <img src="file://{C[k]}" style="position:absolute;left:0;right:0;margin:auto;top:20px;height:560px;filter:drop-shadow(0 30px 30px rgba(0,0,0,.6))">
 <div style="position:absolute;left:0;right:0;top:610px;text-align:center"><div class="en" style="font-weight:600;font-size:30px;letter-spacing:8px;text-transform:uppercase;color:#cfc9c0">{NAME[k]}</div>
 <div style="font-weight:900;font-size:56px;color:#fff;direction:rtl">{N(PR[k])} <span style="font-size:32px">ر.ق</span></div></div></div>'''
    last=order[-1]
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 40%,#3A3740 0%,{BG} 55%,#0B0A0C 100%)"></div>
<div class="abs" style="left:-40%;top:0;bottom:0;width:30%;background:linear-gradient(100deg,transparent,rgba(255,255,255,.10),transparent);animation:shine 2s ease-in-out .5s infinite"></div><!--/bk-->
<img class="abs" data-up src="file://{G.LW}" style="left:0;right:0;margin:auto;top:20px;height:44px">
<div class="abs" data-up style="left:0;right:0;top:90px;text-align:center;color:#fff;direction:rtl;animation-delay:.2s">
 <div class="en" style="font-weight:700;font-size:24px;letter-spacing:8px;color:{GO}">MESH · STAINLESS STEEL</div>
 <div style="font-weight:900;font-size:76px;line-height:1.1">أي لون يشبهك؟</div>
 <div style="font-weight:700;font-size:28px;opacity:.85">لـ <span class="en">Whoop 5.0</span> و <span class="en">MG</span> · شعار <span class="en">974</span> محفور بالليزر</div>
</div>
{slides}
<div class="abs" data-up style="left:0;right:0;top:1160px;text-align:center;direction:rtl;animation-delay:{0.8+n*seg:.1f}s"><span style="background:{GO};color:{BG};border-radius:30px;padding:4px 28px 8px;font-weight:900;font-size:30px">4 ألوان · من {P(279)}</span></div>'''
    extra=CSS+f'''@keyframes slide{{0%{{opacity:0;transform:translateX(500px) scale(.9)}}15%{{opacity:1;transform:none}}85%{{opacity:1;transform:none}}100%{{opacity:0;transform:translateX(-500px) scale(.9)}}}}
@keyframes slidein{{0%{{opacity:0;transform:translateX(500px) scale(.9)}}15%{{opacity:1;transform:none}}100%{{opacity:1;transform:none}}}}
@keyframes shine{{from{{transform:translateX(0)}}to{{transform:translateX(1900px)}}}}'''
    # last slide stays: override for last
    html=G.doc(BG,'#fff',body,pf_ink='#fff',extra=extra)
    return html
if __name__=='__main__':
    G.STORY=False; G.shot('974-mesh-post',post_html())
    G.STORY=True; (story if 'full' in sys.argv else still)('974-mesh',story_html(),10)
