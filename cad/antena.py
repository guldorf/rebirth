# REBIRTH — antena = śrubokręt przez całą wieżę (decyzja autora 2026-12-06).
# 5 segmentów łączonych magnesami (kwadratowy czop przenosi obrót — jak w antena_test.py, wariant B: Ø9,5, magnesy
# Ø2,9 × 3,9 po 2 w kieszeni, połówki klejone). Złożony śrubokręt wchodzi OTWOREM W DACHU (złoty kołnierz) i przechodzi
# przez CAŁĄ WIEŻĘ (rura-prowadnica) do śruby w podstawie: 4 segmenty chowają się w wieży, piąty — RĄCZKA (Ø16, żłobki)
# zostaje nad dachem, za nią się chwyta i obraca. Kilka obrotów — śruba wychodzi z blokady, wieżę można odkręcić od podstawy.
# Potem z tych samych 5 segmentów antena na środku dachu (rączka na dole: w jej spodzie magnesy dla czujnika Halla).
#
# Części (cad/stl/antena/):
#   segment_polowka_1/2   × 3 (segmenty 2–4)    klucz_polowka_1/2 (segment 1: koniec Ø12 z trójkątnym gniazdem)
#   raczka_polowka_1/2    (segment 5)           sruba (gwint Ø10,8 skok 3, 22 mm + trójkątny trzpień)
#   nakretka (w podstawie wieży)                lejek (na dnie wieży: prowadzi klucz na trzpień, gniazdo na rurę)
#   kolnierz (złoty, w otworze dachu, gniazdo na rurę)     rura_1/2 (prowadnica Ø16/13 w dwóch częściach — albo kupna
#   rurka aluminiowa / PVC 16 × 1,5, długość jak RURA_L)
# Drukowanie: połówki płasko (przecięciem do stołu), śruba gwintem do stołu, lejek / kołnierz / rury pionowo — bez podpór.
#
# Uruchom: python cad/antena.py [folder]   (domyślnie cad/stl/antena) + podgląd cad/podglad/antena.png
import os, sys, math
import numpy as np, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import antena_test as at

W = at.WARIANTY['B']                          # Ø9,5, czop 5 × 5, magnesy Ø2,9 × 7,8 (2 szt.)
# --- wieża (jak docs/model.html) ---
KORP, DACH, PODST, GR = 255.0, 4.0, 14.0, 3.0  # dno wnętrza wieży = v 0, wierzch dachu = v KORP + DACH
KOLN_H = 1.5                                  # złoty kołnierz wystaje nad dach
ODST_RACZKI = 2.0                             # rączka wisi nad kołnierzem, gdy klucz siedzi na trzpieniu (zablokowana)
# --- śruba w podstawie (trójkątny trzpień w górę) ---
GW_L = 22.0                                   # gwint (w antena_test 14 — dłuższy, żeby wejść w blokadę pod podstawą)
OBROTY = 4                                    # tyle obrotów odkręca (skok 3 → 12 mm w górę)
NAKR_H, NAKR_Z = 10.0, -12.0                  # nakrętka w podstawie: v -12 … -2
TR_ZAZ = 5.8                                  # klucz nasunięty na trzpień
# zablokowana: szyjka zaczyna się na dnie wnętrza (v 0), trzpień v 1,5 … 7,5, gwint v -22 … 0 (8 mm pod podstawą)
TRZP_GORA = at.SZYJKA + at.TR_H               # 7,5
KLUCZ_DOL = TRZP_GORA - TR_ZAZ                # v koniec klucza
RAMIE = KORP + DACH + KOLN_H + ODST_RACZKI    # v ramię rączki
L = round((RAMIE - KLUCZ_DOL) / 4, 1)         # 4 segmenty (klucz + 3) = od trzpienia do rączki
RACZKA_L, RACZKA_D, ZLOB_N = 45.0, 16.0, 8
RURA_D, RURA_DW = 16.0, 13.0                  # prowadnica: Ø zewn. / wewn. (klucz Ø12 przechodzi)
LEJEK_H = 24.0                                # lejek: rura wewn. 13 do v LEJEK_H (trzpień odkręcony sięga v 19,5)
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
    # walec Ø26 × 10 z kołnierzem do wklejenia w podstawę; fazki na wejściach gwintu
    n = at.walec(13, NAKR_H) + at.walec(17, 2).translate([0, 0, NAKR_H - 2])
    n -= at.gwint(at.GW_R + at.GW_LUZ, NAKR_H + 2).translate([0, 0, -1])
    r = at.GW_R + at.GW_E + at.GW_LUZ
    n -= at.walec(r + 0.8, 0.8 + 0.01, r).translate([0, 0, -0.01]) + at.walec(r, 0.8 + 0.01, r + 0.8).translate([0, 0, NAKR_H - 0.8])
    return n


