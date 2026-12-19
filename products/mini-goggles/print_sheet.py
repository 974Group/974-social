from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'; FM='/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf'
items=[('onyx','1. ONYX','Black frame / smoke mirror lens. Strap: black with tonal 974 repeat (dark grey ink). Side patch: frame colour, 974 printed in dark grey.'),
       ('lusail','2. GRAPHITE','Grey frame / gunmetal mirror lens. Strap: light grey + graphite split by gold diagonal stripes. No text. Side patch: frame colour, 974 printed in black.'),
       ('maroon','3. QATAR MAROON','White frame / deep maroon mirror lens. Strap: maroon, white serrated (Qatar flag) top edge, white 974 logos only. Side patch: frame colour, 974 printed in maroon.'),
       ('pearl','4. PEARL','White frame / ice-blue mirror lens. Strap: white with ice-blue wave lines. Side patch: frame colour, 974 printed in ice blue.'),
       ('rose','5. ROSE DUNE','Pink frame / rose-gold mirror lens. Strap: pink with white crackle lines. Side patch: frame colour, 974 printed in white.'),
       ('night','6. NIGHT RIDE','Black frame / clear-smoke lens. Strap: black with reflective silver stripe, printed NIGHT RIDE - 974. Side patch: frame colour, 974 printed in light grey.')]
W=3800; RH=560; H=420+len(items)*RH; im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
d.text((120,80),'974 MINI GOGGLES - STRAP PRINT FILE (Dec 2026)',font=ImageFont.truetype(F,84),fill='#720842')
d.text((120,200),'6 colourways. Side label patch keeps the frame colour; only the 974 logo is printed on it (colour per design). Confirm final strap length/width with the factory before printing.',font=ImageFont.truetype(FM,38),fill='#555')
for i,(k,t,n) in enumerate(items):
    y=360+i*RH
    d.text((120,y),t,font=ImageFont.truetype(F,60),fill='#111'); d.text((120,y+80),n,font=ImageFont.truetype(FM,36),fill='#666')
    m=Image.open(f'mock/{k}.png').convert('RGBA'); m.thumbnail((520,300)); bg=Image.new('RGBA',m.size,'white'); bg.alpha_composite(m)
    im.paste(bg.convert('RGB'),(120,y+150))
    s=Image.open(f'strap/{k}.png').convert('RGB').resize((3000,262),Image.LANCZOS)
    sy=y+170; im.paste(s,(700,sy)); d.rectangle([699,sy-1,3700,sy+262],outline='#bbb',width=2)
im.save('974-mini-goggles-straps-print.pdf',resolution=150)
im.resize((W//3,H//3)).save('/tmp/ms.jpg')
