# Extra ad designs (16 Dec, round 2): Brown Edition Goggles (replaces LUSAIL; owner's own renders), MX Clear Goggles,
# Garmin CIRQA fabric 3.0, Fitbit Air nylon loop, The Runner Pro Socks V2. Helpers come from gen.py (run as __main__).
import __main__ as A
G, F, chips, price, en, logo, CSS = A.G, A.F, A.chips, A.price, A.en, A.logo, A.CSS
UP = '/mnt/user-data/uploads/'

def soft(x, y, w, h, src, extra=''):   # render on white background placed on a light colour: multiply drops the white
    return f'<img class="c" src="{F(src)}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;mix-blend-mode:multiply;{extra}">'

def feats(items, ink, acc=None):
    acc = acc or ink
    return ''.join(f'<div><div style="font-weight:900;font-size:33px;color:{acc}">{t}</div><div style="font-weight:600;font-size:22px;color:{ink};opacity:.75">{s}</div></div>' for t, s in items)

# ---------- Brown Edition Goggles ----------
BR1, BR2 = UP + 'cd90ba95-974-brown-angle-brown-lens.jpg', UP + 'bdc604ee-974-brown-angle-clear-lens.jpg'
def brown(story):
    ink, bg, acc = '#3B2414', '#EFE6DA', '#7A4E2D'
    if not story:
        body = f'''<div class="abs" style="inset:0;background:{bg}"></div>
<div class="abs en" style="left:0;right:0;top:330px;text-align:center;font-size:290px;font-weight:900;color:rgba(122,78,45,.08);line-height:1">BROWN</div><!--/bk-->
{logo(False)}<div class="abs trk" style="right:54px;top:62px;color:{acc}">974 GUARDS · BROWN EDITION</div>
<div class="abs h1" style="right:54px;top:118px;font-size:92px;color:{ink};text-align:right">لون البر.. على عيونك</div>
<div class="abs sub" style="right:56px;top:228px;font-size:30px;color:{ink};opacity:.8;text-align:right">قوقلز بني ترابي · عدستين مغناطيس تتبدّل بثانية</div>
{soft(90, 270, 900, 800, BR1)}
<div class="abs" style="left:54px;right:54px;top:1085px;display:flex;align-items:center;justify-content:space-between">{price(319, ink, '#fff')}{chips(['عدسة بني للنهار', 'عدسة فاتحة للّيل', 'ضد الضباب'], '#fff', ink)}</div>'''
    else:
        body = f'''<div class="abs" style="inset:0;background:{bg}"></div><!--/bk-->
{logo(False)}<div class="abs trk" style="right:54px;top:62px;color:{acc}">BROWN EDITION</div>
<div class="abs h1" style="right:54px;top:120px;font-size:100px;color:{ink};text-align:right">عدسة للشمس..<br>وعدسة للّيل</div>
{soft(90, 360, 900, 560, BR1)}
{soft(260, 880, 560, 330, BR2)}
<div class="abs sub" style="right:56px;top:1235px;font-size:29px;color:{ink};text-align:right">عدستين بالعلبة · تتبدّل باليد</div>
<div class="abs" style="left:54px;top:1205px">{price(319, ink, '#fff')}</div>'''
    return G.doc(bg, ink, body, ink, CSS)

# ---------- MX Clear Goggles ----------
MXD = 'products/mx-goggles/'
def mx(story):
    ink, bg, acc = '#14171A', '#F2F3F4', '#E2462B'
    if not story:
        trio = ''.join(f'<div style="text-align:center;width:320px"><img src="{F(MXD + k + "-front.jpg")}" style="width:320px;height:230px;object-fit:contain;mix-blend-mode:multiply"><div class="en" style="font-size:18px;font-weight:700;letter-spacing:3px;color:{ink}">{k.upper()}</div></div>' for k in ('black', 'white', 'grey'))
        body = f'''<div class="abs" style="inset:0;background:{bg}"></div><!--/bk-->
{logo(False)}<div class="abs trk" style="right:54px;top:62px;color:{acc}">974 GUARDS · MX CLEAR</div>
<div class="abs h1" style="right:54px;top:118px;font-size:92px;color:{ink};text-align:right">طلعة البر.. بعين صافية</div>
<div class="abs sub" style="right:56px;top:228px;font-size:30px;color:{ink};opacity:.8;text-align:right">قوقلز بعدسة شفافة للدباب والبقي · الصبح والليل</div>
{soft(140, 280, 800, 560, MXD + 'black-angle.jpg')}
<div class="abs" style="left:40px;right:40px;top:830px;display:flex;justify-content:space-between">{trio}</div>
<div class="abs" style="left:54px;right:54px;top:1110px;display:flex;align-items:center;justify-content:space-between">{price(109, acc, '#fff')}{chips([en('UV400'), 'ضد الخدش', 'إطار مرن'], '#fff', ink)}</div>'''
    else:
        body = f'''<div class="abs" style="inset:0;background:{bg}"></div><!--/bk-->
{logo(False)}<div class="abs trk" style="right:54px;top:62px;color:{acc}">MX CLEAR</div>
<div class="abs h1" style="right:54px;top:120px;font-size:100px;color:{ink};text-align:right">غبار ورمل؟<br>عيونك بأمان</div>
{soft(60, 400, 960, 680, MXD + 'grey-angle.jpg')}
<div class="abs" style="right:54px;top:1100px;width:800px">{chips(['فوم ثلاث طبقات', 'ستراب ما يزحلق', en('UV400')], '#fff', ink)}</div>
<div class="abs sub" style="right:56px;top:1230px;font-size:29px;color:{ink};text-align:right">أسود · أبيض · رمادي</div>
<div class="abs" style="left:54px;top:1205px">{price(109, acc, '#fff')}</div>'''
    return G.doc(bg, ink, body, ink, CSS)

