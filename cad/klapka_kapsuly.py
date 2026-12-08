# REBIRTH — kaseta kapsuły w schowku z trybami: klapka na serwie SG90 (decyzja autora 2026-12-08).
# Kapsuła z próbką (Ø34 × 56,5, cad/kapsula.py) leży w korytku osią w poprzek, dno opada 5° ku klapce, więc kapsuła
# stale opiera się o zamkniętą klapkę. Klapka działa jak zwodzony most: oś na dole (2 kawałki filamentu Ø1,75 przez
# boczne ścianki), zaczep na górze. Ramię orczyka SG90 (zwykły orczyk jednoramienny, bez drukowania) stoi pionowo
# w szczelinie zaczepu = zasuwa. Po zegarach (cmd/zegary) serwo obraca ramię o 90° na bok, klapka pod ciężarem
# kapsuły opada na zewnątrz, a jej wewnętrzna strona staje się równo z dnem: kapsuła wytacza się po niej na stół.
# Reset: mistrz gry wkłada kapsułę, podnosi klapkę, serwo wraca ramieniem do szczeliny.
#
# Układ (mm): x — szerokość (komora kapsuły 0…62, za ścianką działową wnęka serwa), y — w głąb (0 = wewnętrzna strona
# klapki), z — w górę (spód kasety −2,4). Serwo leży we wnęce wałkiem do klapki, wisi uszami na przegrodzie.
#
# Części (cad/stl/klapka/):
#   kaseta.stl  — korytko + wnęka serwa (od góry otwarta: tędy wkłada się serwo, wychodzi kabel i obraca się zaczep),
#                 4 uszy na wkręty M3; druk na tylnej ściance (otwór klapki do góry), bez podpór
#   klapka.stl  — klapka 4,2 mm z zaczepem; druk na zewnętrznej stronie, zaczep do góry
#
# Uruchom: python cad/klapka_kapsuly.py [folder]   (domyślnie cad/stl/klapka) + podgląd cad/podglad/klapka_kapsuly.png
import os, sys, math
import numpy as np, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bateria import zapisz, raport

SEG = 64
T = 2.4                          # ścianki
# --- kapsuła ---
KAP_R, KAP_L = 17.0, 56.5
# --- komora ---
KOM_W = 62.0                     # wnętrze komory (kapsuła 56,5 + luz)
GLEB = 42.0                      # wnętrze w głąb (komora i wnęka serwa)
SPAD = 5.0                       # spadek dna ku klapce [°]
# --- oś klapki: 2,1 mm przed wewnętrzną stroną klapki, dno przy klapce równo z jej wewnętrzną stroną po otwarciu ---
D_OS = 2.1                       # oś → wewnętrzna strona klapki (= promień zaokrąglenia dołu klapki)
Z_OS = 0.5                       # wysokość osi
F0 = Z_OS + D_OS                 # wierzch dna przy klapce (2,6)
SUFIT = 39.5                     # spód sufitu
PIN_D = 1.95                     # otwór na filament Ø1,75 (oś klapki)
PIN_GL = 10.0                    # ile oś wchodzi w klapkę z każdej strony
KL_T = 2 * D_OS                  # grubość klapki 4,2
LUZ_B = 0.3                      # luz klapki z boków
# --- wnęka serwa ---
XB0 = KOM_W + T                  # początek wnęki (za ścianką działową)
SG_L, SG_W = 22.5, 11.8          # korpus SG90
SG_WAL = 5.9                     # oś wałka 5,9 mm od końca korpusu
SG_UCHO = 13.75                  # otwory uszu ±13,75 od środka korpusu
SG_UCHA_L = 32.2                 # rozstaw uszu (całość)
SG_LICO_UCHO = 4.3               # lico (strona wałka) → spód uszu   (jak w cad/beben.py)
SG_LICO_ORCZYK = 4.5             # lico → spód orczyka
ORCZ_R, ORCZ_W, ORCZ_T = 17.5, 5.8, 1.8   # ramię orczyka: zasięg od osi, szerokość, grubość
Y_LICO = 13.0                    # lico serwa (od klapki)
Y_PRZEGR = Y_LICO + SG_LICO_UCHO # tylna strona przegrody (na niej leżą uszy)
X_S = XB0 + SG_W / 2 + 1.1       # oś wałka
Z_S = 15.5                       # oś wałka
XB1 = X_S + ORCZ_R + 2.0         # koniec wnęki (ramię po zwolnieniu leży poziomo w +x)
SZER = XB1 + T                   # x zewnętrznej ścianki
# --- zaczep na klapce (ramię orczyka w szczelinie) ---
Y_ORCZ0 = Y_LICO - SG_LICO_ORCZYK - ORCZ_T          # ramię orczyka y 6,7 … 8,5
ZAC_X = (X_S - 5.0, X_S + 5.0)
ZAC_Y = Y_ORCZ0 - 1.0 + 0.0, Y_LICO - SG_LICO_ORCZYK + 1.0   # szczelina y 5,7 … 9,5
ZAC_Z = (Z_S + ORCZ_R - 9.5, Z_S + ORCZ_R + 5.5)              # zaczep z 23,5 … 38,5
SZCZ_Z1 = Z_S + ORCZ_R + 1.5                                  # szczelina do 34,5 (nad nią mostek)
ZAC_TYL = 13.5                   # zaczep sięga w głąb do 13,5 (przegroda od 14,9)


