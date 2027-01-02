# REBIRTH — zamknięte pudełko w przekroju: luzy leżącej wieży do pleksy trybów, klapy nieba i blatu (2026-12-24, po pytaniu autora
# „czy po odbiciu wieża się zamyka poprawnie?”). Wieża z plików STL (pierścienie 1, 2), kołnierz z szesciokat_tyl_baza.stl.
# Układ jak w schowek_tryby_przekroj.py: środek pudełka (0, 0), segment 2 ma normalną 0°. Uruchom: python cad/zamkniete_pudelko.py
import os, math
import numpy as np, manifold3d as m3, trimesh, shapely, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from shapely.geometry import Polygon
from shapely import affinity
from shapely.ops import unary_union
from wymiary import W as BOK, SR, AP_OS
import schowek_tryby_przekroj as PR, schowek_tryby_boki as BK, schowek_niebo as N, szesciokat_tyl as ST
AP_Z = AP_OS + 3.0           # lico ZEWNĘTRZNE ścianek (oś zawiasu w połowie grubości 6 mm; do 2026-12-24 błędnie AP_OS)
TU = os.path.dirname(os.path.abspath(__file__)); STL = lambda f: trimesh.load(os.path.join(TU, 'stl', f))
B, nn, u = np.array(PR._U['B']), np.array(PR._U['n']), np.array(PR._U['u']); P = lambda t, d: tuple(B + u * t + nn * d); L = PR.PLEKSA_T
pleksa = Polygon([P(0, 0), P(L, 0), P(L, -PR.PLEKSA_GR), P(0, -PR.PLEKSA_GR)])
bok = unary_union([Polygon([P(*q) for q in w]) for w in BK.BOK2D.to_polygons()])
n3, t3 = np.array([.5, math.sqrt(3) / 2]), np.array([-math.sqrt(3) / 2, .5])
zN = lambda g: affinity.affine_transform(g, [t3[0], -n3[0], t3[1], -n3[1], n3[0] * AP_Z - t3[0] * SR, n3[1] * AP_Z - t3[1] * SR])
klapa = zN(unary_union([N.KLAPA, N.LISTWA]))
def scianka(a):
    a = math.radians(a); n, t = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    return Polygon([tuple(n * r + t * s) for r, s in ((AP_Z, 3.4 - SR), (AP_Z, SR - 3.4), (AP_Z - 6, SR - 3.4), (AP_Z - 6, 3.4 - SR))])
SC = {2: 0, 3: 60, 4: 120, 6: 180, 5: 240, 1: 300}; sc = {k: scianka(a) for k, a in SC.items()}
def przekroj(m, z):
    m.merge_vertices(); b = m3.Manifold(m3.Mesh(np.asarray(m.vertices, np.float32), np.asarray(m.faces, np.uint32)))
    assert b.status() == m3.Error.NoError and b.volume() > 0
    g = Polygon()
    for p in sorted((Polygon(np.asarray(w)) for w in b.slice(z).to_polygons()), key=lambda p: -p.area): g = g.symmetric_difference(p.buffer(0))
    return affinity.affine_transform(g, [0, 1, -1, 0, PR.OS_WIEZY[0] - 0.2, 0])           # układ pliku (ściana 0 w +y) → pudełko
