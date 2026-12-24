# REBIRTH — folia chromowa na płytę z trybami, wersja w PASKI jak na wieży (autor 2026-12-24): pionowe ścieżki 2,03 mm co 6,8 mm,
# ze skokami pod 45° na sąsiedni tor, zaokrąglone zgięcia i końce, bez kropek. Zostają chromowe paski, tło schodzi jednym kawałkiem
# (te same linie pozwalają też zostawić tło, a wybrać paski). Otwory i trzpienie z cad/folia_trybow.py; paski omijają je z zapasem.
# Obrys to pełny prostokąt — paski omijają dawne wycięcie na przewody, więc folia pasuje do płyty z wycięciem i bez.
# Wynik: cad/folia/folia_tryby_paski.dxf, .svg, cad/podglad/folia_tryby_paski.png
import os, sys, math, json, io, contextlib, random, glob
import numpy as np, manifold3d as m3, trimesh
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()): import folia_trybow as F, scianka_wzor as SW
from PIL import Image, ImageDraw, ImageFont
TU, CS, NZ = F.TU, m3.CrossSection, m3.FillRule.NonZero
KROK, R, ODST = SW.KROK, SW.SZER / 2, SW.ODST
MARG, ZAP = 3.0, 1.6                          # od krawędzi folii; od brzegu otworu do brzegu paska
X0, Y0, X1, Y1 = F.X0, F.Y0, F.X1, F.Y1
N = int((X1 - X0 - 2 * (MARG + R)) / KROK) + 1; XT = (X0 + X1 - (N - 1) * KROK) / 2; X = lambda k: XT + k * KROK
D0, G0 = Y0 + MARG + R, Y1 - MARG - R
S, V = np.meshgrid(np.arange(X0, X1 + .5, .5), np.arange(Y0, Y1 + .5, .5), indexing='ij'); wolne = np.ones(S.shape, bool)
for x, y, d in F.kola: wolne &= np.hypot(S - x, V - y) > d / 2 + ZAP + R
wolne &= ~((S > 276.5 - R - 1) & (S < 285.5 + R + 1) & (V < F.b[1] + 10 + R + 1))      # dawne wycięcie na przewody
def losuj(ziarno):
    rnd = random.Random(ziarno); odl = np.full(S.shape, 999.0); wyn = []
    for pr in range(2600):
        k = rnd.randrange(N); dl = 58 if pr < 500 else 28 if pr < 1300 else 10
        v0 = D0 if rnd.random() < .45 else rnd.uniform(D0, G0 - dl); v1 = G0 if rnd.random() < .45 else rnd.uniform(v0 + dl, max(v0 + dl, G0))
        pts, v = [(X(k), v0)], v0
        for _ in range(rnd.choice([0, 1, 1, 2, 2, 3])):
            if v1 - v - KROK - 8 <= 0: break
            vj, ki = rnd.uniform(v + 4, v1 - KROK - 4), rnd.choice([-1, 1])
            if not 0 <= k + ki < N: break
            pts += [(X(k), vj), (X(k + ki), vj + KROK)]; k += ki; v = vj + KROK
        pts.append((X(k), v1))
        q = np.concatenate([np.linspace(a, b, int(math.dist(a, b) * 2) + 2) for a, b in zip(pts[:-1], pts[1:])])
        i, j = np.rint((q[:, 0] - X0) * 2).astype(int), np.rint((q[:, 1] - Y0) * 2).astype(int)
        if not wolne[i, j].all() or odl[i, j].min() < ODST + .3: continue
        wyn.append(pts)
        for a, b in zip(pts[:-1], pts[1:]):
            dx, dy = b[0] - a[0], b[1] - a[1]; t = np.clip(((S - a[0]) * dx + (V - a[1]) * dy) / (dx * dx + dy * dy), 0, 1)
            odl = np.minimum(odl, np.hypot(a[0] + t * dx - S, a[1] + t * dy - V))
    return wyn
dlug = lambda w: sum(math.dist(a, b) for l in w for a, b in zip(l[:-1], l[1:]))
linie = max((losuj(s) for s in range(24, 34)), key=dlug)
fol = SW.sciezki_2d(linie).simplify(0.01); obrys = CS([[(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)]], NZ)
otw = CS.batch_boolean([CS.circle(d / 2, 96).translate([x, y]) for x, y, d in F.kola], m3.OpType.Add)
KONT = [np.asarray(p) for p in fol.to_polygons()] + [np.array([(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)])]
L = ['0', 'SECTION', '2', 'HEADER', '9', '$ACADVER', '1', 'AC1009', '9', '$INSUNITS', '70', '4', '0', 'ENDSEC', '0', 'SECTION', '2', 'ENTITIES']
for p in KONT:
    L += ['0', 'POLYLINE', '8', 'CIECIE', '66', '1', '70', '1', '10', '0.0', '20', '0.0', '30', '0.0']
    for x, y in p: L += ['0', 'VERTEX', '8', 'CIECIE', '10', f'{x - X0:.3f}', '20', f'{y - Y0:.3f}', '30', '0.0']
    L += ['0', 'SEQEND', '8', 'CIECIE']