def pudlo(x0, x1, y0, y1, z0, z1):
    return m3.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def walec_x(y, z, r, x0, x1, seg=SEG):      # walec wzdłuż osi x
    return m3.Manifold.cylinder(x1 - x0, r, r, seg).rotate([0, 90, 0]).translate([x0, y, z])


def dno_z(y):
    return F0 + y * math.tan(math.radians(SPAD))


def kaseta(sufit=True):
    zb = -T
    k = pudlo(-T, 0, -5.0, GLEB + T, zb, SUFIT + T)                       # ścianka lewa (z wargą przed klapką)
    k += pudlo(SZER - T, SZER, -5.0, GLEB + T, zb, SUFIT + T)             # ścianka prawa
    k += pudlo(-T, SZER, GLEB, GLEB + T, zb, SUFIT + T)                   # tył
    k += pudlo(KOM_W, XB0, 0, GLEB, zb, SUFIT + T)                        # ścianka działowa
    # dno komory: przekrój w płaszczyźnie y–z wyciągnięty wzdłuż x
    prz = m3.CrossSection([[(0, zb), (GLEB, zb), (GLEB, dno_z(GLEB)), (0, dno_z(0))]])
    k += prz.extrude(KOM_W).rotate([90, 0, 90]).translate([0, 0, 0])
    k += pudlo(XB0, XB1, 0, GLEB, zb, F0)                                 # dno wnęki
    if sufit:
        k += pudlo(-T, XB0, 0, GLEB, SUFIT, SUFIT + T)                    # sufit nad komorą
    # przegroda z oknem na korpus serwa i 2 otworami uszu
    p = pudlo(XB0, XB1, Y_PRZEGR - T, Y_PRZEGR, F0 - 0.01, SUFIT + 0.01)
    zk0, zk1 = Z_S - SG_WAL - 0.3, Z_S + SG_L - SG_WAL + 0.3
    p -= pudlo(X_S - SG_W / 2 - 0.3, X_S + SG_W / 2 + 0.3, Y_PRZEGR - T - 1, Y_PRZEGR + 1, zk0, zk1)
    zc = Z_S + SG_L / 2 - SG_WAL
    for s in (-1, 1):
        p -= walec_x(0, 0, 1.0, -3, 3).rotate([0, 0, 90]).translate([X_S, Y_PRZEGR - T / 2, zc + s * SG_UCHO])
    k += p
    # uszy na wkręty M3 przy dnie
    for x0, x1 in ((-T - 10, -T), (SZER, SZER + 10)):
        for y0 in (8.0, 30.0):
            u = pudlo(x0, x1, y0, y0 + 9, zb, zb + 3)
            u -= m3.Manifold.cylinder(5, 1.7, 1.7, 32).translate([(x0 + x1) / 2, y0 + 4.5, zb - 1])
            k += u
    # oś klapki: otwory na filament w obu bocznych ściankach
    k -= walec_x(-D_OS, Z_OS, PIN_D / 2, -T - 1, SZER + 1, 24)
    return k