p1, p2 = STL('wieza_v2/wieza_1_dol_baza.stl'), STL('wieza/wieza_2_srodek.stl')
prz = [przekroj(p1, z) for z in (3, 30, 60, 85, 104)] + [przekroj(p2, z) for z in (5, 40, 72)]; wieza = unary_union(prz)
q = STL('pudelko_wzor/szesciokat_tyl_baza.stl'); q = np.vstack([q.vertices, trimesh.sample.sample_surface(q, 60000, seed=1)[0]]) - [0, 0, ST.ZO]
q = np.c_[q[:, 0], -q[:, 2], q[:, 1]] + [0, ST.OS_Y, ST.ZO]; q = q[(q[:, 1] > 296.3) & (q[:, 1] < 300) & (q[:, 2] > 6.3)]
kol = shapely.distance(bok, shapely.points(AP_Z - q[:, 2], q[:, 0] - SR)).min()
W = {'klapa nieba → pleksa': pleksa.distance(klapa), 'klapa nieba → bok trybów': bok.distance(klapa), 'wieża → pleksa trybów': pleksa.distance(wieza), 'kołnierz → bok schowka': kol, 'wieża → klapa nieba': klapa.distance(wieza), 'wieża → segment 1': sc[1].distance(wieza), 'wieża → segment 3': sc[3].distance(wieza)}
for k, v in W.items(): print(f'{k:26s} {v:.2f} mm'); assert v > 1.0, k
# pokrętło klapki slotów (segment 1, y 150) pod leżącą wieżą: przekroje pierścienia 2 na długości pokrętła, 0,6 mm na segmenty z gwiazdozbiorami
import klapka_slotow as KS
nk, tk = (np.array(q) for q in ((0.5, -math.sqrt(3) / 2), (math.sqrt(3) / 2, 0.5)))
pok = Polygon([tuple(nk * (AP_Z - KS.DNO_P - KS.FT - 0.2 - z) + tk * x) for x, z in [(r, z) for r, z in KS.POK_PROFIL] + [(-r, z) for r, z in KS.POK_PROFIL[::-1]]]).buffer(0)
wz = unary_union([przekroj(STL('wieza/wieza_2_srodek.stl'), z) for z in (24, 32, 40, 48, 58)])
lp = wz.distance(pok); print(f'{"pokrętło klapki → wieża":26s} {lp:.2f} mm (autor: min. 5)'); assert lp > 4.95
ram = Polygon([tuple(nk * (AP_Z - z) + tk * x) for x, z in ((6.6 - SR, 6), (6.6 - SR, KS.DNO_P + KS.FT), (SR - 6.6, KS.DNO_P + KS.FT), (SR - 6.6, 6))])
lr = wieza.distance(ram); print(f'{"ramka i klapka → wieża":26s} {lr:.2f} mm (autor: min. 5; nad segmentami z gwiazdozbiorami 0,6 mniej); → bok schowka trybów {bok.distance(ram):.2f}, pleksa {pleksa.distance(ram):.2f}'); assert lr > 4.95 and bok.distance(ram) > 1
# uchwyty na końcach klapki (2027-01-02): x klapki + = dalej od segmentu 2; pudełko zamknięte i składanie segmentu 1 na zawiasie 1|2
uch = Polygon([tuple(nk * (AP_Z - KS.DNO_P - KS.FT - z) - tk * x) for x, z in ((KS.UCH_X[0], 0), (KS.UCH_X[1], 0), (KS.UCH_X[1], KS.UCH_H), (KS.UCH_X[0], KS.UCH_H))])
rdz = Polygon([(23.0 + 62 * math.cos(math.radians(q_)), 62 * math.sin(math.radians(q_))) for q_ in range(30, 390, 60)])
os12 = tuple(nk * AP_OS + tk * SR); ruch = min(wieza.union(rdz).distance(affinity.rotate(uch, k_, origin=os12)) for k_ in range(0, 61, 3))
lu = [g_.distance(uch) for g_ in (wieza, rdz, unary_union([bok, pleksa]))]
print(f'{"uchwyty klapki → wieża":26s} {lu[0]:.2f} mm, → szkatułka rdzenia {lu[1]:.2f}, → tryby {lu[2]:.2f}; najbliżej w czasie składania {ruch:.2f}'); assert min(*lu, ruch) > 4.95
fig, (a, b) = plt.subplots(1, 2, figsize=(15, 8), gridspec_kw=dict(width_ratios=[1.25, 1]))
for ax in (a, b):
    def rys(g, c, **k):
        for p in getattr(g, 'geoms', [g]): ax.add_patch(plt.Polygon(np.asarray(p.exterior.coords), fc=c, ec='#333', lw=.8, **k)); [ax.add_patch(plt.Polygon(np.asarray(i.coords), fc='white', ec='#333', lw=.6)) for i in p.interiors]
    for g in sc.values(): rys(g, '#d9c79a')
    rys(prz[3], '#c9a24a'); rys(pleksa, '#8ec5e8'); rys(klapa, '#3c4f86'); rys(ram, '#b99a5a'); rys(pok, '#8a5a1c'); rys(uch, '#c0392b'); ax.set_aspect('equal'); ax.axis('off')
for k, d in SC.items(): a.text((AP_OS + 13) * math.cos(math.radians(d)), (AP_OS + 13) * math.sin(math.radians(d)), f'{"ścianka" if k == 6 else "segment"} {k}', ha='center', va='center', fontsize=12, rotation={0: -90, 180: 90, 60: -30, 240: -30, 120: 30, 300: 30}[d])
a.text(19, 0, 'wieża', ha='center', fontsize=15); a.text(-76, -30, 'tryby', ha='center', fontsize=13); a.text(-6, 88, 'niebo', ha='center', fontsize=13, color='#3c4f86')
a.set_xlim(-118, 118); a.set_ylim(-118, 118); a.set_title('Zamknięte pudełko od końca, segmenty 110 mm', fontsize=15)
r = np.array([-46.0, -29.0]); a.add_patch(plt.Circle(r, 22, fill=False, ec='#b3261e', lw=2)); b.set_xlim(r[0] - 20, r[0] + 20); b.set_ylim(r[1] - 24, r[1] + 24)
b.text(-30.5, -14, 'wieża', fontsize=14, ha='center', va='center'); b.text(-60.5, -35, 'pleksa 3 mm', fontsize=13, rotation=-63, ha='center', va='center')
b.set_title(f'Powiększenie: luz {W["wieża → pleksa trybów"]:.1f} mm (przy segmentach 100 mm: 7,3)'.replace('.', ','), fontsize=15, color='#b3261e')
fig.tight_layout(); fig.savefig(os.path.join(TU, 'podglad', 'zamkniete_pudelko.png'), dpi=95); print('podgląd: cad/podglad/zamkniete_pudelko.png')
