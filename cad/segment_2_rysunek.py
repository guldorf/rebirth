# REBIRTH — segment 2 z góry: gniazda tabliczek fal i soczewki a pierścienie LED totemów. Uruchom: python cad/segment_2_rysunek.py
import io, contextlib, os
with contextlib.redirect_stdout(io.StringIO()):
    import manifold3d as m3, segment_2cz as S2, fale as F, szesciokat_tyl as H
from PIL import Image, ImageDraw, ImageFont
K = 5.2; im = Image.new('RGB', (1760, 760), (246, 242, 233)); d = ImageDraw.Draw(im); INK = (40, 34, 24); X0, Y0 = 60, 640
P = lambda x, y: (X0 + y * K, Y0 - x * K); f = ImageFont.truetype('arial.ttf', 23); B = ImageFont.truetype('arialbd.ttf', 28)
d.text((20, 16), 'Segment 2 z góry: pierścienie LED i gniazda leżą obok siebie, nie jedno na drugim', font=B, fill=INK)
d.rectangle([*P(100, 0), *P(0, 300)], fill=(216, 210, 194), outline=INK, width=3)
c = lambda r, x, y: [P(x + r, y - r), P(x - r, y + r)]
krag = {}
for n, y in S2.S2_PIER.items():
    R, r = S2.PR_OD / 2, S2.PR_ID / 2; krag[n] = m3.CrossSection.circle(R, 64).translate([50, y])
    d.ellipse([*c(R, 50, y)[0], *c(R, 50, y)[1]], fill=(70, 74, 84)); d.ellipse([*c(r, 50, y)[0], *c(r, 50, y)[1]], fill=(216, 210, 194))
    import math
    for i in range(12): a = i * math.pi / 6; q = c(1.9, 50 + (R + r) / 2 * math.cos(a), y + (R + r) / 2 * math.sin(a)); d.rectangle([*q[0], *q[1]], fill=(255, 214, 110))
    d.text(P(50, y), f'LED\n{n}', font=f, fill=INK, anchor='mm', align='center')
tab = [m3.CrossSection.square([30, 30], True).translate([x, y]) for x, y in S2.S2_TAB]; so = F.do_cs(F.soczewka_2d()).translate(list(S2.S2_SOCZ))
for (x, y), k in zip(S2.S2_TAB, ('#d23a2c', '#e8b21e', '#2f9e4f', '#6a3fb5')): d.rectangle([*P(x + 15, y - 15), *P(x - 15, y + 15)], fill=k, outline=INK, width=2); d.text(P(x, y), 'fala', font=f, fill='white', anchor='mm')
for p in so.to_polygons(): d.polygon([P(*q) for q in p], fill='#58b7e6', outline=INK)
d.text(P(*S2.S2_SOCZ), 'socz.', font=f, fill=INK, anchor='mm')
d.text((X0, Y0 + 16), '← przód', font=f, fill=INK); d.text((X0 + 300 * K, Y0 + 16), 'zawias wieży →', font=f, fill=INK, anchor='ra')
g = tab + [so]
for n, k in krag.items(): print(n, 'y', S2.S2_PIER[n], 'nakładanie z gniazdami', round(sum((k ^ q).area() for q in g), 2), 'mm²; najbliżej', round(min(next((e / 10 for e in range(0, 900) if not (k.offset(e / 10, m3.JoinType.Round) ^ q).is_empty()), 99) for q in g), 1), 'mm')
im.save(os.path.join(H.TU, 'podglad', 'segment_2_gniazda.png')); print('ok', S2.PR_OD, S2.PR_ID)
