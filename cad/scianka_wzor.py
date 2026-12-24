# REBIRTH — ścianki pudełka z paskami jak na wieży (autor 2026-12-24: „zastosuj paski z wieży” — bez kropek, zaokrąglone zgięcia,
# szerokość 2,03 i rozstaw 6,8 jak w wieza_pionowa.py; zlicowane, bo ścianka drukuje się tą stroną do stołu). Pierwotnie wzór baterii-kostki (2026-12-11).
# Zewnętrzna obudowa sześciokątna (6 ścianek z zawiasami, scianka.scad) wygląda jak bateria-kostka: „ścieżki” jak na płytce
# drukowanej — odcinki wzdłuż toru i skoki pod 45° na sąsiedni tor. Filamenty (zmiana autora 2026-12-12):
#   - NA ZEWNĄTRZ pudełka: ścianka PLA Silk Dual srebrno-złoty, ścieżki biały silk,
#   - OD ŚRODKA (blat maty, wierzch ścianki) odwrotnie: wierzchnia warstwa WGL biały silk, ścieżki srebrno-złote
#     (ścieżki od środka to po prostu ścianka prześwitująca przez białą warstwę; wokół zostaje srebrno-złota ramka).
# Wkładki mają grubość WGL mm — ścianka zostaje płaska i gładka, różnica jest tylko w kolorze.
# Druk jak dotąd na płasko: SPÓD (z = 0, na stole) = zewnętrzna strona pudełka, WIERZCH (z = T) = blat maty / wnętrze.
# Każda z 6 ścianek ma inne ścieżki (inne ziarno), na zewnątrz i w środku też inne.
# Pliki na ściankę (wczytać RAZEM w Bambu Studio jako jeden obiekt z 3 częściami i przypisać filamenty):
#   scianka_<n>_baza.stl (srebrno-złoty), scianka_<n>_sciezki_zewn.stl (biały), scianka_<n>_bialy_wewn.stl (biały)   (n = 1…6)
# Uruchom: python cad/scianka_wzor.py → cad/stl/pudelko_wzor/ + podgląd cad/podglad/scianka_wzor.png
# Wymaga: pip install manifold3d trimesh matplotlib
import os, math, random
import numpy as np, manifold3d as m3, trimesh

TU = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(TU, 'stl', 'pudelko_wzor'); os.makedirs(OUT, exist_ok=True)
WEJ = os.path.join(TU, 'wejscie'); os.makedirs(WEJ, exist_ok=True)          # ścianki 1–5: tylko wejście dla segment1_*, segment_2…5_* — nie do druku (autor 2026-12-25: „stare pliki usuń, żebym się nie pomylił”)
def plik_sc(n, czesc): return os.path.join(OUT if n == 6 else WEJ, f'scianka_{n}_{czesc}.stl')
from wymiary import W                                                # 110 od 2026-12-24
BAZA_STL = os.path.join(TU, 'stl', 'pudelko', 'scianka_300x110.stl')   # z scianka.scad (L 300, W 110, T 6)
L, T = 300.0, 6.0
E = T / 2 + 0.4                 # krawędź płyty przy osi zawiasu (jak w scianka.scad)
WGL = 0.6                       # głębokość wkładki ścieżek = 3 warstwy po 0,2 mm
SZER = 2.03                     # szerokość ścieżki = wieża (wieza_pionowa: 2 × REL_R)
KROK = 6.8                      # odstęp torów jak na wieży
MARG_U, MARG_V = 4.0, 6.0       # pas bez ścieżek przy zawiasach (u) i przy końcach (v)
ODST = 0.68 * KROK              # najmniejsza odległość osi dwóch ścieżek, jak na wieży (równoległe skoki sąsiadów mają 0,71 · KROK)
ZIARNA = {n: (100 + 7 * n, 300 + 11 * n) for n in range(1, 7)}       # (zewnątrz, w środku) dla ścianki n
RAMKA = 1.5                     # od środka: srebrno-złota ramka wokół białej warstwy (od krawędzi płyty przy zawiasach i końców)

def _pkt(a, b, c):
    abx, aby = b[0] - a[0], b[1] - a[1]; dl = abx * abx + aby * aby
    t = 0.0 if dl == 0 else max(0.0, min(1.0, ((c[0] - a[0]) * abx + (c[1] - a[1]) * aby) / dl))
    return math.hypot(a[0] + t * abx - c[0], a[1] + t * aby - c[1])

