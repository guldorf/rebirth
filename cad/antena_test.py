# REBIRTH — antena/klucz i śruba wieży, wersja 2 po wydruku próbnym (zmiany autora 2026-12-03):
#  - SEGMENTY OKRĄGŁE (delikatniejsze niż kwadrat 12 × 12), łączenie nadal KWADRATOWE (czop w gnieździe przenosi obrót),
#    łączenie GŁĘBSZE o 1 mm (czop 3 mm), kieszenie magnesów +0,1 mm na średnicy (luz 0,4 zamiast 0,3).
#  - DWA WARIANTY magnesów (niewidoczne, segment drukowany w dwóch połówkach i klejony, jak w wersji 1):
#      A: magnes Ø6,9 × 2,2 (jak w wersji 1) — segment Ø11, czop 6 × 6; magnesy siedzą w korpusie pod czopem i nad gniazdem
#         (czop jest za cienki na magnes Ø6,9), więc między magnesami jest ok. 4,6 mm — trzymają słabiej;
#      B: dwa magnesy Ø2,9 × 3,9 jeden na drugim (Ø2,9 × 7,8) — segment Ø9,5, czop 5 × 5; magnesy w osi, w czopie
#         i nad gniazdem, między nimi tylko ok. 1,8 mm — trzymają mocniej. Polecany.
#  - KLUCZ: trójkątne gniazdo bez zmian (pasuje), koniec klucza rozszerzony do Ø12 (trójkąt się w Ø9,5 nie mieści).
#  - ŚRUBA: BEZ ŁBA I KOŁNIERZA — gwint i od razu trójkątny trzpień (Ø opisany 9,2 — nie większy niż segment);
#    KIERUNEK GWINTU ODWRÓCONY (śruba i nakrętka).
#  - ZMIANA 2026-12-04 (decyzja autora): WYBRANY WARIANT B (magnesy Ø2,9 × 3,9); wariant A wyłączony (zostaje w komentarzu).
#    Kieszeń magnesów o 0,05 mm wyższa (+0,35 zamiast +0,3 — magnesy luźniej wchodzą). BEZ OTWORÓW NA KOŁKI
#    (połówki tylko klejone — kołki niepotrzebne).
# Długość segmentu robocza 20 mm (do próby pasowań).
#
# Uruchom: python cad/antena_test.py [folder]   (domyślnie cad/stl/testy/antena)
#   → dla wariantu A i B: segment_X_polowka_1/2.stl, klucz_X_polowka_1/2.stl, antena_X_plyta.stl; wspólne: sruba.stl, nakretka.stl
# Wymaga: pip install manifold3d trimesh
import math, os, sys
import numpy as np, manifold3d as m3

SEG = 72
L = 20.0                    # długość korpusu segmentu (bez czopa)
CZOP_H = 3.0                # czop (było 2,0 — głębsze łączenie o 1 mm)
GN_H = 3.2                  # gniazdo (było 2,2)
LUZ = 0.2                   # luz czopa w gnieździe (na stronę)
SKORA = 0.8                 # ścianka nad magnesem — magnes niewidoczny
FAZ = 0.4
KOLEK_D, KOLEK_GL = 2.0, 4.0
WARIANTY = {
    #     Ø segmentu, czop, magnes Ø × wysokość (łącznie)
    # 'A': dict(D=11.0, CZOP=6.0, MAG_D=6.9, MAG_H=2.2, KOLEK_X=3.4),   # odrzucony 2026-12-04
    'B': dict(D=9.5, CZOP=5.0, MAG_D=2.9, MAG_H=7.8, KOLEK_X=3.1),
}
MAG_LUZ_D, MAG_LUZ_H = 0.4, 0.35    # kieszeń: +0,4 na średnicy, +0,35 na wysokości (2026-12-04: było 0,3)
KOLKI = False                       # otwory na kołki łączące połówki — usunięte 2026-12-04
# --- klucz trójkątny i śruba ---
TR, TR_R, TR_LUZ, TR_GL, TR_H = 8.0, 0.6, 0.25, 7.0, 6.0
KLUCZ_D = 12.0
GW_R, GW_E, GW_SKOK, GW_L = 4.6, 0.8, 3.0, 14.0
GW_LUZ = 0.35
NAKR = (24.0, 24.0, 10.0)
SZYJKA = 1.5                # krótka szyjka Ø9,8 między gwintem a trójkątem (węższa niż gwint, to nie kołnierz)


def walec(r, h, r2=None, seg=SEG):
    return m3.Manifold.cylinder(h, r, r if r2 is None else r2, seg)


