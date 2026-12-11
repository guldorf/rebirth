# REBIRTH — antena = śrubokręt W POPRZEK wieży (decyzja autora 2026-12-11; wcześniej 2026-12-06: przez całą wysokość).
# Wieża leży na ścianie 0 na blacie. Śrubokręt wchodzi od góry przez ścianę 5 (złoty kołnierz), przechodzi przez wnętrze
# i trafia w trójkątny trzpień śruby. Śruba siedzi w nakrętce przyklejonej od środka do ściany 0, a jej koniec wchodzi
# przez otwór w ścianie 0 w otwór w blacie (głęb. 5 mm) — to jest blokada. 4 obroty: śruba podnosi się o 12 mm, wychodzi
# z blatu i wieżę można podnieść (wstaje razem z tylnym sześciokątem). Śruba zostaje w wieży (nie zgubi się).
# Otwór najwyżej, jak się da (autor 2026-12-11: „w najwyższe wolne miejsce”): oś 92 mm od dołu korpusu — nad oknem bębna,
# pod torami segmentów (111–183) na ścianach 0 i 5; wyżej na ścianie 0 jest panel kryptexu (od 196).
# 5 segmentów łączonych magnesami (kwadratowy czop przenosi obrót, wariant B: Ø9,5, magnesy Ø2,9 × 3,9 po 2 w kieszeni,
# połówki klejone). Długość tak dobrana, że POTRZEBNE SĄ WSZYSTKIE: klucz + 3 segmenty sięgają od trzpienia do kołnierza,
# rączka (Ø16, żłobki) zostaje nad ścianą 5. Potem z tych samych 5 segmentów antena na środku dachu (rączka na dole:
# w jej spodzie magnesy dla czujnika Halla).
#
# Części (cad/stl/antena/):
#   segment_polowka_1/2   × 3 (segmenty 2–4)    klucz_polowka_1/2 (segment 1: koniec Ø12 z trójkątnym gniazdem)
#   raczka_polowka_1/2    (segment 5)           sruba (gwint Ø10,8 skok 3, 18 mm + trójkątny trzpień)
#   nakretka (z lejkiem: przyklejona kołnierzem od środka do ściany 0, prowadzi klucz na trzpień, gniazdo na rurę)
#   kolnierz (złoty, w otworze ściany 5, gniazdo na rurę)   rura (prowadnica Ø16/13 — albo kupna rurka 16 × 1,5)
# W blacie: otwór Ø11,6 na 5 mm (blat 6 mm) pod osią śruby, gdy wieża leży.
# Drukowanie: połówki płasko (przecięciem do stołu), śruba gwintem do stołu, nakrętka kołnierzem do stołu, kołnierz
# i rura pionowo — bez podpór.
#
# Uruchom: python cad/antena.py [folder]   (domyślnie cad/stl/antena) + podgląd cad/podglad/antena.png
import os, sys, math
import numpy as np, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import antena_test as at

W = at.WARIANTY['B']                          # Ø9,5, czop 5 × 5, magnesy Ø2,9 × 7,8 (2 szt.)
# --- oś śrubokręta (prostopadle do ścian 0 i 5, gdy wieża leży): v = 0 na blacie (zewnętrzna strona ściany 0) ---
SZER, GR = 123.2, 3.0                         # między ścianami 0 i 5, grubość ściany
WYS_OTW = 92.0                                # oś otworu nad dołem korpusu (dla docs/model.html i opisu)
KOLN_H = 1.5                                  # złoty kołnierz wystaje nad ścianę 5
ODST_RACZKI = 2.0                             # rączka wisi nad kołnierzem, gdy klucz siedzi na trzpieniu (zablokowana)
# --- śruba: nakrętka od środka na ścianie 0, koniec gwintu w otworze w blacie ---
BLAT_GL, OTW_D = 5.0, 11.6                    # otwór w blacie (głęb.) i otwory w ścianie 0 / blacie
GW_L = 18.0                                   # gwint: zablokowana v −5 … 13, odkręcona v 7 … 25 (6 mm w nakrętce)
OBROTY = 4                                    # tyle obrotów odkręca (skok 3 → 12 mm w górę)
NAKR_Z, NAKR_H = GR, 10.0                     # nakrętka: v 3 … 13
NAKR_D, NAKR_KOL_D, NAKR_KOL_H = 26.0, 32.0, 2.0
TR_ZAZ = 5.8                                  # klucz nasunięty na trzpień
GW_DOL = -BLAT_GL                             # dół gwintu (zablokowana)
TRZP_GORA = GW_DOL + GW_L + at.SZYJKA + at.TR_H   # 20,5
KLUCZ_DOL = TRZP_GORA - TR_ZAZ                # v koniec klucza
RAMIE = SZER + KOLN_H + ODST_RACZKI           # v ramię rączki
L = round((RAMIE - KLUCZ_DOL) / 4, 1)         # 4 segmenty (klucz + 3) = od trzpienia do rączki
RACZKA_L, RACZKA_D, ZLOB_N = 45.0, 16.0, 8
RURA_D, RURA_DW = 16.0, 13.0                  # prowadnica: Ø zewn. / wewn. (klucz Ø12 przechodzi)
LEJEK_H = TRZP_GORA + 3.0 * OBROTY + 2.5      # kanał Ø13 nad nakrętką do v LEJEK_H (trzpień odkręcony sięga v 32,5)
KOLN_D = 22.0


