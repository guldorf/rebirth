# REBIRTH — TEST klapki slotów z samymi magnesami zamiast suwaków (autor 2026-12-28: „przesuwanie magnesami … idzie bardzo ciężko,
# chcę zrobić test i zamiast suwaka umieścić po prostu sam magnes”).
# Goły magnes Ø9,9 × 2,9 jest węższy od piasty suwaka (Ø11,5), a tor w pokrywie ma 15,2 mm — luźny odsunąłby się na bok i zamek puściłby
# przy każdej fazie. Wkładka toru (3 sztuki, te same) zwęża tor do 10,5 mm i daje magnesowi ściankę, o którą opiera się przy złej fazie.
# Pasuje do obecnej klapki (tory w jednym rzędzie, od 2026-12-25) — nic innego nie trzeba drukować.
# Z KLIKIEM (autor: „dodaj jakieś sprężyste dzyndzle, aby magnes też mógł wskoczyć w kieszonkę”): w ściance oporowej 7 okrągłych kieszonek,
# po drugiej stronie 7 sprężystych języczków, które wciskają w nie magnes. Między fazami magnes odsuwa języczek o 0,45 mm (lekki klik).
# Wersja GŁADKA (bez kieszonek i języczków) — do porównania, gdyby klik szedł za ciężko.
# Pliki: cad/stl/sloty/klapka_wkladka_magnes_klik.stl i klapka_wkladka_magnes_gladka.stl (po 3 sztuki, wierzchem do stołu, bez podpór). Podgląd: cad/podglad/klapka_wkladka_magnes.png
import os, sys, math
import numpy as np, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import klapka_slotow as K
from bateria import zapisz
TU = os.path.dirname(os.path.abspath(__file__))
MG_R, MG_H, LUZ = 4.95, 2.9, 0.3                  # magnes, luz na bok
DX = -0.9                                         # tor magnesu przesunięty w stronę grzebienia płyty (mniejszy jałowy ruch rygli)
L = 0.15                                          # luz wkładki w pokrywie
XR = DX + MG_R + LUZ                              # ścianka oporowa
G0, G1 = K.B0 + 0.05, K.C0 - 0.05                 # ramka w torze pokrywy
D0 = K.SK + 0.1                                   # dół ścianki oporowej (nad dnem obudowy)


def wkladka():
    """w układzie toru (0, 0 = środek toru), z jak w klapce"""
    y = K.TOR_L - L; x = K.KW - L; r = MG_R + LUZ
    w = K.ext(K.prost(-x, x, -y, y), G0, G1)
    pts = [(XR - 1, G0 + 0.01), (x, G0 + 0.01), (K.IX - 0.2 - K.KX, G0 - (K.IX - 0.2 - K.KX - x)), (K.IX - 0.2 - K.KX, D0), (XR - 1, D0)]    # ścianka oporowa, skos 45° (druk bez podpór)
    w += m3.CrossSection([pts], m3.FillRule.NonZero).extrude(2 * y).rotate([90, 0, 0]).translate([0, y, 0])
    return w - K.ext(K.stadion(DX, -3 * K.FAZA, DX, 3 * K.FAZA, r) + K.prost(-9, DX, -40, 40), D0 - 1, G0) - K.ext(K.stadion(DX, -3 * K.FAZA, DX, 3 * K.FAZA, r), D0 - 1, G1 + 1)


# ---------- wersja z klikiem ----------
KE, KP = 0.4, 0.05                                # głębokość kieszonek, luz magnesu w kieszonce
KL, KT, KT0 = 6.5, 0.75, 0.65                     # języczek: od nasady do styku, grubość (przy pierwszej fazie krótszy, więc cieńszy)
SZ = 0.7                                          # listwa łącząca nasady języczków


def jezyczki_2d():
    s = m3.CrossSection(); xs = -MG_R - KP + 0.0  # powierzchnia styku (docisk wstępny 0,0–0,05)
    for k in range(7):
        y = (k - 3) * K.FAZA; t = KT0 if k == 0 else KT; x1 = -MG_R - KE - 0.15; y0 = y - KL if k else -K.TOR_L + L + 0.5
        s += K.prost(x1 - t, x1, y0, y + 1.1)                                     # ramię
        if k: s += K.prost(-K.KW + L, x1, y0 - 1.8, y0 + 0.01)                     # nasada na listwie
        s += m3.CrossSection([[(x1 - 0.1, y - 1.1), (x1, y - 1.1), (xs + 0.05, y - 0.35), (xs + 0.05, y + 0.35), (x1, y + 1.1), (x1 - 0.1, y + 1.1)]], m3.FillRule.NonZero)   # garbek
    return s


