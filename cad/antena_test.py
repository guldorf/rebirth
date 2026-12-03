# REBIRTH — wydruk testowy anteny/klucza (decyzja autora 2026-12-03):
#  - 2 SEGMENTY anteny z NIEWIDOCZNYMI magnesami Ø6,9 × 2,2 (wymiary autora): segment drukowany w DWÓCH POŁÓWKACH
#    (przecięty wzdłuż), magnes wkłada się do kieszeni w połówce i skleja połówki — z zewnątrz magnesu nie widać.
#    Na jednym końcu kwadratowy CZOP (w nim magnes pod 0,8 mm ścianki), na drugim kwadratowe GNIAZDO (magnes pod dnem):
#    czop w gnieździe przenosi obrót, magnesy tylko trzymają segmenty razem.
#  - KOŃCÓWKA-KLUCZ: segment z gniazdem + magnesem od dołu, a na górze TRÓJKĄTNE GNIAZDO (jak klucz trójkątny do szafek).
#  - ŚRUBA: łeb z TRÓJKĄTNYM TRZPIENIEM (klucz nasuwa się na niego) + gwint z zaokrąglonym zwojem, i NAKRĘTKA-KLOCEK
#    (w wieży: gniazdo, z którego śrubę się wykręca).
# Długości robocze (segment 20 mm) — do próby pasowań, nie do gry.
#
# Uruchom: python cad/antena_test.py [folder]   (domyślnie cad/stl/testy/antena)
#   → segment_polowka_A.stl / _B.stl (×2 każda = 2 segmenty), klucz_polowka_A.stl / _B.stl, sruba.stl, nakretka.stl,
#     antena_test_plyta.stl (wszystko na jednym stole: 4 połówki segmentów, 2 połówki klucza, śruba, nakrętka)
# Wymaga: pip install manifold3d trimesh
import math, os, sys
import numpy as np, manifold3d as m3

SEG = 72
# --- segment ---
A = 12.0                    # przekrój segmentu: kwadrat 12 × 12 mm
R_A = 0.8                   # zaokrąglenie krawędzi wzdłuż segmentu
L = 20.0                    # długość korpusu segmentu (bez czopa)
CZOP, CZOP_H = 9.0, 2.0     # kwadratowy czop 9 × 9 × 2 mm (w nim magnes)
LUZ = 0.2                   # luz czopa w gnieździe (na stronę)
GN_H = 2.2                  # głębokość gniazda
MAG_D, MAG_H = 6.9, 2.2     # magnes autora
KIESZ_D, KIESZ_H = MAG_D + 0.3, MAG_H + 0.3
SKORA = 0.8                 # ścianka nad magnesem (2 linie dyszy 0,4) — magnes niewidoczny
FAZ = 0.4                   # fazki czopa i gniazda
KOLEK_D, KOLEK_GL = 2.0, 4.0  # otwory na kołki z filamentu 1,75 (ustawiają połówki przy klejeniu)
# --- klucz trójkątny ---
TR = 8.0                    # bok trójkąta trzpienia na łbie śruby
TR_R = 0.6                  # zaokrąglenie rogów trójkąta
TR_LUZ = 0.25               # luz gniazda klucza (na stronę)
TR_GL = 7.0                 # głębokość trójkątnego gniazda w kluczu
TR_H = 6.0                  # wysokość trzpienia na łbie
# --- śruba ---
LEB_D, LEB_H = 18.0, 5.0
GW_R, GW_E, GW_SKOK, GW_L = 4.6, 0.8, 3.0, 14.0   # gwint: koło r 4,6 przesunięte o 0,8 i skręcone (Ø zewn. 10,8, rdzeń 7,6)
GW_LUZ = 0.35               # luz gwintu w nakrętce (promieniowo)
NAKR = (24.0, 24.0, 10.0)


def walec(r, h, r2=None, seg=SEG):
    return m3.Manifold.cylinder(h, r, r if r2 is None else r2, seg)


def kwadrat_zaokr(a, r):
    return m3.CrossSection.square([a - 2 * r, a - 2 * r], True).offset(r, m3.JoinType.Round, circular_segments=24)


def trojkat(bok, r=0.0, luz=0.0):
    # trójkąt równoboczny o środku w (0,0), wierzchołek do +y; rogi zaokrąglone r, powiększony o luz
    R = bok / math.sqrt(3)
    p = [[R * math.sin(a), R * math.cos(a)] for a in (0, 4 * math.pi / 3, 2 * math.pi / 3)]   # przeciwnie do wskazówek zegara
    t = m3.CrossSection([p])
    if r > 0:
        t = t.offset(-r, m3.JoinType.Miter).offset(r, m3.JoinType.Round, circular_segments=24)
    return t.offset(luz, m3.JoinType.Round, circular_segments=24) if luz else t


