"""REBIRTH — 4 tabliczki fal światła (krok 8 „Most w czasie”, autor 2026-12-13; model CAD 2026-12-18).

Tabliczka 30 × 30 × 4 mm, narożniki ścięte 3 mm (autor 2026-12-18), wszystkie w jednym kształcie — różnią się ikoną fali:
liczba grzbietów = minuty przejścia przez portal: czerwona 1, żółta 2, zielona 5, fioletowa 10. Grubość linii idzie za
długością fali (czerwona najgrubsza, fioletowa najcieńsza; najcieńsza 0,8 mm — jeszcze 2 linie dyszy 0,4).
Dwa kolory (autor): TŁO (ciemne) + FALA (kolor fali) wtopiona 0,6 mm w lico, równo z powierzchnią.
Nitki jak na bokach baterii v3: 5 splatających się rowków 0,6 × 0,4 w licu (w tle, fala je przykrywa).
Dwustronne (autor 2026-12-19): fala i nitki na OBU stronach (lico i spód) — tabliczka wygląda tak samo z każdej strony;
fala na spodzie odbita lustrzanie, żeby po odwróceniu przez lewą-prawą krawędź wyglądała identycznie.
Druk: licem do stołu, `fala_<n>_tlo` + `fala_<n>_fala` jako jeden obiekt z dwóch części (n = 1, 2, 5, 10); kolor fali
drukarka wstawia dwa razy (pierwsze i ostatnie 0,6 mm).

Soczewka (autor 2026-12-18): przezroczysta, w kształcie soczewki 38 × 22 (dwa łuki), płasko-wypukła: brzeg ok. 2 mm,
środek 4,5 mm. Drukować płaską stroną do stołu, bez podpór, przezroczysty PETG (wolno, 100 % wypełnienia, bez chłodzenia
na pierwszych warstwach — wtedy jest najbardziej szklista); wypukłość można przeszlifować i polakierować.
"""
import os, math
import numpy as np, manifold3d as m3, trimesh
from shapely.geometry import LineString, Polygon
from shapely.geometry.polygon import orient
from shapely.ops import unary_union

TU = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(TU, 'stl', 'fale'); os.makedirs(OUT, exist_ok=True)
A, T, FAZA = 30.0, 4.0, 3.0               # bok, grubość, ścięcie narożników
WGL, NIT_W, NIT_G = 0.6, 0.6, 0.4         # wkładka fali, rowek nitki (szer., głęb.)
FALE = {1: ('czerwona', 2.0, '#e0452f'), 2: ('zolta', 1.6, '#f2c230'), 5: ('zielona', 1.1, '#3fae5a'), 10: ('fioletowa', 0.8, '#8a4fd0')}
X0, X1, AMP = -12.0, 12.0, 8.0            # fala od x0 do x1, wysokość od dołu do grzbietu (amplituda = AMP/2)

def obrys():
    h, f = A / 2, FAZA
    return Polygon([(-h + f, -h), (h - f, -h), (h, -h + f), (h, h - f), (h - f, h), (-h + f, h), (-h, h - f), (-h, -h + f)])

def fala_2d(n, w):
    pts = [(X0 + (X1 - X0) * t, -(AMP / 2) * math.cos(t * n * 2 * math.pi)) for t in np.linspace(0, 1, 60 * n + 40)]
    return LineString(pts).buffer(w / 2, cap_style=1, join_style=1, resolution=12)

def nitki_2d():
    ls = []
    for k in range(5):
        pts = [(A * (0.1 + 0.2 * k) - A / 2 + math.sin(y / A * math.pi * 2.2 + k * 1.7) * A * 0.12 + math.sin(y / A * 9 + k) * 0.7, y - A / 2)
               for y in np.linspace(-1, A + 1, 80)]
        ls.append(LineString(pts).buffer(NIT_W / 2, cap_style=2, join_style=1, resolution=8))
    return unary_union(ls)

def do_cs(g):
    polys = [g] if g.geom_type == 'Polygon' else list(g.geoms)
    cs = m3.CrossSection()
    for p in polys:
        p = orient(p, 1.0)
        cs += m3.CrossSection([list(p.exterior.coords)[:-1]] + [list(r.coords)[:-1] for r in p.interiors], m3.FillRule.EvenOdd)
    return cs

def zapisz(m, nazwa):
    me = m.to_mesh(); t = trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False)
    t.export(os.path.join(OUT, nazwa)); return t.is_watertight