def segment():
    s = at.korpus(W, L) + at.czop_meski(W['CZOP'], L)
    s -= at.gniazdo(W['CZOP'], 0)
    kh = W['MAG_H'] + at.MAG_LUZ_H
    s -= at.kieszen(W, L + at.CZOP_H - at.SKORA - kh)      # magnesy w czopie
    s -= at.kieszen(W, at.GN_H + at.SKORA)                 # magnesy nad gniazdem
    return s


def klucz():
    r, R = W['D'] / 2, at.KLUCZ_D / 2
    z1 = L - at.TR_GL - 2.5
    s = at.korpus(W, z1) + at.walec(r, 2.5, R).translate([0, 0, z1 - 0.01]) + at.walec(R, at.TR_GL - at.FAZ).translate([0, 0, z1 + 2.5 - 0.02])
    s += at.walec(R, at.FAZ + 0.01, R - at.FAZ).translate([0, 0, L - at.FAZ - 0.03])
    s -= at.gniazdo(W['CZOP'], 0)
    s -= at.kieszen(W, at.GN_H + at.SKORA)
    t = at.trojkat(at.TR, at.TR_R, at.TR_LUZ)
    s -= t.extrude(at.TR_GL + 0.01).translate([0, 0, L - at.TR_GL])
    s -= t.offset(0.5, m3.JoinType.Round, circular_segments=24).extrude(0.5 + 0.01).translate([0, 0, L - 0.5])
    return s


def raczka():
    # Ø16 z 8 żłobkami, na górze czop do segmentu, w spodzie magnesy (antena na dachu → czujnik Halla)
    R = RACZKA_D / 2
    s = at.walec(R - 0.8, 0.8 + 0.01, R) + at.walec(R, RACZKA_L - 2.4).translate([0, 0, 0.8]) + at.walec(R, 1.6, W['D'] / 2 + 0.6).translate([0, 0, RACZKA_L - 1.6 - 0.01])
    for k in range(ZLOB_N):
        a = 2 * math.pi * k / ZLOB_N
        s -= at.walec(1.4, RACZKA_L - 12, seg=24).translate([R * math.cos(a), R * math.sin(a), 6])
    s += at.czop_meski(W['CZOP'], RACZKA_L)
    kh = W['MAG_H'] + at.MAG_LUZ_H
    s -= at.kieszen(W, RACZKA_L + at.CZOP_H - at.SKORA - kh)
    s -= at.kieszen(W, at.SKORA)                            # magnesy pod spodem (0,8 mm skóry)
    return s


def sruba():
    g = at.gwint(at.GW_R, GW_L)
    g ^= at.walec(at.GW_R + at.GW_E - 1.0, 1.0 + 0.01, at.GW_R + at.GW_E + 0.2) + at.walec(20, GW_L).translate([0, 0, 1.0])
    s = g + at.walec(4.9, at.SZYJKA + 0.01).translate([0, 0, GW_L - 0.01])
    t = at.trojkat(at.TR, at.TR_R)
    z = GW_L + at.SZYJKA
    s += t.extrude(at.TR_H - 0.6 + 0.01).translate([0, 0, z - 0.01]) + t.extrude(0.6, scale_top=[0.85, 0.85]).translate([0, 0, z + at.TR_H - 0.6])
    return s


