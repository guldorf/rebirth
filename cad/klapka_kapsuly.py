# REBIRTH — kaseta kapsuły w schowku z trybami: klapka na serwie SG90 (decyzja autora 2026-12-08).
# Wersja 2 (2026-12-08, prośba autora: „pigułka się wyturla i schowek zamknie się znowu”): serwo siedzi NA OSI klapki
# i samo ją otwiera i zamyka. Kapsuła (Ø23,2 × 43,7 — wersja 3 kapsuły, cad/kapsula.py) leży w korytku osią w poprzek, dno opada 4° ku
# klapce, więc kapsuła stale opiera się o zamkniętą klapkę. Klapka działa jak zwodzony most: oś na dole.
#   lewy koniec osi  — kawałek filamentu Ø1,75 przez lewą ściankę (ok. 10 mm w klapkę),
#   prawy koniec     — wał w kształcie „D” (Ø6, spłaszczony) przez prawą ściankę komory, na nim DŹWIGNIA (osobny wydruk,
#                      wsuwana na wał), w dźwigni zagłębienie na zwykły orczyk jednoramienny SG90 (2 wkręty M2 przez orczyk).
# Serwo leży obok komory wałkiem do dźwigni (oś wałka = oś klapki), wisi uszami na przegrodzie.
# Po zegarach (cmd/zegary): serwo 0° → 95° (klapka opada trochę poniżej poziomu, jej wewnętrzna strona = przedłużenie dna)
# → kapsuła wytacza się na stół → po ok. 4 s serwo powoli wraca do 0° i schowek jest znów zamknięty.
# Zamkniętą klapkę trzyma serwo (gdy ma zasilanie). Reset: mistrz gry wkłada kapsułę przy otwartej klapce
# (ESP: „otwórz klapkę”) albo przy wyłączonym zasilaniu odchyla klapkę ręką.
#
# Układ (mm): x — szerokość (komora 0…49,2, za prawą ścianką dźwignia i serwo), y — w głąb (0 = wewnętrzna strona klapki),
# z — w górę (spód kasety −2,4).
#
# Części (cad/stl/klapka/):
#   kaseta.stl   — korytko + podstawa serwa z przegrodą; druk na tylnej ściance (otwór klapki do góry), bez podpór
#   klapka.stl   — klapka z wałem „D”; druk na zewnętrznej stronie (spłaszczenie wału leży na stole)
#   dzwignia.stl — dźwignia z otworem „D” i zagłębieniem na orczyk; druk płasko
#
# Uruchom: python cad/klapka_kapsuly.py [folder]   (domyślnie cad/stl/klapka) + podgląd cad/podglad/klapka_kapsuly.png
import os, sys, math
import numpy as np, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bateria import zapisz, raport

SEG = 64
T = 2.4                          # ścianki
# --- kapsuła ---
KAP_R, KAP_L = 11.6, 43.7          # kapsuła v3 (= v1; v2 była Ø34 × 56,5)
# --- komora ---
KOM_W = 49.2                     # wnętrze komory (kapsuła 43,7 + luz)
GLEB = 30.0                      # wnętrze w głąb (na kapsułę Ø23 + miejsce na dźwignię serwa)
SPAD = 4.0                       # spadek dna ku klapce [°]
# --- oś klapki ---
D_OS = 2.1                       # oś → wewnętrzna strona klapki (= promień zaokrąglenia dołu klapki)
Z_OS = 6.2                       # wysokość osi (= oś wałka serwa; pod korpusem serwa 0,3 mm nad podstawą)
F0 = Z_OS + D_OS                 # wierzch dna przy klapce (po otwarciu wewnętrzna strona klapki jest na tej wysokości)
KL_T = 2 * D_OS                  # grubość klapki 4,2
LUZ_B = 0.3                      # luz klapki z boków
PIN_D, PIN_GL = 1.95, 10.0       # lewa oś: filament Ø1,75
WAL_R = 3.0                      # prawy wał Ø6, spłaszczony na zewnętrznej stronie klapki (y = −KL_T)
WARGA = 7.0                      # boczne ścianki wystają 7 mm przed klapkę (materiał wokół osi)
KAT_OTW = 95.0                   # kąt otwarcia
# --- dźwignia + orczyk SG90 (wymiary jak w cad/beben.py) ---
SG_L, SG_W, SG_H = 22.5, 11.8, 22.7
SG_WAL = 5.9                     # oś wałka 5,9 mm od końca korpusu
SG_UCHO = 13.75                  # otwory uszu ±13,75 od środka korpusu
SG_UCHA_L = 32.2
SG_LICO_UCHO = 4.3               # lico (strona wałka) → spód uszu
SG_LICO_ORCZYK = 4.5             # lico → spód orczyka
ORCZ_R, ORCZ_W, ORCZ_T = 17.5, 5.8, 1.8
X_SC = KOM_W + T                 # zewnętrzna strona prawej ścianki komory
DZ_X0 = X_SC + 0.3               # dźwignia od
DZ_T = 4.0                       # grubość dźwigni
DZ_X1 = DZ_X0 + DZ_T             # strona dźwigni z orczykiem
X_LICO = DZ_X1 + SG_LICO_ORCZYK  # lico serwa
X_UCHA = X_LICO + SG_LICO_UCHO   # na tej płaszczyźnie leżą uszy (tylna strona przegrody)
Y_OS = -D_OS
Y_SC = Y_OS + SG_L / 2 - SG_WAL  # środek korpusu serwa (korpus w głąb, +y)
X_KONIEC = X_LICO + SG_H + 2.5   # za serwem (kabel)


