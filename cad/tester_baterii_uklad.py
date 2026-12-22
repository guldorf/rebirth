# REBIRTH — układ podstawki testowej na JEDNĄ baterię-kostkę (autor 2026-12-22: „będę wkładał pojedyncze baterie i sprawdzał”).
# Te same nóżki co slot 5 (GPIO 13 / 6) — sprawdzone już na Rutenie, więc nie trzeba nic zmieniać w programie ani w testerze.
# Uruchom: python cad/tester_baterii_uklad.py → cad/podglad/tester_baterii_uklad.png
import os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch

TU = os.path.dirname(os.path.abspath(__file__))
TX, SZ, PL, MI, V3 = '#222222', '#777777', '#d62828', '#1d3557', '#e07a00'
fig = plt.figure(figsize=(16, 14.5), facecolor='white')
a = fig.add_axes([0.02, 0.40, 0.96, 0.54]); b = fig.add_axes([0.02, 0.01, 0.96, 0.38])
for x in (a, b): x.axis('off')
a.set_xlim(0, 32); a.set_ylim(0, 15.6); a.set_aspect('equal')
fig.suptitle('REBIRTH — podstawka do testu jednej baterii', fontsize=19, y=0.975)


def pud(x, y, w, h, fc, ec=TX, lw=1.4, z=2, r=0.25): a.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={r}', fc=fc, ec=ec, lw=lw, zorder=z))
def lin(p, k, lw=4.5, z=3): a.plot([q[0] for q in p], [q[1] for q in p], color=k, lw=lw, solid_joinstyle='round', solid_capstyle='round', zorder=z)
def kr(x, y, k, r=0.24, z=6): a.add_patch(Circle((x, y), r, fc=k, ec='white', lw=1.2, zorder=z))
def t(x, y, s, k=TX, f=13, ha='center', va='center', w=None, ax=a): ax.text(x, y, s, color=k, fontsize=f, ha=ha, va=va, weight=w, zorder=10)


# ESP32-S3
pud(1, 2.2, 6, 11.2, '#e7ebf0'); t(3.7, 12.3, 'ESP32-S3', f=15, w='bold'); t(3.7, 11.5, '(duża płytka)', SZ, 11.5)
pud(3.0, 0.9, 2, 1.6, '#c4c9cf', z=1); t(4, 1.25, 'USB', f=10.5)
t(4, 0.25, 'do komputera', SZ, 11.5)
Y3, YB, YA = 10.0, 7.2, 4.4
for y, n, k in ((Y3, '3V3', V3), (YB, 'GPIO 6', MI), (YA, 'GPIO 13', PL)): kr(7, y, k, 0.3); t(6.4, y, n, k, 14, 'right', w='bold')
# 10 kΩ
XR = 12.0
lin([(7, Y3), (XR, Y3), (XR, YB)], V3)
pud(XR - 0.55, 7.85, 1.1, 1.75, '#8ecae6', z=5); t(XR + 0.9, 8.75, '10 kΩ', f=14, ha='left', w='bold')
# przewody do podstawki
XZ = 20.0
lin([(7, YB), (XZ, YB), (XZ, 6.35), (22.6, 6.35)], MI); lin([(7, YA), (22.6, YA)], PL); kr(XR, YB, MI, 0.32)
t(15.9, YB + 0.5, 'minus', MI, 13); t(15.9, YA + 0.5, 'plus', PL, 13)
# podstawka i bateria
pud(22.0, 2.2, 1.5, 6.5, '#d8cbb4', '#9b8b6d'); t(22.7, 1.5, 'podstawka\nze złączem (piny)', '#7d6c4c', 11.5, va='top')
pud(24.6, 2.2, 6.9, 6.5, '#fff3d6', '#d9a441'); t(28.05, 1.5, 'bateria (już zlutowana)', '#a5761f', 11.5, va='top')
for y, k in ((6.35, MI), (YA, PL)):
    kr(22.75, y, '#e8c04a', 0.3); kr(24.6, y, '#e8c04a', 0.3); a.plot([23.15, 24.2], [y, y], color=SZ, lw=1.6, ls=(0, (2, 2)), zorder=4)
