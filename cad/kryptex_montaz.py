# REBIRTH — ilustracja montażu kryptexu krok po kroku (prośba autora 2026-12-17) → cad/podglad/kryptex_montaz.png
# Części z kryptex.py (te same co STL). Uruchom z katalogu cad: python kryptex_montaz.py
import sys, math, numpy as np, time
sys.path.insert(0, '.')
import kryptex as K
import manifold3d as m3
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
sys.stdout.reconfigure(encoding='utf-8')
t0 = time.time()
O, TD, TG, S = K.obudowa(), K.tarcza_dol(), K.tarcza_gora(), K.szuflada()
P = {k: K.pierscien(k) for k in range(1, 6)}
MAG = K.walec(3.0, 3.0, -0.2).translate([*K.w_kryptex(*K.SLUPEK_HALL), 0]) if hasattr(K, 'SLUPEK_HALL') else None
print('części', round(time.time() - t0, 1))
BIA, ZLO, MAGC = np.array([0.95, 0.93, 0.88]), np.array([0.85, 0.66, 0.25]), np.array([0.45, 0.47, 0.52])
L = np.array([0.55, -0.35, 0.75]); L /= np.linalg.norm(L)
def tri(man):
    m = man.to_mesh(); v = np.asarray(m.vert_properties)[:, :3]; f = np.asarray(m.tri_verts); return v[f]
BUF = {}
def dodaj(ax, man, kol, dz=0.0, alpha=1.0):
    t = tri(man.translate([0, 0, dz]))
    n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
    s = 0.38 + 0.62 * np.clip(n @ L, 0, 1)
    c = np.clip(kol[None, :] * s[:, None], 0, 1)
    b = BUF.setdefault(ax, ([], [])); b[0].append(t); b[1].append(c)
def zrzut(ax):
    T, C = BUF.pop(ax); T, C = np.concatenate(T), np.concatenate(C)
    ax.add_collection3d(Poly3DCollection(T, facecolors=C, edgecolors='none', zorder=1))
def strzalka(ax, z0, z1, x=0, y=60, txt=None):
    ax.quiver(x, y, z0, 0, 0, z1 - z0, color='#c0392b', linewidth=2.4, arrow_length_ratio=0.18, zorder=5)
    if txt: ax.text(x, y + 5, (z0 + z1) / 2, txt, color='#c0392b', fontsize=9.5, ha='left', zorder=6)
def szczelina(ax, z0, z1):
    ax.plot([K.R_ZEW + 4, K.R_ZEW + 4], [0, 0], [z0, z1], color='#1f6fd1', lw=3, zorder=5)
    ax.text(K.R_ZEW + 4, -3, z1 + 4, 'szczelina (linia odczytu)', color='#1f6fd1', fontsize=8.5, ha='center', zorder=6)
def znaczniki(ax):
    for z0, z1 in ((H + 1.5, H + 9), (-9, -1.5)): ax.plot([K.R_ZEW + 2] * 2, [0, 0], [z0, z1], color='#1f6fd1', lw=4, zorder=5)
    ax.text(K.R_ZEW + 2, 0, H + 12, 'linia odczytu', color='#1f6fd1', fontsize=8.5, ha='center', zorder=6)
def osie(ax, z0, z1, tytul):
    ax.set_xlim(-60, 60); ax.set_ylim(-95, 95); ax.set_zlim(z0, z1); ax.set_box_aspect((120, 190, z1 - z0))
    zrzut(ax); ax.computed_zorder = False
    ax.view_init(elev=16, azim=-12); ax.set_axis_off(); ax.set_title(tytul, fontsize=11, loc='left', pad=2)
def ring(ax, k, dz, z_lab=None, opis=True):
    dodaj(ax, P[k][0], BIA, dz); dodaj(ax, P[k][1], ZLO, dz)
    if opis:
        z = K.z_pier(k) + K.H_PIER / 2 + dz
        ax.text(0, -K.R_ZEW - 12, z, f'pierścień {k}: „{K.KOD[k-1]}” nad szczeliną', fontsize=10, ha='right', color='#222', zorder=6, weight='bold')
