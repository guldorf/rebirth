"""REBIRTH — cyfry 1–9 na 9 przesuwanych segmentach wieży jako gwiazdozbiory (autor 2026-12-16: podgląd 2D zatwierdzony).

Każda cyfra = gwiazdy w wierzchołkach kanciastej, nieregularnej łamanej, połączone liniami 1 mm; gwiazdy Ø1,7–3,2;
kilka luźnych gwiazd tła Ø1,2. Wkładka w drugim kolorze na głębokość WGL = 0,6 (3 warstwy) w licu segmentu 37 × 40 × 1,5.
Druk: segment licem do stołu, `segment_<n>_baza` + `segment_<n>_gwiazdy` jako jeden obiekt z dwóch części (filament jak ścieżki).
Rysunek jest powtarzalny (stałe ziarno), z tego samego kodu powstaje podgląd cad/podglad/segment_cyfry_gwiazdozbiory.png.
Lico segmentu patrzy na zewnątrz wieży: patrząc z zewnątrz, prawa strona = −u, więc rysunek jest odbity w u (cyfra czyta się poprawnie).
"""
import os, math, random
import manifold3d as m3, numpy as np, trimesh
import wieza as W

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stl', 'wieza')
PODGLAD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'podglad', 'segment_cyfry_gwiazdozbiory.png')
# szkielety cyfr w polu 10 × 14 (kanciaste, gwiazdy w wierzchołkach)
CYFRY = {
 1: [[(2.5, 10.5), (6, 14), (6.3, 6.5), (5.6, 0.4)], [(3.0, 0.2), (5.6, 0.4), (8.4, 0.9)]],
 2: [[(1, 11), (3.5, 14), (7.5, 13.2), (9, 10), (7, 6.5), (3, 3), (0.8, 0.3), (5, 0.8), (9.2, 0.2)]],
 3: [[(1, 12.5), (4, 14), (8.5, 13), (8, 9.5), (4.5, 7.5), (8.8, 5.5), (9, 2), (5, 0), (0.8, 1.5)]],
 4: [[(7, 0), (7.3, 4.3), (6.8, 14), (0.5, 4.5), (7.3, 4.3), (9.5, 4.0)]],
 5: [[(9, 14), (1.5, 13.5), (1, 7.5), (5, 8.5), (8.8, 6.5), (9, 2.5), (5.5, 0), (0.8, 1.5)]],
 6: [[(8, 13.5), (4.5, 14), (1, 9), (0.8, 3), (4, 0), (8.5, 1.5), (9, 5.5), (5.5, 8), (1.2, 5.5)]],
 7: [[(0.8, 13), (9.2, 14), (6, 7.5), (4.5, 0.3)], [(3.6, 7.0), (6, 7.5), (8.0, 8.1)]],
 8: [[(5, 7.5), (1.5, 10.5), (3, 14), (7.5, 13.8), (8.5, 10.5), (5, 7.5), (0.8, 4), (2.5, 0.3), (7.5, 0), (9.2, 4), (5, 7.5)]],
 9: [[(8.8, 8.5), (5, 6), (1, 8.5), (1.5, 12.5), (5, 14), (8.8, 12), (8.8, 8.5), (8.5, 3), (5.5, 0), (1.5, 1)]],
}
SW, SH = W.SEG_W, W.SEG_H                 # 37 × 40
GW, GH, X0, Y0 = 21.0, 29.4, 8.0, 5.5     # pole cyfry na segmencie (mm, x od lewej krawędzi patrząc z zewnątrz, y od dołu)
LINIA, R_MIN, R_MAX, R_TLO = 1.0, 0.85, 1.6, 0.6

def rysunek(d):
    """→ (łamane [[(x, y, r), …], …], gwiazdy tła [(x, y, r)]) w mm, x od lewej krawędzi segmentu, y od dołu"""
    rnd = random.Random(1000 + d * 17); wezly = {}; lamane = []
    def p(pt):
        if pt not in wezly:
            wezly[pt] = (X0 + pt[0] / 10 * GW + rnd.uniform(-0.7, 0.7), Y0 + pt[1] / 14 * GH + rnd.uniform(-0.7, 0.7), rnd.uniform(R_MIN, R_MAX))
        return wezly[pt]
    for lin in CYFRY[d]:
        pts = []
        for a, b in zip(lin[:-1], lin[1:]):
            A, B = p(a), p(b); pts.append(A)
            dl = math.dist(A[:2], B[:2])
            if dl > 12 and rnd.random() < 0.8:          # dłuższe odcinki łamią się na dodatkowej gwieździe
                t = rnd.uniform(0.35, 0.65); nx, ny = -(B[1] - A[1]) / dl, (B[0] - A[0]) / dl; o = rnd.uniform(-1.6, 1.6)
                pts.append((A[0] + t * (B[0] - A[0]) + o * nx, A[1] + t * (B[1] - A[1]) + o * ny, rnd.uniform(R_MIN, R_MIN + 0.3)))
        pts.append(p(lin[-1])); lamane.append(pts)
    tlo = [(rnd.uniform(2.5, SW - 2.5), rnd.uniform(2.5, SH - 2.5), R_TLO) for _ in range(4)]
    return lamane, tlo