def klapka(zaczep=True):
    x0, x1 = LUZ_B, XB1 - LUZ_B
    k = pudlo(x0, x1, -KL_T, 0, Z_OS, SUFIT + T)
    k += walec_x(-D_OS, Z_OS, D_OS, x0, x1)                               # zaokrąglony dół wokół osi
    for xa, xb in ((x0 - 0.01, x0 + PIN_GL), (x1 - PIN_GL, x1 + 0.01)):
        k -= walec_x(-D_OS, Z_OS, PIN_D / 2, xa, xb, 24)
    # zaczep: blok z szczeliną na ramię orczyka, szczelina otwarta od dołu i w stronę +x (tędy ramię wychodzi)
    z = pudlo(ZAC_X[0], ZAC_X[1], -0.01, ZAC_TYL, ZAC_Z[0], ZAC_Z[1])
    z -= pudlo(X_S - ORCZ_W / 2 - 1.0, ZAC_X[1] + 1, ZAC_Y[0], ZAC_Y[1], ZAC_Z[0] - 1, SZCZ_Z1)
    return k + z if zaczep else k


def obrot_klapki(m, kat):                    # kąt > 0 = klapka opada na zewnątrz (−y)
    return m.translate([0, D_OS, -Z_OS]).rotate([kat, 0, 0]).translate([0, -D_OS, Z_OS])


def serwo(kat=0):
    # korpus + uszy + orczyk; kat = 0: ramię pionowo w górę (zasuwa), 90: ramię poziomo w +x (zwolnione)
    zc = Z_S + SG_L / 2 - SG_WAL
    s = pudlo(X_S - SG_W / 2, X_S + SG_W / 2, Y_LICO, Y_LICO + 22.7, Z_S - SG_WAL, Z_S + SG_L - SG_WAL)
    s += pudlo(X_S - SG_W / 2, X_S + SG_W / 2, Y_PRZEGR, Y_PRZEGR + 2.5, zc - SG_UCHA_L / 2, zc + SG_UCHA_L / 2)
    s += m3.Manifold.cylinder(Y_LICO - (Y_LICO - SG_LICO_ORCZYK), 2.4, 2.4, 32).rotate([-90, 0, 0]).translate([X_S, Y_LICO - SG_LICO_ORCZYK, Z_S])
    o = m3.CrossSection.circle(3.75, 40) + m3.CrossSection.square([ORCZ_W, ORCZ_R - 2.9]).translate([-ORCZ_W / 2, 0]) \
        + m3.CrossSection.circle(ORCZ_W / 2, 32).translate([0, ORCZ_R - ORCZ_W / 2])
    o = o.rotate(-kat)                                                      # w płaszczyźnie x–z (y = grubość)
    orcz = o.extrude(ORCZ_T).rotate([90, 0, 0]).translate([X_S, Y_ORCZ0 + ORCZ_T, Z_S])
    return s, orcz