t(22.75, 7.4, '−', MI, 20, w='bold'); t(22.75, 3.35, '+', PL, 19, w='bold')
XL, XP = 25.5, 30.7                                    # w baterii: szyna minus (góra), plus (dół), dwie gałęzie pionowe
lin([(24.6, 6.35), (XL, 6.35), (XL, 8.0), (30, 8.0)], MI, 3); lin([(24.6, YA), (XL, YA), (XL, 2.9), (30, 2.9)], PL, 3)
for x in (27.0, 30.0): lin([(x, 2.9), (x, 8.0)], SZ, 2.5, 2.9)
pud(26.55, 6.1, 0.9, 1.4, '#8ecae6', z=5); t(27.7, 6.8, '22 Ω', f=11.5, ha='left')
a.add_patch(Circle((27.0, 4.4), 0.72, fc='#fffbe0', ec=TX, lw=1.4, zorder=5)); t(27.0, 4.4, 'LED', f=10.5)
pud(29.55, 6.1, 0.9, 1.4, '#8ecae6', z=5); t(30.6, 6.8, 'Rx', f=11.5, ha='left')
pud(29.6, 3.8, 0.8, 1.2, '#f0a35e', z=5, r=0.1); a.add_patch(Rectangle((29.6, 4.0), 0.8, 0.2, fc='black', zorder=6)); t(29.45, 5.35, '1N4148', f=10, ha='right')
# uwagi
t(13.0, 13.9, 'Tylko 3 połączenia przy ESP i 1 rezystor. GND i 5 V nie podłączasz.', f=14.5, ha='left', w='bold')
t(13.0, 12.7, '10 kΩ łączy minus (GPIO 6) z 3V3. Wlutuj go przy ESP albo przy podstawce.', f=13, ha='left')
t(13.0, 11.7, 'Podstawka: plus naprzeciw plusa baterii. Zaznacz plus na obu.', f=13, ha='left')
# tabela
b.set_xlim(0, 32); b.set_ylim(0, 12.2)
t(0.7, 11.6, 'Co powinno się pokazać (tester, karta slotów, okienko 5)', f=15, ha='left', w='bold', ax=b)
BAT = [('RU', '1 k', 0.76), ('GD', '2,2 k', 1.01), ('PR', '3,3 k', 1.20), ('DY', '4,7 k', 1.40), ('SM', '6,8 k', 1.63), ('HF', '10 k', 1.90), ('BI', '20 k', 2.37)]
for i, (s, r, u) in enumerate(BAT):
    x = 0.7 + i * 4.4; b.add_patch(Rectangle((x, 8.0), 4.1, 2.8, fc='#f6f1e6', ec='#d9c9a3'))
    t(x + 2.05, 10.1, s, f=16, w='bold', ax=b); t(x + 2.05, 9.25, 'Rx ' + r, SZ, 12, ax=b); t(x + 2.05, 8.5, f'ok. {round(u * 1000)} mV', f=13, ax=b)
W = [('dobry symbol, dioda migocze', 'bateria działa', '#2a7f3f'),
     ('dobry symbol, dioda ciemna', 'LED wlutowana odwrotnie albo przerwa przy LED lub 22 Ω', PL),
     ('inny symbol', 'zły rezystor Rx w baterii', PL),
     ('„?”, ok. 2500–2900 mV', 'plus i minus zamienione: w baterii albo w podstawce', PL),
     ('„·”, 3300 mV przy włożonej baterii', 'brak styku, przerwa przy Rx albo 1N4148 odwrotnie', PL),
     ('blisko 0 mV', 'zwarcie w baterii albo między przewodami', PL)]
for i, (l, p, k) in enumerate(W):
    y = 6.9 - i * 1.18
    if i % 2 == 0: b.add_patch(Rectangle((0.7, y - 0.59), 30.5, 1.18, fc='#f4f5f7', ec='none', zorder=0))
    t(1.1, y, l, f=13.5, ha='left', ax=b); t(13.0, y, p, k, 13.5, 'left', ax=b)
fig.savefig(os.path.join(TU, 'podglad', 'tester_baterii_uklad.png'), dpi=100, facecolor='white'); print('ok')
