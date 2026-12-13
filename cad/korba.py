# REBIRTH — korba zegara (krok „Zegary, które kłamią”), JEDNOCZĘŚCIOWA (zmiana autora 2026-12-03 po wydruku próbnym):
# ramię + nieruchomy uchwyt + KWADRATOWY CZOP od tyłu. Czop wchodzi w gniazdo w boku wieży (z wieży nic nie wystaje),
# gniazdo jest osobnym klockiem jak nakrętka śruby wieży (cad/antena_test.py) — wkleja się go w ścianę wieży na oś mechanizmu.
# Korba mieści się w schowku figurki Dr Dooma (po zmianie zakrętki 2026-12-03) — sprawdza: python cad/korba.py --schowek
#
#  - czop: kwadrat CZOP × CZOP mm, długość CZOP_L, fazka na końcu, w czole magnes 3×2 (drugi na dnie gniazda);
#  - gniazdo: kwadrat CZOP + 2 × LUZ, głębokość CZOP_L + 0,5, fazka wejścia, kieszeń na magnes 3×2 na dnie;
#  - uchwyt: walec z zaokrągleniem, przyklejony na stałe do ramienia (bez osi).
#
# Uruchom: python cad/korba.py [folder]   → korba.stl (domyślnie cad/stl/korba)
# Wymaga: pip install manifold3d trimesh
import os, sys
import numpy as np, manifold3d as m3

SEG = 96
L = float(os.environ.get("KORBA_L", 17.0))   # promień korby: oś czopa → oś uchwytu
T = 4.0                  # grubość ramienia
R_PIASTA, R_KONIEC = 4.5, 4.0
H_PIASTA = 1.5           # dystans od ściany wieży (ramię nie trze o ścianę)
CZOP, CZOP_L = 6.0, 7.0  # kwadratowy czop 6 × 6 × 7 mm
FAZ = 0.6
LUZ = 0.3                # luz czopa w gnieździe (na stronę); 2026-12-03 po teście +0,1 (było 0,2) — korba bez zmian
MAGNES = (3.2, 2.1)      # kieszeń na magnes 3×2
R_UCHW, H_UCHW = 4.0, 10.0
GNIAZDO = (16.0, 16.0)   # klocek gniazda: bok × wysokość
SPLASZCZ = 3.4           # płaski bok ramienia i uchwytu (3,4 mm od osi) — do druku na boku


def walec(r, h, r2=None, seg=SEG):
    return m3.Manifold.cylinder(h, r, r if r2 is None else r2, seg)


def kwadrat(a):
    return m3.CrossSection.square([a, a], True)


def korba():
    # układ: z = 0 przód ramienia (strona gracza) … z = T tył; czop od tyłu w +z, uchwyt od przodu w −z
    a = (m3.CrossSection.circle(R_PIASTA, SEG) + m3.CrossSection.circle(R_KONIEC, SEG).translate([L, 0])).hull().extrude(T)
    a += walec(R_PIASTA, H_PIASTA).translate([0, 0, T])
    z0 = T + H_PIASTA
    c = kwadrat(CZOP)
    a += c.extrude(CZOP_L - FAZ + 0.01).translate([0, 0, z0 - 0.01])
    a += c.extrude(FAZ, scale_top=[(CZOP - 2 * FAZ) / CZOP] * 2).translate([0, 0, z0 + CZOP_L - FAZ])
    a -= walec(MAGNES[0] / 2, MAGNES[1] + 0.01).translate([0, 0, z0 + CZOP_L - MAGNES[1]])
    # uchwyt: walec od przodu, zaokrąglony koniec, przejście (fillet) przy ramieniu
    u = walec(R_UCHW, H_UCHW - 1.2).translate([0, 0, -H_UCHW + 1.2]) + walec(R_UCHW - 1.2, 1.2, R_UCHW).translate([0, 0, -H_UCHW])
    u += walec(R_UCHW + 1.0, 1.0, R_UCHW).translate([0, 0, -1.0])
    k = a + u.translate([L, 0, 0])
    # płaski bok (y = −SPLASZCZ) — na nim korba leży przy druku, bez podpór
    return k ^ m3.Manifold.cube([200, 200, 200], True).translate([0, 100 - SPLASZCZ, 0])


