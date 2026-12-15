# Maroon Monogram bag on a 240 x 80 x 220 mm dieline. Built from the printer's 200x80x220 dieline (974BANDS_200_80_220):
# every line kept, each face widened by 40 mm at its centre; handle holes kept symmetric (spacing scaled x1.2).
import os, importlib.util
_sp = importlib.util.spec_from_file_location('bag_gen', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gen24.py'))
gen = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(gen)
K = 72/25.4; D = 40*K
CA, CB = 611.0, 1404.7            # old face centres
def X(x): return x if x <= CA else (x + D if x <= CB else x + 2*D)
CUT = [((276.5,120.7),(1912.1,120.7)), ((1912.1,120.7),(1912.1,1008.0)), ((1912.1,1008.0),(832.1,1008.0)),
       ((832.1,1008.0),(781.1,957.0)), ((781.1,957.0),(730.0,1008.0)), ((730.0,1008.0),(491.9,1008.0)),
       ((491.9,1008.0),(440.9,957.0)), ((440.9,957.0),(389.9,1008.0)), ((389.9,1008.0),(276.5,1008.0)),
       ((276.5,1008.0),(276.5,120.8))]
FOLD = [((327.5,1008.0),(327.5,120.8)), ((894.5,1008.0),(894.5,120.8)), ((1007.8,1008.0),(1007.8,120.8)),
        ((1121.2,1008.0),(1121.2,120.8)), ((276.5,220.0),(1912.1,220.0)), ((276.5,843.6),(1912.1,843.6)),
        ((276.5,792.6),(440.9,957.0)), ((781.1,957.0),(1007.8,730.2)), ((1007.8,730.2),(1121.2,843.6)),
        ((1007.8,730.2),(1121.2,730.2)), ((1688.2,1008.0),(1688.2,120.8)), ((1801.5,1008.0),(1801.5,120.8)),
        ((1121.2,843.6),(1285.6,1008.0)), ((1121.2,730.2),(1801.5,730.2)), ((1523.7,1008.0),(1801.5,730.2)),
        ((1801.5,730.2),(1912.1,840.7))]
TOP_CUT, TOP_FOLD, BOT_FOLD, BOT_CUT = 120.748, 219.9606, 843.5826, 1007.9921
GLUE_L, A = 276.5039, 327.5276
GA = A + 240*K; B = GA + 80*K; GB = B + 240*K; RIGHT = X(1912.0945)
SW, SH = round(RIGHT + 148), 1232
def ln(p, q, c, w=1): return f'<line x1="{X(p[0]):.2f}" y1="{p[1]}" x2="{X(q[0]):.2f}" y2="{q[1]}" stroke="{c}" stroke-width="{w}"/>'
die = ''.join(ln(p, q, '#231F20') for p, q in CUT) + ''.join(ln(p, q, '#EC1C24') for p, q in FOLD)
for c in (A + 120*K, B + 120*K):          # handle holes, 2 rows, symmetric about each face centre
    for dx in (-126*1.2, 126*1.2):
        for y in (170.4, 269.6):
            die += f'<circle cx="{c+dx:.2f}" cy="{y}" r="7.9" fill="none" stroke="#231F20" stroke-width="1"/>'
def dim(x1, x2, y, label):
    return (f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="#EC1C24" stroke-width="1"/>'
            f'<line x1="{x1}" y1="{y-14}" x2="{x1}" y2="{y+14}" stroke="#EC1C24"/><line x1="{x2}" y1="{y-14}" x2="{x2}" y2="{y+14}" stroke="#EC1C24"/>'
            f'<text x="{(x1+x2)/2}" y="{y+24}" font-family="Poppins" font-size="30" fill="#EC1C24" text-anchor="middle">{label}</text>')
die += dim(A, GA, 1162, '240 mm') + dim(GA, B, 1162, '80 mm')
die += (f'<line x1="121" y1="{TOP_FOLD}" x2="121" y2="{BOT_FOLD}" stroke="#EC1C24"/>'
        f'<text transform="translate(115,{(TOP_FOLD+BOT_FOLD)/2}) rotate(-90)" font-family="Poppins" font-size="30" fill="#EC1C24" text-anchor="middle">220 mm</text>')
art = gen.svg
_pc = [0]
def panel(x, w, vx, vw):
    _pc[0] += 1; i = _pc[0]; h = BOT_FOLD - TOP_FOLD; sx, sy = w / vw, h / gen.PH
    return (f'<defs><clipPath id="pc{i}"><rect x="{x}" y="{TOP_FOLD}" width="{w}" height="{h}"/></clipPath></defs>'
            f'<g clip-path="url(#pc{i})"><g transform="translate({x - vx*sx},{TOP_FOLD - gen.Y*sy}) scale({sx},{sy})">{art}</g></g>')
BL = 8.5
s = [f'<rect width="{SW}" height="{SH}" fill="#fff"/>',
     f'<rect x="{GLUE_L-BL}" y="{TOP_CUT-BL}" width="{RIGHT-GLUE_L+2*BL}" height="{BOT_CUT-TOP_CUT+2*BL}" fill="{gen.BG}"/>',
     panel(A, GA-A, gen.FR, gen.FW), panel(GA, B-GA, gen.LG, gen.GW),
     panel(B, GB-B, gen.FR, gen.FW), panel(GB, (B-GA)*(RIGHT-GB)/(B-GA) if False else RIGHT-GB, gen.RG, gen.GW*(RIGHT-GB)/(B-GA)),
     die]
mm = 25.4/72
gen.render(''.join(s), SW, SH, round(SW*mm, 3), round(SH*mm, 3), '974-bag-monogram-maroon-24cm-DIELINE', '974 Bag — Monogram (maroon) on dieline 240x80x220')
