# REBIRTH — rysunek: pokrętło klapki slotów najpierw chowa zaczepy, potem podnosi klapkę (autor 2027-01-02). Uruchom: python cad/klapka_unoszenie_rysunek.py → cad/podglad/klapka_unoszenie.png
import os
import manifold3d as m3
from PIL import Image, ImageDraw, ImageFont
from render3d import render
import klapka_slotow as K
TU = os.path.dirname(os.path.abspath(__file__)); f = lambda n, b=0: ImageFont.truetype('arialbd.ttf' if b else 'arial.ttf', n)
TLO, INK, PAN = (246, 242, 233), (40, 34, 24), (236, 230, 216); I = Image.new('RGB', (1700, 1600), TLO); d = ImageDraw.Draw(I)
T = lambda x, y, s, n=25, b=0: d.text((x, y), s, font=f(n, b), fill=INK, anchor='lm'); LI = (-0.3, 0.45, 0.85); ob = lambda m: m.rotate([0, 0, 90])
JZ, RY, ZL, CZ, SE, MI = '#a98d5c', '#8a5a2e', '#d9b25a', '#c0392b', '#8b93a0', '#d8762e'
T(20, 36, 'Klapka slotów: jedno pokrętło chowa zaczepy i podnosi klapkę', 38, 1)
W, Z = K.pokrywa(); O = K.obudowa()
I.paste(render([(ob(O - K.bez_garbow()), JZ), (ob(K.listki()), CZ), (ob(K.rygle(K.SKOK, K.SKOK)[0].translate([0, 0, 26])), RY), (ob(K.rygle(K.SKOK, K.SKOK)[1].translate([0, 0, 26])), '#c46a2e')], 0, 38, 1660, 5.3, (0, 0, 12), 520, tlo=PAN, swiatlo=LI), (20, 75))
T(20, 622, 'Czerwone: 4 listki w dnie obudowy, każdy z garbem. Brązowe: płyta rygla z czterema okienkami, lewa krawędź okienka jest ścięta.', 25)
S = 31
def prz(ox, z0, mm, kol, dz=0.0):
    ar = lambda p: sum(u[0] * v[1] - v[0] * u[1] for u, v in zip(p, list(p[1:]) + [p[0]]))
    for p in sorted((list(map(tuple, q)) for q in (mm ^ OKN).translate([0, -K.UN[0][2], 0]).rotate([-90, 0, 0]).slice(0.0).to_polygons()), key=lambda p: -abs(ar(p))): d.polygon([(ox + q[0] * S, z0 - (q[1] + dz) * S) for q in p], fill=kol if ar(p) > 0 else TLO, outline='#333')
OKN = K.ext(K.prost(-41.5, 1, -139, -120), -3, 9)
for j, (s, tyt, op) in enumerate(((0.0, '1. Zamknięta', 'zaczepy trzymają,\ngarb w okienku'), (K.SKOK_Z, '2. Obrót o ok. 45°', 'zaczepy schowane,\nklapka jeszcze leży'), (K.SKOK, '3. Dalej, do ok. 86°', 'płyta wciska listek,\nklapka idzie w górę'))):
    z0 = 890 + 290 * j; h = min(K.UN_H, max(0.0, (s - K.SKOK_Z) * K.UN_H / K.UN_R)); kl = h - (K.B0 - K.AR if h else 0)
    T(20, z0 - 110, tyt, 30, 1)
    for i, l in enumerate(op.split('\n')): T(20, z0 - 64 + 34 * i, l, 25)
    d.rectangle((330, z0 + 1, 1680, z0 + 34), fill=SE); T(350, z0 + 18, 'dno segmentu', 21)
    ox = 1640
    prz(ox, z0, (O - K.bez_garbow() - K.ext(K.prost(-38, 0, K.UN[0][2] - 3.2, K.UN[0][2] + 3.2), -1, K.SK + 0.01) + K.ext(K.prost(-39.5, -37, K.UN[0][2] - 3.2, K.UN[0][2] + 3.2), 0, K.SK)), JZ, kl)
    prz(ox, z0, K.listki(kl * 0.9), CZ, kl); prz(ox, z0, K.rygle(s, 0)[0], RY, kl + (K.B0 - K.AR if h else 0)); prz(ox, z0, W + Z, ZL, kl)
    if kl: T(20, z0 + 18, 'wyżej o ok. 1,8 mm', 25, 1)
T(20, 1560, 'Z powrotem: pokrętło w lewo. Listki same się prostują, klapka siada, na końcu wychodzą zaczepy. Bez osobnych sprężyn.', 25)
I.save(os.path.join(TU, 'podglad', 'klapka_unoszenie.png')); print('ok')
