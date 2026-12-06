# Red-frame 974 sports sunglasses: 3 posts + 1 story, 6 Dec 2026. Sales -> payfoot. Price 319 (all Sunglasses products are 319).
import sys, os
sys.path.insert(0,'/home/claude/974-social/posts/2026-11/ig-ads-best-sellers'); import gen as G
D=os.path.dirname(os.path.abspath(__file__)); G.OUT=D+'/out'; os.makedirs(G.OUT,exist_ok=True)
U='/mnt/user-data/uploads/'; P=lambda k:f'file://{U}{k}-image.jpg'
RED='#E0301E'; DK='#1A0B08'
CSS=G.CTA_CSS+'.chip{display:inline-flex;align-items:center;border-radius:30px;padding:6px 22px 9px;font-weight:800;font-size:26px}'
def price(ink,bg,fg,txt='اطلبها الحين'):
    return f'''<div style="display:flex;align-items:center;gap:30px;direction:rtl;color:{ink}">
<div style="font-weight:900;font-size:32px"><bdi dir="ltr" class="en" style="font-size:84px">319</bdi> ر.ق</div>{G.cta(txt,bg,fg)}</div>'''

# Post 1: sunset hero full-bleed
def p1():
    body=f'''<div class="abs" style="inset:0;background:url({P('425a3c7a')}) center 40%/cover no-repeat"></div>
<div class="abs" style="left:0;right:0;top:0;height:330px;background:linear-gradient(180deg,rgba(20,8,4,.75),rgba(20,8,4,0))"></div>
<div class="abs" style="left:0;right:0;bottom:0;height:560px;background:linear-gradient(0deg,rgba(20,8,4,.96) 30%,rgba(20,8,4,0))"></div><!--/bk-->
<img class="abs" src="file://{G.LW}" style="left:48px;top:46px;height:46px">
<div class="abs en" style="right:48px;top:58px;font-weight:700;font-size:17px;letter-spacing:5px;color:#fff;opacity:.85">AL RUWAIS 26.14° N</div>
<div class="abs ar" style="left:48px;right:48px;top:850px;color:#fff">
  <div style="font-weight:900;font-size:64px;line-height:1.1">عينك على الطريق..<br><span style="color:#FF6A3D">مب على الشمس</span></div>
  <div style="font-weight:700;font-size:30px;opacity:.9;margin-top:8px">عدسة وحدة تتغير مع الشمس · للجري والدراجات</div>
</div>
<div class="abs" style="right:48px;top:1085px">{price('#fff',RED,'#fff')}</div>'''
    return G.doc(DK,'#fff',body,pf_ink='#fff',extra=CSS)

# Post 2: white studio 2x2 grid
def p2():
    cell=lambda k,pos:f'<div style="border-radius:26px;background:url({P(k)}) {pos}/cover no-repeat"></div>'
    body=f'''<div class="abs" style="inset:0;background:#F3F1F0"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:48px;top:46px;height:46px">
<div class="abs" style="right:48px;top:40px;background:{RED};color:#fff;border-radius:30px;padding:4px 22px 8px;font-weight:900;font-size:26px">AL RUWAIS 26.14° N</div>
<div class="abs ar" style="left:48px;right:48px;top:120px;color:{DK}">
  <div style="font-weight:900;font-size:70px;line-height:1.05">تفاصيل <span style="color:{RED}">تفرق</span></div>
</div>
<div class="abs" style="left:40px;right:40px;top:230px;height:800px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:16px">
  {cell('4360dcdc','center 45%')}{cell('946e7b82','center 40%')}{cell('90475830','60% center')}{cell('1f9da2d3','center 40%')}
</div>
<div class="abs ar" style="left:48px;right:48px;top:1050px;display:flex;justify-content:flex-start;gap:12px;direction:rtl;color:{DK}">
  <span class="chip" style="background:#fff">عدسة وحدة</span><span class="chip" style="background:#fff">إطار أحمر شفاف</span><span class="chip" style="background:#fff">خفيفة</span>
</div>
<div class="abs" style="right:48px;top:1120px">{price(DK,RED,'#fff')}</div>'''
    return G.doc('#F3F1F0',DK,body,extra=CSS)

# Post 3: with case, white, split text left
def p3():
    body=f'''<div class="abs" style="inset:0;background:#E8E7E7"></div>
<div class="abs" style="left:0;right:0;top:190px;height:840px;background:url({P('bc7f0174')}) 45% center/cover no-repeat;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 12%,#000 85%,transparent 100%)"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:48px;top:46px;height:46px">
<div class="abs ar" style="left:48px;right:48px;top:110px;color:{DK};text-align:right">
  <div style="font-weight:900;font-size:64px;line-height:1.05">جاهزة <span style="color:{RED}">لكل طلعة</span></div><div class="en" style="font-weight:700;font-size:20px;letter-spacing:4px;color:{RED};margin-top:6px">AL RUWAIS 26.14° N</div>
</div>
<div class="abs ar" style="right:48px;top:1050px;color:{DK};font-weight:700;font-size:28px">تجيك بعلبتها الخاصة مع كلّاب تعلّقها وين ما تبي</div>
<div class="abs" style="right:48px;top:1105px">{price(DK,DK,'#fff')}</div>'''
    return G.doc('#E8E7E7',DK,body,extra=CSS)

# Story: boat portrait full bleed
def story():
    body=f'''<div class="abs" style="inset:0;background:url({P('14da90dd')}) center 45%/cover no-repeat"></div>
<div class="abs" style="left:0;right:0;top:0;height:calc(var(--o) + 420px);background:linear-gradient(180deg,rgba(255,255,255,.92) 55%,rgba(255,255,255,0))"></div>
<div class="abs" style="left:0;right:0;bottom:0;height:700px;background:linear-gradient(0deg,rgba(26,11,8,.95) 45%,rgba(26,11,8,0))"></div><!--/bk-->
<img class="abs" src="file://{G.LB}" style="left:50%;transform:translateX(-50%);top:20px;height:46px">
<div class="abs" style="left:0;right:0;top:95px;text-align:center;color:{DK}">
  <div class="en" style="font-weight:700;font-size:18px;letter-spacing:6px;color:{RED}">AL RUWAIS 26.14° N</div>
  <div style="font-weight:900;font-size:92px;line-height:1.05;margin-top:6px">شوف <span style="color:{RED}">أوضح</span></div>
  <div style="font-weight:700;font-size:32px">عدسة تتغير مع الشمس · خفيفة <bdi dir="ltr" class="en">33</bdi> جرام</div>
</div>
<div class="abs" style="left:0;right:0;top:1190px;display:flex;justify-content:center">{price('#fff',RED,'#fff')}</div>'''
    return G.doc(DK,'#fff',body,pf_ink='#fff',extra=CSS)

G.STORY=False
G.shot('974-red-sunglasses-post-1',p1()); G.shot('974-red-sunglasses-post-2',p2()); G.shot('974-red-sunglasses-post-3',p3())
G.STORY=True; G.shot('974-red-sunglasses-story',story(),1920)