def tabliczka(n):
    """(tło, fala) — z = 0 lico (do stołu), z = T spód"""
    _, w, _ = FALE[n]
    ob = obrys(); fa = fala_2d(n, w) & ob
    plyta = do_cs(ob).extrude(T)
    fcs, ncs = do_cs(fa), do_cs(nitki_2d() & ob)
    fala = (fcs.extrude(WGL + 0.01).translate([0, 0, -0.01]) + fcs.mirror([1, 0]).extrude(WGL + 0.01).translate([0, 0, T - WGL])) ^ plyta
    rowki = ncs.extrude(NIT_G + 0.01).translate([0, 0, -0.01]) + ncs.mirror([1, 0]).extrude(NIT_G + 0.01).translate([0, 0, T - NIT_G])
    tlo = plyta - fala - rowki
    # najwęższa przerwa tła między liniami fali (czy dysza 0,4 ją wydrukuje)
    tlo2 = ob.difference(fa).buffer(-0.2).buffer(0.2)
    zgubione = ob.difference(fa).area - tlo2.area
    return tlo, fala, zgubione

SOCZ_L, SOCZ_W, SOCZ_BRZEG, SOCZ_SR = 38.0, 22.0, 2.0, 4.5

def soczewka_2d():
    hl, hw = SOCZ_L / 2, SOCZ_W / 2
    s2 = (hl * hl) / hw                               # (R - d) = hw, (R - d)(R + d) = hl² → R + d = hl² / hw
    R, d = (hw + s2) / 2, (s2 - hw) / 2
    from shapely.geometry import Point
    return Point(0, -d).buffer(R, resolution=128).intersection(Point(0, d).buffer(R, resolution=128))

def soczewka():
    k = 1.4; s = math.sqrt(1 - 1 / k / k)             # wysokość na brzegu (oś długa i krótka) = zc + c·s
    c = (SOCZ_SR - SOCZ_BRZEG) / (1 - s); zc = SOCZ_SR - c
    el = m3.Manifold.sphere(1.0, 160).scale([SOCZ_L / 2 * k, SOCZ_W / 2 * k, c]).translate([0, 0, zc])
    return do_cs(soczewka_2d()).extrude(SOCZ_SR + 1) ^ el

def podglad(wyniki):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon as MP
    fig, axs = plt.subplots(1, 4, figsize=(14, 4), facecolor='#14100b')
    for ax, n in zip(axs, FALE):
        nazwa, w, kol = FALE[n]; ob = obrys()
        ax.add_patch(MP(list(ob.exterior.coords), fc='#1e170f', ec='#c9a24a', lw=1.2))
        from matplotlib.path import Path; from matplotlib.patches import PathPatch
        def rys(g, fc):
            for p in ([g] if g.geom_type == 'Polygon' else g.geoms):
                v, c = [], []
                for r in [p.exterior] + list(p.interiors):
                    q = list(r.coords); v += q; c += [Path.MOVETO] + [Path.LINETO] * (len(q) - 2) + [Path.CLOSEPOLY]
                ax.add_patch(PathPatch(Path(v, c), fc=fc, ec='none'))
        rys(nitki_2d() & ob, '#3a2c1c'); rys(fala_2d(n, w) & ob, kol)
        ax.set_xlim(-17, 17); ax.set_ylim(-17, 19); ax.set_aspect('equal'); ax.axis('off')
        ax.text(0, 16.5, f'{n} grzb. — {nazwa} (linia {w} mm)', color='#e9d9a6', ha='center', fontsize=10)
    fig.suptitle('REBIRTH — tabliczki fal światła 30 × 30 × 4, narożniki ścięte 3 mm (tło + fala, nitki rowkami) — wzór na obu stronach', color='#c9a24a')
    plt.savefig(os.path.join(TU, 'podglad', 'fale.png'), dpi=110, facecolor='#14100b', bbox_inches='tight')

if __name__ == '__main__':
    wyniki = {}
    for n, (nazwa, w, _) in FALE.items():
        tlo, fala, zg = tabliczka(n)
        sz = zapisz(tlo, f'fala_{n}_{nazwa}_tlo.stl') and zapisz(fala, f'fala_{n}_{nazwa}_fala.stl')
        print(f'fala {n:2d} ({nazwa}): linia {w} mm | fala {fala.volume():5.1f} mm³ | tło / fala {(tlo ^ fala).volume():.3f} | '
              f'tło węższe niż 0,4 między liniami: {zg:.2f} mm² | szczelne {sz}')
    so = soczewka(); sz = zapisz(so, 'soczewka.stl')
    bb = so.bounding_box()
    print(f'soczewka: {bb[3]-bb[0]:.1f} × {bb[4]-bb[1]:.1f} × {bb[5]-bb[2]:.2f} mm, {so.volume():.0f} mm³, szczelna {sz}')
    podglad(wyniki); print('podgląd: cad/podglad/fale.png')
