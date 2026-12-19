# REBIRTH — montaż zaczepu z pływającą nakrętką pod wieczkiem szkatułki (prośba autora 2026-12-19) → podglad/szkatulka_zaczep_montaz.png
# Części z szkatulka.py (te same co STL). Uruchom z katalogu cad: python szkatulka_zaczep_montaz.py
import sys, io, contextlib, math, numpy as np
sys.path.insert(0, '.')
with contextlib.redirect_stdout(io.StringIO()):
    import szkatulka as S
import manifold3d as m3
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
sys.stdout.reconfigure(encoding='utf-8')

def odw(m):   # układ „wieczko do góry nogami na stole”: oś piasty w (0,0), spód wieczka na z = 0, wnętrze w górę
    return m.translate([-S.KX, -S.NY_, -S.H]).rotate([180, 0, 0])
ZC, NK, SW = odw(S.zaczep()), odw(S.nakretka()), odw(S.sworzen())
WK = odw(S.wieko()) ^ S.pudlo(-34, 34, -30, 30, -10, 10)
SZARY, JASNY, ZLO, BRAZ = np.array([.55, .56, .6]), np.array([.85, .84, .8]), np.array([.85, .66, .25]), np.array([.55, .36, .2])
L = np.array([0.5, -0.45, 0.75]); L /= np.linalg.norm(L)
BUF = {}
def dodaj(ax, man, kol, d=(0, 0, 0)):
    m = man.translate(list(d)).to_mesh(); v = np.asarray(m.vert_properties)[:, :3]; t = v[np.asarray(m.tri_verts)]
    n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
    c = np.clip(kol[None, :] * (0.4 + 0.6 * np.clip(n @ L, 0, 1))[:, None], 0, 1)
    b = BUF.setdefault(ax, ([], [])); b[0].append(t); b[1].append(c)
def strz(ax, p0, p1, txt=None, off=(0, 0, 2)):
    p0, p1 = np.array(p0, float), np.array(p1, float)
    ax.quiver(*p0, *(p1 - p0), color='#c0392b', linewidth=2.2, arrow_length_ratio=0.25, zorder=5)
    if txt: ax.text(*(p0 + np.array(off)), txt, color='#c0392b', fontsize=9, zorder=6)
def osie(ax, lim, tytul, elev=28, azim=-58):
    T, C = BUF.pop(ax); ax.add_collection3d(Poly3DCollection(np.concatenate(T), facecolors=np.concatenate(C), edgecolors='none', zorder=1))
    (x0, x1), (y0, y1), (z0, z1) = lim
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_zlim(z0, z1); ax.set_box_aspect((x1 - x0, y1 - y0, z1 - z0))
    ax.computed_zorder = False; ax.view_init(elev=elev, azim=azim); ax.set_axis_off(); ax.set_title(tytul, fontsize=10.5, loc='left', pad=0)

fig = plt.figure(figsize=(16, 11.5), facecolor='white')
LIM = ((-22, 22), (-24, 24), (-2, 16))
# 1. nakrętka między policzki
ax = fig.add_subplot(2, 3, 1, projection='3d')
dodaj(ax, ZC, SZARY); dodaj(ax, NK, JASNY, (0, 0, 9))
strz(ax, (0, 4, 19), (0, 4, 12), 'nakrętka', (2, 0, 0))
osie(ax, ((-22, 22), (-24, 24), (-2, 22)), '1. Zaczep płytką do stołu (policzki w górę).\n    Nakrętkę włóż między policzki, uszami do szczelin,\n    występem-ciężarkiem w stronę dłuższej części płytki.')
# 2. sworznie
ax = fig.add_subplot(2, 3, 2, projection='3d')
dodaj(ax, ZC, SZARY); dodaj(ax, NK, JASNY)
p = SW.bounding_box(); zp = (p[2] + p[5]) / 2; yp = (p[1] + p[4]) / 2
dodaj(ax, SW ^ S.pudlo(0, 30, -30, 30, -30, 30), ZLO, (6, 0, 0)); dodaj(ax, SW ^ S.pudlo(-30, 0, -30, 30, -30, 30), ZLO, (-6, 0, 0))
strz(ax, (21, yp, zp), (15, yp, zp)); strz(ax, (-21, yp, zp), (-15, yp, zp), 'filament 1,75 × 4,3', (-6, 0, 4))
osie(ax, LIM, '2. 2 kawałki filamentu 1,75 × 4,3 mm wsuń z zewnątrz\n    przez szczeliny policzków do otworów w uszach nakrętki.\n    Kropla kleju TYLKO w otwór nakrętki — w szczelinie ma chodzić.')
# 3. sprawdzenie ruchu
ax = fig.add_subplot(2, 3, 3, projection='3d')
dodaj(ax, ZC, SZARY)
piv = (yp, zp)
for e, kol in ((-6, JASNY), (6, JASNY * 0.8)):
    r = lambda m: m.translate([0, -piv[0], -piv[1]]).rotate([e, 0, 0]).translate([0, piv[0], piv[1]])
    dodaj(ax, r(NK + SW), kol)