def nakretka():
    # od v NAKR_Z: kołnierz Ø32 × 2 (klej do ściany 0 od środka), walec Ø26 z gwintem do v 13, nad nim lejek: kanał Ø13
    # do v LEJEK_H (odkręcony trzpień mieści się w środku), rozszerzenie i gniazdo rury Ø16,3 (rura wchodzi 6 mm)
    h = LEJEK_H + 6 - NAKR_Z
    n = at.walec(NAKR_KOL_D / 2, NAKR_KOL_H) + at.walec(NAKR_D / 2, NAKR_H) + at.walec(RURA_D / 2 + 2.4, h)
    n -= at.gwint(at.GW_R + at.GW_LUZ, NAKR_H + 2).translate([0, 0, -1])
    r = at.GW_R + at.GW_E + at.GW_LUZ
    n -= at.walec(r + 0.8, 0.8 + 0.01, r).translate([0, 0, -0.01])
    n -= at.walec(RURA_DW / 2, h - NAKR_H + 1).translate([0, 0, NAKR_H - 0.5])
    n -= at.walec(r, 0.8 + 0.01, RURA_DW / 2).translate([0, 0, NAKR_H - 0.8])            # wyjście gwintu w kanał
    n -= at.walec(RURA_DW / 2, 3.0, RURA_D / 2 + 0.15).translate([0, 0, LEJEK_H - NAKR_Z - 3])
    n -= at.walec(RURA_D / 2 + 0.15, 6.01).translate([0, 0, LEJEK_H - NAKR_Z])
    return n


def kolnierz():
    # złoty kołnierz w ścianie 5: pierścień Ø22 × 1,5 na zewnątrz (fazka do środka), tuleja przez ścianę (3) i gniazdo rury od środka
    k = at.walec(KOLN_D / 2, KOLN_H, KOLN_D / 2 - 0.8).translate([0, 0, GR]) + at.walec(RURA_D / 2 + 2.0, GR + 0.01) + at.walec(RURA_D / 2 + 2.0, 6).translate([0, 0, -6])
    k -= at.walec(RURA_DW / 2, GR + KOLN_H + 2).translate([0, 0, -1])
    k -= at.walec(RURA_DW / 2, 1.2, RURA_DW / 2 + 1.2).translate([0, 0, GR + KOLN_H - 1.2 + 0.01])
    k -= at.walec(RURA_D / 2 + 0.15, 6.01).translate([0, 0, -6.01])
    return k


RURA_L = round(SZER - GR - LEJEK_H, 1)          # od gniazda lejka (v LEJEK_H) do wewnętrznej strony ściany 5, z wejściami po 6 mm


def rura():
    return at.walec(RURA_D / 2, RURA_L) - at.walec(RURA_DW / 2, RURA_L + 2).translate([0, 0, -1])


def polowki(m):
    # jak antena_test.polowki, ale z dużym klockiem (segmenty dłuższe niż 50 mm)
    duzy = m3.Manifold.cube([400, 400, 400], True)
    return (m ^ duzy.translate([0, 200, 0])).rotate([90, 0, 0]), (m ^ duzy.translate([0, -200, 0])).rotate([-90, 0, 0])


def podglad(plik, cz):
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    fig = plt.figure(figsize=(16, 8), facecolor='#120f0b')
    ax = fig.add_subplot(1, 1, 1, projection='3d', facecolor='#120f0b'); ax.set_axis_off()
    def mesz(m, kol):
        me = m.to_mesh(); v = np.asarray(me.vert_properties)[:, :3]; f = np.asarray(me.tri_verts); tri = v[f]
        n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-9
        sw = np.clip(0.35 + 0.65 * (n @ np.array([0.4, -0.5, 0.75])), 0.15, 1); c = np.array(matplotlib.colors.to_rgb(kol))
        ax.add_collection3d(Poly3DCollection(tri, facecolors=c * sw[:, None], linewidths=0))
    for m, kol in cz: mesz(m, kol)
    ax.set_xlim(-40, 40); ax.set_ylim(-40, 40); ax.set_zlim(-10, 175); ax.set_box_aspect((1, 1, 2.3)); ax.view_init(8, -60)
    ax.set_title(f'śrubokręt w poprzek wieży: klucz na trzpieniu śruby, 4 segmenty po {L} mm w rurze, rączka nad ścianą 5', color='#c9a24a', fontsize=11)
    plt.tight_layout(); fig.savefig(plik, dpi=90, facecolor=fig.get_facecolor()); plt.close(fig)