def korpus(dlugosc):
    return kwadrat_zaokr(A, R_A).extrude(dlugosc)


def czop_meski(z0):
    # kwadratowy czop od z0 w górę, z fazką na górze
    c = m3.CrossSection.square([CZOP, CZOP], True)
    dol = c.extrude(CZOP_H - FAZ + 0.01).translate([0, 0, z0 - 0.01])
    gora = c.extrude(FAZ + 0.01, scale_top=[(CZOP - 2 * FAZ) / CZOP] * 2).translate([0, 0, z0 + CZOP_H - FAZ - 0.01])
    return dol + gora


def gniazdo(z0=0.0):
    # kwadratowe gniazdo od spodu (z0 = spód segmentu), z fazką na wejściu
    g = CZOP + 2 * LUZ
    c = m3.CrossSection.square([g, g], True)
    s = c.extrude(GN_H + 0.01).translate([0, 0, z0 - 0.01])
    s += m3.CrossSection.square([g + 2 * FAZ, g + 2 * FAZ], True).extrude(FAZ, scale_top=[g / (g + 2 * FAZ)] * 2).translate([0, 0, z0 - 0.001])
    return s


def kieszen(z_dol):
    return walec(KIESZ_D / 2, KIESZ_H).translate([0, 0, z_dol])


def kolki(z_lista):
    # otwory poprzeczne (wzdłuż y) przez płaszczyznę podziału y = 0
    o = None
    for x, z in z_lista:
        h = walec(KOLEK_D / 2, 2 * KOLEK_GL, seg=24).rotate([90, 0, 0]).translate([x, KOLEK_GL, z])
        o = h if o is None else o + h
    return o


def segment():
    s = korpus(L) + czop_meski(L)
    s -= gniazdo(0)
    s -= kieszen(L + CZOP_H - SKORA - KIESZ_H)          # magnes w czopie: 0,8 mm pod czołem czopa
    s -= kieszen(GN_H + SKORA)                          # magnes pod dnem gniazda
    s -= kolki([(-3.2, L / 2), (3.2, L / 2)])
    return s


def klucz():
    s = korpus(L)
    s -= gniazdo(0)
    s -= kieszen(GN_H + SKORA)
    t = trojkat(TR, TR_R, TR_LUZ)
    s -= t.extrude(TR_GL + 0.01).translate([0, 0, L - TR_GL])
    s -= t.offset(0.5, m3.JoinType.Round, circular_segments=24).extrude(0.5 + 0.01).translate([0, 0, L - 0.5])   # stopień-fazka na wejściu
    s -= kolki([(-3.2, (GN_H + SKORA + KIESZ_H + L - TR_GL) / 2), (3.2, (GN_H + SKORA + KIESZ_H + L - TR_GL) / 2)])
    return s


def gwint(r, dlugosc):
    # zaokrąglony zwój: koło przesunięte o GW_E i skręcone o 360° na skok
    obroty = dlugosc / GW_SKOK
    c = m3.CrossSection.circle(r, SEG).translate([GW_E, 0])
    return c.extrude(dlugosc, n_divisions=int(obroty * 48), twist_degrees=-360 * obroty)


def sruba():
    # od dołu: gwint (z = 0 … GW_L) z fazką na końcu, stożek pod łbem (druk bez podpór), łeb, trójkątny trzpień
    g = gwint(GW_R, GW_L)
    g ^= walec(GW_R + GW_E - 1.0, 1.0 + 0.01, GW_R + GW_E + 0.2) + walec(20, GW_L).translate([0, 0, 1.0])     # fazka końca
    r_gw = GW_R + GW_E
    stozek_h = LEB_D / 2 - r_gw
    s = g + walec(r_gw - 0.6, stozek_h + 0.01, LEB_D / 2).translate([0, 0, GW_L - 0.01])
    z_leb = GW_L + stozek_h
    s += walec(LEB_D / 2, LEB_H - 0.6).translate([0, 0, z_leb]) + walec(LEB_D / 2, 0.6, LEB_D / 2 - 0.6).translate([0, 0, z_leb + LEB_H - 0.6])
    z_tr = z_leb + LEB_H
    t = trojkat(TR, TR_R)
    s += t.extrude(TR_H - 0.6 + 0.01).translate([0, 0, z_tr - 0.01])
    s += t.extrude(0.6, scale_top=[0.85, 0.85]).translate([0, 0, z_tr + TR_H - 0.6])
    return s