osie(ax, LIM, '3. Sprawdź: nakrętka buja się na sworzniach\n    i lekko przesuwa w szczelinach (ok. ±1 mm).\n    Nie może się klinować.')
# 4. do wieczka
ax = fig.add_subplot(2, 3, 4, projection='3d')
dodaj(ax, WK, BRAZ); dodaj(ax, ZC + NK + SW, SZARY, (0, 0, 14))
for (dx, dy) in S.ZAC_WKR: strz(ax, (dx, -dy, 26), (dx, -dy, 18))
ax.text(14, 18, 27, '4 × M2 × 8\n+ klej w gnieździe', color='#c0392b', fontsize=9, zorder=6)
osie(ax, ((-34, 34), (-30, 30), (-8, 30)), '4. Wieczko spodem do góry. Płytkę zaczepu wklej w gniazdo 0,8 mm\n    (otwory pasują tylko w jednym ułożeniu) i przykręć 4 wkrętami M2 × 8.', elev=32)
# 5. przekrój — zamknięte
ax5 = fig.add_subplot(2, 3, 5)
def przekroj(m, kol, ec='#333'):
    cs = m.translate([-S.KX, 0, 0]).rotate([0, 90, 0]).slice(0)
    for pol in cs.to_polygons():
        pol = np.array(pol); ax5.fill(pol[:, 1] - S.NY_, pol[:, 0], color=kol, ec=ec, lw=0.4)
N, K, M = S.kolo(), S.korpus(), S.mostek()
for m, c in ((K, '#8a5a32'), (S.wieko(), '#6e4526'), (M, '#5a381c'), (N, '#d8b15a'), (S.zaczep(), '#9a9894'), (S.nakretka(), '#d9d6ce')):
    przekroj(m ^ S.pudlo(S.KX - 30, S.KX + 30, S.NY_ - 26, S.NY_ + 22, 0, S.H + 8), c)
ax5.set_aspect('equal'); ax5.set_xlim(-26, 22); ax5.set_ylim(S.Z_SZ - 2.5, S.H + 7); ax5.axis('off')
ax5.text(-25, S.Z_SZ - 1.6, '← przód szkatułki', fontsize=9, color='#333'); ax5.text(10, S.Z_SZ - 1.6, 'zawias →', fontsize=9, color='#333'); ax5.text(-24, S.H + 1.5, 'wieczko', fontsize=9, color='white'); ax5.text(-15, S.ZAC_Z0 + 1.5, 'nakrętka', fontsize=8.5, color='#333'); ax5.text(-14, S.H - 2.0, 'zaczep', fontsize=8.5, color='white'); ax5.text(2, S.Z_SZ + 3, 'koło z piastą', fontsize=8.5, color='#333')
ax5.set_title('5. Zamknięte (przekrój przez oś klucza): nakrętka siedzi\n    pełnym gwintem na piaście koła — wieczka nie da się unieść.', fontsize=10.5, loc='left')
# 6. otwieranie
ax6 = fig.add_subplot(2, 3, 6); ax6.axis('off')
ax6.text(0, 0.95, '6. Otwieranie i zamykanie', fontsize=11, weight='bold', va='top')
ax6.text(0, 0.82, '• Klucz w szczelinę z przodu, ok. 2,2 obrotu:\n   nakrętka wkręca się w górę po piaście i unosi wieczko o 5,5 mm.\n\n'
                   '• Gdy zejdzie z gwintu, przechyla się przodem w dół\n   (oparta tyłem o kieszeń w płytce) i wieczko otwiera się do końca.\n\n'
                   '• Zamykanie: opuść wieczko, aż nakrętka oprze się o piastę,\n   i kręć kluczem w drugą stronę — nakrętka sama złapie gwint\n   (fazka od spodu), wieczko dociągnie się do korpusu.\n\n'
                   '• Do przedruku: szkatulka_zaczep + szkatulka_nakretka.\n   Wieczko i koło z piastą zostają te same.', fontsize=9.5, va='top', linespacing=1.35)
plt.tight_layout(h_pad=4.0)
out = 'podglad/szkatulka_zaczep_montaz.png'; fig.savefig(out, dpi=95, facecolor='white'); print(out)
