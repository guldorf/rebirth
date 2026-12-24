# REBIRTH — rysunek zaczepu zawleczki zamka (przekrój wzdłuż zasuwki): dawny zaczep 0,6 mm i obecny 3,5 mm.
# Uruchom: python cad/zamek_zaczep_rysunek.py → cad/podglad/zamek_zaczep.png
import os, math, sys
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon
import zamek as Z
from shapely.geometry import LineString
sys.stdout.reconfigure(encoding='utf-8')
def rec(fn):
    Z.REC.clear(); fn(); return list(Z.REC)
K, P, S, B, R = rec(lambda: Z.body_part()), rec(Z.pin_part), rec(Z.slider_part), rec(Z.back_part), rec(lambda: Z.ring_part(0))
Y = Z.PIN_Y
def rys(ax, czesc, kol, dy=0, dz=0, ys=None, z=2):
    for s, z0, z1 in czesc:
        c = s.intersection(LineString([(0.001, -200), (0.001, 200)]))
        for g in getattr(c, 'geoms', [c]):
            if g.is_empty or g.geom_type != 'LineString': continue
            a, b = g.bounds[1], g.bounds[3]
            ax.add_patch(Rectangle((a + dy, z0 + dz), b - a, z1 - z0 + 0.01, fc=kol, ec=kol, lw=0.3, zorder=z))
KOR, ZAS, ZAW, POK, PIE = '#d8c9a3', '#c9862b', '#3f5f86', '#efe8d6', '#b99a4e'
fig, axs = plt.subplots(1, 3, figsize=(16, 5))
# 1: było (te same wymiary z y, dawny zaczep 0,6 mm)
a = axs[0]; c = Y - 1.9
a.add_patch(Rectangle((80.3, 2), 40, 10, fc=KOR, ec='none')); a.add_patch(Rectangle((60, 0), 60, 2, fc=POK, ec='none')); a.add_patch(Rectangle((60, 2), 20.3, 3, fc='white', ec='none'))
a.add_patch(Rectangle((60, 2), Y + 1 - 60, 3, fc='white', ec='none')); a.add_patch(Rectangle((Y - 2.8, 0), 5.6, 12, fc='white', ec='none'))
a.add_patch(Rectangle((60, 2.3), c - 60, 2.4, fc=ZAS, ec='none'))
a.add_patch(Polygon([(Y - 2.5, 0), (Y - 2.5, 1.2), (c, 2.2), (c, 4.8), (Y - 2.5, 4.8), (Y - 2.5, 12), (Y - 7, 12), (Y - 7, 16), (Y + 1.5, 16), (Y + 1.5, 12), (Y + 2.5, 12), (Y + 2.5, 4.8), (Y + 1.9, 4.8), (Y + 1.9, 2.2), (Y + 2.5, 1.2), (Y + 2.5, 0)], fc=ZAW, ec='none', zorder=3))
a.set_title('BYŁO: zaczep 0,6 mm', color='#b3261e', fontsize=15)
for ax, dy, dz, t in ((axs[1], 0, 0, 'JEST: zaczep 3,5 mm (zamknięte)'), (axs[2], -Z.ZAP, 5.6, 'Dobre glify: zasuwka cofa się o 3,5 mm')):
    rys(ax, K, KOR); rys(ax, B, POK); rys(ax, R, PIE); rys(ax, S, ZAS, dy=dy, z=4); rys(ax, P, ZAW, dz=dz, z=3)
    ax.set_title(t, color='#2e7d32', fontsize=15)
axs[2].annotate('', (Y + 5.2, 21.5), (Y + 5.2, 14), arrowprops=dict(arrowstyle='-|>', lw=2.5, color=ZAW)); axs[2].annotate('', (89, 7.2), (96, 7.2), arrowprops=dict(arrowstyle='-|>', lw=2.5, color='white'), zorder=6)
for ax, zt in ((axs[0], 3.4), (axs[1], 5.5)):
    ax.text(97, zt, 'zasuwka', ha='center', va='center', fontsize=12, color='white', zorder=6)
    ax.text(Y - 2.7, 14, 'zawleczka', ha='center', va='center', fontsize=10, color='white', zorder=6); ax.text(98, 10.6, 'korpus', ha='center', va='center', fontsize=11)
axs[1].text(82, -1.2, 'pierścienie bez zmian', ha='center', va='top', fontsize=11, color='#7a5f1c')
for ax in axs: ax.set_xlim(76, 117); ax.set_ylim(-3, 23); ax.set_aspect('equal'); ax.axis('off')
fig.suptitle('Zamek w przekroju: przód u góry, środek zamka po lewej', fontsize=13); fig.tight_layout()
f = os.path.join(Z.DIR, 'podglad', 'zamek_zaczep.png'); fig.savefig(f, dpi=90, facecolor='white'); print(f)
