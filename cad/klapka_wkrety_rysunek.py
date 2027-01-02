# REBIRTH — rysunek: klapka slotów z wkrętami w bokach i składanie (autor 2027-01-01). Uruchom: python cad/klapka_wkrety_rysunek.py → cad/podglad/klapka_wkrety.png
import os, math
import numpy as np, manifold3d as m3
from PIL import Image, ImageDraw, ImageFont
from render3d import render
import klapka_slotow as K
TU = os.path.dirname(os.path.abspath(__file__)); fo = lambda n, b=1: ImageFont.truetype('arialbd.ttf' if b else 'arial.ttf', n)
TLO, INK, PAN = (246, 242, 233), (40, 34, 24), (236, 230, 216); I = Image.new('RGB', (1800, 1560), TLO); d = ImageDraw.Draw(I)
T = lambda x, y, s, n=25, b=0, a='lm': d.text((x, y), s, font=fo(n, b), fill=INK, anchor=a)
W_, Z_ = K.pokrywa(); O = K.obudowa(); n, s = K.rygle(0, 0); JZ, ZL, CI, SR = '#a98d5c', '#d9b25a', '#33261a', '#c3c8ce'
ob = lambda m: m.rotate([0, 0, 90])                                                  # dolne tory do patrzącego, +y w lewo
wk = lambda o: sum((K.na_boku((K.ext(K.kolo(1.6, n=32), 0.3, 0.7) + K.ext(K.kolo(2.0, n=32), 0.69, K.WS_G) + K.ext(K.kolo(1.0, n=24), K.WS_G - 0.01, K.WS_G + 5)).translate([0, 0, -o]), b) for b in K.BOKI), m3.Manifold())
T(16, 34, 'Klapka slotów: 7 wkrętów w bokach, dno i wierzch bez wkrętów', 38, 1)
T(16, 82, 'M2 × 5 z okrągłym łbem: po 2 w krótkich bokach, 1 w dolnym długim i 2 w górnym (z dala od magnesów). Łby schowane.', 25)
I.paste(render([(ob(O), JZ), (ob(W_), ZL), (ob(Z_), CI), (ob(K.pokretlo()), '#b8693a'), (ob(n), '#8a5a2e'), (ob(s), '#8a5a2e'), (ob(wk(11)), SR)], 0, 42, 1768, 5.2, (0, -4, 3), 560, tlo=PAN, swiatlo=(-0.3, 0.45, 0.85)), (16, 112))
T(16, 712, 'Kolejność składania', 30, 1)
sz = [(ob(O), JZ), (ob(n.translate([0, 0, 22])), '#8a5a2e'), (ob(s.translate([0, 0, 22])), '#c46a2e'), (ob(K.tarcza(K.KAT).translate([0, 0, 40])), '#e03c31')] + [(ob(K.suwak(*K.poz(i, k)).translate([0, 0, 40])), '#5f9e78') for i, k in enumerate(K.KSIEZYC)] + [(ob(W_.translate([0, 0, 88])), ZL), (ob(Z_.translate([0, 0, 88])), CI), (ob(K.pokretlo().translate([0, 0, 108])), '#b8693a')]
I.paste(render(sz, 0, 26, 1180, 3.9, (0, 0, 56), 560, tlo=PAN, swiatlo=(-0.3, 0.45, 0.85)), (16, 740))
for j, t in enumerate(('1. Do obudowy włóż dwie płyty rygli.', '2. Tarcza czopami w oba wycięcia płyt.', '3. Trzy koszyczki z magnesami,', '    kołnierzem do góry.', '4. Wierzch wciśnij z góry.', '5. Wkręć 7 wkrętów w boki. Najpierw', '    lekko wszystkie, potem dociągnij.', '6. Pokrętło na czop tarczy, od spodu', '    taki sam wkręt M2 × 5.', '', 'Wkręcaj lekko: gwint trzyma', 'w plastiku na 3 mm.')):
    T(1222, 768 + 44 * j, t, 27, int('Wkręcaj' in t or 'w plastiku' in t))
S, x0, z0 = 30, 250, 1540                                                            # przekroje przez wkręt w długim boku i w krótkim
def przekroj(ox, m_obr, tyt):
    for m, kol in ((O, JZ), (W_ + Z_, ZL), (wk(0), SR)):
        c = m_obr(m).rotate([-90, 0, 0]).slice(0.0) ^ K.prost(-11, 1, -1, 8); im = Image.new('L', I.size, 0); q = ImageDraw.Draw(im)
        ps = [[(ox + (a + 11) * S, z0 - b * S) for a, b in p] for p in c.to_polygons()]; ar = lambda p: sum(u[0] * v[1] - v[0] * u[1] for u, v in zip(p, p[1:] + p[:1]))
        for p in sorted(ps, key=lambda p: -abs(ar(p))): q.polygon(p, fill=255 if ar(p) < 0 else 0)
        I.paste(Image.new('RGB', I.size, kol), (0, 0), im)
        for p in ps: d.line(p + p[:1], fill='#333', width=2)
    T(ox + 360, 1360 - 12, tyt, 25, 1)
T(16, 1348, 'Przekrój przez wkręt', 30, 1)
przekroj(x0 + 130, lambda m: m.translate([-K.FX, -K.BOKI[5][1], 0]), 'długi bok')
przekroj(x0 + 620, lambda m: m.translate([-30, 0, 0]).rotate([0, 0, -90]).translate([-K.FY, 0, 0]), 'krótki bok')
for j, (k, t) in enumerate(((JZ, 'obudowa'), (ZL, 'wierzch z klockiem'), (SR, 'wkręt M2 × 5'))):
    d.rectangle((1330, 1392 + 46 * j, 1362, 1420 + 46 * j), fill=k, outline='#333', width=2); T(1378, 1406 + 46 * j, t, 25)
I.save(os.path.join(TU, 'podglad', 'klapka_wkrety.png')); print('ok', len(K.BOKI))
