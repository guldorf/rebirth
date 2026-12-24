# REBIRTH — rysunek: wkręty klapki slotów od spodu (autor 2026-12-24). Uruchom: python cad/klapka_wkrety_rysunek.py → cad/podglad/klapka_wkrety.png
import os
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.path import Path; from matplotlib.patches import PathPatch
TU = os.path.dirname(os.path.abspath(__file__))

def rys(ax, cs, k, **o):
    v, c = [], []
    for p in cs.to_polygons(): v += list(map(tuple, p)) + [tuple(p[0])]; c += [Path.MOVETO] + [Path.LINETO] * (len(p) - 1) + [Path.CLOSEPOLY]
    if v: ax.add_patch(PathPatch(Path(v, c), fc=k, ec='#4a3a28', lw=0.8, **o))
import klapka_slotow as K
O, P = K.obudowa(), sum(K.pokrywa()[1:], K.pokrywa()[0])
fig, (a, b) = plt.subplots(2, 1, figsize=(11, 7.6), facecolor='#f7f2e8', gridspec_kw={'height_ratios': [1.15, 1]})
cs = O.slice(0.05).rotate(90); rys(a, cs, '#c9a24a'); bb = cs.bounds()
a.set_xlim(bb[0] - 6, bb[2] + 6); a.set_ylim(bb[1] - 6, bb[3] + 6); a.set_title('Klapka slotów od spodu: 4 wkręty M2 × 5 stożkowe w narożnikach (pomarańczowe)', fontsize=13)
wk = [(x, y) for x, y in K.SLUP]
for x, y in wk: a.add_patch(plt.Circle((-y, x), 3.6, fill=False, ec='#e0761a', lw=2.4))
x0, y0 = wk[0]; obr = lambda m: m.translate([0, -y0, 0]).rotate([-90, 0, 0]).slice(0)
for m, k in ((O, '#c9a24a'), (P, '#8a6a35')): rys(b, obr(m), k)
b.add_patch(plt.Polygon([(x0 - 1.9, 0.05), (x0 + 1.9, 0.05), (x0 + 1, 1.0), (x0 + 1, 5.0), (x0 - 1, 5.0), (x0 - 1, 1.0)], fc='#9aa4ad', ec='#333'))
b.set_xlim(x0 - 6, x0 + 22) if x0 < 0 else b.set_xlim(x0 - 22, x0 + 6); b.set_ylim(-1.5, 7); b.set_title('Przekrój przez wkręt: ciemny wierzch bez otworu, jasna obudowa, łeb od spodu', fontsize=13)
for ax in (a, b): ax.set_aspect('equal'); ax.axis('off')
plt.tight_layout(); plt.savefig(os.path.join(TU, 'podglad', 'klapka_wkrety.png'), dpi=110); print('ok', len(wk))
