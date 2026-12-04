# REBIRTH — bateria z pierwiastka, WERSJA 3 (druk PIONOWY) = wersja 1 (cad/bateria_v1.py) + „ŻYŁY” (pomysł autora 2026-12-03).
# Zmiana autora 2026-12-04 (kolorowanie malowaniem w Bambu Studio nie wychodziło — napisy zostawały białe, żyły z przerwami):
#  - na dwóch bokach BEZ napisów (±y) po 3 ŻYŁY (było 5) — GRUBSZE: szer. ok. 2,2 mm, garb 0,6 mm; biegną przez całą wysokość
#    (wychodzą spod dolnej krawędzi i znikają za górną), łagodnie się wiją i splatają,
#  - DRUGI KOLOR JAKO OSOBNE CZĘŚCI zamiast malowania: napis (symbol + „+” i „−”) i żyły to osobne bryły, korpus ma na nie
#    dokładne wycięcia. Napis przechodzi PRZEZ CAŁĄ ŚCIANKĘ (1,2 mm, równo z obu stron) — w każdej warstwie pasek
#    ok. 3 ścieżek zamiast cienkiego dna wklęsłej litery, więc drukarka go nie pomija. Żyły wchodzą w ściankę na ok. 1 mm.
#    Z diodą w środku: napis z PRZEZROCZYSTEGO / jasnego filamentu świeci w kolorze filamentu.
#  - wariant jednokolorowy dalej: napis wklęsły 0,6 mm, żyły wypukłe.
# Reszta jak w v1: komora, otwory na przewody, ta sama zakrętka (v1).
#
# Uruchom: python cad/bateria_v3.py [folder] [--podglad SYM]   (domyślnie cad/stl/baterie/v3)
#   → bateria_<sym>.stl (jeden kolor), bateria_<sym>_korpus.stl + bateria_<sym>_napis.stl + bateria_<sym>_zyly.stl (kolory),
#     bateria_zakretka.stl
# W Bambu Studio: zaznacz 3 pliki jednej baterii i wczytaj NARAZ → „Wczytać jako jeden obiekt z wieloma częściami?” → Tak;
#   potem w liście obiektów każdej części (korpus / napis / żyły) przypisz filament. Bez malowania.
# Wymaga: pip install manifold3d trimesh fonttools
import math, os, sys
import numpy as np, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bateria_v1 as B

S, R, H, W = B.S, B.R, B.H, B.W
ZYLA_R, ZYLA_GL = 1.15, 0.55   # żyła: rurka r 1,15, środek 0,55 mm w ściance → garb 0,6 mm, szer. na powierzchni ok. 2 mm
ILE = 3                        # żył na boku (2026-12-04: było 5)
Z0, Z_KONIEC = -1.5, H + 1.5   # przez całą wysokość (końce obcięte równo z czołami — żyły „nie mają końca”)
GL_ZYL_W_SCIANCE = 1.0         # część „żyły” sięga w ściankę na tyle (reszta ścianki 0,2 mm — korpus zostaje szczelny)


def obwod_punkt(s, off):
    # punkt na obwodzie zaokrąglonego kwadratu (S, R); s mierzone wzdłuż obwodu od środka ściany +y w stronę +x
    h, r = S / 2, R
    a = 2 * (h - r); P = 4 * a + 2 * math.pi * r
    s = (s % P) + a / 2
    cx = [(h - r, h - r), (h - r, -(h - r)), (-(h - r), -(h - r)), (-(h - r), h - r)]
    for k in range(4):
        if s <= a:
            p, n = [((-(h - r) + s, h), (0, 1)), ((h, (h - r) - s), (1, 0)), (((h - r) - s, -h), (0, -1)), ((-h, -(h - r) + s), (-1, 0))][k]
            return (p[0] + n[0] * off, p[1] + n[1] * off)
        s -= a
        if s <= math.pi * r / 2 or k == 3:
            an = [math.pi / 2, 0, -math.pi / 2, math.pi][k] - s / r
            c = cx[k]
            return (c[0] + (r + off) * math.cos(an), c[1] + (r + off) * math.sin(an))
        s -= math.pi * r / 2


def obwod_dl():
    return 4 * (S - 2 * R) + 2 * math.pi * R


def rura(pts, r, seg=14):
    kule = [m3.Manifold.sphere(r, seg).translate(list(p)) for p in pts]
    return m3.Manifold.batch_boolean([m3.Manifold.batch_hull([kule[i], kule[i + 1]]) for i in range(len(kule) - 1)], m3.OpType.Add)


def zyla(u0, faza, lam, amp, strona):
    # ścieżka (s, z) na boku: u0 = położenie, falowanie amp/lam — przez całą wysokość, bez końca
    pts, n = [], 160
    for i in range(n + 1):
        p = i / n; z = Z0 + (Z_KONIEC - Z0) * p
        u = u0 * (1 - 0.25 * math.sin(math.pi * p)) + amp * math.sin(2 * math.pi * (z - Z0) / lam + faza)
        pts.append((u, z))
    s_mid = 0.0 if strona > 0 else obwod_dl() / 2
    return [(*obwod_punkt(s_mid + u, -ZYLA_GL), z) for u, z in pts]


