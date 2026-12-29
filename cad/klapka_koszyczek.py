# REBIRTH — koszyczek na MAŁY magnes Ø6,9 × 2,3 do wkładki toru klapki slotów (autor 2026-12-29: „magnesy będą za mocne, dodaj mi wariant,
# zmień te trzy ruchome magnesy wewn. na mniejsze i umieść je w koszyczku, aby pasowały do nowej wkładki”).
# Krążek Ø9,8 × 3,6 zajmuje miejsce gołego magnesu Ø9,9 (klapka_magnes_test.py) i pasuje do obu wkładek (z klikiem i gładkiej).
# Magnes od spodu w gniazdo Ø7,2 (jak w bokach schowka) na kroplę kleju; nad nim sufit 0,6. Wyliczone (Br 1,2 T): kółko przyciąga
# ok. 2,0 N zamiast 4,7 N (goły Ø9,9), w bok ciągnie do ok. 1,0 N. Magnesy w kółkach graczy zostają Ø9,9.
# Plik: cad/stl/sloty/klapka_koszyczek_magnes.stl (3 + 1 zapasowy, sufitem do stołu, bez podpór). Podgląd: cad/podglad/klapka_koszyczek_magnes.png
import os, sys, numpy as np, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import klapka_slotow as K, klapka_magnes_test as T
from bateria import zapisz
TU = T.TU
KO_R, KO_H, SUFIT = 4.9, 3.6, 0.6
GN_R, MM_R, MM_H = 3.6, 3.45, 2.3                 # gniazdo, mały magnes
ZG = K.C0 - 0.02                                  # wierzch koszyczka pod pokrywą (kółko ciągnie go w górę)


def koszyczek():
    """oś w (0, 0), wierzch (sufit) w z = 0"""
    f = 0.35; k = m3.CrossSection([[(0, 0), (KO_R - f, 0), (KO_R, -f), (KO_R, -KO_H + f), (KO_R - f, -KO_H), (0, -KO_H)][::-1]], m3.FillRule.NonZero).revolve(96)
    return k - K.ext(K.kolo(GN_R), -KO_H - 1, -SUFIT) - m3.Manifold.cylinder(0.4, GN_R + 0.4, GN_R, 96).translate([0, 0, -KO_H - 0.001])


def maly_magnes(): return K.ext(K.kolo(MM_R), -SUFIT - MM_H, -SUFIT)


