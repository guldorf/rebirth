# REBIRTH — ścianki pudełka we wzorze baterii-kostki (decyzja autora 2026-12-11).
# Zewnętrzna obudowa sześciokątna (6 ścianek z zawiasami, scianka.scad) wygląda jak bateria-kostka: „ścieżki” jak na płytce
# drukowanej — odcinki wzdłuż toru i skoki pod 45° na sąsiedni tor. Filamenty:
#   - ścianka: PLA Silk Dual złoto-srebrny,
#   - ścieżki NA ZEWNĄTRZ pudełka: Silk Dual zielono-czarny,
#   - ścieżki OD ŚRODKA (blat maty, wierzch ścianki): biały silk.
# Ścieżki są wkładkami w płytkich rowkach (WGL mm) — ścianka zostaje płaska i gładka, różnica jest tylko w kolorze.
# Druk jak dotąd na płasko: SPÓD (z = 0, na stole) = zewnętrzna strona pudełka, WIERZCH (z = T) = blat maty / wnętrze.
# Każda z 6 ścianek ma inne ścieżki (inne ziarno), na zewnątrz i w środku też inne.
# Pliki na ściankę (wczytać RAZEM w Bambu Studio jako jeden obiekt z 3 częściami i przypisać filamenty):
#   scianka_<n>_baza.stl, scianka_<n>_sciezki_zewn.stl, scianka_<n>_sciezki_wewn.stl   (n = 1…6)
# Uruchom: python cad/scianka_wzor.py → cad/stl/pudelko_wzor/ + podgląd cad/podglad/scianka_wzor.png
# Wymaga: pip install manifold3d trimesh matplotlib
import os, math, random
import numpy as np, manifold3d as m3, trimesh

TU = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(TU, 'stl', 'pudelko_wzor'); os.makedirs(OUT, exist_ok=True)
BAZA_STL = os.path.join(TU, 'stl', 'pudelko', 'scianka_300x100.stl')   # z scianka.scad (L 300, W 100, T 6)
L, W, T = 300.0, 100.0, 6.0
E = T / 2 + 0.4                 # krawędź płyty przy osi zawiasu (jak w scianka.scad)
WGL = 0.6                       # głębokość wkładki ścieżek = 3 warstwy po 0,2 mm
SZER = 2.0                      # szerokość ścieżki (kostka 30 mm: 1,4; ścianka jest 10× większa — trochę grubiej)
KROK = 4.6                      # odstęp torów (między ścieżkami min. 2,6 mm złota)
MARG_U, MARG_V = 4.0, 6.0       # pas bez ścieżek przy zawiasach (u) i przy końcach (v)
ODST = KROK - 0.05              # najmniejsza odległość osi dwóch ścieżek (sąsiedni tor jeszcze wolno)
ZIARNA = {n: (100 + 7 * n, 300 + 11 * n) for n in range(1, 7)}       # (zewnątrz, w środku) dla ścianki n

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

def sciezki_2d(linie):
    r = SZER / 2; cs = m3.CrossSection()
    for l in linie:
        for a, b in zip(l[:-1], l[1:]):
            cs += m3.CrossSection.batch_hull([m3.CrossSection.circle(r, 24).translate(a), m3.CrossSection.circle(r, 24).translate(b)])
        cs += m3.CrossSection.circle(SZER * 0.95, 24).translate(l[0]) + m3.CrossSection.circle(SZER * 0.95, 24).translate(l[-1])  # pola lutownicze na końcach
    return cs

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
        sw = sciezki_2d(lw).extrude(WGL + 0.01).translate([0, 0, T - WGL]) ^ baza
        b = baza - sz - sw
        for cz in (b, sz, sw): assert cz.status() == m3.Error.NoError
        tb = zapisz(b, f'scianka_{n}_baza.stl'); tz = zapisz(sz, f'scianka_{n}_sciezki_zewn.stl'); tw = zapisz(sw, f'scianka_{n}_sciezki_wewn.stl')
        wyniki[n] = (lz, lw)
        print(f'ścianka {n}: ścieżek zewn. {len(lz)}, wewn. {len(lw)}; objętość baza {b.volume() / 1000:.1f} cm³, '
              f'ścieżki zewn. {sz.volume() / 1000:.1f} cm³, wewn. {sw.volume() / 1000:.1f} cm³; szczelne {tb.is_watertight}/{tz.is_watertight}/{tw.is_watertight}')

    # ---------- podgląd: mata (6 ścianek obok siebie) od zewnątrz i od środka ----------
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle, Polygon
    ZLOTO, ZIELEN, BIALY = '#c9a24a', '#1f6b3a', '#f2f2ec'
    fig, axs = plt.subplots(1, 2, figsize=(16, 5.6))
    for ax, strona in zip(axs, ('zewn', 'wewn')):
        for n in range(1, 7):
            x0 = (n - 1) * W
            ax.add_patch(Rectangle((x0, 0), W, L, fc=ZLOTO, ec='#6b5420', lw=0.8))
            linie = wyniki[n][0] if strona == 'zewn' else wyniki[n][1]
            cs = sciezki_2d(linie).translate([x0 if strona == 'wewn' else x0 + W, 0])
            if strona == 'zewn': cs = sciezki_2d(linie).scale([-1, 1]).translate([x0 + W, 0])   # od spodu: lustro
            for poly in cs.to_polygons():
                poly = np.asarray(poly); pole = 0.5 * np.sum(poly[:, 0] * np.roll(poly[:, 1], -1) - np.roll(poly[:, 0], -1) * poly[:, 1])
                ax.add_patch(Polygon(poly, closed=True, fc=(ZIELEN if strona == 'zewn' else BIALY) if pole > 0 else ZLOTO, ec='none'))
            ax.text(x0 + W / 2, -10, f'ścianka {n}', ha='center', va='top', fontsize=9)
        ax.set_xlim(-5, 6 * W + 5); ax.set_ylim(-25, L + 5); ax.set_aspect('equal'); ax.axis('off')
        ax.set_title('od zewnątrz (spód wydruku): złoto-srebrny + zielono-czarny' if strona == 'zewn'
                     else 'od środka (blat maty): złoto-srebrny + biały silk', fontsize=11)
    plt.suptitle('REBIRTH — ścianki pudełka we wzorze baterii-kostki (ścieżki pionowe i pod 45°)', fontsize=13)
    plt.tight_layout(); plt.savefig(os.path.join(TU, 'podglad', 'scianka_wzor.png'), dpi=90)
    print('zapisano', OUT, 'i podglad/scianka_wzor.png')