def wkladka_klik(jez=True):
    y = K.TOR_L - L; x = K.KW - L; xs = MG_R + KP - KE; xo = K.IX - 0.2 - K.KX
    sc = K.prost(xs, 20, -40, 40) - sum((K.kolo(MG_R + KP, 0, (k - 3) * K.FAZA) for k in range(7)), m3.CrossSection()) - K.prost(-9, 20, y - 0.95, 41) - K.prost(-9, 20, -41, -y + 0.95)
    konc = K.prost(-x, 20, y - 0.95, y) + K.prost(-x, 20, -y, -y + 0.95)
    g = (sc + konc + K.prost(-x, -x + SZ, -y, y)) ^ K.prost(-x, x, -y, y)
    if jez: g += jezyczki_2d() ^ K.prost(-x, 0, -y, y)
    w = K.ext(g, G0, G1)
    pts = [(xs - 1, G0 + 0.01), (x, G0 + 0.01), (xo, G0 - (xo - x)), (xo, D0), (xs - 1, D0)]
    dol = m3.CrossSection([pts], m3.FillRule.NonZero).extrude(2 * y).rotate([90, 0, 0]).translate([0, y, 0])
    return w + (dol ^ K.ext(sc + (konc ^ K.prost(xs, 20, -40, 40)), D0 - 1, G0 + 0.02))


def magnes(i, k, dx=0.0, z=None):
    x, y = K.poz(i, k); z = K.C0 - MG_H - 0.02 if z is None else z
    return K.ext(K.kolo(MG_R, x + DX + dx, y), z, z + MG_H)


def sprawdz(nazwa, W, dx0, wol0):
    """dx0 = x magnesu w spoczynku, wol0 = najdalej w stronę ścianki oporowej"""
    global DX; DX = dx0
    WS = sum((W.translate([K.KX, y, 0]) for y in K.TOR_Y), m3.Manifold())
    print(f'{nazwa}: części {len(W.decompose())}, kolizja z pokrywą {K.kol(WS, P):.3f}, z obudową {K.kol(WS, O):.3f}, z ryglami w ruchu {max(K.kol(WS, n) + K.kol(WS, s) for n, s in ruch):.3f}')
    for nz, z in (('przy pokrywie', K.C0 - MG_H - 0.02), ('na dnie', K.SK + 0.02)):
        wol = max(K.kol(magnes(i, k, 0, z), P + O + WS) for i in range(3) for k in range(7))
        dob = sum((magnes(i, k, 0, z) for i, k in enumerate(K.KSIEZYC)), m3.Manifold()); ot = max(K.kol(dob, n) for n, _ in ruch); jal = []
        for i in range(3):
            for k in range(7):
                if k != K.KSIEZYC[i]: jal.append(next((d for d in np.arange(0, K.SKOK + 0.01, 0.1) if K.kol(magnes(i, k, wol0, z), K.rygle(d, 0)[0]) > 0.02), 99))
        print(f'  magnes {nz}: w torze {wol:.3f}, dobra kombinacja otwiera ({ot:.3f}), zła zatrzymuje rygle po {min(jal):.1f}–{max(jal):.1f} mm (zaczep trzyma {K.WYS_R - max(jal):.1f} mm), nie blokuje {sum(q > 90 for q in jal)} faz')


def druk(W, plik):
    d = W.translate([0, 0, -G1]).rotate([180, 0, 0]); b = d.bounding_box(); szer = b[3] - b[0] + 4
    zapisz(sum((K._do_stl(d).translate([j * szer, 0, 0]) for j in range(3)), m3.Manifold()), os.path.join(TU, 'stl', 'sloty', plik))