def gniazdo():
    b, h = GNIAZDO
    g = m3.Manifold.cube([b, b, h], True).translate([0, 0, h / 2])
    k = CZOP + 2 * LUZ
    g -= kwadrat(k).extrude(CZOP_L + 0.5 + 0.01).translate([0, 0, h - CZOP_L - 0.5])
    g -= kwadrat(k + 2 * FAZ).extrude(FAZ + 0.01, scale_top=[k / (k + 2 * FAZ)] * 2).rotate([180, 0, 0]).translate([0, 0, h + 0.01])
    g -= walec(MAGNES[0] / 2, MAGNES[1] + 0.01).translate([0, 0, h - CZOP_L - 0.5 - MAGNES[1]])
    return g


def schowek():
    # wnętrze schowka figurki Dooma po zmianie zakrętki (cad/doom_schowek.py, 2026-12-03), z = 0 spód cokołu:
    # kubeczek zakrętki Ø31,6 (dno 2,4 … 3,8), dalej gwint figurki (wewn. Ø36,4) do 8, komora Ø35 do 13, stożek do Ø25,4 na 17,8
    return (walec(15.8, 1.4).translate([0, 0, 2.4]) + walec(18.2, 4.2).translate([0, 0, 3.8])
            + walec(17.5, 5.0).translate([0, 0, 8.0]) + walec(17.5, 4.8, 12.7).translate([0, 0, 13.0]))


def sprawdz_schowek(k):
    S = schowek()
    for tilt in (90, 75, 60):
        for yaw in range(0, 180, 10):
            K = k.rotate([tilt, 0, 0]).rotate([0, 0, yaw]); bb = K.bounding_box()
            K = K.translate([-(bb[0] + bb[3]) / 2, -(bb[1] + bb[4]) / 2, -bb[2]])
            for dx in np.arange(-3, 3.1, 1.0):
                for dy in np.arange(-3, 3.1, 1.0):
                    for z in np.arange(2.4, 8.1, 0.5):
                        P = K.translate([dx, dy, z])
                        if (P - S).volume() < 1e-3:
                            return tilt, yaw, dx, dy, z
    return None


def zapisz(obj, plik):
    import trimesh
    me = obj.to_mesh(); v = np.asarray(me.vert_properties)[:, :3]; f = np.asarray(me.tri_verts)
    t = trimesh.Trimesh(v - [0, 0, v[:, 2].min()], f, process=False); t.export(plik)
    return t


if __name__ == '__main__' and '--schowek' in sys.argv:
    r = sprawdz_schowek(korba())
    print('MIESCI SIE: pochylenie %d st., obrot %d st., przesuniecie %.1f / %.1f mm, spod na z = %.1f mm' % r if r else 'NIE MIESCI SIE')
    sys.exit(0)

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stl', 'korba')
    os.makedirs(out, exist_ok=True)
    k = korba()
    # druk NA BOKU: płaski bok (y = −SPLASZCZ) na stole, czop i uchwyt leżą poziomo — bez podpór
    kp = k.rotate([90, 0, 0])
    for nazwa, obj in [('korba', kp)]:   # klocek gniazda wycofany 2026-12-13 (korba_enkoder.py) — gniazdo() zostaje do kontroli niżej
        t = zapisz(obj, os.path.join(out, nazwa + '.stl'))
        print(nazwa, 'szczelny' if t.is_watertight else 'NIESZCZELNY', 'wymiary', np.round(t.extents, 1), 'genus', obj.genus())
    # kontrola: czop w gnieździe (gniazdo od ściany: wejście na górze klocka)
    b, h = GNIAZDO
    kz = k.translate([0, 0, -(T + H_PIASTA)])                 # tył ramienia (dystans) na z = 0
    gz = gniazdo().rotate([180, 0, 0]).translate([0, 0, h])   # wejście gniazda na z = 0, klocek w +z
    print('czop w gniezdzie: kolizja', round((kz ^ gz).volume(), 3), 'mm3')
