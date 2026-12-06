# REBIRTH — bęben w wieży z dwiema kieszeniami: Kogut i Sowa (decyzja autora 2026-12-06).
# Za oknem na ścianie 0 (na dole wieży) stoi pionowy bęben obracany serwem SG90:
#   90°  — do okna zwrócony pełny bok bębna (pusto, od początku gry)
#    0°  — kieszeń A z KOGUTEM w oknie: po zamontowaniu anteny (krok 6)
#  180°  — kieszeń B z SOWĄ w oknie: później (moment do ustalenia)
# Kieszenie otwarte od góry (bez mostów przy druku), nad kieszenią w oknie świeci LED 5 mm z górnej płyty, pod nią
# w dolnej płycie czujnik Halla SS49E (analogowy: Kogut N w dół, Sowa S — rozróżni, która figurka stoi i czy ją wyjęto).
# Figurki: 50 mm wysokości, podstawa Ø30 × 5, magnes Ø9,9 × 2,9 na środku spodu; Kogut ma ogon do 18,1 mm w bok.
#
# Części (cad/stl/beben/):
#   beben.stl       — bęben Ø70 × 58, dno 2 mm, w środku piasta z gniazdem na orczyk serwa (od góry) i na oś (od spodu)
#   beben_dol.stl   — płyta dolna (leży na dnie wieży) z osią Ø6, gniazdem SS49E i 2 słupkami (M3 od góry)
#   beben_gora.stl  — płyta górna: okno na korpus SG90 (wisi na uszach, wałkiem w dół), otwór na LED 5 mm, 2 otwory na M3
# Druk: bęben dnem do stołu, płyty płasko — bez podpór.
#
# Uruchom: python cad/beben.py [folder]   (domyślnie cad/stl/beben) + podgląd cad/podglad/beben.png
import os, sys, math
import numpy as np, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bateria import zapisz, raport

SEG = 96
# --- wieża (docs/model.html): wnętrze od ściany 0 ---
AP, GR = 61.6, 3.0
R = 35.0                       # promień bębna
SZCZ_OKNO = 1.5                # szczelina bęben – wewnętrzna strona ściany 0
OS_OD_SRODKA = AP - GR - SZCZ_OKNO - R      # oś bębna przesunięta od osi wieży w stronę ściany 0 (ok. 22 mm)
H, DNO = 58.0, 2.0             # wysokość bębna, dno kieszeni
KIESZ_X0, KIESZ_W = 4.5, 38.0  # kieszeń od x 4,5 do brzegu, szerokość 38 (±19)
FIG_X, FIG_Y = 19.5, -1.5      # środek podstawy figurki w kieszeni (ogon Koguta w +y)
# --- płyty ---
PL_T, SZCZ = 3.0, 1.0          # grubość płyt, szczelina płyta–bęben
OS_D, OS_H = 6.0, 3.0          # oś w dolnej płycie
SLUPKI = [(-29.0, 29.0), (-29.0, -29.0)]    # słupki Ø9 łączące płyty (od strony środka wieży)
SLUP_D = 9.0
# --- serwo SG90 (wiszące na uszach, wałkiem w dół) ---
SG_L, SG_W = 22.8, 12.4        # okno na korpus (22,5 × 11,8 + luz)
SG_WAL = 5.9                   # oś wałka 5,9 mm od końca korpusu
SG_UCHO_X = 27.5 / 2           # otwory uszu ±13,75 od środka korpusu
SG_LICO_UCHO = 4.3             # od lica serwa (strona wałka) do spodu uszu
SG_LICO_ORCZYK = 4.5           # od lica do spodu orczyka
ORCZ_ZAGL = 1.5                # orczyk wpuszczony w piastę bębna
LED_D = 5.1


def walec(r, h, r2=None, seg=SEG):
    return m3.Manifold.cylinder(h, r, r if r2 is None else r2, seg)