# ---------- Garmin CIRQA fabric 3.0 ----------
C3 = 'products/garmin-cirqa-fabric3/cut/'
C3C = ['pink', 'purple', 'orange', 'light-pink', 'navy', 'green', 'black', 'starlight', 'cement-gray']
def cirqa3(story):
    ink, bg = '#2A1640', 'linear-gradient(160deg,#F1E9FA 0%,#DCCBF0 100%)'
    if not story:
        row = ''.join(f'<img src="{F(C3 + k + ".png")}" style="width:108px;height:150px;object-fit:contain;filter:drop-shadow(0 6px 8px rgba(42,22,64,.25))">' for k in C3C[1:])
        body = f'''<div class="abs" style="inset:0;background:{bg}"></div><!--/bk-->
{logo(False)}<div class="abs trk" style="right:54px;top:62px;color:{ink}">GARMIN CIRQA · FABRIC 3.0</div>
<div class="abs h1" style="right:54px;top:118px;font-size:96px;color:{ink};text-align:right">تمرّن.. وانسَ السير</div>
<div class="abs sub" style="right:56px;top:232px;font-size:30px;color:{ink};opacity:.8;text-align:right">سير نسيج لـ {en('Garmin CIRQA')} · يتسكّر باللزقة</div>
<img class="c" src="{F(C3 + 'pink.png')}" style="left:90px;top:300px;width:520px;height:680px;filter:drop-shadow(0 26px 26px rgba(42,22,64,.3))">
<div class="abs" style="right:54px;top:420px;width:360px;display:flex;flex-direction:column;gap:20px;direction:rtl;text-align:right">{feats([('للمعصم وللذراع', 'نسختين حسب مكان اللبس'), ('مقاسين', en('S/M') + ' و ' + en('L/XL')), ('نسيج يتنفّس', 'مريح بالتمرين')], ink)}</div>
<div class="abs" style="left:40px;right:40px;top:985px;display:flex;justify-content:space-between">{row}</div>
<div class="abs" style="left:54px;right:54px;top:1150px;display:flex;align-items:center;justify-content:space-between">{price(109, ink, '#fff')}<div class="sub" style="font-size:28px;color:{ink}">{en('9')} ألوان · سير فقط بدون الجهاز</div></div>'''
    else:
        grid = ''.join(f'<img src="{F(C3 + k + ".png")}" style="width:250px;height:262px;object-fit:contain;filter:drop-shadow(0 10px 12px rgba(42,22,64,.25))">' for k in C3C)
        body = f'''<div class="abs" style="inset:0;background:{bg}"></div><!--/bk-->
{logo(False)}<div class="abs trk" style="right:54px;top:62px;color:{ink}">GARMIN CIRQA</div>
<div class="abs h1" style="right:54px;top:120px;font-size:96px;color:{ink};text-align:right">{en('9', 800)} ألوان..<br>لكل تمرين</div>
<div class="abs" style="left:60px;right:60px;top:345px;display:grid;grid-template-columns:repeat(3,1fr);gap:14px 0;justify-items:center">{grid}</div>
<div class="abs" style="left:54px;right:54px;top:1225px;display:flex;align-items:center;justify-content:space-between">{price(109, ink, '#fff')}<div class="sub" style="font-size:28px;color:{ink}">للمعصم وللذراع · يتسكّر باللزقة</div></div>'''
    return G.doc('#E6DAF5', ink, body, ink, CSS)

