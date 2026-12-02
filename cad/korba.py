# REBIRTH — korba zegara (krok „Zegary, które kłamią”) w dwóch częściach: ramię + rączka.
# Obie części mieszczą się w schowku figurki Dr Dooma (kubeczek Ø32 + komora Ø35, patrz cad/doom_schowek.py):
# ramię leży płasko w kubeczku zakrętki (czop do góry), rączka w poprzek obok czopa (sprawdza: python cad/korba.py --schowek).
# Gracze składają korbę i WKŁADAJĄ jej czop w gniazdo w boku wieży — z wieży nic nie wystaje (zmiana autora 2026-12-02).
#
# Połączenia:
#  - ramię → wieża: CZOP D (Ø6 ze ścięciem na 5,0 mm, minus 0,15 mm luzu), długość 8 mm, fazka na końcu; w czole czopa
#    magnes 3×2 mm. W wieży: gniazdo D Ø6 / 5,0 mm, głęb. min. 8,5 mm, w czole osi mechanizmu (oś równo ze ścianą),
#    na dnie drugi magnes 3×2 (albo podkładka stalowa) — korba trzyma się sama, ale da się ją wyjąć.
#  - krótka piasta-dystans 3 mm: ramię nie trze o ścianę, a zadzior kołka rączki (wystaje ok. 1,9 mm z tyłu) ma miejsce.
#  - rączka ↔ ramię: rozcięty kołek z zadziorem wciskany w otwór Ø4,0 (klik); rączka obraca się swobodnie.
# Ramię 20 mm między osiami (korba „jak w pozytywce”): 1 obrót = 1 godzina na zegarze AR, więc kręci się kilka razy.
#
# Uruchom: python cad/korba.py [folder]   → korba_ramie.stl, korba_raczka.stl (domyślnie cad/stl/korba)
# Wymaga: pip install manifold3d trimesh
import math, os, sys
import numpy as np, manifold3d as m3

SEG = 96
L = 20.0            # rozstaw: oś korby → oś rączki
T = 4.5             # grubość ramienia
R_PIASTA, H_PIASTA = 6.0, 3.0       # piasta-dystans od strony wieży
R_KONIEC = 4.0      # zaokrąglenie końca z rączką
OS_D, OS_SCIECIE = 6.0, 5.0         # oś wieży: Ø6, ścięcie D na 5,0 mm (od krawędzi do ścięcia)
CZOP_LUZ = 0.15     # czop cieńszy o tyle od gniazda D w wieży (promieniowo i na ścięciu)
CZOP_L = 8.0        # długość czopa (gniazdo w wieży min. 8,5 mm)
MAGNES = (3.2, 2.1) # kieszeń na magnes 3×2 w czole czopa
OTW = 4.0           # otwór na kołek rączki
R_RACZKA, H_RACZKA = 4.5, 14.0      # rączka (beczułka Ø9 × 14)
KOLEK, ZADZIOR = 3.8, 4.6           # kołek Ø3,8 (obraca się w Ø4,0), zadzior Ø4,6
SZCZELINA = 1.2


def walec(r, h, r2=None, seg=SEG):
    return m3.Manifold.cylinder(h, r, r if r2 is None else r2, seg)


def ramie():
    # płaskie ramię: otoczka dwóch kół, z = 0 (przód) … T (tył); piasta od tyłu z = T … T + H_PIASTA
    plyta = m3.CrossSection.circle(R_PIASTA - 0.5, SEG) + m3.CrossSection.circle(R_KONIEC, SEG).translate([L, 0])
    a = plyta.hull().extrude(T)
    a += walec(R_PIASTA, H_PIASTA).translate([0, 0, T])
    # czop D od tyłu (wchodzi w gniazdo w wieży), z fazką na końcu i magnesem w czole
    r = OS_D / 2 - CZOP_LUZ
    plaskie = OS_SCIECIE - OS_D / 2 - CZOP_LUZ                                # ścięcie: 1,85 mm od środka
    d = m3.CrossSection.circle(r, SEG) ^ m3.CrossSection.square([2 * r, r + plaskie]).translate([-r, -r])
    z0 = T + H_PIASTA
    czop = d.extrude(CZOP_L + 0.01).translate([0, 0, z0 - 0.01])
    czop ^= walec(r + 2, CZOP_L - 0.6).translate([0, 0, z0 - 0.01]) + walec(r + 0.5, 0.61, r - 0.6).translate([0, 0, z0 + CZOP_L - 0.6])
    a += czop
    a -= walec(MAGNES[0] / 2, MAGNES[1] + 0.01).translate([0, 0, z0 + CZOP_L - MAGNES[1]])
    # otwór na kołek rączki + fazki
    a -= walec(OTW / 2, T + 0.02).translate([L, 0, -0.01])
    a -= walec(OTW / 2 + 0.5, 0.5, OTW / 2).translate([L, 0, -0.01])
    return a