def kapsula(y_srodek=None):
    yc = KAP_R + 0.3 if y_srodek is None else y_srodek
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
        ax.set_xlim(-15, 105); ax.set_ylim(-45, 75); ax.set_zlim(-20, 60); ax.set_box_aspect((120, 120, 80)); ax.view_init(el, az)
        ax.set_title(tytul, color='#c9a24a', fontsize=11)
    fig.suptitle('kaseta kapsuły: SG90 we wnęce, ramię orczyka = zasuwa w zaczepie klapki; po zegarach klapka opada i kapsuła się wytacza',
                 color='#c9a24a', fontsize=11)
    plt.tight_layout(); fig.savefig(plik, dpi=90, facecolor=fig.get_facecolor()); plt.close(fig)


if __name__ == '__main__':
    tu = os.path.dirname(os.path.abspath(__file__))
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(tu, 'stl', 'klapka')
    os.makedirs(out, exist_ok=True)
    K, KL = kaseta(), klapka()
    raport('kaseta', K); raport('klapka', KL)
    # druk: kaseta na tylnej ściance (y = GLEB + T na stół), klapka na zewnętrznej stronie (y = −KL_T na stół)
    zapisz(K.rotate([-90, 0, 0]), os.path.join(out, 'kaseta.stl'))
    zapisz(KL.rotate([90, 0, 0]), os.path.join(out, 'klapka.stl'))
    S, O0 = serwo(0); _, O90 = serwo(90); KAP = kapsula()
    v = lambda a: round(a.volume(), 3)
    print(f'kaseta {SZER + T + 20:.1f} (z uszami) × {GLEB + T + 5:.1f} × {SUFIT + 2 * T:.1f} mm | dno przy klapce z {F0:.1f}, z tyłu {dno_z(GLEB):.1f} '
          f'| kapsuła góra z {kapsula().bounding_box()[5]:.1f} (sufit {SUFIT})')
    print('kolizje mm³ — kapsuła/kaseta:', v(KAP ^ K), '| kapsuła/klapka:', v(KAP ^ KL), '| klapka/kaseta:', v(KL ^ K),
          '| serwo/kaseta:', v(S ^ K), '| orczyk zasuwa/klapka:', v(O0 ^ KL), '| orczyk zwolniony/klapka:', v(O90 ^ KL),
          '| orczyk/kaseta (0°, 90°):', v(O0 ^ K), v(O90 ^ K))
    # zasuwa trzyma: klapka uchylona o 2° wchodzi na ramię; zwolniona: obrót bez kolizji z kasetą i orczykiem
    print('zasuwa: klapka uchylona 2° na ramię orczyka mm³:', v(obrot_klapki(KL, 2) ^ O0),
          '| zwolniona, max kolizja przy 5…95° z kasetą / orczykiem:',
          max(v(obrot_klapki(KL, a) ^ K) for a in range(5, 96, 5)), '/', max(v(obrot_klapki(KL, a) ^ O90) for a in range(5, 96, 5)))
    k90 = obrot_klapki(klapka(False), 90).bounding_box()
    print(f'klapka otwarta 90°: wewnętrzna strona na z {k90[5]:.2f} (dno przy klapce {F0:.2f}) — kapsuła wytacza się bez progu')
    # kapsuła na otwartej klapce (podgląd)
    KAPo = walec_x(-25, F0 + KAP_R, KAP_R, KOM_W / 2 - KAP_L / 2, KOM_W / 2 + KAP_L / 2)
    Kp = kaseta(sufit=False)
    podglad(os.path.join(tu, 'podglad', 'klapka_kapsuly.png'), [
        ('zamknięta (bez sufitu): ramię w zaczepie', [(Kp, '#6b5a44'), (KL, '#8a6b45'), (S, '#2b6cb0'), (O0, '#e8e4dc'), (KAP, '#e0b100')], 55, -115),
        ('po zegarach: ramię na bok, klapka opadła', [(Kp, '#6b5a44'), (obrot_klapki(KL, 90), '#8a6b45'), (S, '#2b6cb0'), (O90, '#e8e4dc'), (KAPo, '#e0b100')], 30, -65)])
    print('ok')
