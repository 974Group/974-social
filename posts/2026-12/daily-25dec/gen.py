# Daily plan 25 Dec 2026 (Friday). All 4 feed slots + the poll story were already scheduled in Buffer.
# Only missing piece: a story for the 20:30 Whoop silicone 24-colour reel -> 21:30 story «الأكثر طلباً هالأسبوع» (podium, top 3 colours by units 18-24 Dec).
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
R='/home/claude/974-social/'
F=R+'reels/2026-11/nov-deals/assets/fonts/'
G.FONTS=G.FONTS.replace(G.SP+'/aw/fonts/cairo-SLXVc1nY6HkvangtZmpQdkhzfH5lkSscQyyS8p4_RHH1.woff2',F+'cairo-ar.woff2').replace(G.SP+'/aw/fonts/cairo-SLXVc1nY6HkvangtZmpQdkhzfH5lkSscRiyS8p4_RA.woff2',F+'cairo-lat.woff2')
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
C=R+'posts/2026-11/whoop5-silicone-all/cut/'
M=R+'posts/2026-11/maroon-qatar/cut/p49m-50.png'
CSS=G.CTA_CSS+'''.h{direction:rtl;font-weight:900;line-height:1.16}
.kick{font-family:Poppins;font-weight:700;letter-spacing:6px;font-size:20px;direction:ltr}
.price{display:inline-flex;align-items:baseline;gap:10px;direction:rtl;font-weight:900;font-size:34px}
.price b{font-family:Poppins;font-weight:900;font-size:88px;line-height:1}
.bd{position:absolute;filter:drop-shadow(0 26px 22px rgba(40,20,25,.30))}
.pd{position:absolute;border-radius:26px 26px 0 0;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;padding-top:14px}
.pd b{font-family:Poppins;font-weight:900;line-height:1}
.pd i{font-style:normal;font-family:Poppins;font-weight:700;letter-spacing:3px;font-size:19px;margin-top:6px}'''

def si_story():
    G.STORY=True
    ink='#1E1E20'; mar='#7A1430'
    body=f'''<div class="abs" style="inset:0;background:radial-gradient(80% 50% at 50% 45%,#F4F3F1 0%,#E3E2DF 62%,#D2D1CD 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:50%;transform:translateX(-50%);top:20px;height:50px">
<div class="abs kick" style="left:0;right:0;text-align:center;top:96px;color:{mar}">WHOOP 5.0 · MG · SILICONE</div>
<div class="abs h" style="left:0;right:0;text-align:center;top:134px;font-size:100px;color:{ink}">الأكثر طلباً..<br><span style="color:{mar}">هالأسبوع</span></div>
<img class="bd" src="file://{C}whitegrey.png" style="left:40px;top:575px;height:345px">
<img class="bd" src="file://{C}blue.png" style="right:40px;top:650px;height:305px">
<img class="bd" src="file://{M}" style="left:50%;transform:translateX(-50%);top:420px;height:440px">
<div class="pd" style="left:40px;width:300px;top:920px;height:150px;background:#fff;color:{ink}"><b style="font-size:62px">2</b><i>WHITE &amp; GREY</i></div>
<div class="pd" style="left:350px;width:380px;top:860px;height:210px;background:{mar};color:#fff;box-shadow:0 -6px 30px rgba(122,20,48,.25)"><b style="font-size:84px">1</b><i>MAROON</i></div>
<div class="pd" style="right:40px;width:300px;top:960px;height:110px;background:#fff;color:{ink}"><b style="font-size:52px">3</b><i>BLUE</i></div>
<div class="abs" style="left:40px;right:40px;top:1070px;height:6px;background:rgba(30,30,32,.12)"></div>
<div class="abs h" style="left:0;right:0;text-align:center;top:1100px;font-size:33px;font-weight:700;color:#4A4A4E">24 لون بنفس السعر · سير فقط بدون الجهاز</div>
<div class="abs" style="left:0;right:0;top:1168px;display:flex;justify-content:center;align-items:center;gap:34px;direction:rtl">
 <div class="price" style="color:{ink}"><b>99</b> ر.ق</div>{G.cta('اختار لونك',mar,'#fff')}</div>'''
    return G.doc('#E3E2DF',ink,body,extra=CSS)

if __name__=='__main__':
    J={'2130-story-whoop-silicone-top3':(si_story,1920)}
    for k in (sys.argv[1:] or J):
        G.shot(k,J[k][0](),J[k][1])