H = K.H_CALOSC
fig = plt.figure(figsize=(16, 11), facecolor='white')
# 1
ax = fig.add_subplot(2, 3, 1, projection='3d')
dodaj(ax, O, BIA); dodaj(ax, S + TG, BIA, 55); dodaj(ax, TG, ZLO, 55)
strzalka(ax, H + 70, H + 10, txt='od góry'); szczelina(ax, K.Z_RURA_DOL, K.Z_KOL)
osie(ax, -5, H + 62, '1. Tarcza górna (złota) na klej na szufladę.\n    Szuflada od góry do obudowy, zęby w szczelinie, do końca.')
# 2
ax = fig.add_subplot(2, 3, 2, projection='3d')
dodaj(ax, O, BIA); dodaj(ax, S, BIA); dodaj(ax, TG, ZLO)
ring(ax, 1, -60); strzalka(ax, -55, -5, txt='od dołu'); szczelina(ax, K.Z_RURA_DOL, K.Z_KOL)
osie(ax, -65, H + 5, '2. Obudowa kołnierzem do góry. Pierścień 1 od dołu,\n    liczbą 11 nad szczeliną — przejeżdża aż pod kołnierz.')
# 3
ax = fig.add_subplot(2, 3, 3, projection='3d')
dodaj(ax, O, BIA); dodaj(ax, S, BIA); dodaj(ax, TG, ZLO); ring(ax, 1, 0, opis=False)
for i, k in enumerate(range(2, 6)): ring(ax, k, -22 * (i + 1))
strzalka(ax, -95, -10, txt='po kolei\n2, 3, 4, 5')
osie(ax, -105, H + 5, '3. Kolejno pierścienie 2, 3, 4, 5 — każdy swoją\n    liczbą nad szczeliną: 10, 8, 3, 15.')
# 4
ax = fig.add_subplot(2, 3, 4, projection='3d')
dodaj(ax, O, BIA); [ring(ax, k, 0, opis=False) for k in range(1, 6)]
dodaj(ax, S, BIA, 40); dodaj(ax, TG, ZLO, 40); strzalka(ax, H + 5, H + 40, txt='wysuwa się')
ax.text(0, -K.R_ZEW - 12, H / 2, 'kod na szczelinie:\n11 · 10 · 8 · 3 · 15', fontsize=10, ha='right', color='#222', weight='bold', zorder=6)
for z0, z1 in ((-9, -1.5),): ax.plot([K.R_ZEW + 2] * 2, [0, 0], [z0, z1], color='#1f6fd1', lw=4, zorder=5)
osie(ax, -12, H + 48, '4. TEST przed klejeniem: kod na szczelinie → szuflada\n    wychodzi; jeden pierścień o 1 dalej → blokuje.')
# 5
ax = fig.add_subplot(2, 3, 5, projection='3d')
dodaj(ax, O, BIA); dodaj(ax, S, BIA); dodaj(ax, TG, ZLO); [ring(ax, k, 0, opis=False) for k in range(1, 6)]
dodaj(ax, TD, ZLO, -30)
if MAG is not None: dodaj(ax, MAG, MAGC, -40)
strzalka(ax, -38, -4, txt='klej na rurę')
ax.text(0, -K.R_ZEW - 12, -34, 'tarcza dolna (złota),\nznacznik przy szczelinie;\nod spodu magnes 6×3', fontsize=9, ha='right', color='#222', zorder=6)
osie(ax, -48, H + 5, '5. Tarcza dolna na klej (gniazdo 1,2 mm na rurę),\n    uważaj na pierścień 5. Magnes 6×3 od spodu.')
# 6
ax = fig.add_subplot(2, 3, 6, projection='3d')
dodaj(ax, TD, ZLO); dodaj(ax, O, BIA); dodaj(ax, S, BIA); dodaj(ax, TG, ZLO); [ring(ax, k, 0, opis=False) for k in range(1, 6)]
znaczniki(ax)
ax.text(0, -K.R_ZEW - 12, H / 2, 'na linii odczytu od góry:\n11 · 10 · 8 · 3 · 15', fontsize=10, ha='right', color='#222', weight='bold', zorder=6)
osie(ax, -12, H + 16, '6. Gotowe: Ø80 × 62 mm.\n    Pierścienie od góry: 1 · 2 · 3 · 4 · 5.')
fig.suptitle('REBIRTH — montaż kryptexu', fontsize=15, x=0.02, ha='left')
plt.tight_layout(rect=(0, 0, 1, 0.96))
fig.savefig('podglad/kryptex_montaz.png', dpi=90)
print('gotowe', round(time.time() - t0, 1))
