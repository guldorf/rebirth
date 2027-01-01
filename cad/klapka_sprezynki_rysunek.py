# REBIRTH — rysunek: sprężynki w dnie klapki slotów (autor 2027-01-01). Uruchom: python cad/klapka_sprezynki_rysunek.py → cad/podglad/klapka_sprezynki.png
import os
import numpy as np, manifold3d as m3
from PIL import Image, ImageDraw, ImageFont
from render3d import render
import klapka_slotow as K
TU = os.path.dirname(os.path.abspath(__file__)); f = lambda n, b=0: ImageFont.truetype('arialbd.ttf' if b else 'arial.ttf', n)
TLO, INK, PAN = (246, 242, 233), (40, 34, 24), (236, 230, 216); I = Image.new('RGB', (1700, 1390), TLO); d = ImageDraw.Draw(I)
T = lambda x, y, s, n=25, b=0, a='lm': d.text((x, y), s, font=f(n, b), fill=INK, anchor=a)
JZ, CZ, MO, ZL, SE = '#a98d5c', '#c0392b', '#7fb0d8', '#d9b25a', '#8d8d93'
T(20, 36, 'Klapka slotów: 4 sprężynki wydrukowane razem z obudową', 38, 1)
T(20, 82, 'Zmienione części: klapka_obudowa i klapka_rygiel_n. Nic się nie dokleja ani nie wkłada.')
ob = lambda m: m.rotate([0, 0, 90]); O, G = K.obudowa(False), K.garby(-0.01)
I.paste(render([(ob(O), JZ), (ob(G), CZ)], 0, 52, 1660, 5.2, (0, 0, 2), 470, tlo=PAN, swiatlo=(-0.3, 0.45, 0.85)), (20, 110))
T(40, 606, 'Obudowa od środka: 4 języczki w dnie (czerwone garby)', 27, 1)
x, y = K.SPR[1]; S = 29; A = K.w_segmencie; n0 = K.rygle(0, 0)[0]; u = K.ugiecie(K.SKOK); n6 = K.rygle(K.SKOK, 0)[0].translate([0, 0, K.B0 - K.AR]); P = sum(K.pokrywa(), m3.Manifold())
c = x + (K.SPR_N + K.SPR_P) / 2; sy = np.sign(y); nas = y - sy * K.SPR_L
okno = K.ext(K.prost(c - K.SPR_W / 2 - 0.01, c + K.SPR_W / 2 + 0.01, *sorted((nas, y + sy * 3.2))), -1, K.SK + 0.005)
jez = K.ext(K.prost(c - K.SPR_W / 2, c + K.SPR_W / 2, y - 2, y + 2), 0, K.SK) + (K.garby() ^ K.ext(K.prost(c - 9, c + 9, y - 3, y + 3), 0.9, 9))
def przekroj(ox, tyt, pl, lift, g):
    T(ox, 660, tyt, 27, 1); z0 = 985; okn = K.ext(K.prost(-41.5, -4, y - 3, y + 3), -3, 9)
    def rys(m, kol, dz):
        cs = (m ^ okn).translate([41.5, -y, 0]).rotate([-90, 0, 0]).slice(0.0)
        ps = cs.to_polygons(); ar = lambda p: np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1])
        for p in sorted(ps, key=lambda p: -abs(ar(p))): q = [(ox + a * S * 0.72, z0 - b * S * 0.72 * 1.6 - dz * S * 0.72 * 1.6) for a, b in p]; d.polygon(q, fill=kol if ar(p) > 0 else TLO, outline='#333')
    d.rectangle((ox, z0, ox + 37.5 * S * 0.72, z0 + 46), fill=SE); T(ox + 390, z0 + 23, 'dno segmentu 1', 23, 0, 'mm')
    rys(P, ZL, lift); rys(O - okno, JZ, lift); rys(pl, MO, lift); rys(jez.translate([0, 0, -g]), CZ, lift)
przekroj(40, 'Zamknięta: sprężynka luźna', n0, 0, 0)
przekroj(880, f'Zaczepy schowane: klapka {u:.1f} mm wyżej'.replace('.', ','), n6, u, u)
for j, (k, t) in enumerate(((ZL, 'wierzch'), (JZ, 'obudowa'), (MO, 'płyta rygla N'), (CZ, 'sprężynka z garbem'))): d.rectangle((40 + 400 * j, 1070, 72 + 400 * j, 1098), fill=k, outline='#333'); T(84 + 400 * j, 1084, t)
for j, t in enumerate(('Jak to działa: pokrętło w prawo najpierw chowa zaczepy. Pod koniec obrotu płyta rygla najeżdża na garby', 'i wciska je w dół, a klapka staje na nich wyżej. Przy złych fazach sprężynki się nie ruszają.', 'Zamykanie: dociśnij klapkę palcami i przekręć pokrętło w lewo.', 'Druk: dnem do stołu, warstwa 0,2, bez podpór. Po druku rozrusz każdy języczek palcem.')): T(40, 1150 + 42 * j, t, 26, int(j > 1))
I.save(os.path.join(TU, 'podglad', 'klapka_sprezynki.png')); print('ok', round(u, 2))
