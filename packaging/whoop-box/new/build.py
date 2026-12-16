# 28 new Whoop 5.0/MG boxes (Night White design, same die as final/), 16 Dec 2026 — bands that sell but had no box (Scarlet left out by owner).
import os, sys, asyncio
from PIL import Image
sys.path.insert(0, '/home/claude/974-social/packaging/fitbit-box'); from c128 import code128c
R = '/home/claude/974-social/'; D = os.path.dirname(os.path.abspath(__file__))
WM = R + 'products/waterproof-matte/'; WC = R + 'reels/2026-11/waterproof-src/cut/'; WF = R + 'products/whoop5-fabric/cut/'
F4 = R + 'posts/2026-12/fabric-4colours/cut/'; GC = R + 'posts/2026-11/whoop5-guide/cut/'; SL = R + 'posts/2026-11/whoop5-silicone-all/cut/'
RX = R + 'posts/2026-11/rolex-3d/src/'; SF = R + 'products/whoop5-soft-fabric/cut/'; WL = R + 'products/wool-logo/'
AR = {'sil': ('سير سيليكون لساعة Whoop', 'ناعم · مقاوم للماء والعرق · يناسب 5.0 و MG'),
      'fab': ('سير قماش لساعة Whoop', 'خفيف · يتنفس · يناسب 5.0 و MG'),
      'wp': ('سير مقاوم للماء لساعة Whoop', 'للسباحة والتمرين · يجف بسرعة · يناسب 5.0 و MG'),
      'nav': ('سير Navigator لساعة Whoop', 'متين · يتنفس · يناسب 5.0 و MG'),
      'wool': ('سير صوف لساعة Whoop', 'ناعم ودافي · يناسب 5.0 و MG')}
def two(a, b=None): return (a, b or a)
# (file key, colour, material line, copy key, barcode, (img0, img1), shopify product / variant)
B = [
 ('wp-maroon-matte', 'Maroon', 'WATERPROOF · MATTE', 'wp', '29741175', two(WM + 'maroon-1.png', WM + 'maroon-2.png'), 'Maroon waterproof / Matte'),
 ('wp-grey-matte', 'Grey', 'WATERPROOF · MATTE', 'wp', '29741205', two(WM + 'grey-1.png', WM + 'grey-2.png'), 'Grey waterproof / Matte'),
 ('wp-black-matte', 'Black', 'WATERPROOF · MATTE', 'wp', '29741236', two(WM + 'black-1.png', WM + 'black-2.png'), 'Black waterproof / Matte'),
 ('wp-blue-matte', 'Blue', 'WATERPROOF · MATTE', 'wp', '86375215', two(WM + 'blue-1.png', WM + 'blue-2.png'), 'Blue waterproof / Matte'),
 ('wp-orange-matte', 'Orange', 'WATERPROOF · MATTE', 'wp', '06277532', two(WM + 'orange-1.png', WM + 'orange-2.png'), 'Orange waterproof / Matte'),
 ('wp-blue-shiny', 'Blue', 'WATERPROOF · SHINY SILVER', 'wp', '29745319', two(WC + 'blue.png'), 'Blue waterproof / Shiny'),
 ('wp-orange-shiny', 'Orange', 'WATERPROOF · SHINY SILVER', 'wp', '29745302', two(WC + 'orange.png'), 'Orange waterproof / Shiny'),
 ('wp-ice', 'Ice', 'WATERPROOF · MATTE', 'wp', '45095363', two(WC + 'ice.png'), 'ice waterproof Whoop 5.0 band'),
 ('fab-espresso', 'Espresso', 'FABRIC', 'fab', '29742424', two(WF + 'espresso.png'), 'Espresso Whoop 5 fabric bands'),
 ('fab-copper', 'Copper', 'FABRIC', 'fab', '29742417', two(WF + 'copper.png'), 'Copper Whoop 5 fabric bands'),
 ('fab-light-pink', 'Light Pink', 'FABRIC', 'fab', '64792378', two(D + '/light-pink.png'), 'Light pink Whoop 5 fabric bands'),
 ('fab-wine-red', 'Wine Red', 'FABRIC', 'fab', '29745180', two(WF + 'wine-red.png'), 'Wine red Whoop 5 fabric bands'),
 ('fab-aqua', 'Aqua', 'FABRIC', 'fab', '11884742', two(F4 + 'aqua.png', F4 + 'aqua-b.png'), 'Aqua Whoop 5 fabric bands'),
 ('nav-black', 'Black', 'NAVIGATOR', 'nav', '29740413', two(D + '/navigator-black.png'), 'Navigator Whoop band / Black'),
 ('nav-green', 'Green', 'NAVIGATOR', 'nav', '29740468', two(GC + 'navigator-green.png'), 'Navigator Whoop band / Green'),
 ('nav-white', 'White', 'NAVIGATOR', 'nav', '29745166', two(GC + 'navigator-white.png'), 'Navigator Whoop band / White'),
 ('nav-navy', 'Navy', 'NAVIGATOR', 'nav', '29745173', two(GC + 'navigator-navy.png'), 'Navigator Whoop band / Navy'),
 ('sil-creamy-blue', 'Creamy & Blue', 'SILICONE', 'sil', '97697605', two(SL + 'creamyblue.png'), 'Creamy and Blue Whoop Silicone bands'),
 ('sil-drenched-blue', 'Drenched Blue', 'SILICONE', 'sil', '72654984', two(SL + 'drenched.png'), 'Drenched Whoop Silicone bands / Blue'),
 ('sil-drenched-green', 'Drenched Green', 'SILICONE', 'sil', '25773664', two(SL + 'drenched-green.png'), 'Drenched Whoop Silicone bands / Green'),
 ('sil-drenched-orange', 'Drenched Orange', 'SILICONE', 'sil', '86044450', two(SL + 'drenched-orange.png'), 'Drenched Whoop Silicone bands / Orange'),
 ('rolex-white-pink', 'White · Pink', 'ROLEX FABRIC · 3D PRINT', 'fab', '29740666', two(RX + 'white-pink-cut.png'), 'Rolex customised / 3D print / White – Pink'),
 ('rolex-green-white', 'Green · White', 'ROLEX FABRIC · 3D PRINT', 'fab', '29740659', two(RX + 'green-white-cut.png'), 'Rolex customised / 3D print / Green – White'),
 ('soft-dune-matte', 'Dune', 'SOFT FABRIC · MATTE SILVER', 'fab', '67630219', two(SF + 'dune.png'), 'Dune soft fabric / Matte Silver'),
 ('soft-desert-matte', 'Desert', 'SOFT FABRIC · MATTE SILVER', 'fab', '29741113', two(SF + 'desert.png'), 'Desert soft fabric / Matte Silver'),
 ('soft-twilight-matte', 'Twilight', 'SOFT FABRIC · MATTE SILVER', 'fab', '29741052', two(SF + 'twilight.png'), 'Twilight soft fabric / Matte Silver'),
 ('soft-pink-matte', 'Pink', 'SOFT FABRIC · MATTE SILVER', 'fab', '49827689', two(SF + 'pink.png'), 'Pink soft fabric / Matte Silver'),
 ('wool-sky', 'Sky', 'WOOL', 'wool', '19838284', two(WL + 'sky-1.png', WL + 'sky-2.png'), 'Sky Whoop wool band'),
]
SP = '/tmp/claude-0/-home-claude/bcc2c2d5-4d57-5df4-9795-f402b1a1cd9a/scratchpad/aw/fonts/'
LW = R + 'posts/2026-11/pilates-socks/src/logo-white.png'; LBK = R + 'posts/2026-12/collections/box/logo-black.png'
os.makedirs(D + '/bcw', exist_ok=True); os.makedirs(D + '/pages', exist_ok=True)
tpl = open(R + 'packaging/whoop-box/final/tpl.html').read()
tpl = tpl.replace('../aw/fonts/', 'file://' + SP).replace('../pkg/logo-white.png', 'file://' + LW).replace('../pkg/logo-black.png', 'file://' + LBK).replace('bcw/', 'file://' + D + '/bcw/')
for k, col, mat, ar, bc, (i0, i1), _ in B:
    code128c(bc, f'{D}/bcw/{bc}.png')
    t = tpl
    for a, b in dict(__IMG0__=i0, __IMG1__=i1, __IMG2__=i0, __COL__=col, __MATU__=mat, __ARTITLE__=AR[ar][0], __ARSUB__=AR[ar][1], __BC__=bc,
                     __C__='#151519', __TINT__='#151519', __FG__='#fff', __FG2__='#8A8A90').items(): t = t.replace(a, b)
    open(f'{D}/pages/{k}.html', 'w').write(t)
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 3530, 'height': 4072})
        for k, *_ in B:
            await pg.goto(f'file://{D}/pages/{k}.html'); await pg.wait_for_timeout(700)
            await pg.screenshot(path=f'{D}/pages/{k}.png')
        await b.close()