def nakretka():
    x, y, h = NAKR
    n = m3.Manifold.cube([x, y, h], True).translate([0, 0, h / 2])
    n -= gwint(GW_R + GW_LUZ, h + 2).translate([0, 0, -1])
    r = GW_R + GW_E + GW_LUZ
    n -= walec(r + 0.8, 0.8 + 0.01, r).translate([0, 0, -0.01]) + walec(r, 0.8 + 0.01, r + 0.8).translate([0, 0, h - 0.8])
    return n


def polowki(m):
    # przecięcie wzdłuż (płaszczyzna y = 0); każda połówka obrócona płaszczyzną podziału do stołu
    duzy = m3.Manifold.cube([100, 100, 100], True)
    a = m ^ duzy.translate([0, 50, 0])          # y >= 0
    b = m ^ duzy.translate([0, -50, 0])         # y <= 0
    return a.rotate([90, 0, 0]), b.rotate([-90, 0, 0])


def na_stol(m):
    lo = np.array(m.bounding_box()[:3])
    return m.translate([0, 0, -lo[2]])


def zapisz(obj, plik):
    import trimesh
    me = obj.to_mesh(); v = np.asarray(me.vert_properties)[:, :3]; f = np.asarray(me.tri_verts)
    trimesh.Trimesh(v - [0, 0, v[:, 2].min()], f, process=False).export(plik)


def raport(nazwa, m):
    bb = m.bounding_box()
    print(f'{nazwa:22s} {bb[3]-bb[0]:6.1f} × {bb[4]-bb[1]:5.1f} × {bb[5]-bb[2]:5.1f} mm  objętość {m.volume()/1000:5.2f} cm³  genus {m.genus()}  ok={m.status() == m3.Error.NoError}')


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stl', 'testy', 'antena')
    os.makedirs(out, exist_ok=True)
    seg, klu, sr, nk = segment(), klucz(), sruba(), nakretka()
    sa, sb = polowki(seg)
    ka, kb = polowki(klu)
    czesci = {'segment_polowka_A': sa, 'segment_polowka_B': sb, 'klucz_polowka_A': ka, 'klucz_polowka_B': kb, 'sruba': sr, 'nakretka': nk}
    for n, m in czesci.items():
        m = na_stol(m); czesci[n] = m
        raport(n, m); zapisz(m, os.path.join(out, n + '.stl'))
    # płyta: 2 × każda połówka segmentu, połówki klucza, śruba, nakrętka
    uklad = [('segment_polowka_A', 0, 0), ('segment_polowka_A', 16, 0), ('segment_polowka_B', 32, 0), ('segment_polowka_B', 48, 0),
             ('klucz_polowka_A', 0, 34), ('klucz_polowka_B', 16, 34), ('sruba', 44, 40), ('nakretka', 74, 40)]
    plyta = m3.Manifold()
    for n, x, y in uklad:
        m = czesci[n]; bb = m.bounding_box()
        plyta += m.translate([x - bb[0], y - bb[1], 0])
    raport('PŁYTA', plyta); zapisz(plyta, os.path.join(out, 'antena_test_plyta.stl'))
    # kontrola pasowań: czop w gnieździe drugiego segmentu, magnesy schowane, odstęp magnesów
    print('odstęp magnesów po złożeniu:', round(2 * SKORA + (GN_H - CZOP_H), 2), 'mm (2 × ścianka + luz czoła)')
    print('ścianka czopa obok magnesu:', round((CZOP - KIESZ_D) / 2, 2), 'mm | ścianka segmentu obok gniazda:', round((A - CZOP - 2 * LUZ) / 2, 2), 'mm')
    print('dwa segmenty złożone: kolizja', round((seg ^ seg.translate([0, 0, L])).volume(), 3), 'mm³')
    z_top = GW_L + (LEB_D / 2 - GW_R - GW_E) + LEB_H + TR_H                  # wierzch trzpienia śruby
    k = klu.rotate([0, 180, 0]).translate([0, 0, z_top - 5.8 + L])           # klucz gniazdem w dół, nasunięty 5,8 mm (do łba)
    print('klucz nasunięty na trzpień 5,8 mm: kolizja', round((sr ^ k).volume(), 3), 'mm³')
    print('śruba w nakrętce (zwój w fazie): kolizja', round((sr ^ nk.translate([0, 0, 1])).volume(), 3), 'mm³')