def trojkat(bok, r=0.0, luz=0.0):
    R = bok / math.sqrt(3)
    p = [[R * math.sin(a), R * math.cos(a)] for a in (0, 4 * math.pi / 3, 2 * math.pi / 3)]
    t = m3.CrossSection([p])
    if r > 0:
        t = t.offset(-r, m3.JoinType.Miter).offset(r, m3.JoinType.Round, circular_segments=24)
    return t.offset(luz, m3.JoinType.Round, circular_segments=24) if luz else t


def czop_meski(a, z0):
    c = m3.CrossSection.square([a, a], True)
    return (c.extrude(CZOP_H - FAZ + 0.01).translate([0, 0, z0 - 0.01])
            + c.extrude(FAZ + 0.01, scale_top=[(a - 2 * FAZ) / a] * 2).translate([0, 0, z0 + CZOP_H - FAZ - 0.01]))


def gniazdo(a, z0=0.0):
    g = a + 2 * LUZ
    s = m3.CrossSection.square([g, g], True).extrude(GN_H + 0.01).translate([0, 0, z0 - 0.01])
    s += m3.CrossSection.square([g + 2 * FAZ, g + 2 * FAZ], True).extrude(FAZ, scale_top=[g / (g + 2 * FAZ)] * 2).translate([0, 0, z0 - 0.001])
    return s


def kieszen(w, z_dol):
    return walec((w['MAG_D'] + MAG_LUZ_D) / 2, w['MAG_H'] + MAG_LUZ_H).translate([0, 0, z_dol])


def kolki(x, z_lista):
    o = None
    for z in z_lista:
        for xx in (-x, x):
            h = walec(KOLEK_D / 2, 2 * KOLEK_GL, seg=24).rotate([90, 0, 0]).translate([xx, KOLEK_GL, z])
            o = h if o is None else o + h
    return o


def korpus(w, dlugosc):
    # walec z fazkami 0,4 na obu końcach
    r = w['D'] / 2
    return walec(r - FAZ, FAZ + 0.01, r) + walec(r, dlugosc - 2 * FAZ).translate([0, 0, FAZ]) + walec(r, FAZ + 0.01, r - FAZ).translate([0, 0, dlugosc - FAZ - 0.01])


def segment(w):
    s = korpus(w, L) + czop_meski(w['CZOP'], L)
    s -= gniazdo(w['CZOP'], 0)
    kh = w['MAG_H'] + MAG_LUZ_H
    gora_magn = L + CZOP_H - SKORA if w['MAG_D'] + MAG_LUZ_D + 2 * 0.8 <= w['CZOP'] else L - SKORA   # w czopie albo pod nim
    s -= kieszen(w, gora_magn - kh)
    s -= kieszen(w, GN_H + SKORA)
    if KOLKI: s -= kolki(w['KOLEK_X'], [L / 2])
    return s


def klucz(w):
    r, R = w['D'] / 2, KLUCZ_D / 2
    z1 = L - TR_GL - 2.5
    s = korpus(w, z1) + walec(r, 2.5, R).translate([0, 0, z1 - 0.01]) + walec(R, TR_GL - FAZ).translate([0, 0, z1 + 2.5 - 0.02])
    s += walec(R, FAZ + 0.01, R - FAZ).translate([0, 0, L - FAZ - 0.03])
    s -= gniazdo(w['CZOP'], 0)
    s -= kieszen(w, GN_H + SKORA)
    t = trojkat(TR, TR_R, TR_LUZ)
    s -= t.extrude(TR_GL + 0.01).translate([0, 0, L - TR_GL])
    s -= t.offset(0.5, m3.JoinType.Round, circular_segments=24).extrude(0.5 + 0.01).translate([0, 0, L - 0.5])
    if KOLKI: s -= kolki(w['KOLEK_X'], [(GN_H + SKORA + w['MAG_H'] + MAG_LUZ_H + L - TR_GL) / 2])
    return s


def gwint(r, dlugosc):
    # zwój zaokrąglony: koło przesunięte o GW_E, skręcone — KIERUNEK ODWRÓCONY względem wersji 1 (+360° na skok)
    obroty = dlugosc / GW_SKOK
    return m3.CrossSection.circle(r, SEG).translate([GW_E, 0]).extrude(dlugosc, n_divisions=int(obroty * 48), twist_degrees=360 * obroty)


