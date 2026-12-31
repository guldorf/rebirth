# REBIRTH — wzory do modelu 3D (docs/model.html): kontury pasków czytane wprost z plików do druku, w mm.
# Od 2026-12-31 tylko dach wieży i folia chromowa — ścianki, segmenty, sześciokąty i klapka są w modelu prawdziwymi bryłami (cad/model_czesci.py).
# Uruchom po zmianie dachu albo folii: python cad/model_wzor.py → docs/model_wzor.js
import os, json
import numpy as np, trimesh, manifold3d as m3
TU = os.path.dirname(os.path.abspath(__file__)); W = {}
def st(n):
    t = trimesh.load(os.path.join(TU, 'stl', n)); t.merge_vertices()
    return m3.Manifold(m3.Mesh(np.asarray(t.vertices, np.float32), np.asarray(t.faces, np.uint32)))
def sr(m): b = m.bounding_box(); return (b[2] + b[5]) / 2
def zap(nazwa, cs, f=lambda p: p):
    W[nazwa] = [[round(float(v), 1) for q in p for v in f(q)] for p in cs.simplify(0.08).to_polygons() if len(p) > 2]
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
