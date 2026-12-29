# REBIRTH — rysunek: dokładane drzwi na bębnie i 3 fałszywych wnękach + części wieży ustawione tak, jak leżą na stole (filament duo)
# Uruchom: python cad/drzwi_rysunek.py → cad/podglad/drzwi_bebna.png
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import manifold3d as m3, numpy as np, trimesh
from PIL import Image, ImageDraw, ImageFont
import beben as B, wneki_imitacje as WI, wieza_pionowa as WP
from render3d import render
W = WP.W; ZL, BI, BR, SR = '#c9a24a', '#f7f5ee', '#8a6b45', '#9d9da3'
f = lambda n, b='': ImageFont.truetype(rf'C:\Windows\Fonts\arial{b}.ttf', n)
def plik(n):
    t = trimesh.load(os.path.join(W.TU, 'stl', n)); return m3.Manifold(m3.Mesh(np.asarray(t.vertices, np.float32), np.asarray(t.faces, np.uint32)))
A = Image.new('RGB', (1900, 1330), (246, 242, 233)); d = ImageDraw.Draw(A)
d.text((30, 18), 'Dokładane drzwi: ten sam panel na bębnie i na 3 fałszywych wnękach', font=f(30, 'bd'), fill='#2a241c')
b, (bz, sc) = B.beben(), B.drzwi('0'); s = lambda m: m.translate([0, 26, 0])
A.paste(render([(bz, ZL), (sc, BI)], 180, 6, 460, 7.0, (0, 57, 35), 520), (10, 70)); d.text((60, 600), 'panel: złoty + białe paski', font=f(22), fill='#5a5146')
A.paste(render([(b, BR), (s(bz), ZL), (s(sc), BI)], 215, 30, 560, 4.7, (0, 24, 38), 520), (480, 70)); d.text((540, 600), 'bęben 1-kolorowy, panel wkleja się w bęben', font=f(22), fill='#5a5146')
P1b, P1s = W.zloz(W.pierscien1(), W.sciezki_scian()[0][1], True); od = W.odbij
cz = [(od(P1b), ZL), (od(P1s), BI), (od(b), BR), (od(bz), ZL), (od(sc), BI)]
for n in WI.GRUPY: cz += [(od(q), k) for q, k in zip(WI.para(n), (BR, ZL, BI))]
A.paste(render(cz, 216, 10, 790, 4.1, (0, 0, 54), 520), (1090, 70)); d.text((1200, 600), 'dolny pierścień: jedno okno prawdziwe, drugie fałszywe', font=f(22), fill='#5a5146')
d.line([(30, 660), (1870, 660)], fill='#c9bfa8', width=2)
d.text((30, 675), 'Tak leżą na stole. NIE obracać w Bambu Studio: ten sam bok filamentu duo wypada wtedy z tej samej strony wieży', font=f(28, 'bd'), fill='#2a241c')
x = 20
for n, w, op in (('wieza_v2/wieza_1_dol', 330, 'wieza_1_dol'), ('wieza/wieza_2_srodek', 330, 'wieza_2_srodek'), ('wieza_v2/wieza_3_pierscien', 330, 'wieza_3_pierscien'), ('wieza_v2/wieza_4_dach', 330, 'wieza_4_dach'), ('wieza_v2/klapka_kryptexu', 270, 'klapka_kryptexu'), ('beben/drzwi_4szt', 250, 'drzwi_4szt')):
    c = [(plik(n + '.stl'), SR)] if 'srodek' in n else [(plik(n + '_baza.stl'), ZL), (plik(n + '_sciezki.stl'), BI)]
    bb = c[0][0].bounding_box(); m = [(bb[k] + bb[k + 3]) / 2 for k in range(3)]
    A.paste(render(c, 205, 28, w, 2.2, m, 400), (x, 730)); d.text((x + 40, 1135), op, font=f(21, 'bd'), fill='#5a5146'); x += w + 6
for i, t in enumerate(('• „Auto-orientacja” wyłączona, a przy rozmieszczaniu wyłączone obracanie. Części można przesuwać, nie obracać.',
                       '• Góra stołu = ściana 0 (okno bębna). Wszystko z jednej szpuli, bez wyjmowania filamentu między wydrukami.',
                       '• Dach jest osobno: 3 wkręty M3 × 6 od środka i klej. Klapka i klucz mają mały klocek podporowy, wyłamać po druku.')):
    d.text((40, 1185 + 40 * i), t, font=f(25), fill='#2a241c')
A.save(os.path.join(W.TU, 'podglad', 'drzwi_bebna.png')); print('cad/podglad/drzwi_bebna.png')
