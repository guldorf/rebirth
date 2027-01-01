# REBIRTH — rysunek: wierzch klapki slotów z kółkami z magnesem na liniach. Uruchom: python cad/klapka_kolka_rysunek.py → cad/podglad/klapka_kolka.png
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import klapka_slotow as K, szkatulka as S
TU = os.path.dirname(os.path.abspath(__file__)); Z = 6; W, H = int(2 * K.FY * Z) + 60, int(2 * K.FX * Z) + 130
I = Image.new('RGB', (W, H), (246, 242, 233)); d = ImageDraw.Draw(I)
ar = lambda p: float(np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]))
def rys(cs, kol):
    M = Image.new('L', I.size, 0); h = ImageDraw.Draw(M)
    for p in sorted(cs.to_polygons(), key=lambda p: -abs(ar(p))): h.polygon([(W / 2 - y * Z, 100 + (K.FX - x) * Z) for x, y in p], fill=255 if ar(p) > 0 else 0)
    I.paste(Image.new('RGB', I.size, kol), (0, 0), M)
d.text((30, 24), 'Kółko z magnesem jeździ po linii, fazy Księżyca zostają odkryte', font=ImageFont.truetype('arialbd.ttf', 40), fill='#2a241c')
rys(K.prost(-K.FX, K.FX, -K.FY, K.FY), '#3a2a1a'); rys(K.znaki_2d(), '#d9c48a'); rys(K.kolo(K.POK_R, n=96) - K.pok_rowki(), '#b08a48'); rys(K.strzalka_2d(), '#2a1d10')
for i, k in enumerate(K.KSIEZYC): rys(S.kolo_zebate(12, S.OZ_M, luz=0.1).translate([*K.poz(i, k)]), '#a55a2e')
I.save(os.path.join(TU, 'podglad', 'klapka_kolka.png')); print('ok')
