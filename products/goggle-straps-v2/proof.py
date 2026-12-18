from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'; FM='/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf'
items=[('grey-silver-line','GREY - Silver Line','Grey goggle / silver mirror lens. Centre line = reflective silver.'),
       ('black-ghost-974','BLACK - Ghost 974','Black goggle / smoke lens. Repeat 974 = gloss black ink on matte black; edges = reflective silver.'),
       ('red-static','RED - Static','Red goggle / red-gold mirror lens.'),
       ('white-dune-lines','WHITE (NEW) - Dune Lines','White frame / light ice-blue mirror lens.')]
W=6400; H=520+len(items)*700; im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
d.text((240,120),'974 x HB-500 GOGGLE STRAPS - PRINT PROOF',font=ImageFont.truetype(F,120),fill='#720842')
d.text((240,290),'Strap 500 mm x 25 mm, 300 dpi (5906 x 295 px). Dashed line = start of the last 50 mm end zone (no logo inside). Print files: *_500x25mm.pdf / .png',font=ImageFont.truetype(FM,56),fill='#444')
x0=240; L=5906
for i,(k,t,n) in enumerate(items):
    y=560+i*700
    d.text((x0,y),t,font=ImageFont.truetype(F,84),fill='#111'); d.text((x0,y+110),n,font=ImageFont.truetype(FM,52),fill='#666')
    s=Image.open(f'prod/{k}_500x25mm.png'); sy=y+250; im.paste(s,(x0,sy)); d.rectangle([x0-1,sy-1,x0+L,sy+295],outline='#999',width=2)
    zx=x0+L-int(L*50/500)
    for yy in range(sy-30,sy+325,30): d.line([(zx,yy),(zx,yy+15)],fill='#888',width=4)
    d.text((zx+20,sy+300),'50 mm',font=ImageFont.truetype(FM,44),fill='#888')
    d.line([(x0,sy+360),(x0+L,sy+360)],fill='#720842',width=4); d.text((x0+L//2-120,sy+370),'500 mm',font=ImageFont.truetype(F,48),fill='#720842')
    d.text((x0+L+30,sy+110),'25 mm',font=ImageFont.truetype(F,48),fill='#720842')
im.save('prod/974-HB500-straps-proof.pdf',resolution=300)
