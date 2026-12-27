# REBIRTH — rysunek komory sprężyny zamka: widok od tyłu (bez pokrywy) i przekrój. Wynik: cad/podglad/zamek_sprezyna.png
# Uruchom: python cad/zamek_sprezyna_rysunek.py
import os
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, PathPatch; from matplotlib.path import Path
import zamek as Z
TU = os.path.dirname(os.path.abspath(__file__)); plt.rcParams['font.family'] = 'Arial'
def rec(fn, *a): Z.REC.clear(); fn(*a); return list(Z.REC)
K, S, C, W = rec(Z.body_part), rec(Z.slider_part), rec(Z.cap_part), rec(Z.ring_part, 2)
fg, ax = plt.subplots(1, 2, figsize=(15, 8.2), dpi=120, facecolor='#f6f3ec', gridspec_kw=dict(width_ratios=[1, 1.75], left=.02, right=.98, bottom=.05, top=.80, wspace=.04))
fg.text(.03, .93, 'Zamek: gdzie idzie sprężyna', fontsize=25, weight='bold', color='#222')
fg.text(.03, .885, 'Metalowa sprężyna z długopisu, zewnątrz ok. 4 mm (najwyżej 4,3), długość 20–27 mm. Ściska się do 18 mm.', fontsize=15, color='#333')
def rys(a, g, fc, z):
    for p in (getattr(g, 'geoms', [g])):
        if p.is_empty or p.geom_type != 'Polygon': continue
        v, c = [], []
        for r in [p.exterior] + list(p.interiors): q = [(-x, y) for x, y in r.coords]; v += q; c += [Path.MOVETO] + [Path.LINETO] * (len(q) - 2) + [Path.CLOSEPOLY]
        a.add_patch(PathPatch(Path(v, c), fc=fc, ec='#333', lw=.8, zorder=z))
prz = lambda R, z: [s for s, a, b in R if a <= z < b]
okno = Z.box(-22, -8, 22, 48); a = ax[0]
for s in prz(K, 3.0): rys(a, s.intersection(okno), '#cbb27a', 1)
for s in prz(S, 3.0): rys(a, s.intersection(okno), '#8a5a2b', 2)
t = np.linspace(0, 1, 900); L = (Z.SPR_Y0 + .2, Z.JEZYK_Y - .2); a.plot(1.9 * np.cos(2 * np.pi * 11 * t), L[0] + (L[1] - L[0]) * t, color='#c62828', lw=2, zorder=5)
a.text(-7.5, 8, 'sprężyna', color='#c62828', fontsize=14, weight='bold', va='center', ha='right', zorder=6) if False else a.annotate('sprężyna', (2, 8), (19.5, 16), color='#c62828', fontsize=15, weight='bold', ha='right', arrowprops=dict(arrowstyle='->', color='#c62828', lw=1.6), zorder=6)
a.text(0, 38, 'zasuwka', color='w', fontsize=13, weight='bold', ha='center', rotation=90, va='center', zorder=6)
a.set_xlim(-22, 22); a.set_ylim(-8, 48); a.set_title('Od tyłu, bez pokrywy', fontsize=17, weight='bold')
b = ax[1]
def pas(R, fc, z):   # przekrój x = 0
    from shapely.geometry import LineString
    for s, z0, z1 in R:
        l = s.intersection(LineString([(0.01, -8), (0.01, 48)]))
        for g in getattr(l, 'geoms', [l]):
            if g.is_empty or g.geom_type != 'LineString': continue
            y = [p[1] for p in g.coords]; b.add_patch(Rectangle((min(y), z0), max(y) - min(y), z1 - z0, fc=fc, ec=fc, lw=.6, zorder=z))
b.add_patch(Rectangle((-8, 0), 56, 2, fc='#9fb0c4', ec='none', zorder=1)); pas(K, '#cbb27a', 1); pas(C, '#3a3a40', 1); pas(W, '#d8c48f', 1); pas(S, '#8a5a2b', 2)
b.plot(L[0] + (L[1] - L[0]) * t, 4.1 + 1.9 * np.cos(2 * np.pi * 11 * t), color='#c62828', lw=2, zorder=5)
for x, y, tx, k in ((8, 9, 'środek (6)', 'w'), (34, 9.4, 'pierścień', '#222'), (20, 1, 'pokrywa (2)', '#222'), (34, 3.5, 'zasuwka (7)', 'w'), (-4.6, 3.5, 'korpus (1)', '#222')): b.text(x, y, tx, color=k, fontsize=13, ha='center', va='center', weight='bold', zorder=7)
b.set_xlim(-8, 48); b.set_ylim(-3, 15); b.set_title('Przekrój z boku', fontsize=17, weight='bold')
for q in ax: q.set_aspect('equal'); q.axis('off')
fg.savefig(os.path.join(TU, 'podglad', 'zamek_sprezyna.png'), facecolor=fg.get_facecolor()); print('podgląd: cad/podglad/zamek_sprezyna.png')