if __name__ == '__main__':
    P = sum(K.pokrywa(), m3.Manifold()); O = K.obudowa(); ruch = [K.rygle(d, d) for d in np.linspace(0, K.SKOK, 9)]
    GL, W, B = wkladka(), wkladka_klik(), wkladka_klik(False)
    sprawdz('GŁADKA', GL, DX, LUZ - 0.01); sprawdz('Z KLIKIEM', W, 0.0, KP - 0.01)
    # przejazd magnesu między fazami: jedzie po ściance oporowej, języczki ustępują (liczone bez nich), nasady i listwa muszą być poza drogą
    naj, gdzie = 0.0, 0.0; ug = 0.0
    for y in np.arange(-30, 30.01, 0.25):
        x = 0.0
        while K.kol(K.ext(K.kolo(MG_R, x, y), 4.0, 4.9), B) > 1e-4: x -= 0.02
        ug = max(ug, -x)
        sty = K.ext(K.kolo(MG_R, x, y), 4.0, 4.9) ^ K.ext(sum((K.prost(-8, 0, (k - 3) * 10 - KL - 1.8, (k - 3) * 10 - KL + 0.3) for k in range(1, 7)), m3.CrossSection()), 0, 9)
        naj = max(naj, K.kol(sty, W))
    b = 1.35; k = 3 * 3000 * (b * KT ** 3 / 12) / KL ** 3
    print(f'przejazd: magnes odsuwa się o {ug:.2f} mm, nasady języczków w drodze {naj:.3f}; wolne za języczkiem {(-MG_R - KE - 0.15 - KT) - (-K.KW + L + SZ):.2f} mm; języczek ok. {k:.1f} N/mm → {k * ug:.2f} N, odkształcenie {1.5 * KT * ug / KL ** 2 * 100:.1f} %')
    for t in (0.5, 1.0, 1.5): print(f'  nie na fazie o {t} mm: kolizja z otwieraną płytą {max(K.kol(K.ext(K.kolo(MG_R, K.KX, K.poz(1, K.KSIEZYC[1])[1] + t), 2.1, 4.99), n) for n, _ in ruch):.2f}')
    druk(W, 'klapka_wkladka_magnes_klik.stl'); druk(GL, 'klapka_wkladka_magnes_gladka.stl')

    # ---------- rysunek montażu ----------
    import render3d as R; from PIL import Image, ImageDraw, ImageFont
    F = lambda s, b=True: ImageFont.truetype(rf'C:\Windows\Fonts\arial{"bd" if b else ""}.ttf', s)
    I = Image.new('RGB', (1800, 1160), (246, 242, 233)); q = ImageDraw.Draw(I); T = lambda x, y, s, n=24, b=False, k='#222', a='lm': q.text((x, y), s, font=F(n, b), fill=k, anchor=a)
    T(40, 48, 'Klapka slotów: sam magnes zamiast suwaka (test)', 40, True); T(40, 98, 'Trzy jednakowe wkładki, po jednej w każdy tor. Sprężyste języczki wciskają magnes w kieszonkę na każdej fazie.', 24)
    odwr = lambda m: m.rotate([180, 0, 0])                                     # klapka leży wierzchem w dół, tak jak przy montażu
    pp = P ^ K.ext(K.prost(8, K.FX + 1, -46, 46), -1, 10)
    I.paste(R.render([(odwr(pp), '#e9e6dc')], 25, 42, 560, 6.0, (26, 0, -3), wys=440), (30, 190)); I.paste(R.render([(odwr(W.translate([K.KX, 0, 0])), '#e8902a'), (odwr(magnes(1, 5)), '#b9c0c8')], 25, 42, 560, 6.0, (30, 0, -3), wys=440), (600, 190))
    I.paste(R.render([(odwr(pp), '#e9e6dc'), (odwr(W.translate([K.KX, 0, 0])), '#e8902a'), (odwr(magnes(1, 5)), '#b9c0c8')], 25, 42, 560, 6.0, (26, 0, -3), wys=440), (1190, 190))
    for x, s in ((310, '1. Pokrywa wierzchem w dół'), (880, '2. Wkładka i magnes'), (1470, '3. Włożone w tor')): T(x, 165, s, 26, True, a='mm')
    s, x0, z0 = 46, 80, 1085                                                    # przekrój w poprzek toru, zła faza
    def rys(m, kol, y=K.FAZA):
        c = m.translate([0, -y, 0]).rotate([-90, 0, 0]).slice(0.0)      # (x, z)
        im = Image.new('L', I.size, 0); dd = ImageDraw.Draw(im); ps = [[(x0 + (a - 18) * s, z0 - b * s) for a, b in p] for p in c.to_polygons()]
        for p in sorted(ps, key=lambda p: -abs(sum(u[0] * v[1] - v[0] * u[1] for u, v in zip(p, p[1:] + p[:1])))):
            ar = sum(u[0] * v[1] - v[0] * u[1] for u, v in zip(p, p[1:] + p[:1])); dd.polygon(p, fill=255 if ar < 0 else 0)
        I.paste(Image.new('RGB', I.size, kol), (0, 0), im)
        for p in ps: q.line(p + p[:1], fill='#333', width=2)
    T(80, 790, 'Przekrój przy złej fazie: płyta rygli opiera się o magnes, magnes o wkładkę', 24, True)
    ok = K.ext(K.prost(18, 60, -200, 200), -1, 10)
    for m, kol in ((P ^ ok, '#e9e6dc'), (O ^ ok, '#cfd3d6'), (K.rygle(1.2, 0)[0] ^ ok, '#7fb0d8'), (W.translate([K.KX, 0, 0]), '#e8902a'), (magnes(1, 4, KP - .02), '#9aa3ad')): rys(m, kol)
    for y, (kol, t) in enumerate((('#e9e6dc', 'pokrywa (masz)'), ('#e8902a', 'wkładka (do wydruku)'), ('#9aa3ad', 'magnes Ø9,9 × 2,9'), ('#7fb0d8', 'płyta rygli (masz)'), ('#cfd3d6', 'obudowa (masz)'))):
        q.rectangle((1230, 975 + 32 * y, 1258, 999 + 32 * y), fill=kol, outline='#333', width=2); T(1272, 987 + 32 * y, t, 22)
    T(1230, 660, 'Z bliska: języczek wciska magnes w kieszonkę', 24, True)
    I2 = R.render([(odwr(W), '#e8902a'), (odwr(K.ext(K.kolo(MG_R, 0, 10), 2.1, 4.99)), '#9aa3ad')], 90, 89, 560, 15.5, (0, -10, -3), wys=280); I.paste(I2, (1225, 685))
    I.save(os.path.join(TU, 'podglad', 'klapka_wkladka_magnes.png')); print('podgląd ok')
