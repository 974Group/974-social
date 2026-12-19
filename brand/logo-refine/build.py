import math,subprocess
LT='#720842';DK='#51022D'
T=0.4115  # tan of the 7's slant (22.37 deg)
def svg(v, light=LT, dark=DK, bg=None):
    C=(563,562.5);R=563;G=94.5;top=39;bot=1617
    hole_c=(563,562.5) if v>=1 else (563.2,556.5)
    tan9=T if v>=1 else None
    dx4=34 if v>=2 else 0
    W=2910+dx4
    # 9 tail
    if tan9:
        th=math.atan(T);tx=C[0]+R*math.cos(th);ty=C[1]+R*math.sin(th)  # tangent point: tail edge meets bowl smoothly
        rb=tx-T*(bot-ty);lb=rb-603
        tail=[(lb,bot),(rb,bot),(tx,ty),(lb+T*(bot-ty),ty)]
    else:  # original slightly different angles
        tail=[(127,bot),(730,bot),(730+0.4249*(bot-700),700),(127+0.4164*(bot-700),700)]
    t4=top if v>=1 else 41
    r2=R+G
    xt=C[0]+math.sqrt(r2**2-(C[1]-top)**2); yb=511.5; xb=C[0]+math.sqrt(r2**2-(C[1]-yb)**2)
    bar=f"M{xt:.1f},{top} L1900,{top} L1900,{yb} L{xb:.1f},{yb} A{r2} {r2} 0 0 0 {xt:.1f},{top}Z"
    d7=[(1617.5,top),(2221.5,top),(2221.5-T*(bot-top),bot),(1617.5-T*(bot-top),bot)]
    s=lambda pts:'M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in pts)+'Z'
    X=lambda x:x+dx4
    four_dark=f"M{X(2823.5)},{t4} L{X(1778.5)},1261.5 L{X(2823.5)},1261.5Z M{X(2525.5)},719 L{X(2525.5)},906.5 L{X(2365)},906.5Z"
    four_light=f"M{X(2358.5)},1261.5 L{W},1261.5 L{W},{bot} L{X(2358.5)},{bot}Z M{X(2823.5)},{top if v>=1 else 40} L{W},{top if v>=1 else 40} L{W},1261.5 L{X(2823.5)},1261.5Z"
    hc,hr=hole_c,128
    bowl=f"M{C[0]-R},{C[1]} a{R},{R} 0 1,0 {2*R},0 a{R},{R} 0 1,0 {-2*R},0Z M{hc[0]-hr},{hc[1]} a{hr},{hr} 0 1,1 {2*hr},0 a{hr},{hr} 0 1,1 {-2*hr},0Z"
    b=f'<rect width="{W}" height="1618" fill="{bg}"/>' if bg else ''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 1618" width="{W}" height="1618">{b}
<path fill="{dark}" d="{s(tail)}"/>
<path fill="{dark}" d="{bar}"/>
<path fill="{light}" fill-rule="evenodd" d="{bowl}"/>
<path fill="{light}" d="{s(d7)}"/>
<path fill="{dark}" fill-rule="evenodd" d="{four_dark}"/>
<path fill="{light}" d="{four_light}"/>
</svg>'''
for v in (0,1,2):
    open(f'974-logo-v{v}.svg','w').write(svg(v))