def pudlo(x0, x1, y0, y1, z0, z1):
    return m3.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def walec_x(y, z, r, x0, x1, seg=SEG):      # walec wzdłuż osi x
    return m3.Manifold.cylinder(x1 - x0, r, r, seg).rotate([0, 90, 0]).translate([x0, y, z])


def dno_z(y):
    return F0 + y * math.tan(math.radians(SPAD))


SUFIT = round(dno_z(KAP_R + 0.3) + KAP_R / math.cos(math.radians(SPAD)) + KAP_R + 1.2, 1)   # spód sufitu
GORA = SUFIT + T


def wal_d(x0, x1, luz=0.0):                  # wał „D”: koło Ø6 spłaszczone na y = −KL_T
    k = m3.CrossSection.circle(WAL_R + luz, SEG).translate([Y_OS, Z_OS]) ^ m3.CrossSection.square([30, 30]).translate([-KL_T - luz, Z_OS - 15])
    return k.extrude(x1 - x0).rotate([90, 0, 90]).translate([x0, 0, 0])   # przekrój (y, z) → wzdłuż x


def kaseta():
    zb = -T
    k = pudlo(-T, 0, -WARGA, GLEB + T, zb, GORA)                         # ścianka lewa
    k += pudlo(KOM_W, X_SC, -WARGA, GLEB + T, zb, GORA)                   # ścianka prawa komory
    k += pudlo(-T, X_SC, GLEB, GLEB + T, zb, GORA)                        # tył
    prz = m3.CrossSection([[(0, zb), (GLEB, zb), (GLEB, dno_z(GLEB)), (0, dno_z(0))]])
    k += prz.extrude(KOM_W).rotate([90, 0, 90])                           # dno komory (pochyłe)
    k += pudlo(-T, X_SC, 0, GLEB, SUFIT, GORA)                            # sufit
    # podstawa serwa: płyta przy dnie, przegroda z oknem i uszami, ścianka za serwem; od dźwigni do przodu otwarte
    yp0, yp1 = Y_OS - SG_WAL - 6.5, GLEB + T
    k += pudlo(X_SC - 0.01, X_KONIEC + T, yp0, yp1, zb, 0)
    p = pudlo(X_UCHA - T, X_UCHA, yp0, yp1, 0 - 0.01, Z_OS + SG_W / 2 + 4)
    p -= pudlo(X_UCHA - T - 1, X_UCHA + 1, Y_OS - SG_WAL - 0.3, Y_OS + SG_L - SG_WAL + 0.3, -0.5, Z_OS + SG_W / 2 + 0.3)
    for s in (-1, 1):
        p -= walec_x(Y_SC + s * SG_UCHO, Z_OS, 1.0, X_UCHA - T - 1, X_UCHA + 1, 24)
    k += p
    k += pudlo(X_KONIEC, X_KONIEC + T, yp0, yp1, 0 - 0.01, Z_OS + SG_W / 2 + 4)
    # uszy M3: 2 z lewej, 2 otwory w podstawie serwa za korpusem
    for y0 in (8.0, 30.0):
        u = pudlo(-T - 10, -T, y0, y0 + 9, zb, zb + 3)
        u -= m3.Manifold.cylinder(5, 1.7, 1.7, 32).translate([-T - 5, y0 + 4.5, zb - 1])
        k += u
    for x in (X_SC + 6, X_KONIEC - 5):
        k -= m3.Manifold.cylinder(5, 1.7, 1.7, 32).translate([x, 34, zb - 1])
    # oś: filament w lewej ściance, wał D w prawej (okrągły otwór)
    k -= walec_x(Y_OS, Z_OS, PIN_D / 2, -T - 1, 1, 24)
    k -= walec_x(Y_OS, Z_OS, WAL_R + 0.25, KOM_W - 1, X_SC + 1)
    return k