def raczka():
    # beczułka (z = 0 … H_RACZKA), od spodu kołek (z < 0) przechodzący przez ramię, zadzior na końcu, rozcięty
    b = walec(R_RACZKA - 0.6, H_RACZKA / 2, R_RACZKA) + walec(R_RACZKA, H_RACZKA / 2, R_RACZKA - 0.9).translate([0, 0, H_RACZKA / 2])
    b += walec(R_RACZKA + 0.6, 1.2, R_RACZKA - 0.6)                         # kołnierz od strony ramienia
    dl = T + 0.3                                                              # 0,3 mm luzu osiowego
    b += walec(KOLEK / 2, dl + 0.3).translate([0, 0, -dl - 0.2])
    b += walec(KOLEK / 2 - 0.3, 1.6, ZADZIOR / 2).translate([0, 0, -dl - 1.6])   # zadzior: stożek (wchodzi łatwo, nie wychodzi)
    b -= m3.Manifold.cube([SZCZELINA, ZADZIOR + 1, dl + 1.6 - 0.5]).translate([-SZCZELINA / 2, -(ZADZIOR + 1) / 2, -dl - 1.6 - 0.01])
    return b


def zapisz(obj, plik):
    import trimesh
    m = obj.to_mesh(); v = np.asarray(m.vert_properties)[:, :3]; f = np.asarray(m.tri_verts)
    t = trimesh.Trimesh(v - [0, 0, v[:, 2].min()], f, process=False); t.export(plik)
    return t


def schowek():
    # wnętrze schowka figurki (cad/doom_schowek.py): kubeczek zakrętki Ø32 (dno z = 2, do 8), komora Ø35 (8–13),
    # sufit-stożek 45° do Ø25,4 na z = 17,8
    return walec(16.0, 6.0).translate([0, 0, 2.0]) + walec(17.5, 5.0).translate([0, 0, 8.0]) + walec(17.5, 4.8, 12.7).translate([0, 0, 13.0])


def sprawdz_schowek(ra, rc):
    # ramię płasko na dnie kubeczka (czop do góry), rączka leży w poprzek obok czopa; szuka ułożenia bez kolizji
    S = schowek(); naj = None
    rb = ra.bounding_box(); cx = (rb[0] + rb[3]) / 2
    for dx in np.arange(-4, 4.1, 0.5):
        A = ra.translate([-cx + dx, 0, 2.0 - rb[2]])
        if (A - S).volume() > 1e-3: continue
        for ang in range(0, 180, 15):
            for x in np.arange(-8, 14.1, 0.5):
                for z in np.arange(2.0, 9.6, 0.5):
                    B = rc.rotate([0, 90, 0]).rotate([0, 0, ang])
                    bb = B.bounding_box(); B = B.translate([x - (bb[0] + bb[3]) / 2, -(bb[1] + bb[4]) / 2, z - bb[2]])
                    if (B - S).volume() < 1e-3 and (A ^ B).volume() < 1e-3:
                        return dx, ang, x, z
    return None


if __name__ == '__main__' and '--schowek' in sys.argv:
    r = sprawdz_schowek(ramie(), raczka())
    print('MIEŚCI SIĘ: ramię przesunięte o %.1f mm, rączka obrót %d°, x = %.1f, spód na z = %.1f mm' % r if r else 'NIE MIEŚCI SIĘ')
    sys.exit(0)

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stl', 'korba')
    os.makedirs(out, exist_ok=True)
    for nazwa, obj in [('korba_ramie', ramie()), ('korba_raczka', raczka())]:
        t = zapisz(obj, os.path.join(out, nazwa + '.stl'))
        print(nazwa, 'szczelny' if t.is_watertight else 'NIESZCZELNY', 'wymiary', np.round(t.extents, 1), 'genus', obj.genus())
