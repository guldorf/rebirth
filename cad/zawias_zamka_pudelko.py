# REBIRTH — kontrola zawiasu zamka na PRAWDZIWYCH plikach do druku (segment 2 + przedni sześciokąt + szkatułka rdzenia), 2026-12-26.
# Obrót 0…90° bez kolizji, oś drożna, 4 przewody z wnęki segmentu 2 przez zawias pod szkatułkę rdzenia. Rysunek: cad/podglad/zawias_zamka_pudelko.png
# Uruchom po segment_2cz.py i szesciokaty_wzor.py: python cad/zawias_zamka_pudelko.py
import os, math
import numpy as np, manifold3d as m3
import zawias_zamka as Z, rdzen_szkatulka as RS
from scianka_wzor import wczytaj
from wymiary import W
TU = os.path.dirname(os.path.abspath(__file__)); WZ = os.path.join(TU, 'stl', 'pudelko_wzor')
st = lambda n: wczytaj(os.path.join(WZ, n + '.stl'))
suma = lambda ms: m3.Manifold.batch_boolean(list(ms), m3.OpType.Add)

def z_zamka(m):                       # układ zamka → układ testu zawiasu (odwrotność Z.na_zamek)
    c, s, u, v = (f(math.radians(k)) for f, k in ((math.cos, 300), (math.sin, 300), (math.cos, 210), (math.sin, 210)))
    return m.transform([[u, v, 0, W / 2], [-c, -s, 0, Z.YC], [0, 0, -1, Z.TZ]])

def czesci():
    seg_t = [Z.na_segment(st(f'segment_2_zewn_{n}')) for n in ('baza', 'sciezki', 'bialy')]                    # na_segment jest swoją odwrotnością
    wierzch = [Z.na_segment(st(f'segment_2_wewn_{n}').translate([-W, 0, 0]).mirror([1, 0, 0]).translate([0, 0, -6]).mirror([0, 0, 1])) for n in ('biale', 'zlote')]
    kor = [z_zamka(st(f'szesciokat_przod_korpus_{n}')) for n in ('baza', 'sciezki_zewn')]
    pok = [z_zamka(st(f'szesciokat_przod_pokrywa_{n}').translate([0, 0, -2]).rotate([-180, 0, 0])) for n in ('baza', 'bialy_wewn')]
    return seg_t, wierzch, kor, pok

def szkatulka():
    k = RS.korpus(); v = lambda a: (math.cos(math.radians(a)), math.sin(math.radians(a)))
    (ax, ay), (bx, by), (cx, cy) = v(120), v(30), v(300)
    return z_zamka(k.transform([[ax, bx, 0, RS.PRZES * cx], [ay, by, 0, RS.PRZES * cy], [0, 0, -1, 0.6]]))