def pudlo(x0, x1, y0, y1, z0, z1):
    return m3.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def beben():
    b = walec(R, H)
    for s in (1, -1):                                    # kieszenie A (+x) i B (−x), otwarte od góry
        k = pudlo(KIESZ_X0, R + 5, -KIESZ_W / 2, KIESZ_W / 2, DNO, H + 1)
        b -= k if s > 0 else k.rotate([0, 0, 180])
    b -= walec(OS_D / 2 + 0.25, OS_H + 0.5).translate([0, 0, -0.01])                  # gniazdo osi od spodu
    # orczyk jednoramienny SG90 od góry: piasta Ø7,5 + ramię 5,5 × 17 wzdłuż piasty (oś y)
    orcz = m3.CrossSection.circle(3.75, 40) + m3.CrossSection.square([5.8, 17.5]).translate([-2.9, 0])
    b -= orcz.extrude(ORCZ_ZAGL + 0.01).translate([0, 0, H - ORCZ_ZAGL])
    b -= walec(1.0, 6).translate([0, 13, H - 6])                                       # wkręt M2 przez ramię orczyka
    return b


def obrys_wiezy(z0, h):
    # wnętrze wieży (koło wpisane − 1,5 mm), we współrzędnych bębna (środek wieży na x = −OS_OD_SRODKA)
    return walec(AP - GR - 1.5, h).translate([-OS_OD_SRODKA, 0, z0])


def dol():
    p = (walec(R + 6, PL_T) ^ obrys_wiezy(-1, PL_T + 2))
    for (x, y) in SLUPKI: p += walec(SLUP_D / 2 + 3, PL_T).translate([x, y, 0])          # ucho pod słupek
    p += walec(OS_D / 2, OS_H + SZCZ).translate([0, 0, PL_T - 0.01])                     # oś
    z_gora = PL_T + SZCZ + H + 4.3                                                       # spód płyty górnej
    for (x, y) in SLUPKI:
        p += walec(SLUP_D / 2, z_gora - PL_T).translate([x, y, PL_T - 0.01])
        p -= walec(1.25, 12).translate([x, y, z_gora - 12 + 0.01])                       # pod wkręt M3 (samogwint.)
    # SS49E (TO-92S 4 × 3 × 1,5) czołem do góry pod środkiem figurki w oknie; kanał na nóżki do tyłu
    p -= pudlo(FIG_X - 2.2, FIG_X + 2.2, FIG_Y - 1.0, FIG_Y + 1.0, PL_T - 1.7, PL_T + 0.01)
    p -= pudlo(FIG_X - 2.2, FIG_X + 2.2, FIG_Y - 1.0 - 14, FIG_Y - 1.0 + 0.01, PL_T - 1.2, PL_T + 0.01)
    return p


def gora():
    z0 = PL_T + SZCZ + H + 4.3
    srodek_x = -(SG_L / 2 - SG_WAL)                      # korpus serwa w stronę środka wieży (−x), wałek w osi bębna
    obr = m3.CrossSection.batch_hull([m3.CrossSection.circle(SLUP_D / 2 + 3, 40).translate(list(s)) for s in SLUPKI]
                                     + [m3.CrossSection.circle(7, 40).translate([FIG_X, FIG_Y]),
                                        m3.CrossSection.square([SG_L + 12, SG_W + 8], True).translate([srodek_x, 0])])
    p = obr.extrude(PL_T).translate([0, 0, z0])
    p -= pudlo(srodek_x - SG_L / 2, srodek_x + SG_L / 2, -SG_W / 2, SG_W / 2, z0 - 1, z0 + PL_T + 1)
    for s in (-1, 1): p -= walec(1.0, PL_T + 2).translate([srodek_x + s * SG_UCHO_X, 0, z0 - 1])   # wkręty uszu
    p -= walec(LED_D / 2, PL_T + 2).translate([FIG_X, FIG_Y, z0 - 1])                              # LED w dół do kieszeni
    p -= walec(LED_D / 2 + 0.5, 1.0 + 0.01).translate([FIG_X, FIG_Y, z0 + PL_T - 1.0])             # kołnierz LED od góry
    for (x, y) in SLUPKI: p -= walec(1.7, PL_T + 2).translate([x, y, z0 - 1])                      # M3
    return p


