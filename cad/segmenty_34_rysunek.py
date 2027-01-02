# REBIRTH — podgląd białych wierzchów segmentów 2, 3 i 4 ze złotymi liniami (autor 2027-01-01): blat i strona wewnętrzna, prosto z plików do druku.
import os, manifold3d as m3
from render3d import render
from segment_2cz import wczytaj, OUT
from PIL import Image, ImageDraw, ImageFont
TU = os.path.dirname(os.path.abspath(__file__)); fo = lambda n, b=0: ImageFont.truetype('arialbd.ttf' if b else 'arial.ttf', n)
jas = lambda i: i.point(lambda v: min(255, int(v * 1.17)))                     # render przyciemnia płaskie lica; biel ma być bielą
im = Image.new('RGB', (1800, 1135), (214, 206, 190)); d = ImageDraw.Draw(im); INK = (40, 34, 24)
d.text((30, 14), 'Segmenty 2, 3 i 4, część „wewn”: cała biała, złote tylko linie', font=fo(34, 1), fill=INK)
for j, n in enumerate((2, 3, 4)):
    czesci = [(wczytaj(os.path.join(OUT, f'segment_{n}_wewn_biale.stl')), '#fbfaf5'), (wczytaj(os.path.join(OUT, f'segment_{n}_wewn_zlote.stl')), '#a8802c')]
    for k, t in enumerate(('blat', 'strona wewnętrzna')):
        cz = [((m.rotate([180, 0, 0]) if k == 0 else m).rotate([0, 0, 90 if k else -90]), c) for m, c in czesci]; b = cz[0][0].bounding_box()
        sr = tuple((b[i] + b[i + 3]) / 2 for i in range(3))
        im.paste(jas(render(cz, 0, 62, 860, 2.75, sr, 300, tlo=(165, 158, 144))), (30 + 880 * k, 110 + 345 * j)); d.text((40 + 880 * k, 72 + 345 * j), f'segment {n}: {t}', font=fo(26, 1), fill=INK)
im.save(os.path.join(TU, 'podglad', 'segmenty_34_wewn.png')); print('podgląd: cad/podglad/segmenty_34_wewn.png')
