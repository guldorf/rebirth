# REBIRTH — bateria z pierwiastka, WERSJA 3 (druk PIONOWY) = wersja 1 (cad/bateria_v1.py) + „LIANY” (pomysł autora 2026-12-03):
# na dwóch bokach BEZ napisów (±y) po 5 wypukłych nitek jak ŻYŁY (poprawka autora 2026-12-03: bez wąsów, „idą bez końca”):
# biegną przez całą wysokość — wychodzą spod dolnej krawędzi i znikają za górną — łagodnie się wiją i splatają. Reszta jak w v1: symbol (2 litery) i + / − na bokach ±x,
# komora, otwory na przewody, ta sama zakrętka (v1).
# Nitki DELIKATNIE wypukłe (prośba autora): łagodny garb 0,3 mm, szerokość ok. 1 mm — bez nawisu, druk pionowy bez problemu.
#
# Uruchom: python cad/bateria_v3.py [folder] [--podglad SYM]   (domyślnie cad/stl/baterie/v3)
#   → bateria_<sym>.stl (10 korpusów), bateria_zakretka.stl
# Wymaga: pip install manifold3d trimesh fonttools
import math, os, sys
import numpy as np, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bateria_v1 as B

S, R, H = B.S, B.R, B.H
NITKA_R, NITKA_GL = 0.6, 0.3   # delikatnie wypukłe (prośba autora): środek nitki 0,3 mm w ściance → garb 0,3 mm, szer. ok. 1 mm
ILE = 5                     # nitek na boku
Z0, Z_KONIEC = -1.5, H + 1.5   # przez całą wysokość (końce obcięte równo z czołami — nitki „nie mają końca”)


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


def rura(pts, r, seg=10):
    kule = [m3.Manifold.sphere(r, seg).translate(list(p)) for p in pts]
    return m3.Manifold.batch_boolean([m3.Manifold.batch_hull([kule[i], kule[i + 1]]) for i in range(len(kule) - 1)], m3.OpType.Add)


def liana(u0, faza, lam, amp, strona):
    # ścieżka (s, z) na boku: u0 = położenie, falowanie amp/lam — przez całą wysokość, bez wąsa na końcu
    pts, n = [], 160
    for i in range(n + 1):
        p = i / n; z = Z0 + (Z_KONIEC - Z0) * p
        u = u0 * (1 - 0.22 * math.sin(math.pi * p)) + amp * math.sin(2 * math.pi * (z - Z0) / lam + faza)
        pts.append((u, z))
    s_mid = 0.0 if strona > 0 else obwod_dl() / 2
    return [(*obwod_punkt(s_mid + u, -NITKA_GL), z) for u, z in pts]


def liany():
    # 5 nitek na boku +y i 5 na −y (lustrzanie przesunięte fazy, żeby boki nie były identyczne)
    wynik = []
    for strona in (1, -1):
        for i in range(ILE):
            u0 = (i - (ILE - 1) / 2) * 1.75
            faza = i * 1.9 + (0.8 if strona < 0 else 0.0)
            lam = 19.0 + 3.0 * ((i * 7) % 5) / 4
            amp = 1.15 + 0.25 * ((i * 3) % 3) / 2
            wynik.append(rura(liana(u0, faza, lam, amp, strona), NITKA_R))
    return m3.Manifold.batch_boolean(wynik, m3.OpType.Add)


_LIANY = None
def korpus(sym):
    global _LIANY
    if _LIANY is None:
        _LIANY = liany()
    k = B.korpus(sym)
    # żyły tylko na zewnątrz ścianki (nie wchodzą do komory), obcięte równo z dolną krawędzią i z górnym czołem (z jego fazką)
    a = S - 2 * B.W
    komora = B.kwadrat(a, R - B.W).extrude(H + 4).translate([0, 0, -2])
    g = NITKA_R - NITKA_GL
    obrys = B.pryzmat_fazka(S + 2 * g, R + g, H, B.FAZ + g, dol=False, gora=True)
    return k + ((_LIANY - komora) ^ obrys)


def zapisz(obj, plik):
    import trimesh
    me = obj.to_mesh(); v = np.asarray(me.vert_properties)[:, :3]; f = np.asarray(me.tri_verts)
    trimesh.Trimesh(v - [0, 0, v[:, 2].min()], f, process=False).export(plik)


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    out = args[0] if args else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stl', 'baterie', 'v3')
    os.makedirs(out, exist_ok=True)
    lista = [sys.argv[sys.argv.index('--podglad') + 1]] if '--podglad' in sys.argv else B.PIERWIASTKI
    for n in lista:
        k = korpus(n); B.raport(n, k); zapisz(k, os.path.join(out, 'bateria_' + n.lower() + '.stl'))
    if '--podglad' not in sys.argv:
        zk = B.zakretka(); B.raport('zakretka (jak v1)', zk); zapisz(zk, os.path.join(out, 'bateria_zakretka.stl'))