if __name__ == '__main__':
    tu = os.path.dirname(os.path.abspath(__file__))
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(tu, 'stl', 'antena')
    os.makedirs(out, exist_ok=True)
    seg, klu, rac = segment(), klucz(), raczka()
    for nazwa, m in [('segment', seg), ('klucz', klu), ('raczka', rac)]:
        for i, p in enumerate(polowki(m), 1):
            p = at.na_stol(p); at.raport(f'{nazwa}_polowka_{i}', p); at.zapisz(p, os.path.join(out, f'{nazwa}_polowka_{i}.stl'))
    sr, nk, kl, ru = sruba(), nakretka(), kolnierz(), rura()
    for n, m in [('sruba', sr), ('nakretka', nk), ('kolnierz', kl), ('rura', ru)]:
        m = at.na_stol(m); at.raport(n, m); at.zapisz(m, os.path.join(out, n + '.stl'))
    for stary in ('lejek.stl', 'rura_1.stl', 'rura_2.stl'):             # z wersji 2026-12-06
        if os.path.exists(os.path.join(out, stary)): os.remove(os.path.join(out, stary))
    # --- kontrola złożenia (oś v prostopadle do ścian 0 i 5, v = 0 na blacie) ---
    sr_z = sr.rotate([0, 0, 240]).translate([0, 0, GW_DOL])               # zablokowana: gwint v −5 … 13 (obrót = faza gwintu jak po wkręceniu)
    nk_z = nk.translate([0, 0, NAKR_Z])
    kl_z = kl.translate([0, 0, SZER - GR])
    ru_z = ru.translate([0, 0, LEJEK_H])
    sciana0 = at.walec(30, GR) - at.walec(OTW_D / 2, GR + 2).translate([0, 0, -1])
    blat = (at.walec(30, 6) - at.walec(OTW_D / 2, BLAT_GL + 1).translate([0, 0, 6 - BLAT_GL])).translate([0, 0, -6])
    kl_dol = klu.rotate([180, 0, 0]).rotate([0, 0, 60]).translate([0, 0, KLUCZ_DOL + L])       # trójkąt w dół, koniec na v KLUCZ_DOL
    segi = [seg.rotate([180, 0, 0]).translate([0, 0, KLUCZ_DOL + L * (k + 2)]) for k in range(3)]
    rac_z = rac.rotate([180, 0, 0]).translate([0, 0, RAMIE + RACZKA_L])
    sd = kl_dol + segi[0] + segi[1] + segi[2]
    print(f'L segmentu {L} mm | klucz od v {KLUCZ_DOL:.1f}, ramię rączki v {RAMIE:.1f} | rura {RURA_L} mm | antena na dachu {4 * L + RACZKA_L:.1f} mm')
    print('kolizje mm³ — klucz/śruba:', round((kl_dol ^ sr_z).volume(), 3), '| segmenty/rura:', round((sd ^ ru_z).volume(), 3),
          '| segmenty/nakrętka:', round((sd ^ nk_z).volume(), 3), '| segmenty/kołnierz:', round((sd ^ kl_z).volume(), 3),
          '| śruba/nakrętka:', round((sr_z ^ nk_z).volume(), 3), '| śruba/ściana 0:', round((sr_z ^ sciana0).volume(), 3),
          '| śruba/blat:', round((sr_z ^ blat).volume(), 3), '| rączka/kołnierz:', round((rac_z ^ kl_z).volume(), 3))
    sr_o = sr_z.translate([0, 0, 3.0 * OBROTY])
    print('odkręcona: gwint v', round(GW_DOL + 3.0 * OBROTY, 1), '…', round(GW_DOL + GW_L + 3.0 * OBROTY, 1),
          '| w nakrętce', round(NAKR_Z + NAKR_H - (GW_DOL + 3.0 * OBROTY), 1), 'mm | trzpień do v', round(TRZP_GORA + 3.0 * OBROTY, 1),
          f'(kanał do {LEJEK_H:.1f}) | kolizja z nakrętką', round((sr_o ^ nk_z).volume(), 3), '| z blatem', round((sr_o ^ blat).volume(), 3))
    podglad(os.path.join(tu, 'podglad', 'antena.png'), [(blat, '#3a2e22'), (sciana0, '#6b5a40'), (sr_z, '#9a9a9a'), (nk_z, '#555'), (ru_z, '#7a6a55'), (kl_z, '#d4a537'),
                                                       (kl_dol.translate([45, 0, 0]), '#e0b040'), (segi[0].translate([45, 0, 0]), '#c9962e'),
                                                       (segi[1].translate([45, 0, 0]), '#e0b040'), (segi[2].translate([45, 0, 0]), '#c9962e'), (rac_z.translate([45, 0, 0]), '#b8862a')])
    print('ok')
