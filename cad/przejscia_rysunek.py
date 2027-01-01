# REBIRTH — rysunek: przewody przez zawiasy 1|2 i 2|3 (przejscia.py) i przeróbka gotowych wydruków. → cad/podglad/przewody_blat.png
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, manifold3d as m3, klapka_slotow as K, segment_2cz as S, przejscia as P
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.path import Path; from matplotlib.patches import PathPatch, Circle, FancyArrowPatch
W = P.W; RED, BLUE, INK = '#c8321e', '#1f6fd0', '#222'
b, s = K.segment1_zewn(); S1 = [b + s, K.segment1_wewn()]; S2 = list(S.segment(2)[:2]); S3 = list(S.segment(3)[:2]); S4 = list(S.segment(4)[:2])
def rys(ax, cs, fc, ec='#555', lw=.7, z=1):
    v, c = [], []
    for p in cs.to_polygons():
        p = np.asarray(p); v += [*p, p[0]]; c += [Path.MOVETO] + [Path.LINETO] * (len(p) - 1) + [Path.CLOSEPOLY]
    if v: ax.add_patch(PathPatch(Path(v, c), fc=fc, ec=ec, lw=lw, zorder=z))
def przekroj(m, y): return m.translate([0, -y, 0]).rotate([-90, 0, 0]).slice(0.0)         # (x, z)
fig = plt.figure(figsize=(17, 14), facecolor='white')
# --- widok z góry, przekrój przez wnękę ---
a = fig.add_axes([.03, .40, .94, .535]); a.set_aspect('equal'); a.axis('off')
for i, (seg, n) in enumerate(((S1, '1 (sloty)'), (S2, '2 (wieża)'), (S3, '3 (tabliczki)'), (S4, '4 (skośny)'))):
    rys(a, seg[0].translate([i * W, 0, 0]).slice(3.0), '#c9a14a'); rys(a, seg[1].translate([i * W, 0, 0]).slice(3.0), '#e6ddc6')
    a.text(i * W + W / 2, 313, f'SEGMENT {n}', ha='center', fontsize=14, weight='bold', color=INK)
ym = sum(P.Y_P) / 2; xo, yo, ro = P.OTW_SERWA; kw = dict(lw=4, solid_capstyle='round', zorder=6)
a.plot([2 * W + xo, 2 * W + 62, 2 * W + 56, 2 * W + 10, 2 * W - 8.6, 2 * W - 8.6, W + 92, W + 30, W + 15, W + 15], [yo, 120, 272, ym, ym, 268, 262, 262, 272, 296], color=BLUE, **kw)
a.plot([W + 18, W + 18, W + 10, W - 14, W - 14, 14, -6], [296, ym + 3, ym, ym, 281.5, 281.5, 290], color=RED, **kw)
a.add_patch(Circle((2 * W + xo, yo), 4, fc='white', ec=BLUE, lw=3, zorder=7))
a.annotate('otwór Ø5 w wierzchu segmentu 3\n(60 mm od końca z zamkiem,\n14 mm od osi zawiasu 3|4)', (2 * W + xo + 4, yo), (3 * W + 14, 58), fontsize=12.5, color=BLUE, va='center', arrowprops=dict(arrowstyle='->', color=BLUE, lw=1.8), bbox=dict(fc='white', ec=BLUE, pad=4), zorder=9)
a.text(3 * W + 55, 170, 'SEGMENT 4:\nnic nie wiercić\n\nserwo leży na wierzchu,\npod klapą z niebem', ha='center', va='center', fontsize=13, weight='bold', color=INK, bbox=dict(fc='white', ec='#888', pad=6), zorder=9)
for x, n in ((W, 'A'), (2 * W, 'B')):
    a.add_patch(Circle((x, ym), 11, fill=False, ec=INK, lw=2.5, zorder=8)); a.text(x, ym - 23, n, ha='center', va='center', fontsize=18, weight='bold', zorder=9, bbox=dict(fc='white', ec=INK, boxstyle='circle,pad=.25'))