def klapka():
    x0, x1 = LUZ_B, KOM_W - LUZ_B
    k = pudlo(x0, x1, -KL_T, 0, Z_OS, GORA)
    k += walec_x(Y_OS, Z_OS, D_OS, x0, x1)                                # zaokrąglony dół wokół osi
    k -= walec_x(Y_OS, Z_OS, PIN_D / 2, x0 - 0.01, x0 + PIN_GL, 24)       # lewa oś (filament)
    k += wal_d(x1 - 0.5, DZ_X1 - ORCZ_T - 0.4)                            # wał D przez prawą ściankę w dźwignię
    return k


def dzwignia():
    pr = m3.CrossSection.hull(m3.CrossSection.circle(6.0, SEG).translate([Y_OS, Z_OS])
                              + m3.CrossSection.circle(4.0, SEG).translate([Y_OS, Z_OS + ORCZ_R]))
    d = pr.extrude(DZ_T).rotate([90, 0, 90]).translate([DZ_X0, 0, 0])
    d -= wal_d(DZ_X0 - 0.01, DZ_X1 - ORCZ_T - 0.2, luz=0.15)              # otwór D (ślepy, od strony ścianki)
    # zagłębienie na orczyk jednoramienny (ramię w górę = wzdłuż klapki), piasta nad osią
    o = m3.CrossSection.circle(3.75 + 0.25, 40) + m3.CrossSection.square([ORCZ_W + 0.4, ORCZ_R - 2.6]).translate([-(ORCZ_W + 0.4) / 2, 0]) \
        + m3.CrossSection.circle(ORCZ_W / 2 + 0.2, 32).translate([0, ORCZ_R - ORCZ_W / 2])
    d -= o.extrude(ORCZ_T + 0.01).rotate([90, 0, 90]).translate([DZ_X1 - ORCZ_T, Y_OS, Z_OS])
    for zz in (9.0, 14.0):                                                # wkręty M2 przez otwory orczyka
        d -= walec_x(Y_OS, Z_OS + zz, 0.8, DZ_X0 + 0.8, DZ_X1 + 0.1, 16)
    return d


def obrot(m, kat):                           # kąt > 0 = klapka opada na zewnątrz (−y)
    return m.translate([0, -Y_OS, -Z_OS]).rotate([kat, 0, 0]).translate([0, Y_OS, Z_OS])


def serwo():
    s = pudlo(X_LICO, X_LICO + SG_H, Y_OS - SG_WAL, Y_OS + SG_L - SG_WAL, Z_OS - SG_W / 2, Z_OS + SG_W / 2)
    s += pudlo(X_UCHA, X_UCHA + 2.5, Y_SC - SG_UCHA_L / 2, Y_SC + SG_UCHA_L / 2, Z_OS - SG_W / 2, Z_OS + SG_W / 2)
    s += walec_x(Y_OS, Z_OS, 2.4, DZ_X1 + 0.2, X_LICO)                   # wałek z piastą orczyka
    return s


def orczyk(kat=0):
    o = m3.CrossSection.circle(3.75, 40) + m3.CrossSection.square([ORCZ_W, ORCZ_R - 2.9]).translate([-ORCZ_W / 2, 0]) \
        + m3.CrossSection.circle(ORCZ_W / 2, 32).translate([0, ORCZ_R - ORCZ_W / 2])
    return obrot(o.extrude(ORCZ_T).rotate([90, 0, 90]).translate([DZ_X1 - ORCZ_T + 0.1, Y_OS, Z_OS]), kat)


def kapsula():
    yc = KAP_R + 0.3
    zc = dno_z(yc) + KAP_R / math.cos(math.radians(SPAD)) + 0.05
    return walec_x(yc, zc, KAP_R, KOM_W / 2 - KAP_L / 2, KOM_W / 2 + KAP_L / 2)


def podglad(plik, sceny):
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    fig = plt.figure(figsize=(15, 7.5), facecolor='#120f0b')
    for i, (tytul, czesci, el, az) in enumerate(sceny):
        ax = fig.add_subplot(1, len(sceny), i + 1, projection='3d', facecolor='#120f0b'); ax.set_axis_off()
        T_all, C_all = [], []                     # jedna kolekcja = wspólne sortowanie głębi wszystkich brył
        for m, kol in czesci:
            me = m.to_mesh(); v = np.asarray(me.vert_properties)[:, :3]; f = np.asarray(me.tri_verts); tri = v[f]
            n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-9
            sw = np.clip(0.35 + 0.65 * (n @ np.array([0.35, -0.6, 0.7])), 0.15, 1); c = np.array(matplotlib.colors.to_rgb(kol))
            T_all.append(tri); C_all.append(c * sw[:, None])
        ax.add_collection3d(Poly3DCollection(np.concatenate(T_all), facecolors=np.concatenate(C_all), linewidths=0))
        ax.set_xlim(-15, 115); ax.set_ylim(-65, 65); ax.set_zlim(-20, 60); ax.set_box_aspect((130, 130, 80)); ax.view_init(el, az)
        ax.set_title(tytul, color='#c9a24a', fontsize=11)
    fig.suptitle('kaseta kapsuły v2: SG90 na osi klapki — po zegarach otwiera ją do 95°, kapsuła się wytacza, klapka wraca',
                 color='#c9a24a', fontsize=11)
    plt.tight_layout(); fig.savefig(plik, dpi=90, facecolor=fig.get_facecolor()); plt.close(fig)


