# REBIRTH — wzory do modelu 3D (docs/model.html): kontury pasków czytane wprost z plików do druku, w mm.
# Układ ścianek i segmentów: x 0…110 (między osiami zawiasów), y 0 przód … 300 tył. Sześciokąt przedni: środek (0, 0), a w prawo,
# b w stronę zawiasu, widok z góry na rozłożoną grę (wnętrze pudełka u góry). Tylny: x − 55, y od osi zawiasu do tyłu.
# Uruchom po zmianie wzoru ścianek, segmentów 1–3, sześciokątów albo folii: python cad/model_wzor.py → docs/model_wzor.js
import os, json, math
import numpy as np, trimesh, manifold3d as m3
from wymiary import W as SZ
TU = os.path.dirname(os.path.abspath(__file__)); W = {}
def st(n):
    t = trimesh.load(os.path.join(TU, 'stl', n)); t.merge_vertices()
    return m3.Manifold(m3.Mesh(np.asarray(t.vertices, np.float32), np.asarray(t.faces, np.uint32)))
def sr(m): b = m.bounding_box(); return (b[2] + b[5]) / 2
def zap(nazwa, cs, f=lambda p: p):
    W[nazwa] = [[round(float(v), 1) for q in p for v in f(q)] for p in cs.simplify(0.08).to_polygons() if len(p) > 2]
for n in range(1, 7):
    kat = 'pudelko_wzor' if n == 6 else '../wejscie'; m = st(f'{kat}/scianka_{n}_sciezki_zewn.stl'); zap(f'z{n}', m.slice(sr(m)))
    if n in (4, 5, 6): m = st(f'{kat}/scianka_{n}_bialy_wewn.stl'); zap(f'w{n}', m.slice(sr(m)))
for n in (2, 3):                                                              # blat: wierzch (plik odwrócony blatem do stołu) + białe pasy tacki
    m = st(f'pudelko_wzor/segment_{n}_wewn_bialy.stl').mirror([1, 0, 0]).translate([SZ, 0, 0]); t = st(f'pudelko_wzor/segment_{n}_zewn_bialy.stl')
    zap(f'w{n}', m.slice(0.3) + t.slice(t.bounding_box()[5] - 0.3))
m = st('sloty/segment1_dno_sciezki.stl').translate([0, -300, 0]).rotate([180, 0, 0])   # plik leży licem do stołu
zap('dno1', m.slice(sr(m)))
def przod(q):                                                                 # widok od przodu → z góry na rozłożony: lustro i obrót o 210°
    x, y, a = -q[0], q[1], math.radians(210); return (x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a))
m = st('pudelko_wzor/szesciokat_przod_korpus_sciezki_zewn.stl'); zap('hp_z', m.slice(sr(m)), przod)
m = st('pudelko_wzor/szesciokat_przod_korpus_znacznik.stl'); zap('hp_zn', m.slice(sr(m)), przod)
m = st('pudelko_wzor/szesciokat_przod_pokrywa_bialy_wewn.stl').rotate([180, 0, 0]); zap('hp_w', m.slice(sr(m)), przod)   # plik leży stroną zamka do stołu
tyl = lambda q: (q[0] - SZ / 2, q[1])
m = st('pudelko_wzor/szesciokat_tyl_sciezki_zewn.stl'); zap('ht_z', m.slice(sr(m)), tyl)
m = st('pudelko_wzor/szesciokat_tyl_bialy_wewn.stl'); zap('ht_w', m.slice(sr(m)), tyl)
b = st('pudelko_wzor/szesciokat_tyl_baza.stl'); p = max(b.slice(3.0).to_polygons(), key=lambda p: np.ptp(np.asarray(p)[:, 0])); W['ht_o'] = [[round(float(v), 1) for q in p for v in tyl(q)]]
# dach wieży: od 2026-12-29 osobny plik, leży jak w wieży (góra stołu = ściana 0): y pliku odwrotnie niż dotąd (był dachem do stołu)
d_ = st('wieza_v2/wieza_4_dach_sciezki.stl'); zap('dach', d_.slice(sum(d_.bounding_box()[k] for k in (2, 5)) / 2), lambda q: (-q[0], -q[1]))
L = open(os.path.join(TU, 'folia', 'folia_tryby_paski.dxf')).read().split('\n'); pts, P = [], []       # folia: punkty od lewego dolnego rogu
for i in range(0, len(L) - 1, 2):
    if (L[i], L[i + 1]) == ('0', 'VERTEX'): pts.append((float(L[i + 5]), float(L[i + 7])))
    if (L[i], L[i + 1]) == ('0', 'SEQEND'): P.append(pts); pts = []
zap('folia', m3.CrossSection([np.array(p) for p in P if np.ptp(np.array(p)[:, 0]) < 250], m3.FillRule.NonZero))
pl = os.path.join(TU, '..', 'docs', 'model_wzor.js')
open(pl, 'w', encoding='utf-8', newline='\n').write('// REBIRTH — kontury pasków do modelu 3D (generuje cad/model_wzor.py z plików do druku; nie edytować ręcznie)\nconst WZOR = ' + json.dumps(W, separators=(',', ':')) + ';\n')
print({k: (len(v), [round(min(min(p[::2]) for p in v)), round(max(max(p[::2]) for p in v)), round(min(min(p[1::2]) for p in v)), round(max(max(p[1::2]) for p in v))]) for k, v in W.items()}); print(os.path.getsize(pl) // 1024, 'kB')