def figurka(kogut=True):
    # uproszczona bryła do kontroli: podstawa Ø30 × 5 + korpus; ogon Koguta w +y
    f = walec(15, 5).translate([FIG_X, FIG_Y, DNO]) + pudlo(FIG_X - 11, FIG_X + 11, FIG_Y - 11, FIG_Y + (18.1 - 1.5 if kogut else 11), DNO + 5, DNO + 50)
    return f


def podglad(plik, czesci):
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    fig = plt.figure(figsize=(14, 8), facecolor='#120f0b')
    for i, (el, az) in enumerate([(22, -35), (55, 150)]):
        ax = fig.add_subplot(1, 2, i + 1, projection='3d', facecolor='#120f0b'); ax.set_axis_off()
        for m, kol in czesci:
            me = m.to_mesh(); v = np.asarray(me.vert_properties)[:, :3]; f = np.asarray(me.tri_verts); tri = v[f]
            n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-9
            sw = np.clip(0.35 + 0.65 * (n @ np.array([0.4, -0.5, 0.75])), 0.15, 1); c = np.array(matplotlib.colors.to_rgb(kol))
            ax.add_collection3d(Poly3DCollection(tri, facecolors=c * sw[:, None], linewidths=0))
        ax.set_xlim(-60, 45); ax.set_ylim(-52, 52); ax.set_zlim(0, 95); ax.set_box_aspect((105, 104, 95)); ax.view_init(el, az)
    fig.suptitle('bęben: kieszeń A (Kogut) w oknie ściany 0 (+x), kieszeń B (Sowa) z tyłu; serwo SG90 na górnej płycie, LED nad kieszenią, Hall pod nią',
                 color='#c9a24a', fontsize=11)
    plt.tight_layout(); fig.savefig(plik, dpi=90, facecolor=fig.get_facecolor()); plt.close(fig)


if __name__ == '__main__':
    tu = os.path.dirname(os.path.abspath(__file__))
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(tu, 'stl', 'beben')
    os.makedirs(out, exist_ok=True)
    b, d, g = beben(), dol(), gora()
    for n, m in [('beben', b), ('beben_dol', d), ('beben_gora', g.translate([0, 0, -g.bounding_box()[2]]))]:
        raport(n, m); zapisz(m, os.path.join(out, n + '.stl'))
    bz = b.translate([0, 0, PL_T + SZCZ])
    sciana0 = pudlo(AP - GR - OS_OD_SRODKA, AP - OS_OD_SRODKA, -20, 20, 0, 120)          # ściana 0 (fragment)
    kog = figurka(True).translate([0, 0, PL_T + SZCZ]); sow = figurka(False).rotate([0, 0, 180]).translate([0, 0, PL_T + SZCZ])
    print(f'oś bębna {OS_OD_SRODKA:.1f} mm od osi wieży w stronę ściany 0 | bęben v {PL_T + SZCZ:.0f} … {PL_T + SZCZ + H:.0f}, '
          f'dno kieszeni v {PL_T + SZCZ + DNO:.0f} | płyta górna v {PL_T + SZCZ + H + 4.3:.1f} … {PL_T + SZCZ + H + 4.3 + PL_T:.1f}')
    print('kolizje mm³ — bęben/płyty:', round((bz ^ (d + g)).volume(), 3), '| bęben/ściana 0:', round((bz ^ sciana0).volume(), 3),
          '| Kogut/bęben:', round((kog ^ bz).volume(), 3), '| Sowa/bęben:', round((sow ^ bz).volume(), 3),
          '| Kogut/płyta górna:', round((kog ^ g).volume(), 3), '| obrót 90° bęben/płyty:', round((bz.rotate([0, 0, 90]) ^ (d + g)).volume(), 3))
    print('zasięg bębna od osi wieży:', round(OS_OD_SRODKA + R, 1), '(ściana od środka', AP - GR, ') | pełny bok bębna w oknie przy 90°: kieszenie od',
          round(math.degrees(math.asin(KIESZ_W / 2 / R)), 1), '° od osi kieszeni')
    podglad(os.path.join(tu, 'podglad', 'beben.png'), [(d, '#5a4a38'), (g, '#6b5a44'), (bz, '#8a6b45'), (kog, '#c0392b'), (sow, '#e8e4dc')])
    print('ok')