def zyly(deg):
    """4 przewody Ø1,6: przez zawias jak w teście, dalej kieszenią w bok (2 × 2) i rowkiem pod szkatułkę; część w zamku obrócona razem z nim"""
    a = math.radians(deg); ob = lambda p: np.array([p[0], p[1] * math.cos(a) - (p[2] - Z.ZO) * math.sin(a), p[1] * math.sin(a) + (p[2] - Z.ZO) * math.cos(a) + Z.ZO]); w = []
    for j, p in enumerate(Z.zyly_pts(deg)):
        xl = 58.0 + 2.0 * j; y, z = (8.0, 10.2)[j % 2], (6.4, 8.6)[j // 2]; xh = 35.0 + 2.0 * j
        dal = [(xl, 2.6, 6.2), (xl, 5.2, 6.4), (xl - 1.0, y, z), (xh + 1.2, y, z), (xh, 10.4, 9.1), (xh, 12.8, 9.1), (xh, Z.SZK + 1.2, 9.1), (xh, Z.SZK + 1.7, 12.6), (xh, Z.SZK + 2.4, 13.9), (xh, Z.SZK + 5.0, 14.0)]
        w.append(p[:5] + [ob(np.array(q)) for q in dal])
    return w

if __name__ == '__main__':
    import sys; sys.stdout.reconfigure(encoding='utf-8')
    sg, wi, ko, po = czesci(); S, V, K, P = suma(sg), suma(wi), suma(ko), suma(po); SZ = szkatulka(); kol = lambda a, b: (a ^ b).volume()
    print('styk części: tacka/wierzch', round(kol(S, V), 3), '| korpus/pokrywa', round(kol(K, P), 3), '| pokrywa/szkatułka', round(kol(P, SZ), 3))
    zam = K + P + SZ; kons = S + V
    naj = [(round(kol(Z.obrot(zam, d), kons), 3), d) for d in range(0, 91, 3)]; print('obrót 0…90° / segment 2: największa kolizja', max(naj))
    osie = Z.walec_x(0.875, Z.X_L, Z.OS_X[0], 24) + Z.walec_x(0.875, Z.OS_X[1], Z.X_P, 24); print('oś (2 × filament) / wszystko:', round(kol(osie, zam + kons), 3))
    for d in (0, 45, 90):
        c = Z.obrot(zam, d) + kons; print(f'przewody pod {d}°: kolizja', [round(kol(Z.zyla(p), c), 3) for p in zyly(d)], 'długość', [round(sum(np.linalg.norm(b - a) for a, b in zip(p, p[1:])), 1) for p in zyly(d)])
    pus = lambda m, x0, x1, y0, y1, z0, z1: round(kol(m, Z.pudlo(x0, x1, y0, y1, z0, z1)), 2)
    print('otwór w pokrywie pod wycięciem szkatułki: materiał w środku', pus(P + SZ, Z.DZ_X[0] + .2, Z.DZ_X[1] - .2, Z.DZ_Y[0] + .2, Z.DZ_Y[1] - .2, 10, 14), '| z zewnątrz zakryty szkatułką:', Z.DZ_Y[0] > Z.SZK)
    from render3d import render
    from PIL import Image, ImageDraw, ImageFont
    f = lambda n, r: ImageFont.truetype('C:/Windows/Fonts/' + n, r); INK = (40, 34, 24); KO = ('#d8433b', '#30343c', '#3f9b57', '#3c6fc4')
    im = Image.new('RGB', (1500, 1080), (246, 242, 233)); d = ImageDraw.Draw(im); d.text((24, 14), 'Zawias zamka w pudełku: segment 2, sześciokąt z zamkiem i droga przewodów do rdzenia', font=f('arialbd.ttf', 26), fill=INK)
    ZL, BI, SR, RD = '#c9a24a', '#f2f0e8', '#b08d3e', '#6f8fb0'; wyt = lambda m: m ^ Z.pudlo(-70, W + 70, -75, 200, -20, 200)
    baz = [(wyt(sg[0]), ZL), (wyt(sg[2]), BI), (wyt(wi[0]), SR), (wyt(wi[1]), BI)]
    def pok_(xy, t, cz, *a): d.text((xy[0], xy[1] - 30), t, font=f('arialbd.ttf', 20), fill=INK); im.paste(render(cz, *a), xy)
    zz = [(Z.zyla(p), k) for p, k in zip(zyly(0), KO)]
    pok_((24, 96), '1. Bez pokrywy: przewody idą kieszenią w bok, pod szkatułkę', baz[:2] + [(ko[0] ^ Z.pudlo(-70, W + 70, -20, 45, -5, 30), ZL)] + zz, 0, 60, 720, 5.0, (50, 4, 6), 430)
    pok_((760, 96), '2. Rozłożone: z pokrywą i szkatułką rdzenia nic nie widać', baz + [(ko[0], ZL), (po[0], ZL), (po[1], BI), (SZ, RD)], 28, 42, 720, 3.1, (55, 45, 5), 430)
    o9 = lambda m: Z.obrot(m, 90)
    pok_((24, 590), '3. Zamykanie w połowie', baz + [(Z.obrot(m, 45), k) for m, k in ((ko[0], ZL), (ko[1], BI), (po[0], ZL), (po[1], BI), (SZ, RD))], 35, 28, 720, 2.6, (55, 20, 40), 450)
    pok_((760, 590), '4. Zamknięte: sześciokąt stoi na końcu segmentu', baz + [(o9(m), k) for m, k in ((ko[0], ZL), (ko[1], BI), (po[0], ZL), (po[1], BI), (SZ, RD))], 35, 28, 720, 2.6, (55, -10, 60), 450)
    im.save(os.path.join(TU, 'podglad', 'zawias_zamka_pudelko.png')); print('podgląd ok')