a.text(-8, 290, 'do schowka\nz trybami', ha='right', va='center', fontsize=12, color=RED)
a.text(W + 20, 303, 'do wieży (zawias sześciokąta)', fontsize=12, color=INK, va='center', bbox=dict(fc='white', ec='none', pad=1), zorder=9)
a.text(W * 2, -19, 'koniec z zamkiem', ha='center', fontsize=12, color='#666')
a.set_xlim(-52, 4 * W + 8); a.set_ylim(-24, 322)
fig.text(.5, .972, 'Przewody w blacie — widok z góry, wierzch zdjęty', ha='center', fontsize=20, weight='bold', color=INK)
fig.text(.5, .948, 'niebieski: serwo klapy nieba (3 żyły)      czerwony: 5 V i GND do schowka z trybami', ha='center', fontsize=14, color=INK)
# --- przeróbka gotowych wydruków ---
def zgory(ax, L, P_, c, tyt):
    for m, k in zip((L[0], L[1], P_[0].translate([W, 0, 0]), P_[1].translate([W, 0, 0])), ('#c9a14a', '#e6ddc6', '#b58a35', '#f2ecdc')): rys(ax, m.slice(3.0), k)
    ax.plot([W, W], [262, P.OS_K], color='#333', lw=4, zorder=4); ax.text(W + 8, 271, 'filament kończy się\n20 mm od końca', fontsize=10.5, va='center', bbox=dict(fc='white', ec='none', pad=1.5), zorder=6)
    ax.add_patch(FancyArrowPatch(c[0], c[1], arrowstyle='-|>', mutation_scale=20, lw=5, color=RED, zorder=7)); ax.text(W + 9, 303.5, 'wiertło Ø3,5', color=RED, fontsize=12, weight='bold', ha='center')
    xw = W + 24; ax.annotate('', (xw, 300), (xw, ym), arrowprops=dict(arrowstyle='<->', color=INK, lw=1.5), zorder=7); ax.text(xw - 1, 293, '15,5', ha='right', fontsize=12, weight='bold', bbox=dict(fc='white', ec='none', pad=1), zorder=7)
    ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(W - 20, W + 27); ax.set_ylim(262, 307); ax.set_title(tyt, fontsize=13, weight='bold', color=INK)
def zaw(ax, kat, tyt):
    for m, k in zip((S1[0], S1[1], P.zloz(S2[0], kat), P.zloz(S2[1], kat)), ('#c9a14a', '#e6ddc6', '#b58a35', '#f2ecdc')): rys(ax, przekroj(m, ym), k)
    rys(ax, przekroj(P.wiazka(kat, 12), ym), RED, RED, z=5)
    ax.plot([W - 20, W + 20], [0, 0], color='#999', lw=1); ax.text(W - 15, -1.8, 'spód pudełka', fontsize=10, color='#666', va='center')
    ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(W - 16, W + 17); ax.set_ylim(-4, 20); ax.set_title(tyt, fontsize=13, weight='bold', color=INK)
zgory(fig.add_axes([.01, .09, .24, .25]), S2, S3, ((W - 6, ym), (W + 13, ym)), 'B: segment 3 — przewierć krawędź')
zgory(fig.add_axes([.26, .09, .24, .25]), S1, S2, ((W + 18, ym), (W - 11, ym)), 'A: segment 1 — przewierć knykieć')
zaw(fig.add_axes([.51, .09, .24, .25]), 0, 'A z boku, pudełko otwarte')
zaw(fig.add_axes([.75, .09, .24, .25]), 60, 'A z boku, pudełko zamknięte')
fig.text(.5, .025, 'Wierć każdy segment osobno, przed złożeniem zawiasu: poziomo, 3 mm od spodu, 15,5 mm od końca przy wieży (widok z góry).\n'
         'Segment 1: za osią wypiłuj jeszcze rowek do góry, szeroki na 6 mm, żeby przewód mógł się zgiąć przy zamykaniu.', ha='center', fontsize=13.5, color=INK)
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'podglad', 'przewody_blat.png'), dpi=95); print('cad/podglad/przewody_blat.png')