# ---------- Fitbit Air nylon loop ----------
FN = 'posts/2026-12/fitbit-nylon/cut/'
FNC = ['ice-mint', 'plum', 'navy', 'army', 'seashell', 'black', 'silver', 'starlight-grey', 'navy-black']
def fnylon(story):
    ink, bg = '#123B3A', 'linear-gradient(165deg,#E9F7F4 0%,#CDEBE5 100%)'
    if not story:
        row = ''.join(f'<img src="{F(FN + k + ".png")}" style="width:110px;height:120px;object-fit:contain;filter:drop-shadow(0 6px 8px rgba(18,59,58,.2))">' for k in FNC[1:])
        body = f'''<div class="abs" style="inset:0;background:{bg}"></div><!--/bk-->
{logo(False)}<div class="abs trk" style="right:54px;top:62px;color:{ink}">FITBIT AIR · NYLON LOOP</div>
<div class="abs h1" style="right:54px;top:118px;font-size:92px;color:{ink};text-align:right">لفّة.. ولزقة.. وخلاص</div>
<div class="abs sub" style="right:56px;top:228px;font-size:30px;color:{ink};opacity:.8;text-align:right">سير نايلون منسوج لـ {en('Fitbit Air')} · مقاس واحد يناسب الكل</div>
<img class="c" src="{F(FN + 'ice-mint.png')}" style="left:110px;top:320px;width:860px;height:640px;filter:drop-shadow(0 26px 26px rgba(18,59,58,.25))">
<div class="abs" style="left:40px;right:40px;top:990px;display:flex;justify-content:space-between">{row}</div>
<div class="abs" style="left:54px;right:54px;top:1135px;display:flex;align-items:center;justify-content:space-between">{price(79, ink, '#fff')}{chips(['يتنفّس', 'خفيف', en('9', 800) + ' ألوان'], '#fff', ink)}</div>'''
    else:
        grid = ''.join(f'<img src="{F(FN + k + ".png")}" style="width:300px;height:240px;object-fit:contain;filter:drop-shadow(0 10px 12px rgba(18,59,58,.22))">' for k in FNC)
        body = f'''<div class="abs" style="inset:0;background:{bg}"></div><!--/bk-->
{logo(False)}<div class="abs trk" style="right:54px;top:62px;color:{ink}">FITBIT AIR</div>
<div class="abs h1" style="right:54px;top:120px;font-size:100px;color:{ink};text-align:right">{en('9', 800)} ألوان..<br>وكلها تتنفّس</div>
<div class="abs" style="left:30px;right:30px;top:390px;display:grid;grid-template-columns:repeat(3,1fr);gap:24px 0;justify-items:center">{grid}</div>
<div class="abs" style="left:54px;right:54px;top:1225px;display:flex;align-items:center;justify-content:space-between">{price(79, ink, '#fff')}<div class="sub" style="font-size:28px;color:{ink}">يتسكّر باللزقة · سير فقط بدون الجهاز</div></div>'''
    return G.doc('#D9F0EB', ink, body, ink, CSS)

# ---------- The Runner Pro Socks V2 ----------
RN = 'posts/2026-11/runner-v2/src/cut/'
def runner(story):
    bg, acc = 'linear-gradient(160deg,#3B1C7A 0%,#5A2BB0 60%,#7B3BC0 100%)', '#FFB23F'
    if not story:
        body = f'''<div class="abs" style="inset:0;background:{bg}"></div>
<div class="abs en" style="left:-10px;top:330px;font-size:250px;font-weight:900;color:rgba(255,255,255,.07);line-height:.9">RUN<br>WILD</div><!--/bk-->
{logo()}<div class="abs trk" style="right:54px;top:62px;color:{acc}">974 SOCKS · RUNNER PRO V2</div>
<div class="abs h1" style="right:54px;top:118px;font-size:92px;color:#fff;text-align:right">كل كيلو.. بنفس الراحة</div>
<div class="abs sub" style="right:56px;top:228px;font-size:30px;color:#fff;opacity:.85;text-align:right">دلاغات جري · كعب وأصابع مقوّاة</div>
<img class="c" src="{F(RN + 'sideL.png')}" style="left:50px;top:320px;width:470px;height:660px;filter:drop-shadow(0 26px 26px rgba(0,0,0,.35))">
<img class="c" src="{F(RN + 'front.png')}" style="left:540px;top:320px;width:250px;height:660px;filter:drop-shadow(0 26px 26px rgba(0,0,0,.35))">
<div class="abs" style="right:54px;top:470px;width:200px;display:flex;flex-direction:column;gap:20px;direction:rtl;text-align:right">{feats([('يتنفّس', 'رجولك تظل ناشفة'), ('مرن', 'نايلون وسباندكس')], '#fff', acc)}</div>
<div class="abs" style="left:54px;right:54px;top:1080px;display:flex;align-items:center;justify-content:space-between">{price(59, acc, '#2A1450')}{chips([en('M', 800) + ' ' + en('38–43'), en('L', 800) + ' ' + en('43–46')], 'rgba(255,255,255,.16)', '#fff')}</div>'''
    else:
        body = f'''<div class="abs" style="inset:0;background:{bg}"></div><!--/bk-->
{logo()}<div class="abs trk" style="right:54px;top:62px;color:{acc}">RUNNER PRO V2</div>
<div class="abs h1" style="right:54px;top:120px;font-size:100px;color:#fff;text-align:right">اركض أبعد..<br>والدلاغ يتكفّل</div>
<img class="c" src="{F(RN + 'sideR.png')}" style="left:140px;top:400px;width:800px;height:760px;filter:drop-shadow(0 30px 30px rgba(0,0,0,.35))">
<div class="abs" style="left:54px;right:54px;top:1200px;display:flex;align-items:center;justify-content:space-between">{price(59, acc, '#2A1450')}<div class="sub" style="font-size:28px;color:#fff">يتنفّس · كعب مقوّى · مقاسين</div></div>'''
    return G.doc('#4A23A0', '#fff', body, '#fff', CSS)

ALL = {'brown': brown, 'mx': mx, 'cirqa3': cirqa3, 'fnylon': fnylon, 'runner': runner}