if __name__ == '__main__':
    KO = koszyczek(); W, B, GL = T.wkladka_klik(), T.wkladka_klik(False), T.wkladka()
    print('koszyczek: części', len(KO.decompose()), 'ścianka', round(KO_R - GN_R, 2), 'magnes w gnieździe', round(K.kol(KO, maly_magnes()), 3))
    T.P = sum(K.pokrywa(), m3.Manifold()); T.O = K.obudowa(); T.ruch = [K.rygle(d, d) for d in np.linspace(0, K.SKOK, 9)]
    T.MG_R, T.MG_H = KO_R, KO_H                                            # te same kontrole, co dla gołego magnesu
    T.sprawdz('GŁADKA + koszyczek', GL, -0.9, 0.34); T.sprawdz('Z KLIKIEM + koszyczek', W, 0.0, 0.09)
    ug = 0.0
    for y in np.arange(-30, 30.01, 0.25):                                  # przejazd: ścianka oporowa odsuwa krążek, języczek ustępuje
        x = 0.05
        while K.kol(K.ext(K.kolo(KO_R, x, y), 4.0, 4.9), B) > 1e-4: x -= 0.02
        ug = max(ug, -x)
    print(f'przejazd: krążek wciska języczek o {ug - 0.05:.2f} mm, ok. {1.6 * (ug - 0.05):.2f} N (goły magnes 0,56 N)')
    zapisz(sum((K._do_stl(KO.rotate([180, 0, 0])).translate([14 * j, 0, 0]) for j in range(4)), m3.Manifold()), os.path.join(TU, 'stl', 'sloty', 'klapka_koszyczek_magnes.stl'))

    import render3d as R; from PIL import Image, ImageDraw, ImageFont
    F = lambda s, b=True: ImageFont.truetype(rf'C:\Windows\Fonts\arial{"bd" if b else ""}.ttf', s)
    I = Image.new('RGB', (1800, 1080), (246, 242, 233)); q = ImageDraw.Draw(I); TX = lambda x, y, s, n=24, b=False, a='lm': q.text((x, y), s, font=F(n, b), fill='#222', anchor=a)
    TX(40, 48, 'Mały magnes Ø6,9 w koszyczku', 40, True); TX(40, 98, 'Koszyczek wchodzi we wkładkę w miejsce dużego magnesu. Magnesy w kółkach graczy zostają bez zmian.', 24)
    od = lambda m: m.rotate([180, 0, 0]); ZOL, SZ, POM = '#d9b23c', '#8d97a3', '#e8902a'
    I.paste(R.render([(od(KO), ZOL), (od(maly_magnes()).translate([0, 0, 5]), SZ)], 25, 38, 560, 34, (0, 0, 3.6), wys=440), (30, 190))
    kw = KO + m3.Manifold(); I.paste(R.render([(od(KO), ZOL), (od(maly_magnes()), SZ)], 25, 38, 560, 34, (0, 0, 2), wys=440), (620, 190))
    w = W.translate([0, 0, -ZG]); I.paste(R.render([(od(w), POM), (od(KO.translate([0, 10, 0])), ZOL), (od(maly_magnes().translate([0, 10, 0])), SZ)], 25, 45, 560, 11, (0, -10, 0), wys=440), (1210, 190))
    for x, s in ((310, '1. Magnes w gniazdo, kropla kleju'), (900, '2. Dociśnięty do dna'), (1490, '3. Otworem do góry we wkładkę')): TX(x, 165, s, 26, True, 'mm')
    TX(1490, 640, '(pokrywa leży wierzchem w dół)', 22, a='mm')
    s, x0, z0 = 46, 80, 1010
    def rys(m, kol):
        c = m.translate([0, -K.FAZA, 0]).rotate([-90, 0, 0]).slice(0.0); im = Image.new('L', I.size, 0); dd = ImageDraw.Draw(im); ps = [[(x0 + (a - 18) * s, z0 - b * s) for a, b in p] for p in c.to_polygons()]
        ar = lambda p: sum(u[0] * v[1] - v[0] * u[1] for u, v in zip(p, p[1:] + p[:1]))
        for p in sorted(ps, key=lambda p: -abs(ar(p))): dd.polygon(p, fill=255 if ar(p) < 0 else 0)
        I.paste(Image.new('RGB', I.size, kol), (0, 0), im)
        for p in ps: q.line(p + p[:1], fill='#333', width=2)
    ok = K.ext(K.prost(18, 60, -200, 200), -1, 10); w3 = lambda m: m.translate([K.KX, K.poz(1, 4)[1], ZG])
    for m, kol in ((T.P ^ ok, '#e9e6dc'), (T.O ^ ok, '#cfd3d6'), (K.rygle(1.2, 0)[0] ^ ok, '#7fb0d8'), (W.translate([K.KX, 0, 0]), POM), (w3(KO), ZOL), (w3(maly_magnes()), SZ)): rys(m, kol)
    TX(80, 705, 'Przekrój przy złej fazie: płyta rygli opiera się o koszyczek', 24, True)
    for y, (kol, t) in enumerate(((ZOL, 'koszyczek (do wydruku)'), (SZ, 'magnes Ø6,9 × 2,3'), (POM, 'wkładka toru (28.12)'), ('#e9e6dc', 'pokrywa'), ('#7fb0d8', 'płyta rygli'), ('#cfd3d6', 'obudowa'))):
        q.rectangle((1230, 745 + 42 * y, 1262, 773 + 42 * y), fill=kol, outline='#333', width=2); TX(1280, 760 + 42 * y, t, 24)
    I.save(os.path.join(TU, 'podglad', 'klapka_koszyczek_magnes.png')); print('podgląd ok')
