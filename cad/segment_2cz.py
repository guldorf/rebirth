# REBIRTH — segmenty blatu z dwóch części (decyzja autora 2026-12-16): dostęp do elektroniki w blacie.
# Grubość jak dotąd 6 mm (autor), zawiasy i wygląd bez zmian — ścianka ze scianka_wzor.py (baza + ścieżki zewn. + biała warstwa
# od środka) dzielona na:
#   ZEWNĘTRZNA (tacka): dno 1,6 mm (od spodu białe ścieżki), wzdłuż długich boków pasy z knykciami zawiasów (do 6,4 mm od osi),
#                       na krótkich końcach ścianki 3 mm z otworami na wkręty (fazowane pod łeb stożkowy),
#   WEWNĘTRZNA (wierzch = blat): płyta 1,6 mm (od góry biała warstwa ze ścieżkami) wchodząca w tackę jak wieko pudełka,
#                       od spodu 4 klocki przy końcach (w nie wkręty) i 6 słupków opartych na dnie tacki.
# Między nimi wnęka 2,8 mm na przewody, czujniki SS49E na płasko itp. Wkręty M2 × 8 (łeb stożkowy) — 2 na każdym krótkim
# końcu, poziomo przez ściankę końca tacki w klocek wierzchu (Ø1,6 pod wkręt).
# Dotyczy ścianek 2, 3, 4 (blat). Ścianka 1 = segment ze slotami (klapka_slotow.py), 5 i 6 = schowek — bez zmian (autor).
# Pliki: cad/stl/pudelko_wzor/segment_<n>_zewn_baza / _zewn_sciezki / _zewn_bialy (1 obiekt, spodem do stołu)
#        i segment_<n>_wewn_baza / _wewn_bialy (1 obiekt, blatem do stołu — plik już obrócony).
# Uruchom: python cad/segment_2cz.py (po scianka_wzor.py) + podgląd cad/podglad/segment_2cz.png
import os, sys, math
import numpy as np, manifold3d as m3, trimesh
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scianka_wzor import wczytaj, L, W, T, E, OUT

SEGMENTY = (2, 3, 4)
DNO, WIE = 1.6, 1.6                      # dno tacki, płyta wierzchu
PAS = 6.4                                # wierzch od 6,4 do 93,6 (od osi zawiasu) — pasy z knykciami zostają w tacce
KON = 3.0                                # ścianka końca tacki (y)
LUZ = 0.15
KL_Y, KL_X = 8.0, 16.0                   # klocki wierzchu pod wkręty: długość (y), szerokość (x)
WKR_X = (30.0, 70.0)                     # wkręty na każdym końcu (x)
WKR_Z = (DNO + T) / 2                    # oś wkrętów (z) = środek klocka
WKR_D, WKR_PIL, WKR_LEB = 2.3, 1.6, 4.0  # przelot w tacce, otwór pod wkręt w klocku, łeb stożkowy
SLUPKI = [(x, y) for x in (30.0, 70.0) for y in (75.0, 150.0, 225.0)]
SL_D = 6.0


def pudlo(x0, x1, y0, y1, z0, z1):
    return m3.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def walec_y(x, z, r, y0, y1, n=32):
    return m3.Manifold.cylinder(y1 - y0, r, r, n).rotate([-90, 0, 0]).translate([x, y0, z])


def wierzch_obrys(luz=0.0):
    return pudlo(PAS + luz, W - PAS - luz, KON + luz, L - KON - luz, -1, T + 1)


def wkrety(dla_tacki):
    """otwory wkrętów na obu końcach: w tacce przelot + stożek pod łeb od zewnątrz, w wierzchu otwór pod wkręt 7 mm"""
    m = m3.Manifold()
    for x in WKR_X:
        for koniec in (0, 1):
            if dla_tacki:
                y0, y1 = (-1, KON + 0.5) if koniec == 0 else (L - KON - 0.5, L + 1)
                m += walec_y(x, WKR_Z, WKR_D / 2, y0, y1)
                st = m3.Manifold.cylinder(WKR_LEB / 2 - WKR_D / 2 + 0.01, WKR_LEB / 2, WKR_D / 2, 32)   # stożek 90°
                st = st.rotate([-90, 0, 0]).translate([x, -0.01, WKR_Z]) if koniec == 0 else st.rotate([90, 0, 0]).translate([x, L + 0.01, WKR_Z])
                m += st
            else:
                y0, y1 = (KON - 1, KON + 7) if koniec == 0 else (L - KON - 7, L - KON + 1)
                m += walec_y(x, WKR_Z, WKR_PIL / 2, y0, y1)
    return m