def wzor_2d(d):
    lamane, tlo = rysunek(d); cs = m3.CrossSection()
    for pts in lamane:
        for (ax, ay, _), (bx, by, _) in zip(pts[:-1], pts[1:]):
            dl = math.hypot(bx - ax, by - ay); nx, ny = -(by - ay) / dl * LINIA / 2, (bx - ax) / dl * LINIA / 2
            cs += m3.CrossSection([[(ax + nx, ay + ny), (ax - nx, ay - ny), (bx - nx, by - ny), (bx + nx, by + ny)]])
        for x, y, r in pts: cs += m3.CrossSection.circle(r, 32).translate([x, y])
    for x, y, r in tlo: cs += m3.CrossSection.circle(r, 24).translate([x, y])
    # do układu segmentu: u = −(x − 18,5) (z zewnątrz prawa = −u), v = y
    return cs.translate([-SW / 2, 0]).mirror([1, 0])

def zapisz(m, nazwa):
    me = m.to_mesh(); t = trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False)
    t.export(os.path.join(OUT, nazwa)); return t.is_watertight

def podglad():
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.patches import FancyBboxPatch, Circle
    fig, axs = plt.subplots(2, 5, figsize=(15, 7.6), facecolor='#0b0d16')
    for ax in axs.flat: ax.axis('off'); ax.set_facecolor('#0b0d16')
    for d in range(1, 10):
        ax = axs.flat[d - 1]; lamane, tlo = rysunek(d)
        ax.add_patch(FancyBboxPatch((0, 0), SW, SH, boxstyle='round,pad=0,rounding_size=1.5', fc='#141a2e', ec='#c9a24a', lw=1.4))
        for pts in lamane:
            ax.plot([q[0] for q in pts], [q[1] for q in pts], color='#e8d9a8', lw=2.0, solid_joinstyle='miter', solid_capstyle='butt', zorder=2)
            for x, y, r in pts: ax.add_patch(Circle((x, y), r, fc='#fff6dc', ec='#c9a24a', lw=0.6, zorder=3))
        for x, y, r in tlo: ax.add_patch(Circle((x, y), r, fc='#8c8aa0', ec='none', zorder=1))
        ax.set_xlim(-2, SW + 2); ax.set_ylim(-6, SH + 2); ax.set_aspect('equal')
        ax.text(SW / 2, -3.8, f'segment {d}', color='#c9a24a', ha='center', fontsize=11)
    axs.flat[9].text(0.02, 0.5, 'Cyfry 1–9 jak gwiazdozbiory\n\nsegment 37 × 40 mm (skala 1:1)\nlinie 1 mm, gwiazdy Ø1,7–3,2 mm\n(druk dyszą 0,4)\n\nwkładka 0,6 mm w drugim kolorze\n(widok z zewnątrz wieży)',
                     color='#e8d9a8', fontsize=10.5, va='center', transform=axs.flat[9].transAxes)
    fig.suptitle('REBIRTH — cyfry na segmentach wieży jako gwiazdozbiory', color='#c9a24a', fontsize=14)
    plt.savefig(PODGLAD, dpi=90, facecolor='#0b0d16', bbox_inches='tight'); plt.close(fig)

if __name__ == '__main__':
    seg = W.segment()
    for d in range(1, 10):
        g = wzor_2d(d).extrude(W.WGL).translate([0, 0, -0.01])
        pole = m3.Manifold.cube([SW, SH, W.SEG_T]).translate([-SW / 2, 0, 0])
        gw = g ^ pole; baza = seg - gw
        po_obrysie = (g - pole).volume(); styk = (baza ^ gw).volume()
        sz = zapisz(baza, f'segment_{d}_baza.stl') and zapisz(gw, f'segment_{d}_gwiazdy.stl')
        print(f'segment {d}: gwiazdy {gw.volume():5.1f} mm³ ({gw.volume() / W.WGL / (SW * SH) * 100:4.1f}% lica) | poza obrysem {po_obrysie:.2f} | baza / gwiazdy {styk:.3f} | szczelne {sz}')
    podglad(); print('podgląd:', os.path.relpath(PODGLAD))