def lejek():
    # na dnie wieży nad śrubą: stopa Ø34 × 2, rura wewn. 13 (trzpień odkręcony mieści się w środku), u góry lejek
    # rozszerzający się do gniazda rury Ø16,3 (rura wchodzi 6 mm). Wewnątrz tylko ściany pionowe i rozszerzenie w górę.
    h = LEJEK_H + 6
    l = at.walec(17, 2) + at.walec(RURA_D / 2 + 2.4, h)
    l -= at.walec(RURA_DW / 2, h + 2).translate([0, 0, -1])
    l -= at.walec(RURA_DW / 2, 3.0, RURA_D / 2 + 0.15).translate([0, 0, LEJEK_H - 3])
    l -= at.walec(RURA_D / 2 + 0.15, 6.01).translate([0, 0, LEJEK_H])
    l -= at.walec(5.6, 2.2).translate([0, 0, -0.01])        # szyjka śruby pod stopą
    return l


def kolnierz():
    # złoty kołnierz w dachu: pierścień Ø22 × 1,5 nad dachem (fazka do środka), tuleja przez dach (4) i gniazdo rury od spodu
    k = at.walec(KOLN_D / 2, KOLN_H, KOLN_D / 2 - 0.8).translate([0, 0, DACH]) + at.walec(RURA_D / 2 + 2.0, DACH + 0.01) + at.walec(RURA_D / 2 + 2.0, 6).translate([0, 0, -6])
    k -= at.walec(RURA_DW / 2, DACH + KOLN_H + 2).translate([0, 0, -1])
    k -= at.walec(RURA_DW / 2, 1.2, RURA_DW / 2 + 1.2).translate([0, 0, DACH + KOLN_H - 1.2 + 0.01])
    k -= at.walec(RURA_D / 2 + 0.15, 6.01).translate([0, 0, -6.01])
    return k


RURA_L = round(KORP - LEJEK_H - 6 + 0.0, 1)     # od gniazda lejka (v LEJEK_H) do spodu dachu (v KORP), z wejściami po 6 mm


def rury():
    # dwie połowy z łącznikiem na wcisk (zakładka 6 mm); razem RURA_L + zakładki w gniazdach
    h = RURA_L / 2 + 6
    a = at.walec(RURA_D / 2, h) - at.walec(RURA_DW / 2, h + 2).translate([0, 0, -1])
    a -= (at.walec(RURA_D / 2 + 1, 6.01) - at.walec(RURA_D / 2 - 0.75 - 0.1, 6.01)).translate([0, 0, h - 6])   # czop (cieńsza ścianka)
    b = at.walec(RURA_D / 2, h) - at.walec(RURA_DW / 2, h + 2).translate([0, 0, -1])
    b -= at.walec(RURA_D / 2 - 0.75 + 0.1, 6.01).translate([0, 0, h - 6])                                         # gniazdo czopa
    return a, b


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
    ax.set_xlim(-40, 40); ax.set_ylim(-40, 40); ax.set_zlim(-30, 300); ax.set_box_aspect((1, 1, 4.1)); ax.view_init(8, -60)
    ax.set_title(f'śrubokręt w wieży: klucz na trzpieniu śruby, 4 segmenty po {L} mm w rurze, rączka nad dachem', color='#c9a24a', fontsize=11)
    plt.tight_layout(); fig.savefig(plik, dpi=90, facecolor=fig.get_facecolor()); plt.close(fig)