def segment(n):
    baza = wczytaj(os.path.join(OUT, f'scianka_{n}_baza.stl'))
    sz = wczytaj(os.path.join(OUT, f'scianka_{n}_sciezki_zewn.stl'))
    sw = wczytaj(os.path.join(OUT, f'scianka_{n}_bialy_wewn.stl'))
    calosc = baza + sz + sw
    kiesz = pudlo(PAS, W - PAS, KON, L - KON, DNO, T + 1)          # w tacce: miejsce na wierzch i wnękę
    tacka = calosc - kiesz - wkrety(True)
    # wierzch: płyta + klocki przy końcach + słupki do dna tacki
    o = (PAS + LUZ, W - PAS - LUZ, KON + LUZ, L - KON - LUZ)
    wz = pudlo(o[0], o[1], o[2], o[3], T - WIE, T)
    for x in WKR_X:
        wz += pudlo(x - KL_X / 2, x + KL_X / 2, o[2], o[2] + KL_Y, DNO + 0.1, T)
        wz += pudlo(x - KL_X / 2, x + KL_X / 2, o[3] - KL_Y, o[3], DNO + 0.1, T)
    for x, y in SLUPKI:
        wz += m3.Manifold.cylinder(T - DNO - 0.1, SL_D / 2, SL_D / 2, 32).translate([x, y, DNO + 0.1])
    wz -= wkrety(False)
    # kolory: tacka = baza + ścieżki zewn. + biel na pasach przy zawiasach; wierzch = baza + biała warstwa
    tz_b, tz_s, tz_w = baza - kiesz - wkrety(True), sz - kiesz, sw - kiesz
    wz_w = sw ^ wz
    wz_b = wz - wz_w
    return tacka, wz, (tz_b, tz_s, tz_w), (wz_b, wz_w), calosc


def zapisz(m, nazwa, obrot=False):
    if obrot: m = m.mirror([0, 0, 1]).translate([0, 0, T]).mirror([1, 0, 0]).translate([W, 0, 0])   # blatem do stołu
    me = m.to_mesh()
    t = trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False)
    t.export(os.path.join(OUT, nazwa)); return t


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    kol = lambda a, b: round((a ^ b).volume(), 3)
    for n in SEGMENTY:
        tacka, wz, (tb, ts, tw), (wb, ww), calosc = segment(n)
        ok = [zapisz(tb, f'segment_{n}_zewn_baza.stl').is_watertight, zapisz(ts, f'segment_{n}_zewn_sciezki.stl').is_watertight,
              zapisz(tw, f'segment_{n}_zewn_bialy.stl').is_watertight,
              zapisz(wb, f'segment_{n}_wewn_baza.stl', True).is_watertight, zapisz(ww, f'segment_{n}_wewn_bialy.stl', True).is_watertight]
        wn = pudlo(PAS + LUZ, W - PAS - LUZ, KON + LUZ, L - KON - LUZ, DNO, T - WIE) - wz
        print(f'segment {n}: tacka / wierzch {kol(tacka, wz)} | wierzch poza obrysem ścianki {round((wz - calosc).volume(), 3)} '
              f'| wierzch na dnie tacki (styk słupków) {kol(wz.translate([0, 0, -0.2]), tacka) > 0} '
              f'| wnęka {wn.volume() / 1000:.0f} cm³ (wys. {T - WIE - DNO:.1f} mm) | tacka {tacka.volume() / 1000:.0f} cm³, wierzch {wz.volume() / 1000:.0f} cm³ '
              f'| szczelne {all(ok)}')
    # wkręt w otworach: przelot w tacce współosiowy z otworem w klocku
    tacka, wz, *_ = segment(SEGMENTY[0])
    sruba = m3.Manifold()
    for x in WKR_X:
        sruba += walec_y(x, WKR_Z, 0.75, 0.5, KON + 5.0) + walec_y(x, WKR_Z, 0.75, L - KON - 5.0, L - 0.5)
    print('trzpień Ø1,5 przez oba otwory wkrętu / tacka, wierzch:', kol(sruba, tacka), kol(sruba, wz))

    # podgląd: przekrój w poprzek i rzut wierzchu od spodu
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon as Pg
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(15, 6.5), gridspec_kw={'width_ratios': [1.6, 1]})
    def rys(ax, cs, kolor):
        for poly in cs.to_polygons():
            p = np.asarray(poly); pole = 0.5 * np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1])
            ax.add_patch(Pg(p, closed=True, fc=kolor if pole > 0 else 'white', ec='#333', lw=0.4))
    for m, kolor in ((tacka, '#c9a24a'), (wz, '#e8dcb0')):
        rys(a1, m.rotate([90, 0, 0]).slice(150.0).scale([1, -1]), kolor)
        rys(a1, m.rotate([90, 0, 0]).slice(KON + 3.0).scale([1, -1]).translate([0, 9]), kolor)
    a1.set_xlim(-5, 105); a1.set_ylim(-2, 17); a1.set_aspect('equal'); a1.axis('off')
    a1.set_title('przekrój w poprzek: na dole w połowie długości (słupek), na górze przy końcu (klocek z wkrętem)\n'
                 'złota = część zewnętrzna (tacka z zawiasami), jasna = wierzch (blat); między nimi wnęka 2,8 mm', fontsize=10)
    rys(a2, wz.slice(3.0), '#e8dcb0')
    for poly in tacka.slice(3.0).to_polygons():
        a2.add_patch(Pg(np.asarray(poly), closed=True, fc='none', ec='#8a6a2c', lw=0.5))
    a2.set_xlim(-5, 105); a2.set_ylim(-5, 305); a2.set_aspect('equal'); a2.axis('off')
    a2.set_title('rzut na wysokości wnęki: klocki z wkrętami na końcach,\n6 słupków; obrys tacki brązowy', fontsize=10)
    fig.suptitle('REBIRTH — segment blatu z dwóch części (6 mm, ścianki 2–4), 2026-12-16', fontsize=13)
    plt.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'podglad', 'segment_2cz.png'), dpi=85, bbox_inches='tight')
    print('podgląd: cad/podglad/segment_2cz.png')