def _odl_odc(p, q, r, s):
    d1 = (q[0] - p[0], q[1] - p[1]); d2 = (s[0] - r[0], s[1] - r[1]); rp = (r[0] - p[0], r[1] - p[1])
    den = d1[0] * d2[1] - d1[1] * d2[0]
    if abs(den) > 1e-9:
        t = (rp[0] * d2[1] - rp[1] * d2[0]) / den; u = (rp[0] * d1[1] - rp[1] * d1[0]) / den
        if 0 <= t <= 1 and 0 <= u <= 1: return 0.0
    return min(_pkt(p, q, r), _pkt(p, q, s), _pkt(r, s, p), _pkt(r, s, q))

def sciezki(ziarno):
    """Ścieżki na płycie ścianki: tory wzdłuż długości (v = 0…300), skoki pod 45° o jeden tor (jak na baterii-kostce).
    Wybiera najgęstsze z kilku losowań."""
    u0, u1 = E + MARG_U, W - E - MARG_U
    n_tor = int((u1 - u0) // KROK) + 1
    tory = [(u0 + u1) / 2 + (i - (n_tor - 1) / 2) * KROK for i in range(n_tor)]
    v_min, v_max = MARG_V, L - MARG_V
    najl, najd = None, -1
    for proba in range(12):
        rnd = random.Random(ziarno * 1000 + proba); linie = []
        for _ in range(500):
            i = rnd.randrange(n_tor)
            v0 = v_min if rnd.random() < 0.3 else rnd.uniform(v_min, v_max - 40)
            v1 = v_max if rnd.random() < 0.3 else rnd.uniform(v0 + 25, min(v_max, v0 + 220))
            pts = [(tory[i], v0)]; v = v0
            for _ in range(rnd.choice([1, 2, 2, 3, 4])):
                if v1 - v - KROK - 10 <= 0: break
                vj = rnd.uniform(v + 5, v1 - KROK - 5)
                kier = rnd.choice([-1, 1])
                if not 0 <= i + kier < n_tor: break
                pts += [(tory[i], vj), (tory[i + kier], vj + KROK)]; i += kier; v = vj + KROK
            pts.append((tory[i], v1))
            seg = list(zip(pts[:-1], pts[1:]))
            if all(_odl_odc(a, b, c, d) >= ODST for (a, b) in seg for l in linie for (c, d) in zip(l[:-1], l[1:])):
                linie.append(pts)
        dl = sum(math.dist(a, b) for l in linie for a, b in zip(l[:-1], l[1:]))
        if dl > najd: najd, najl = dl, linie
    return najl

REL_ZG = 2.0                    # zaokrąglenie zgięć jak na wieży (wieza.REL_ZG)

def zaokr_zgiecia(pts):
    """łamana z zaokrąglonymi zgięciami"""
    out = [tuple(pts[0])]
    for a, b, c in zip(pts[:-2], pts[1:-1], pts[2:]):
        d1, d2 = math.dist(a, b), math.dist(b, c); t = min(REL_ZG, d1 * 0.45, d2 * 0.45)
        p = [b[k] + (a[k] - b[k]) * t / d1 for k in (0, 1)]; q = [b[k] + (c[k] - b[k]) * t / d2 for k in (0, 1)]
        out += [tuple((1 - s) ** 2 * p[k] + 2 * s * (1 - s) * b[k] + s * s * q[k] for k in (0, 1)) for s in (0, 0.25, 0.5, 0.75, 1)]
    return out + [tuple(pts[-1])]

def sciezki_2d(linie):
    """rzut pasków: zaokrąglone zgięcia i końce, bez kropek (jak na wieży)"""
    r = SZER / 2; k = lambda p: m3.CrossSection.circle(r, 24).translate([float(p[0]), float(p[1])]); cs = m3.CrossSection()
    for l in linie:
        z = zaokr_zgiecia(l)
        for a, b in zip(z[:-1], z[1:]): cs += m3.CrossSection.batch_hull([k(a), k(b)])
    return cs.simplify(0.005)

def wczytaj(plik):
    t = trimesh.load(plik)
    return m3.Manifold(m3.Mesh(vert_properties=np.asarray(t.vertices, np.float32), tri_verts=np.asarray(t.faces, np.uint32)))

def zapisz(man, nazwa):
    mm = man.to_mesh()
    t = trimesh.Trimesh(mm.vert_properties[:, :3], mm.tri_verts)
    t.export(os.path.join(OUT, nazwa)); return t

if __name__ == '__main__':
    baza = wczytaj(BAZA_STL)
    assert abs(baza.bounding_box()[5] - T) < 0.01
    wyniki = {}
    for n, (zz, zw) in ZIARNA.items():
        lz, lw = sciezki(zz), sciezki(zw)
        # zewnątrz = spód (z 0…WGL); ścieżki widziane od spodu są lustrzane — rysujemy je w układzie ścianki, wygląd ten sam styl
        sz = sciezki_2d(lz).extrude(WGL + 0.01).translate([0, 0, -0.01]) ^ baza
        # od środka odwrotnie: biała warstwa WGL na wierzchu (w ramce), ścieżki zostają w ściance (srebrno-złote)
        pole = m3.CrossSection.square([W - 2 * (E + RAMKA), L - 2 * RAMKA]).translate([E + RAMKA, RAMKA])
        sw = ((pole - sciezki_2d(lw)).extrude(WGL + 0.01).translate([0, 0, T - WGL]) ^ baza)
        b = baza - sz - sw
        for cz in (b, sz, sw): assert cz.status() == m3.Error.NoError
        tb = zapisz(b, plik_sc(n, 'baza')); tz = zapisz(sz, plik_sc(n, 'sciezki_zewn')); tw = zapisz(sw, plik_sc(n, 'bialy_wewn'))
        stary = os.path.join(OUT, f'scianka_{n}_sciezki_wewn.stl')
        if os.path.exists(stary): os.remove(stary)
        wyniki[n] = (lz, lw)
        print(f'ścianka {n}: ścieżek zewn. {len(lz)}, wewn. {len(lw)}; objętość baza {b.volume() / 1000:.1f} cm³, '
              f'ścieżki zewn. {sz.volume() / 1000:.1f} cm³, biała warstwa wewn. {sw.volume() / 1000:.1f} cm³; szczelne {tb.is_watertight}/{tz.is_watertight}/{tw.is_watertight}')

    # ---------- podgląd: mata (6 ścianek obok siebie) od zewnątrz i od środka ----------
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle, Polygon
    ZLOTO, BIALY = '#c9a24a', '#f2f2ec'
    fig, axs = plt.subplots(1, 2, figsize=(16, 5.6))
    for ax, strona in zip(axs, ('zewn', 'wewn')):
        for n in range(1, 7):
            x0 = (n - 1) * W
            ax.add_patch(Rectangle((x0, 0), W, L, fc=ZLOTO, ec='#6b5420', lw=0.8))
            if strona == 'wewn': ax.add_patch(Rectangle((x0 + E + RAMKA, RAMKA), W - 2 * (E + RAMKA), L - 2 * RAMKA, fc=BIALY, ec='none'))
            linie = wyniki[n][0] if strona == 'zewn' else wyniki[n][1]
            cs = sciezki_2d(linie).translate([x0 if strona == 'wewn' else x0 + W, 0])
            if strona == 'zewn': cs = sciezki_2d(linie).scale([-1, 1]).translate([x0 + W, 0])   # od spodu: lustro
            for poly in cs.to_polygons():
                poly = np.asarray(poly); pole = 0.5 * np.sum(poly[:, 0] * np.roll(poly[:, 1], -1) - np.roll(poly[:, 0], -1) * poly[:, 1])
                ax.add_patch(Polygon(poly, closed=True, fc=(BIALY if strona == 'zewn' else ZLOTO) if pole > 0 else (ZLOTO if strona == 'zewn' else BIALY), ec='none'))
            ax.text(x0 + W / 2, -10, f'ścianka {n}', ha='center', va='top', fontsize=9)
        ax.set_xlim(-5, 6 * W + 5); ax.set_ylim(-25, L + 5); ax.set_aspect('equal'); ax.axis('off')
        ax.set_title('od zewnątrz (spód wydruku): srebrno-złoty + ścieżki biały silk' if strona == 'zewn'
                     else 'od środka (blat maty): biały silk + ścieżki srebrno-złote', fontsize=11)
    plt.suptitle('REBIRTH — ścianki pudełka z paskami jak na wieży', fontsize=13)
    plt.tight_layout(); plt.savefig(os.path.join(TU, 'podglad', 'scianka_wzor.png'), dpi=90)
    print('zapisano', OUT, 'i podglad/scianka_wzor.png')