if __name__ == '__main__':
    tu = os.path.dirname(os.path.abspath(__file__))
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(tu, 'stl', 'antena')
    os.makedirs(out, exist_ok=True)
    seg, klu, rac = segment(), klucz(), raczka()
    for nazwa, m in [('segment', seg), ('klucz', klu), ('raczka', rac)]:
        for i, p in enumerate(polowki(m), 1):
            p = at.na_stol(p); at.raport(f'{nazwa}_polowka_{i}', p); at.zapisz(p, os.path.join(out, f'{nazwa}_polowka_{i}.stl'))
    sr, nk, lj, kl = sruba(), nakretka(), lejek(), kolnierz()
    ra, rb = rury()
    for n, m in [('sruba', sr), ('nakretka', nk), ('lejek', lj), ('kolnierz', kl), ('rura_1', ra), ('rura_2', rb)]:
        m = at.na_stol(m); at.raport(n, m); at.zapisz(m, os.path.join(out, n + '.stl'))
    # --- kontrola złożenia (oś pionowa v, dno wnętrza wieży v = 0) ---
    sr_z = sr.translate([0, 0, -GW_L])                                      # zablokowana: gwint v -22 … 0
    nk_z = nk.translate([0, 0, NAKR_Z])
    lj_z = lj
    kl_z = kl.translate([0, 0, KORP])
    ru_z = ra.translate([0, 0, LEJEK_H]) + rb.rotate([180, 0, 0]).translate([0, 0, KORP])
    kl_dol = klu.rotate([180, 0, 0]).rotate([0, 0, 60]).translate([0, 0, KLUCZ_DOL + L])       # trójkąt w dół, koniec na v KLUCZ_DOL
    segi = [seg.rotate([180, 0, 0]).translate([0, 0, KLUCZ_DOL + L * (k + 2)]) for k in range(3)]
    rac_z = rac.rotate([180, 0, 0]).translate([0, 0, RAMIE + RACZKA_L])
    sd = kl_dol + segi[0] + segi[1] + segi[2]
    print(f'L segmentu {L} mm | klucz od v {KLUCZ_DOL:.1f}, ramię rączki v {RAMIE:.1f} | rura {RURA_L} mm (2 × {RURA_L / 2 + 6:.1f} z zakładką)')
    print('kolizje mm³ — klucz/śruba:', round((kl_dol ^ sr_z).volume(), 3), '| segmenty/rura:', round((sd ^ ru_z).volume(), 3),
          '| segmenty/lejek:', round((sd ^ lj_z).volume(), 3), '| segmenty/kołnierz:', round((sd ^ kl_z).volume(), 3),
          '| śruba/nakrętka:', round((sr_z ^ nk_z).volume(), 3), '| śruba/lejek:', round((sr_z ^ lj_z).volume(), 3),
          '| rączka/kołnierz:', round((rac_z ^ kl_z).volume(), 3))
    sr_o = sr_z.translate([0, 0, 3.0 * OBROTY])
    print('odkręcona: gwint v', round(sr_o.bounding_box()[2], 1), '…', round(-GW_L + 3.0 * OBROTY + GW_L, 1), '| w nakrętce', round(min(NAKR_Z + NAKR_H, 3.0 * OBROTY) - max(NAKR_Z, -GW_L + 3.0 * OBROTY), 1), 'mm',
          '| trzpień do v', round(TRZP_GORA + 3.0 * OBROTY, 1), '(lejek do', LEJEK_H, ')')
    podglad(os.path.join(tu, 'podglad', 'antena.png'), [(sr_z, '#9a9a9a'), (nk_z, '#555'), (lj_z, '#6b5a40'), (ru_z, '#7a6a55'), (kl_z, '#d4a537'),
                                                       (kl_dol.translate([45, 0, 0]), '#e0b040'), (segi[0].translate([45, 0, 0]), '#c9962e'),
                                                       (segi[1].translate([45, 0, 0]), '#e0b040'), (segi[2].translate([45, 0, 0]), '#c9962e'), (rac_z.translate([45, 0, 0]), '#b8862a')])
    print('ok')
