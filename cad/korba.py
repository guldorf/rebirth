# REBIRTH — korba zegara (krok „Zegary, które kłamią”) w dwóch częściach: ramię + rączka.
# Obie części mieszczą się w schowku figurki Dr Dooma (kubeczek Ø32 + komora Ø35, patrz cad/doom_schowek.py):
# ramię leży płasko w kubeczku zakrętki, rączka w poprzek na nim. Gracze składają korbę i nakładają ją na oś w boku wieży.
#
# Połączenia:
#  - ramię ↔ oś wieży: gniazdo D (oś Ø6 ze ścięciem na 5,0 mm), głębokość 6 mm; od przodu magnes 6×3 mm w kieszeni,
#    a w czole osi drugi magnes (albo podkładka stalowa) — korba trzyma się sama, ale da się ją zdjąć.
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
R_PIASTA, H_PIASTA = 6.0, 5.0       # piasta od strony wieży (odsuwa ramię od ściany)
R_KONIEC = 4.0      # zaokrąglenie końca z rączką
OS_D, OS_SCIECIE = 6.0, 5.0         # oś wieży: Ø6, ścięcie D na 5,0 mm (od krawędzi do ścięcia)
LUZ = 0.2           # luz w gnieździe osi
G_GNIAZDO = 6.0     # głębokość gniazda (od tyłu piasty)
MAGNES = (6.2, 3.1) # kieszeń na magnes 6×3 od przodu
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
    # gniazdo D od tyłu
    r = OS_D / 2 + LUZ
    plaskie = OS_SCIECIE - OS_D / 2 + LUZ                                     # ścięcie: 2,0 mm od środka (+ luz)
    d = m3.CrossSection.circle(r, SEG) ^ m3.CrossSection.square([2 * r, r + plaskie]).translate([-r, -r])
    a -= d.extrude(G_GNIAZDO + 0.01).translate([0, 0, T + H_PIASTA - G_GNIAZDO])
    a -= walec(r, 0.61, r + 0.6).translate([0, 0, T + H_PIASTA - 0.6])        # fazka wejścia
    # magnes od przodu (nad gniazdem zostaje 0,4 mm ścianki)
    a -= walec(MAGNES[0] / 2, MAGNES[1] + 0.01).translate([0, 0, -0.01])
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


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stl', 'korba')
    os.makedirs(out, exist_ok=True)
    for nazwa, obj in [('korba_ramie', ramie()), ('korba_raczka', raczka())]:
        t = zapisz(obj, os.path.join(out, nazwa + '.stl'))
        print(nazwa, 'szczelny' if t.is_watertight else 'NIESZCZELNY', 'wymiary', np.round(t.extents, 1), 'genus', obj.genus())
