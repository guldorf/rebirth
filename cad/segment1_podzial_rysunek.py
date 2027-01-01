# REBIRTH — segment 1 z trzech części: dno ze slotami, ramka, tacka (autor 2026-12-24: podpory we wnęce trwały za długo).
# Pokazuje położenie w druku i miejsca wkrętów. Wynik: cad/podglad/segment1_podzial.png
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
import klapka_slotow as K, manifold3d as m3
from render3d import render
f = lambda n, b='bd': ImageFont.truetype(rf'C:\Windows\Fonts\arial{b}.ttf', n)
W, H = 1700, 1640; im = Image.new('RGB', (W, H), (246, 242, 233)); d = ImageDraw.Draw(im); INK, CZ = '#2a241c', '#b3261e'
dn, sc, ra = K.segment1_czesci()
odw = lambda m: m.rotate([180, 0, 0]).rotate([0, 0, -90])               # położenie w druku, długość w poprzek obrazu
def widok(cz, y, wy, elew=48):
    b = cz[0][0].bounding_box(); s = ((b[0] + b[3]) / 2, (b[1] + b[4]) / 2, (b[2] + b[5]) / 2); im.paste(render(cz, 0, elew, 1640, 4.9, s, wy), (30, y))
def tyt(y, t, p): d.text((30, y), t, font=f(29), fill=INK); d.text((30, y + 36), p, font=f(21, ''), fill=INK)
tyt(16, '1. Dno ze slotami, tak leży na stole: licem do dołu', 'segment1_dno_baza + segment1_dno_sciezki jako jeden obiekt. Korytarze i komory złączy są otwarte do góry, bez podpór.')
widok([(odw(dn), '#b9a37a'), (odw(sc), '#f4efe2')], 88, 450)
tyt(556, '2. Ramka, tak leży na stole: górą do dołu', 'segment1_ramka. Kieszenie na zaczepy są otwarte do góry, bez podpór. Dwa kołki wchodzą w otwory dna.')
widok([(odw(ra), '#8c6a3a')], 628, 420)
tyt(1064, '3. Skręcanie od spodu dna', '8 wkrętów M2 × 8 z łbem stożkowym (czerwone kropki). Zrób to przed założeniem tacki, która zakryje łby.')
S = 5.2; X0, Y0 = 70, 1140; q = lambda x, y: (X0 + y * S, Y0 + (K.SZ_W - x) * S * 0.8)
g = [[tuple(v) for v in p] for p in dn.slice(1.5).to_polygons()]
pole = lambda p: sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1]))
for p in sorted(g, key=lambda p: -abs(pole(p))): d.polygon([q(*v) for v in p], fill='#cdb98e' if pole(p) > 0 else '#7b684a')
for x, y in K.SKR_R: a, b = q(x, y); d.ellipse((a - 13, b - 13, a + 13, b + 13), fill=CZ, outline='white', width=3)
im.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'podglad', 'segment1_podzial.png')); print('ok rys')