def sruba():
    g = gwint(GW_R, GW_L)
    g ^= walec(GW_R + GW_E - 1.0, 1.0 + 0.01, GW_R + GW_E + 0.2) + walec(20, GW_L).translate([0, 0, 1.0])     # fazka na końcu
    s = g + walec(4.9, SZYJKA + 0.01).translate([0, 0, GW_L - 0.01])
    t = trojkat(TR, TR_R)
    z = GW_L + SZYJKA
    s += t.extrude(TR_H - 0.6 + 0.01).translate([0, 0, z - 0.01])
    s += t.extrude(0.6, scale_top=[0.85, 0.85]).translate([0, 0, z + TR_H - 0.6])
    return s


def nakretka():
    x, y, h = NAKR
    n = m3.Manifold.cube([x, y, h], True).translate([0, 0, h / 2])
    n -= gwint(GW_R + GW_LUZ, h + 2).translate([0, 0, -1])
    r = GW_R + GW_E + GW_LUZ
    n -= walec(r + 0.8, 0.8 + 0.01, r).translate([0, 0, -0.01]) + walec(r, 0.8 + 0.01, r + 0.8).translate([0, 0, h - 0.8])
    return n


def polowki(m):
    duzy = m3.Manifold.cube([100, 100, 100], True)
    return (m ^ duzy.translate([0, 50, 0])).rotate([90, 0, 0]), (m ^ duzy.translate([0, -50, 0])).rotate([-90, 0, 0])


def na_stol(m):
    return m.translate([0, 0, -m.bounding_box()[2]])


def zapisz(obj, plik):
    import trimesh
    me = obj.to_mesh(); v = np.asarray(me.vert_properties)[:, :3]; f = np.asarray(me.tri_verts)
    trimesh.Trimesh(v - [0, 0, v[:, 2].min()], f, process=False).export(plik)


def raport(nazwa, m):
    bb = m.bounding_box()
    print(f'{nazwa:22s} {bb[3]-bb[0]:6.1f} × {bb[4]-bb[1]:5.1f} × {bb[5]-bb[2]:5.1f} mm  genus {m.genus()}  ok={m.status() == m3.Error.NoError}')


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stl', 'testy', 'antena')
    os.makedirs(out, exist_ok=True)
    sr, nk = sruba(), nakretka()
    for n, m in [('sruba', sr), ('nakretka', nk)]:
        m = na_stol(m); raport(n, m); zapisz(m, os.path.join(out, n + '.stl'))
    for X, w in WARIANTY.items():
        seg, klu = segment(w), klucz(w)
        czesci = {}
        for nazwa, m in [('segment', seg), ('klucz', klu)]:
            a, b = polowki(m)
            for i, p in enumerate((a, b), 1):
                p = na_stol(p); czesci[f'{nazwa}_{X}_polowka_{i}'] = p; raport(f'{nazwa}_{X}_polowka_{i}', p)
                zapisz(p, os.path.join(out, f'{nazwa}_{X}_polowka_{i}.stl'))
        # płyta wariantu: 2 segmenty (4 połówki) + klucz (2 połówki)
        plyta = m3.Manifold(); x = 0
        for n in [f'segment_{X}_polowka_1', f'segment_{X}_polowka_1', f'segment_{X}_polowka_2', f'segment_{X}_polowka_2', f'klucz_{X}_polowka_1', f'klucz_{X}_polowka_2']:
            m = czesci[n]; bb = m.bounding_box(); plyta += m.translate([x - bb[0], -bb[1], 0]); x += bb[3] - bb[0] + 4
        raport(f'PŁYTA {X}', plyta); zapisz(plyta, os.path.join(out, f'antena_{X}_plyta.stl'))
        # kontrola: dwa segmenty złożone, magnesy niewidoczne, odstęp magnesów
        print(f'  {X}: kolizja 2 segmentów', round((seg ^ seg.translate([0, 0, L])).volume(), 3), 'mm³;',
              'ścianka gniazda (najcieńsza)', round(w['D'] / 2 - (w['CZOP'] + 2 * LUZ) / math.sqrt(2), 2), 'mm')
        k = klu.rotate([0, 180, 0]).translate([0, 0, GW_L + SZYJKA + TR_H - 5.8 + L])
        print(f'  {X}: klucz nasunięty na trzpień śruby 5,8 mm: kolizja', round((sr ^ k).volume(), 3), 'mm³')
    print('śruba w nakrętce: kolizja', round((sr ^ nk.translate([0, 0, 1])).volume(), 3), 'mm³; trzpień trójkątny Ø opisany', round(2 * TR / math.sqrt(3), 2), 'mm')
