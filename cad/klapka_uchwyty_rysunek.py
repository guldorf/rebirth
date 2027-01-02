# REBIRTH — rysunek: doklejane uchwyty klapki slotów (autor 2027-01-02). Uruchom: python cad/klapka_uchwyty_rysunek.py → cad/podglad/klapka_uchwyty.png
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from render3d import render
import klapka_slotow as K
TU = os.path.dirname(os.path.abspath(__file__)); f = lambda n, b=0: ImageFont.truetype('arialbd.ttf' if b else 'arial.ttf', n)
TLO, INK, PAN = (246, 242, 233), (40, 34, 24), (236, 230, 216); I = Image.new('RGB', (1700, 1330), TLO); d = ImageDraw.Draw(I)
T = lambda x, y, s, n=25, b=0: d.text((x, y), s, font=f(n, b), fill=INK, anchor='lm'); LI = (-0.3, 0.45, 0.85)
T(20, 36, 'Klapka slotów: 2 uchwyty doklejane na końcach', 38, 1)
W, Z = K.pokrywa(); ob = lambda m: m.rotate([0, 0, 90]); GO, CI, WI, ZN = '#c9a24a', '#2a2622', '#6b4f33', '#e3cf9a'
gora = [(ob(W), WI), (ob(Z), ZN), (ob(K.pokretlo()), '#b08a48'), (ob(K.pokretlo_znak()), CI), *[(ob(q), c) for q, c in zip(K.znacznik(), (CI, '#e6b93c'))]]
I.paste(render(gora + [(ob(K.uchwyt(s)), GO) for s in (-1, 1)], 0, 55, 1660, 5.6, (0, 0, 6), 480, tlo=PAN, swiatlo=LI), (20, 75))
T(20, 590, 'Widok od strony graczy: uchwyty bliżej górnego brzegu, bo nad dolną połową klapki leży wieża', 25, 1)
I.paste(render([(ob(W), WI), (ob(Z), ZN), (ob(K.uchwyt(1).translate([0, 0, 11])), GO)], -28, 32, 800, 12, (-K.UCH_Y + 10, 15, 9), 470, tlo=PAN, swiatlo=LI), (20, 640))
T(20, 1140, 'Kołki uchwytu w otwory, kropla kleju pod szyjką', 25, 1)
S, ox, z0 = 32, 1290, 1010; d.rectangle((880, 640, 1680, 1110), fill=PAN)
def prz(m, kol, x=8.0):
    for p in m.rotate([0, 90, 0]).slice(-x).to_polygons(): d.polygon([(ox + (q[1] - K.UCH_Y) * S, z0 - (q[0] - K.FT) * S) for q in p], fill=kol, outline='#333')
prz(K.uchwyt(1), GO, 2.0); okn = K.ext(K.prost(0, 20, K.UCH_Y - 11.5, K.FY), 3.6, 9); prz(W ^ okn, WI, 2.0)
h = K.UCH_ZN; x1 = ox + 9.5 * S; d.line((x1, z0, x1, z0 - h * S), fill='#b3261e', width=4); T(x1 - 60, z0 - h * S - 24, f'{h:.1f} mm'.replace('.', ','), 24, 1); T(900, 672, 'przekrój w poprzek uchwytu', 24, 1); T(900, 704, 'pod główką miejsce na czubki palców', 24)
T(880, 1140, f'Wysokość {K.UCH_H:.0f} mm, jak pokrętło', 25, 1)
T(20, 1205, 'Druk uchwytu: 2 sztuki, płaską główką do stołu, kołkami w górę, bez podpór. Wierzch klapki dalej leży płasko na stole.')
T(20, 1247, 'Masz już wydrukowany wierzch bez otworów? Obetnij kołki i przyklej uchwyt: środek 8 mm od krótkiego brzegu,')
T(20, 1283, 'koniec uchwytu 9,5 mm od górnego brzegu klapki.')
I.save(os.path.join(TU, 'podglad', 'klapka_uchwyty.png')); print('ok')