asyncio.run(main())
QR = Image.open(D + '/qr-block.png'); IC = Image.open(D + '/icons-block.png')  # QR + cert icons copied from the printed boxes (same template position)
ims = []
for k, *_ in B:
    im = Image.open(f'{D}/pages/{k}.png').convert('RGB'); im.paste(QR, (1650, 2815)); im.paste(IC, (1930, 3044)); im.save(f'{D}/pages/{k}.png'); ims.append(im)
ims[0].save(f'{D}/974-whoop-boxes-new-28.pdf', save_all=True, append_images=ims[1:], resolution=300, quality=92)
# overview: front + side + back crop of each, 7 per row
th = [im.crop((280, 200, 2602, 3660)).resize((387, 577)) for im in ims]
from PIL import ImageDraw
cols = 7; rows = (len(th) + cols - 1) // cols
ov = Image.new('RGB', (cols * 397 + 10, rows * 610 + 10), (90, 90, 90)); d = ImageDraw.Draw(ov)
for i, (im, e) in enumerate(zip(th, B)):
    x, y = 10 + (i % cols) * 397, 10 + (i // cols) * 610; ov.paste(im, (x, y)); d.text((x, y + 580), f'{e[1]} - {e[2]} - {e[4]}', fill='white')
ov.save(f'{D}/overview-new.jpg', quality=88)
with open(f'{D}/BARCODES.md', 'w') as f:
    f.write('# New Whoop boxes (16 Dec 2026) — page → product → barcode\n\nPDF: 974-whoop-boxes-new-28.pdf (same die and Night White design as final/).\n\n| Page | Colour | Material | Barcode | Shopify product / variant |\n|---|---|---|---|---|\n')
    for i, (k, col, mat, ar, bc, _, sh) in enumerate(B): f.write(f'| {i+1} | {col} | {mat} | {bc} | {sh} |\n')
print('ok', len(B))