for x, y, d in F.kola: L += ['0', 'CIRCLE', '8', 'CIECIE', '10', f'{x - X0:.3f}', '20', f'{y - Y0:.3f}', '30', '0.0', '40', f'{d / 2:.3f}']
open(os.path.join(F.OUT, 'folia_tryby_paski.dxf'), 'w', newline='\r\n').write('\n'.join(L + ['0', 'ENDSEC', '0', 'EOF', '']))
w, h = X1 - X0, Y1 - Y0; d = ' '.join('M' + ' L'.join(f'{x - X0:.3f} {Y1 - y:.3f}' for x, y in p) + ' Z' for p in KONT)
open(os.path.join(F.OUT, 'folia_tryby_paski.svg'), 'w', encoding='utf-8').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.3f}mm" height="{h:.3f}mm" viewBox="0 0 {w:.3f} {h:.3f}">\n<g fill="none" stroke="#ff0000" stroke-width="0.1">\n<path d="{d}"/>\n' + ''.join(f'<circle cx="{x - X0:.3f}" cy="{Y1 - y:.3f}" r="{q / 2:.3f}"/>\n' for x, y, q in F.kola) + '</g>\n</svg>\n')
cz = fol.decompose(); ANT = (208.5, -79.5); okno = CS.circle(20, 96).translate(ANT)
print(f'folia {w:.0f} × {h:.0f} mm; pasków {len(linie)}, kawałków {len(cz)}, najkrótszy {min(dlug([l]) for l in linie):.0f} mm, łącznie {dlug(linie) / 1000:.1f} m; chrom {fol.area() / obrys.area() * 100:.0f} %, w kole Ø40 przed anteną {(fol ^ okno).area() / okno.area() * 100:.0f} %')
print('paski / otwory:', round((fol ^ otw).area(), 3), '| paski / trzpienie:', round((fol ^ F.M.slice(F.Z0 + .02)).area(), 3), '| paski poza płytą:', round((fol - F.plyta).area(), 3), '| paski poza obrysem:', round((fol - obrys).area(), 3),
      '| tło w jednym kawałku:', len((obrys - fol - otw).decompose()) == 1, '| najwęższa szczelina między paskami ≥ 2,5 mm:', len(fol.offset(1.25, m3.JoinType.Round).decompose()) == len(cz))
P, ss = 5.6, 2; f = lambda n: ImageFont.truetype(r'C:\Windows\Fonts\arialbd.ttf', n * ss); HF = int(h * P); WW, HH = int(w * P) + 80, 2 * HF + 330
im = Image.new('RGB', (WW * ss, HH * ss), '#f6f2e9'); d_ = ImageDraw.Draw(im); PL, CH = '#3a2c20', '#d3dae0'
def maska(y0, cs):
    mk = Image.new('L', im.size, 0); dm = ImageDraw.Draw(mk)
    for p in sorted((np.asarray(p) for p in cs.to_polygons()), key=lambda p: -np.ptp(p[:, 0]) * np.ptp(p[:, 1])):
        a = np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]); dm.polygon([((40 + (x - X0) * P) * ss, (y0 + (Y1 - y) * P) * ss) for x, y in p], fill=255 if a > 0 else 0)
    return mk
y1, y2 = 105, 105 + HF + 130
d_.text((40 * ss, 18 * ss), 'Folia chromowa w paski jak na wieży: 293 × 97 mm, widok od przodu', font=f(28), fill='#2a241c')
d_.text((40 * ss, 60 * ss), 'jasne = chromowe paski, ciemne = płyta (tło folii zdjęte), szare = otwory', font=f(20), fill='#2a241c')
d_.text((40 * ss, (y1 + HF + 15) * ss), 'To samo z prawdziwymi trybami przed folią', font=f(22), fill='#2a241c')
d_.text((40 * ss, (y2 + HF + 14) * ss), '', font=f(20), fill='#2a241c')
for y in (y1, y2): im.paste(PL, (0, 0), maska(y, obrys)); im.paste(CH, (0, 0), maska(y, fol))
im.paste('#8d8478', (0, 0), maska(y1, otw))
MIEDZ = ['#b8693a', '#a55a2e', '#c9a24a', '#b06a3c', '#8c6a3a', '#a55a2e', '#b8693a', '#c9a24a', '#a55a2e']
for k in json.load(open(os.path.join(TU, 'tryby_uklad.json'), encoding='utf-8'))['kola']:
    s = trimesh.load(glob.glob(os.path.join(TU, 'stl', 'tryby', f"kolo_{k['nr']:02d}_*.stl"))[0]); s.merge_vertices()
    c = m3.Manifold(m3.Mesh(np.asarray(s.vertices, np.float32), np.asarray(s.faces, np.uint32)))
    c = max((c.slice(float(s.bounds[0, 2] + q * np.ptp(s.bounds[:, 2]))) for q in (.15, .3, .5, .8)), key=lambda x: x.area()).scale([1, -1]).translate([k['u'], -k['t']])
    im.paste(MIEDZ[k['nr']], (0, 0), maska(y2, c))
im.resize((WW, HH), Image.LANCZOS).save(os.path.join(TU, 'podglad', 'folia_tryby_paski.png'))
