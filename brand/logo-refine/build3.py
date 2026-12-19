import math,sys
LT='#720842';DK='#51022D'
T=0.4115;top=39;bot=1617;C=(563,562.5);R=563;G=94.5
def logo(apex=500, gap=G, light=LT, dark=DK, bg=None, strip=86.5):
    W=2910
    th=math.atan(T);tx=C[0]+R*math.cos(th);ty=C[1]+R*math.sin(th)
    rb=tx-T*(bot-ty);lb=rb-603
    tail=[(lb,bot),(rb,bot),(tx,ty),(lb+T*(bot-ty),ty)]
    r2=R+G
    xt=C[0]+math.sqrt(r2**2-(C[1]-top)**2); yb=511.5; xb=C[0]+math.sqrt(r2**2-(C[1]-yb)**2)
    bar=f"M{xt:.1f},{top} L1900,{top} L1900,{yb} L{xb:.1f},{yb} A{r2} {r2} 0 0 0 {xt:.1f},{top}Z"
    d7=[(1617.5,top),(2221.5,top),(2221.5-T*(bot-top),bot),(1617.5-T*(bot-top),bot)]
    # 4: diagonal parallel to the 7, constant gap
    gh=gap/math.cos(th)                 # horizontal gap
    L0=2221.5+gh                        # diag left edge at y=top
    lx=lambda y:L0-T*(y-top)
    cb_top,cb_bot=906.5,1261.5
    stem_in=2358.5
    # counter: right edge = stem inner edge, hypotenuse parallel to diag through (stem_in, apex)
    hx=lambda y:stem_in-T*(y-apex)
    dark4=f"M{L0:.1f},{top} L{W-strip:.1f},{top} L{W-strip:.1f},{cb_bot} L{lx(cb_bot):.1f},{cb_bot}Z M{stem_in},{apex} L{stem_in},{cb_top} L{hx(cb_top):.1f},{cb_top}Z"
    light4=f"M{stem_in},{cb_bot} L{W},{cb_bot} L{W},{bot} L{stem_in},{bot}Z M{W-strip:.1f},{top} L{W},{top} L{W},{cb_bot} L{W-strip:.1f},{cb_bot}Z"
    s=lambda pts:'M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in pts)+'Z'
    bowl=f"M{C[0]-R},{C[1]} a{R},{R} 0 1,0 {2*R},0 a{R},{R} 0 1,0 {-2*R},0Z M{C[0]-128},{C[1]} a128,128 0 1,1 256,0 a128,128 0 1,1 -256,0Z"
    b=f'<rect width="{W}" height="1618" fill="{bg}"/>' if bg else ''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 1618" width="{W}" height="1618">{b}
<path fill="{dark}" d="{s(tail)}"/>
<path fill="{dark}" d="{bar}"/>
<path fill="{light}" fill-rule="evenodd" d="{bowl}"/>
<path fill="{light}" d="{s(d7)}"/>
<path fill="{dark}" fill-rule="evenodd" d="{dark4}"/>
<path fill="{light}" d="{light4}"/>
</svg>'''
if __name__=='__main__':
    for name,kw in [('v3',{}),('v3b',{'apex':640})]:
        open(f'974-logo-{name}.svg','w').write(logo(**kw))
