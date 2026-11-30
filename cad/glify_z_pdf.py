# REBIRTH — wyciąga glify z pliku autora (glyphs.pdf: 3 koncentryczne pierścienie) do cad/glify.json.
# Każdy glif: lista wielokątów (mm, środek pierścieni = 0,0, oś Y w górę), pierścień 0 = zewnętrzny,
# kąt środka glifu (stopnie, zgodnie z ruchem wskazówek od godziny 12) i promień środka.
# Skala: SKALA mm na punkt PDF (zewnętrzny brzeg pierścienia z pliku → R_ZEW mm).
# Uruchomienie: python cad/glify_z_pdf.py "<ścieżka do glyphs.pdf>"
import json, math, os, sys
import pymupdf
from shapely.geometry import Polygon, MultiPolygon
from shapely.ops import unary_union

PDF = sys.argv[1] if len(sys.argv) > 1 else r"C:\Users\krzys\Documents\_MEGA\projekty\2022-01-17 escape room\2022-12-28 stargate\glyphs.pdf"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'glify.json')
R_ZEW = 80.0                       # mm: zewnętrzny brzeg zewnętrznego pierścienia na pudełku

def bez(p0, p1, p2, p3, n=10):
    return [((1-t)**3*p0.x + 3*(1-t)**2*t*p1.x + 3*(1-t)*t**2*p2.x + t**3*p3.x,
             (1-t)**3*p0.y + 3*(1-t)**2*t*p1.y + 3*(1-t)*t**2*p2.y + t**3*p3.y) for t in (i / n for i in range(1, n + 1))]

def ksztalt(d):
    subs, cur, last = [], [], None
    for it in d['items']:
        if it[0] == 'l':
            a, b = it[1], it[2]
            if last is None or math.dist((a.x, a.y), last) > 0.05:
                if len(cur) > 2: subs.append(cur)
                cur = [(a.x, a.y)]
            cur.append((b.x, b.y)); last = (b.x, b.y)
        elif it[0] == 'c':
            a = it[1]
            if last is None or math.dist((a.x, a.y), last) > 0.05:
                if len(cur) > 2: subs.append(cur)
                cur = [(a.x, a.y)]
            cur += bez(*it[1:5]); last = cur[-1]
        elif it[0] == 're':
            r = it[1]; subs.append([(r.x0, r.y0), (r.x1, r.y0), (r.x1, r.y1), (r.x0, r.y1)])
    if len(cur) > 2: subs.append(cur)
    g = None
    for s in subs:
        p = Polygon(s).buffer(0)
        g = p if g is None else g.symmetric_difference(p)      # parzysto-nieparzyście: dziury w glifach
    return g

doc = pymupdf.open(PDF); page = doc[0]; D = page.get_drawings()
kola = [d for d in D if d['type'] == 's' and d['rect'].x1 < 760]
cx = (kola[0]['rect'].x0 + kola[0]['rect'].x1) / 2; cy = (kola[0]['rect'].y0 + kola[0]['rect'].y1) / 2
promienie = sorted({round((d['rect'].x1 - d['rect'].x0) / 2, 1) for d in kola}, reverse=True)
SKALA = R_ZEW / promienie[0]
granice = [promienie[0], promienie[1], promienie[3], promienie[5]]   # zew., [linia], środ., [linia], wewn.
kawalki = []
for d in D:
    if d['type'] != 'fs' or d['rect'].x1 > 760 or d.get('fill') is None or sum(d['fill']) > 1: continue
    g = ksztalt(d)
    if g is None or g.is_empty: continue
    c = g.centroid; r = math.hypot(c.x - cx, c.y - cy)
    ring = 0 if r > promienie[1] else 1 if r > promienie[3] else 2
    kawalki.append((ring, g))

wynik = {'skala_mm_na_pt': SKALA, 'pierscienie_mm': [round(v * SKALA, 2) for v in promienie], 'glify': []}
for ring in range(3):
    ks = [g for rr, g in kawalki if rr == ring]
    katy = [math.degrees(math.atan2(g.centroid.x - cx, -(g.centroid.y - cy))) % 360 for g in ks]
    # glify stoją co równy kąt: szukamy najmniejszej liczby pól N, w której każde pole ma glif,
    # a kawałki leżą blisko środka pola; kawałki z jednego pola = jeden glif (np. dwa trójkąty)
    best = None
    for N in range(6, 60):
        sp = 360 / N
        faza = math.degrees(math.atan2(sum(math.sin(math.radians(a * N)) for a in katy),
                                       sum(math.cos(math.radians(a * N)) for a in katy))) / N
        pola = [round((a - faza) / sp) % N for a in katy]
        reszta = max(abs(((a - faza) / sp - round((a - faza) / sp))) for a in katy)
        if len(set(pola)) == N and reszta < 0.3:
            best = (N, faza, pola); break
    N, faza, pola = best
    grupy = [unary_union([g for g, p in zip(ks, pola) if p == k]) for k in range(N)]
    for gr in grupy:
        c = gr.centroid
        ang = math.degrees(math.atan2(c.x - cx, -(c.y - cy))) % 360
        geoms = gr.geoms if isinstance(gr, MultiPolygon) else [gr]
        polys = []
        for p in geoms:
            polys.append({'zew': [[round((x - cx) * SKALA, 3), round(-(y - cy) * SKALA, 3)] for x, y in p.exterior.coords[:-1]],
                          'dziury': [[[round((x - cx) * SKALA, 3), round(-(y - cy) * SKALA, 3)] for x, y in h.coords[:-1]] for h in p.interiors]})
        wynik['glify'].append({'pierscien': ring, 'kat': round(ang, 2), 'r': round(math.hypot(c.x - cx, c.y - cy) * SKALA, 2), 'poly': polys})
wynik['glify'].sort(key=lambda g: (g['pierscien'], g['kat']))
for ring in range(3):
    n = [g for g in wynik['glify'] if g['pierscien'] == ring]
    print(f'pierścień {ring}: {len(n)} glifów, kąty:', ' '.join(f"{g['kat']:.0f}" for g in n))
print('promienie linii (mm):', wynik['pierscienie_mm'])
json.dump(wynik, open(OUT, 'w', encoding='utf-8'))
print('zapisano', OUT)
