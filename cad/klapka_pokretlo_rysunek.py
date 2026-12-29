# REBIRTH — rysunek: nowe połączenie pokrętła z tarczą klapki slotów (autor 2026-12-29: trójkąt za słaby, pokrętło kręciło się w miejscu)
# Uruchom: python cad/klapka_pokretlo_rysunek.py → cad/podglad/klapka_pokretlo_wkret.png
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import manifold3d as m3, numpy as np
from PIL import Image, ImageDraw, ImageFont
import klapka_slotow as K
from render3d import render
TU = os.path.dirname(os.path.abspath(__file__)); f = lambda n, b='': ImageFont.truetype(rf'C:\Windows\Fonts\arial{b}.ttf', n)
ZL, MI, BR, SR, ST = '#d8ae4a', '#c0733f', '#8a6b45', '#9d9da3', '#5f6f7a'
A = Image.new('RGB', (1700, 1120), (246, 242, 233)); d = ImageDraw.Draw(A)
d.text((30, 18), 'Pokrętło klapki: gruby sześciokątny czop zamiast trójkąta', font=f(32, 'bd'), fill='#2a241c')
T, P, W = K.tarcza(K.KAT), K.pokretlo(), K.wkret_tarczy()
A.paste(render([(T, MI)], 30, 34, 520, 15, (0, 0, 5), 420), (20, 80)); d.text((60, 505), 'klapka_tarcza: czop Ø16, sześciokąt z 1 ściętym rogiem', font=f(20), fill='#5a5146')
A.paste(render([(P.rotate([180, 0, 0]), ZL)], 30, 40, 520, 13, (0, 0, -8), 420), (590, 80)); d.text((640, 505), 'klapka_pokretlo od spodu: gniazdo na czop', font=f(20), fill='#5a5146')
pok = (K.pokrywa()[0] + K.pokrywa()[1]) ^ m3.Manifold.cube([44, 44, 10], True).translate([0, 0, 4])
A.paste(render([(P.translate([0, 0, 16]), ZL), (pok, BR), (T.translate([0, 0, -14]), MI), (W.translate([0, 0, -26]), ST)], 30, 16, 480, 7.6, (0, 0, 2), 470), (1180, 60)); d.text((1230, 535), 'składanie: wkręt M2 × 8 od spodu', font=f(20), fill='#5a5146')
d.line([(30, 570), (1670, 570)], fill='#c9bfa8', width=2)
d.text((30, 585), 'Przekrój po złożeniu', font=f(26, 'bd'), fill='#2a241c'); S = 36; X0, Y0 = 640, 1090
def rys(m, k):
    for p in sorted(m.rotate([-90, 0, 0]).slice(0.0).decompose(), key=lambda q: -q.area()):
        for w in sorted(p.to_polygons(), key=lambda v: -abs(np.ptp(v[:, 0]) * np.ptp(v[:, 1]))):
            a = np.sum(w[:, 0] * np.roll(w[:, 1], -1) - np.roll(w[:, 0], -1) * w[:, 1]); q = [(X0 + x * S, Y0 - y * S) for x, y in w]; d.polygon(q, fill=k if a > 0 else (246, 242, 233), outline='#2a241c')
O = K.obudowa() ^ m3.Manifold.cube([30, 44, 10], True); n, s = K.rygle(0, 0); b30 = m3.Manifold.cube([30, 44, 20], True).translate([0, 0, 5])
for m, k in ((O, '#6b5a44'), (n ^ b30, SR), (s ^ b30, SR), (pok ^ b30, BR), (P, ZL), (T, MI), (W, ST)): rys(m, k)
for y, t in ((640, 'złote: pokrętło'), (680, 'miedziane: tarcza z czopem'), (720, 'brązowe: pokrywa (otwór Ø17)'), (760, 'szare: rygle'), (800, 'ciemne: wkręt M2 × 8')): d.text((1270, y), t, font=f(24), fill='#5a5146')
d.text((1270, 860), 'Pokrywa już wydrukowana?', font=f(24, 'bd'), fill='#2a241c')
for i, t in enumerate(('Wetknij klapka_szablon_otworu', 'w otwór pokrętła, odrysuj krążek', 'i powiększ otwór do Ø17.', 'Pokrętło zakryje brzeg.')): d.text((1270, 895 + 32 * i), t, font=f(22), fill='#5a5146')
A.save(os.path.join(TU, 'podglad', 'klapka_pokretlo_wkret.png')); print('ok rysunek')
