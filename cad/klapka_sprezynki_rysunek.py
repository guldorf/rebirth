# REBIRTH — rysunek: sprężyny i okienko z kłódką w klapce slotów (autor 2027-01-02). Uruchom: python cad/klapka_sprezynki_rysunek.py → cad/podglad/klapka_sprezynki.png
import os
import numpy as np, manifold3d as m3
from PIL import Image, ImageDraw, ImageFont
from render3d import render
import klapka_slotow as K
TU = os.path.dirname(os.path.abspath(__file__)); f = lambda n, b=0: ImageFont.truetype('arialbd.ttf' if b else 'arial.ttf', n)
TLO, INK, PAN = (246, 242, 233), (40, 34, 24), (236, 230, 216); I = Image.new('RGB', (1700, 1500), TLO); d = ImageDraw.Draw(I)
T = lambda x, y, s, n=25, b=0, a='lm': d.text((x, y), s, font=f(n, b), fill=INK, anchor=a)
JZ, CZ, MO, ZL, SE, GO, CI = '#a98d5c', '#c0392b', '#7fb0d8', '#d9b25a', '#8d8d93', '#e6b93c', '#2a2622'
T(20, 36, 'Klapka slotów: sprężyny, które ją podnoszą, i kłódka w okienku', 38, 1)
W, Z = K.pokrywa(); zb, zz = K.znacznik(); ob = lambda m: m.rotate([0, 0, 90])
def gora(t):
    a = K.KAT - 60 * t; dn = K.SKOK * t
    return [(ob(W), '#6b4f33'), (ob(Z), '#e3cf9a'), (ob(K.pokretlo(a)), '#b08a48'), (ob(K.pokretlo_znak(a)), CI), (ob(zb.translate([dn, 0, 0])), CI), (ob(zz.translate([dn, 0, 0])), GO)]
for i, (t, s) in enumerate(((0, 'Zamknięta: złota kłódka na ciemnym'), (1, 'Otwarta: całe okienko złote, kłódka otwarta'))):
    I.paste(render(gora(t), 0, 62, 800, 12.5, (-10, 0, 6), 400, tlo=PAN, swiatlo=(-0.3, 0.45, 0.85)), (20 + 860 * i, 80)); T(20 + 860 * i, 510, s, 27, 1)
T(20, 580, 'Przekrój przez róg klapki', 27, 1); S = 17; y = K.SPRE[0][1]; P = W + Z; O = K.obudowa(); n6, s6 = K.rygle(K.SKOK, K.SKOK); n0, s0 = K.rygle(0, 0); R = K.segment1_czesci()
inv = lambda m: m.translate([-K.SRO, -150, -K.DNO_P]).rotate([0, 0, 180]); ra, dn_ = inv(R[2]), inv(R[0] + R[1])
def przekroj(ox, tyt, lift, rn):
    z0 = 800; okn = K.ext(K.prost(-50, -16, y - 3, y + 3), -4, 14)
    def rys(m, kol, dz, yy=y):
        cs = (m ^ okn).translate([50, -yy, 0]).rotate([-90, 0, 0]).slice(0.0); ar = lambda p: np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1])
        for p in sorted(cs.to_polygons(), key=lambda p: -abs(ar(p))): d.polygon([(ox + a * S * 1.3, z0 - (b + dz) * S * 1.3) for a, b in p], fill=kol if ar(p) > 0 else TLO, outline='#333')
    rys(dn_, SE, 0); rys(ra, SE, 0); rys(P, ZL, lift); rys(O, JZ, lift)
    x = K.SPRE[0][0]; h = K.C0 + lift; n = 9; pt = [(ox + (50 + x + (2.1 if j % 2 else -2.1)) * S * 1.3, z0 - h * j / n * S * 1.3) for j in range(n + 1)]
    d.line(pt, fill=CZ, width=6, joint='curve'); T(ox, 925, tyt, 25, 1)
przekroj(20, 'Zamknięta: sprężyna ściśnięta do 5 mm', 0, n0); przekroj(880, 'Zaczepy schowane: klapka sama wyskakuje', 3.5, n6)
I.paste(render([(ob(O).rotate([180, 0, 0]), JZ), (ob(K.sprezyny(K.SPRE_L)).rotate([180, 0, 0]), CZ)], 0, 50, 1000, 3.3, (0, 0, 0), 350, tlo=PAN, swiatlo=(-0.3, 0.45, 0.85)), (20, 985)); T(20, 1365, 'Klapka od spodu: 4 sprężyny w rogach wystają ok. 4 mm', 25, 1)
I.paste(render([(zb.rotate([0, 0, 90]), CI), (zz.rotate([0, 0, 90]), GO)], 25, 50, 620, 15, (-26, -3, 4), 350, tlo=PAN, swiatlo=(-0.3, 0.45, 0.85)), (1060, 985)); T(1060, 1365, 'Znacznik: naklej na rygiel N, ząbek w okno', 25, 1)
T(20, 1415, 'Sprężyny: 2 z długopisów (Ø do 4,8), pocięte na 4 kawałki po 9 mm. Wsuń od spodu w rogi, koniec przy wierzchu na kropli kleju.')
T(20, 1457, 'Zamykanie: dociśnij klapkę obiema dłońmi i przekręć pokrętło w lewo, aż w okienku będzie zamknięta kłódka.', 25, 1)
I.save(os.path.join(TU, 'podglad', 'klapka_sprezynki.png')); print('ok')