def zyly_rury():
    # 3 żyły na boku +y i 3 na −y (inne fazy, żeby boki nie były identyczne); szersze rozstawienie i większe fale niż przy 5
    wynik = []
    for strona in (1, -1):
        for i in range(ILE):
            u0 = (i - (ILE - 1) / 2) * 2.6
            faza = i * 2.3 + (1.1 if strona < 0 else 0.0)
            lam = 22.0 + 4.0 * ((i * 2) % 3) / 2
            amp = 1.7 + 0.3 * (i % 2)
            wynik.append(rura(zyla(u0, faza, lam, amp, strona), ZYLA_R))
    return m3.Manifold.batch_boolean(wynik, m3.OpType.Add)


def korpus_gladki():
    # B.korpus bez napisów: zaokrąglony kwadrat z fazką u góry, wypustka „+”, komora ze skośnym dachem, otwór na przewody
    k = B.pryzmat_fazka(S, R, H, B.FAZ, dol=False, gora=True)
    k += B.walec(B.WYP_D / 2, B.WYP_H + 0.01, seg=48).translate([0, 0, H - 0.01])
    k -= komora()
    k -= B.walec(B.OTW / 2, 10, seg=32).translate([0, 0, H - 8])
    return k


def komora():
    a = S - 2 * W
    z_skos = H - B.DACH - 5.0
    kom = B.kwadrat(a, R - W).extrude(z_skos + 0.01).translate([0, 0, -0.01])
    kom += m3.Manifold.hull(B.kwadrat(a, R - W).extrude(0.01).translate([0, 0, z_skos]) + m3.CrossSection.square([3, 3], True).extrude(0.01).translate([0, 0, H - B.DACH]))
    return kom


def napisy(sym, gl):
    # symbol na środku, „+” przy wypustce, „−” przy zakrętce — na obu bokach ±x (jak v1), wcięte na głębokość gl
    kreska = m3.CrossSection.square([6, 1.4], True)
    t = []
    for strona in (1, -1):
        t.append(B.na_scianke(B.napis(sym, B.NAPIS_H, B.NAPIS_MAXL), gl, strona, H / 2))
        t.append(B.na_scianke(kreska + kreska.rotate(90), gl, strona, H - 6))
        t.append(B.na_scianke(kreska, gl, strona, 6))
    return m3.Manifold.batch_boolean(t, m3.OpType.Add)


_ZYLY = None
def zyly_obszar():
    # cała bryła żył: garb na zewnątrz + część w ściance (do GL_ZYL_W_SCIANCE), obcięta równo z dołem i z górnym czołem
    global _ZYLY
    if _ZYLY is None:
        g = ZYLA_R - ZYLA_GL
        obrys = B.pryzmat_fazka(S + 2 * g, R + g, H, B.FAZ + g, dol=False, gora=True)
        a = S - 2 * (GL_ZYL_W_SCIANCE)
        wnetrze = B.kwadrat(a, R - GL_ZYL_W_SCIANCE).extrude(H + 4).translate([0, 0, -2])
        _ZYLY = (zyly_rury() - wnetrze) ^ obrys
    return _ZYLY


def czesci(sym):
    gladki = korpus_gladki()
    zy = zyly_obszar()
    # napis przez całą ściankę: wycinek 0,1 mm w komorę, żeby nie zostawała żadna cienka błonka
    nap = napisy(sym, W + 0.1) ^ gladki
    zy = zy - nap
    korp = gladki - nap - zy
    jeden = (gladki - napisy(sym, B.NAPIS_GL)) + zy        # jeden kolor: napis wklęsły, żyły wypukłe
    return jeden, korp, nap, zy


def zapisz(obj, plik, z0=None):
    import trimesh
    me = obj.to_mesh(); v = np.asarray(me.vert_properties)[:, :3]; f = np.asarray(me.tri_verts)
    trimesh.Trimesh(v - [0, 0, v[:, 2].min() if z0 is None else z0], f, process=False).export(plik)


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    out = args[0] if args else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stl', 'baterie', 'v3')
    os.makedirs(out, exist_ok=True)
    lista = [sys.argv[sys.argv.index('--podglad') + 1]] if '--podglad' in sys.argv else B.PIERWIASTKI
    for n in lista:
        jeden, korp, nap, zy = czesci(n)
        z0 = jeden.bounding_box()[2]          # wspólne zero dla części — po wczytaniu naraz leżą na swoich miejscach
        B.raport(n, jeden); zapisz(jeden, os.path.join(out, f'bateria_{n.lower()}.stl'))
        for nazwa, m in (('korpus', korp), ('napis', nap), ('zyly', zy)):
            B.raport(f'  {n}_{nazwa}', m); zapisz(m, os.path.join(out, f'bateria_{n.lower()}_{nazwa}.stl'), z0)
        print(f'  kolizje części: korpus×napis {(korp ^ nap).volume():.3f}, korpus×żyły {(korp ^ zy).volume():.3f}, napis×żyły {(nap ^ zy).volume():.3f} mm³;'
              f'  suma części − jedna bryła (napis wypełniony): {(korp + nap + zy).volume() - (korpus_gladki() + zy).volume():.3f} mm³')
    if '--podglad' not in sys.argv:
        zk = B.zakretka(); B.raport('zakretka (jak v1)', zk); zapisz(zk, os.path.join(out, 'bateria_zakretka.stl'))
