# REBIRTH — podgląd segmentu 1 z dwóch części i cieńszej klapki (autor 2026-12-23). Wynik: cad/podglad/segment1_nowy.png
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import manifold3d as m3
from PIL import Image, ImageDraw, ImageFont
import klapka_slotow as K
from render3d import render
f = lambda n, b='bd': ImageFont.truetype(rf'C:\Windows\Fonts\arial{b}.ttf', n)
W, H = 1700, 1650; im = Image.new('RGB', (W, H), (246, 242, 233)); d = ImageDraw.Draw(im); INK = '#2a241c'
b, s = K.segment1_zewn(); w = K.segment1_wewn(); wa, wc = K.segment1_wewn_para(); P, Z = K.pokrywa(); kl = K.obudowa(); n, r = K.rygle(0, 0)
obr = lambda m: m.rotate([0, 0, -90])                       # długość w poprzek obrazu
sr = obr(m3.Manifold.cube([.1, .1, .1]).translate([K.SRO, 150, 0])).bounding_box()[:3]
def widok(cz, x, y, sz, wy, elew, skala, az=0):
    im.paste(render([(obr(m), k) for m, k in cz], az, elew, sz, skala, sr, wy), (x, y))
SEG, TAC, BI = '#b9a37a', '#a98f63', '#f4efe2'
def tyt(x, y, t): d.text((x, y), t, font=f(27), fill=INK)
tyt(30, 18, '1. Wierzch segmentu: 7 slotów i ramka klapki'); widok([(wa, SEG), (wc, BI), (b, TAC)], 30, 55, 1640, 480, 48, 4.9)
tyt(30, 545, '2. Wierzch od spodu (przekrój 1,5 mm nad spodem): złącza, numery slotów i droga przewodów')
S = 5.2; X0, Y0 = 70, 590                                   # widok od spodu: y segmentu → w prawo, x → w górę
q = lambda x, y: (X0 + y * S, Y0 + (K.SZ_W - x) * S * 0.86)
def wielokaty(cs, kol):
    ps = [[tuple(v) for v in p] for p in cs.to_polygons()]; pole = lambda p: abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1])))
    for i_, p in sorted(enumerate(ps), key=lambda z: -pole(z[1])):
        gl = sum(_w(p[0], o) for k, o in enumerate(ps) if k != i_); d.polygon([q(*v) for v in p], fill=kol if gl % 2 == 0 else '#5b4a33')
def _w(pt, o):
    w_ = False; j_ = len(o) - 1
    for i_ in range(len(o)):
        if (o[i_][1] > pt[1]) != (o[j_][1] > pt[1]) and pt[0] < (o[j_][0] - o[i_][0]) * (pt[1] - o[i_][1]) / (o[j_][1] - o[i_][1]) + o[i_][0]: w_ = not w_
        j_ = i_
    return w_
wielokaty(w.slice(1.5), '#cdb98e')
KOL = ('#e53935', '#fb8c00', '#c9a200', '#43a047', '#1e88e5', '#8e44ad', '#795548')
for k_, y in enumerate(K.SLOTY_Y):
    zl = K._BK.stadion(K._BK.ZL_UCHO_L, K._BK.ZL_UCHO_W).rotate(45).translate([K.SLOT_X, y]).to_polygons()[0]; d.polygon([q(*v) for v in zl], fill='#8a8f96')
    xr = 80.5 - 1.35 * k_; ye = 278.5 + 1.2 * k_
    for s_ in (-1, 1):
        px, py = K.SLOT_X + 2.7 * s_, y + 2.7 * s_
        d.line([q(px, py), q(K.SLOT_X + 7.5, y + 0.9 * s_), q(xr - 0.45 * (s_ + 1) / 2, y + 0.9 * s_), q(xr - 0.45 * (s_ + 1) / 2, ye), q(12 + 1.2 * k_, ye), q(12 + 1.2 * k_, 287.6 + 1.3 * k_), q(-5, 287.6 + 1.3 * k_)], fill=KOL[k_], width=3, joint='curve')
        d.ellipse((q(px, py)[0] - 7, q(px, py)[1] - 7, q(px, py)[0] + 7, q(px, py)[1] + 7), fill='#e6c25a', outline=INK)
d.text((q(0, 284)[0], q(-4, 0)[1]), "przez zawias do segmentu 5", font=f(20), fill=INK, anchor='rm')
tyt(30, 1070, '3. Założona klapka (5,6 mm) z niskim pokrętłem')
ws = K.w_segmencie
widok([(w, SEG), (b, TAC), (ws(kl), '#8c6a3a'), (ws(P), '#6b4a2a'), (ws(Z), '#e0c57a'), (ws(K.pokretlo()), '#d0a24a')], 30, 1107, 1640, 520, 48, 4.9)
im.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'podglad', 'segment1_nowy.png')); print('ok rys')