if __name__ == '__main__':
    tu = os.path.dirname(os.path.abspath(__file__))
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(tu, 'stl', 'klapka')
    os.makedirs(out, exist_ok=True)
    for f in os.listdir(out):
        if f.endswith('.stl'): os.remove(os.path.join(out, f))
    K, KL, DZ = kaseta(), klapka(), dzwignia()
    for n, m in (('kaseta', K), ('klapka', KL), ('dzwignia', DZ)): raport(n, m)
    zapisz(K.rotate([-90, 0, 0]), os.path.join(out, 'kaseta.stl'))       # tylna ścianka na stół
    zapisz(KL.rotate([90, 0, 0]), os.path.join(out, 'klapka.stl'))       # zewnętrzna strona (i spłaszczenie wału) na stół
    zapisz(DZ.rotate([0, -90, 0]), os.path.join(out, 'dzwignia.stl'))    # płasko
    S, KAP = serwo(), kapsula()
    v = lambda a: round(a.volume(), 3)
    bb = K.bounding_box()
    print(f'kaseta {bb[3]-bb[0]:.1f} × {bb[4]-bb[1]:.1f} × {bb[5]-bb[2]:.1f} mm | dno przy klapce z {F0:.1f}, z tyłu {dno_z(GLEB):.1f} | '
          f'kapsuła góra z {KAP.bounding_box()[5]:.1f}, sufit {SUFIT}')
    print('kolizje mm³ — kapsuła/kaseta:', v(KAP ^ K), '| kapsuła/klapka:', v(KAP ^ KL), '| klapka/kaseta:', v(KL ^ K),
          '| dźwignia/kaseta:', v(DZ ^ K), '| dźwignia/klapka (wał w otworze):', v(DZ ^ KL), '| serwo/kaseta:', v(S ^ K), '| serwo/dźwignia:', v(S ^ DZ))
    ruch = range(5, int(KAT_OTW) + 1, 5)
    print(f'obrót 5…{KAT_OTW:.0f}°: max kolizja klapka+dźwignia z kasetą', max(v(obrot(KL + DZ, a) ^ K) for a in ruch),
          '| z serwem', max(v(obrot(KL + DZ, a) ^ S) for a in ruch))
    kp = obrot(pudlo(LUZ_B, KOM_W - LUZ_B, -0.01, 0, Z_OS, GORA), 90).bounding_box()
    print(f'klapka przy 90°: wewnętrzna strona na z {kp[5]:.2f} (dno {F0:.2f}); przy {KAT_OTW:.0f}° koniec klapki '
          f'{(GORA - Z_OS) * math.sin(math.radians(KAT_OTW - 90)):.1f} mm niżej — rampa w dół')
    KAPo = walec_x(-28, F0 + KAP_R - 1.5, KAP_R, KOM_W / 2 - KAP_L / 2, KOM_W / 2 + KAP_L / 2)
    bez_sufitu = K - pudlo(-T - 1, X_SC + 1, 0, GLEB, SUFIT - 0.01, GORA + 1)
    podglad(os.path.join(tu, 'podglad', 'klapka_kapsuly.png'), [
        ('zamknięta: serwo trzyma klapkę (bez sufitu)', [(bez_sufitu, '#6b5a44'), (KL, '#8a6b45'), (DZ, '#c0392b'),
                                                         (S, '#2b6cb0'), (orczyk(0), '#e8e4dc'), (KAP, '#e0b100')], 50, -115),
        (f'po zegarach: klapka {KAT_OTW:.0f}°, kapsuła się wytacza; potem klapka wraca', [(K, '#6b5a44'), (obrot(KL, KAT_OTW), '#8a6b45'),
                                                         (obrot(DZ, KAT_OTW), '#c0392b'), (S, '#2b6cb0'), (orczyk(KAT_OTW), '#e8e4dc'), (KAPo, '#e0b100')], 28, -65)])
    print('ok')
