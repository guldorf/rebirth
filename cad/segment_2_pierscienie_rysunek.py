# REBIRTH — rysunek: gdzie w segmencie 2 leżą pierścienie LED Ø50 (piny 7 mm) i czujniki. → cad/podglad/segment_2_pierscienie.png
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, manifold3d as m3, segment_2cz as S
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.path import Path; from matplotlib.patches import PathPatch
W, T, INK = S.W, S.T, '#222'; t, w, *_ = S.segment(2)
def rys(ax, cs, fc, ec='#555', lw=.7, z=1, al=1):
    v, c = [], []
    for p in cs.to_polygons(): p = np.asarray(p); v += [*p, p[0]]; c += [Path.MOVETO] + [Path.LINETO] * (len(p) - 1) + [Path.CLOSEPOLY]
    if v: ax.add_patch(PathPatch(Path(v, c), fc=fc, ec=ec, lw=lw, zorder=z, alpha=al))
def kolo(d, n=12): return m3.CrossSection.circle(d / 2, 96)
fig = plt.figure(figsize=(14, 12), facecolor='white')
a = fig.add_axes([.02, .03, .40, .88]); a.set_aspect('equal'); a.axis('off')
rys(a, t.slice(1.3), '#c9a14a'); rys(a, t.slice(1.7) - t.slice(1.3), '#dcc48a')
rys(a, w.slice(3.0), '#e6ddc6', z=3)
for n, y in S.S2_PIER.items():
    rys(a, (kolo(50) - kolo(35)).translate([W / 2, y]), '#2b2b2b', z=4, al=.8)
    for k in range(12):
        x0, y0 = W / 2 + 21.25 * np.cos(k * np.pi / 6 + .26), y + 21.25 * np.sin(k * np.pi / 6 + .26); rys(a, m3.CrossSection.square([5, 5], True).rotate(np.degrees(k * np.pi / 6 + .26)).translate([x0, y0]), '#f4f1ea', z=5)
    rys(a, m3.CrossSection.square([7, 7], True).translate([W / 2 + 21.25, y]), '#c8321e', z=6)
    rys(a, m3.CrossSection.square([4, 3], True).translate([W / 2, y]), '#1f6fd0', z=6)
    a.text(W + 7, y, {'Słońce': 'Słońce (Kogut)', 'Księżyc': 'Księżyc (Sowa)', 'próbka': 'próbka (kapsuła)'}[n], fontsize=14, weight='bold', va='center', color=INK)
a.text(W + 7, S.S2_SRUBA[1], 'otwór na śrubę wieży', fontsize=12, va='center', color='#666')
a.text(W / 2, 312, 'strona wieży', ha='center', fontsize=12, color='#666'); a.text(W / 2, -19, 'strona zamka', ha='center', fontsize=12, color='#666')
a.set_xlim(-6, W + 62); a.set_ylim(-24, 318)
b = fig.add_axes([.46, .52, .52, .34]); b.set_aspect('equal'); b.axis('off'); y = S.S2_PIER['Księżyc']
prz = lambda m: m.translate([0, -y, 0]).rotate([-90, 0, 0]).slice(0.0)
rys(b, prz(t), '#c9a14a'); rys(b, prz(w), '#e6ddc6')
z0 = S.DNO - S.PR_DNO
for s in (-1, 1):
    rys(b, m3.CrossSection.square([7.5, 1.0]).translate([W / 2 + s * 21.25 - 3.75, z0 + 1.4]), '#2b2b2b', z=4); rys(b, m3.CrossSection.square([5, 1.6]).translate([W / 2 + s * 21.25 - 2.5, z0 + 2.4]), '#f4f1ea', z=4)
rys(b, m3.CrossSection.square([7, 1.4]).translate([W / 2 + 17.75, z0]), '#c8321e', z=4); rys(b, m3.CrossSection.square([4, 1.5]).translate([W / 2 - 2, S.DNO]), '#1f6fd0', z=4)
for tx, x, zz, xt, c in (('piny, do 1,4 mm', W / 2 + 21, z0 + .7, W / 2 + 21, '#c8321e'), ('czujnik', W / 2, S.DNO + .7, W / 2 - 8, '#1f6fd0')):
    b.annotate(tx, (x, zz), (xt, -5.5), fontsize=13, color=c, ha='center', arrowprops=dict(arrowstyle='-', color=c))
b.annotate('dioda', (W / 2 - 21, z0 + 3.4), (W / 2 - 21, 10), fontsize=13, ha='center', arrowprops=dict(arrowstyle='-', color=INK))
b.text(W / 2 + 21, 9.2, 'cienki biały blat, światło\nprzez niego prześwituje', fontsize=12, ha='center')
b.set_xlim(W / 2 - 33, W / 2 + 33); b.set_ylim(-8, 15); b.set_title('Przekrój przez pole (z boku)', fontsize=15, weight='bold', color=INK)
fig.text(.46, .40, 'Pierścień: Ø50 / Ø35, 4 mm razem z pinami.\n\n'
         'Czerwone = piny. Skieruj je w stronę segmentu 3,\ntam jest dla nich zagłębienie 10 × 17 mm.\n\n'
         'Diody do góry, kropla kleju trzyma pierścień w kieszeni tacki.\n\nPrzewody czujnika idą pod pierścieniem, obok pinów.', fontsize=14, color=INK, va='top', linespacing=1.35)
fig.suptitle('Segment 2: pierścienie LED w środku (widok z góry, blat zdjęty)', fontsize=19, weight='bold', color=INK, y=.965)
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'podglad', 'segment_2_pierscienie.png'), dpi=90); print('cad/podglad/segment_2_pierscienie.png')
