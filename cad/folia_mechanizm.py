# REBIRTH — folia chromowa z mechanizmem zegarka (autor 2026-12-23, wzór: rysunek mechanizmu i zdjęcie werku): chromowe koła
# zachodzące na siebie, mostki, dźwignie, śrubki i kamienie. Zostaje folia = części, wycięte = tło i szczeliny między częściami.
# Te same otwory i obrys co cad/folia_trybow.py. Przed anteną ESP32-S3 otwarty wieniec zębaty (podstawka: u 146–212, t 60–99, antena w stronę wieży).
# Wynik: cad/folia/folia_tryby_mechanizm.dxf, .svg, cad/podglad/folia_tryby_mechanizm.png
import os, sys, math, json, io, contextlib
import numpy as np, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()): import folia_trybow as F
from PIL import Image, ImageDraw
TU = F.TU; CS = m3.CrossSection; NZ = m3.FillRule.NonZero; RND = m3.JoinType.Round
UKL = json.load(open(os.path.join(TU, 'tryby_uklad.json'), encoding='utf-8'))
SZ, MIN_F, MIN_W, ROW = 1.0, 1.1, 0.8, 1.0               # szczelina między częściami; najwęższy pasek folii; najwęższe wycięcie
ESP = (146, 60, 66, 39); ANT = (ESP[0] + 66 - 3.5, ESP[1] + 19.5)       # podstawka: u, t, długość, szerokość; środek anteny
def kr(r, x=0, y=0, n=96): return CS.circle(r, n).translate([x, y])
def off(c, r): return c.simplify(0.006).offset(r, RND, 2.0, 32).simplify(0.006)
def suma(l): return CS.batch_boolean(l, m3.OpType.Add)
def pol(r, a): return [r * math.cos(a), r * math.sin(a)]
def pier(r, w): return kr(r + w / 2, n=160) - kr(r - w / 2, n=160)
def zeby(R, z, h):
    p = 2 * math.pi / z; w = [kr(R - h, n=180)]
    for k in range(z):
        a = k * p; w.append(CS([np.array([pol(R - h - .4, a - p * .28), pol(R - h - .4, a + p * .28), pol(R - h * .3, a + p * .22), pol(R, a + p * .12), pol(R, a - p * .12), pol(R - h * .3, a - p * .22)])], NZ))
    return suma(w)
def okna(R0, R1, n, w0, w1, luk=0.0, zr=1.0):
    pas = []
    for k in range(n):
        a0 = 2 * math.pi * k / n; L, P_ = [], []
        for s in np.linspace(0, 1, 21):
            r = R0 - 1 + (R1 - R0 + 2) * s; a = a0 + luk * s * s; w = (w0 + (w1 - w0) * s) / 2; c, t = np.array(pol(r, a)), np.array([-math.sin(a), math.cos(a)])
            L.append(c + t * w); P_.append(c - t * w)
        pas.append(CS([np.array(P_ + L[::-1])], NZ))
    return off(off(kr(R1, n=160) - kr(R0) - suma(pas), -zr), zr)
def piasta(R): return pier(R * .15 + 1.6, ROW) if R > 13 else CS()
def kolo(typ, R, z, n=6, obr=0.0):
    """chromowe koło: zwraca folię (z wyciętymi oknami) i pełny obrys"""
    h = max(1.5, min(2.3, 2.2 * R / z * 1.05)); o = zeby(R, z, h); W = R - h - max(1.7, R * .085)      # W = wewnętrzny brzeg wieńca
    if typ == 'szprychy': c = o - okna(R * .26, W, n, max(1.6, R * .11), max(1.4, R * .075)) - piasta(R) - kr(max(1.1, R * .07))
    elif typ == 'gesta': c = o - okna(R * .27, W, n, max(1.4, R * .07), max(1.5, R * .085), zr=.5) - piasta(R) - kr(max(1.1, R * .07))
    elif typ == 'otwory':
        c = o - pier(W - .5, ROW) - piasta(R) - kr(max(1.1, R * .07))
        for k in range(n): c -= kr(R * .145, *pol(R * .5, 2 * math.pi * k / n))
    elif typ == 'lopatki':                                                     # turbina: wygięte łopatki i wieniec z nitami
        c = o - okna(R * .2, R * .62, n, R * .13, R * .16, 1.0) - pier(R * .68, ROW) - kr(R * .07)
        for k in range(2 * n): c -= kr(max(.8, R * .035), *pol((R * .69 + R - h) / 2, math.pi * k / n))
    elif typ == 'platki':
        c = o - piasta(R) - kr(max(1.1, R * .07))
        for k in range(n):
            a = 2 * math.pi * k / n; q = CS.batch_hull([kr(R * .05 + .5, *pol(R * .36, a)), kr(R * .17, *pol(W - R * .17, a))]); c -= q
    elif typ == 'mala': c = o - kr(max(1.2, R * .16)) - (pier(R * .52, ROW) if R > 7 else CS())
    return c.rotate(obr), o
def sruba(r, obr): return pier(r, ROW) + CS.square([2 * r - 3.4, 1.1], True).rotate(obr)      # śrubka: rowek dookoła łba i nacięcie
def mostek(pkt):
    """mostek werku: wygięta blacha z pogrubieniami na śruby; zwraca kształt i oś (do rowka ozdobnego)"""
    a, b, c = (np.array(p, float) for p in pkt); s = np.linspace(0, 1, 25)[:, None]; b = b.copy(); b[:2] = 2 * b[:2] - (a[:2] + c[:2]) / 2
    q = (1 - s) ** 2 * a + 2 * s * (1 - s) * b + s ** 2 * c; w = pkt[1][2] + np.abs(2 * s[:, 0] - 1) ** 3 * 0.4
    k = [kr(w[i], q[i, 0], -q[i, 1], 40) for i in range(25)]; ks = suma([CS.batch_hull([x, y]) for x, y in zip(k, k[1:])] + [kr(a[2], a[0], -a[1]), kr(c[2], c[0], -c[1])])
    z = [kr(.55, q[i, 0], -q[i, 1], 16) for i in range(25) if min(math.hypot(*(q[i] - a)[:2]) - a[2], math.hypot(*(q[i] - c)[:2]) - c[2]) > 1.5]
    return off(off(ks, 4), -4), suma([CS.batch_hull([x, y]) for x, y in zip(z, z[1:])])
def balans(R, n=14):                                                           # balans ze śrubkami i sprężyną włosową
    o = suma([kr(R - 1.8, n=180)] + [CS.square([2.8, 2.6], True).translate([R - 1.2, 0]).rotate(360 * k / n) for k in range(n)]); W = R - 5
    c = o - kr(W, n=180); c += suma([CS.square([2 * W + 1, 2.4], True).rotate(a) for a in (25, 115)]) - kr(W * .78)
    Rs = W * .78 - 1.2; wl = np.array([pol(3.4 + (Rs - 3.4) * s, s * 2 * math.pi * (Rs - 3.4) / 2.6) for s in np.linspace(0, 1, 300)])
    tt = np.gradient(wl, axis=0); nn = np.stack([-tt[:, 1], tt[:, 0]], 1) / np.hypot(*tt.T)[:, None] * .65
    return c + CS([np.concatenate([wl - nn, (wl + nn)[::-1]])], NZ) + kr(3.9) - kr(1.3), o
# ---------------- skład: od spodu do wierzchu ----------------
DUZE = [('otwory', 33, 96, 23, 42, 6, 10), ('gesta', 22, 55, 20, 38, 16, 0), ('szprychy', 68, 62, 25, 46, 12, 0), ('platki', 57, 107, 17, 32, 5, 20), ('otwory', 106, 54, 20, 36, 6, 0),
        ('lopatki', 96, 99, 26, 44, 6, 0), ('szprychy', 137, 109, 19, 36, 5, 12), ('gesta', 155, 44, 18, 34, 14, 0), ('platki', 190, 40, 13, 26, 5, 0), ('szprychy', 172, 113, 15, 28, 5, 0),
        ('szprychy', 246, 53, 23, 42, 6, 15), ('lopatki', 271, 96, 26, 44, 5, 0), ('platki', 282, 48, 18, 34, 6, 0), ('gesta', 240, 113, 15, 30, 12, 0)]
WR = 34.0                                                                      # wieniec przed anteną: środek i promień
# mostki i dźwignie: (początek, środek łuku, koniec) po (u, t, promień)
MOSTKI = [((9, 37, 6), (32, 46, 3.4), (45, 79, 6.8)), ((84, 35, 6), (93, 58, 3.4), (82, 84, 6.8)), ((121, 76, 6.2), (131, 97, 3.6), (120, 118, 5.6)), ((124, 38, 5.8), (138, 62, 3.4), (167, 66, 5.4)),
          ((256, 34, 5.8), (254, 56, 3.4), (268, 74, 6.4)), ((13, 117, 6), (44, 111, 3.4), (76, 117, 6)), ((243, 88, 5.4), (253, 102, 3.2), (247, 118, 5.4)), ((290, 68, 4.8), (285, 90, 3), (290, 108, 4.8)),
          ((180, 118, 5), (200, 122, 2.8), (222, 114, 4.6)), ((172, 33, 4.8), (192, 38, 2.8), (221, 33, 5))]
fol = CS(); zaj = []
def poloz(c, o, u, t):
    global fol; fol = ((fol - off(o, SZ).translate([u, -t])) + c.translate([u, -t])).simplify(0.006)
rng = np.random.default_rng(7); kandy = [(d[1], d[2], d[3]) for d in DUZE] + [(ANT[0], ANT[1], WR), (146, 82, 20)]; male = []
for R, z in [(13, 24), (11, 20), (11, 20), (10, 18), (9, 16)] + [(8, 14)] * 6 + [(7, 13)] * 10 + [(6, 11)] * 14:      # małe kółka same szukają wolnych miejsc pod dużymi
    best = None
    for _ in range(1500):
        u, t = rng.uniform(4, 296), rng.uniform(30, 124); m = min(math.hypot(u - a, t - b) - r for a, b, r in kandy)
        if math.hypot(u - ANT[0], t - ANT[1]) < WR + R - 2: continue
        if best is None or m > best[0]: best = (m, u, t)
    if best[0] < R * .35: continue
    male.append((R, z, *best[1:])); kandy.append((best[1], best[2], R))
for i, (R, z, u, t) in enumerate(male):
    c, o = kolo(['szprychy', 'otwory', 'platki'][i % 3] if R > 9.5 else 'mala', R, z, 5, 17 * i); poloz(c, o, u, t)
for typ, u, t, R, z, n, ob in DUZE: c, o = kolo(typ, R, z, n, ob); poloz(c, o, u, t)
c, o = balans(20); poloz(c, o, 146, 82)
o = zeby(WR, 60, 1.9); c = o - kr(WR - 4.6, n=200)                              # wieniec przed anteną: pusty w środku, w 6 kawałkach
for k in range(6): c -= CS.square([10, 1.4], True).translate([WR - 2, 0]).rotate(60 * k + 12)
poloz(c, o, *ANT)
for pkt in MOSTKI:
    o, os_ = mostek(pkt); c = o - os_
    for i, (u, v, r) in enumerate((pkt[0], pkt[2])): c -= (sruba(r - 2.1, 35 + 50 * i + u) if i == 0 else pier(r - 2.1, ROW) + kr(1.2)).translate([u, -v])
    fol = (fol - off(o, SZ)) + c
for u, t in [(42, 63), (112, 78), (74, 88), (150, 63.5), (170, 92), (236, 77), (262, 118), (270, 57), (20, 74), (128, 56)]:      # wolne śrubki
    if min(math.hypot(u - x, t + y) - d / 2 for x, y, d in F.kola) > 6: fol = (fol - kr(3.6 + SZ, u, -t)) + kr(3.6, u, -t) - CS.square([4.6, 1.1], True).rotate(37 * u).translate([u, -t])
obrys = CS([F.OBR], NZ); otw = CS()
for x, y, d in F.kola:                                                         # wkręty i trzpienie płyty dostają chromową podkładkę
    if math.hypot(x - ANT[0], -y - ANT[1]) > WR - 6: fol = (fol - kr(d / 2 + 2.3 + SZ, x, y)) + kr(d / 2 + 2.3, x, y)
    otw += kr(d / 2, x, y)
RAMKA = obrys - off(obrys, -2.0)
fol = ((fol - off(RAMKA, SZ)) + RAMKA) ^ obrys
def czysc(cs, w, pole):
    cs = off(off(cs, -w / 2), w / 2); return CS.batch_boolean([q for q in cs.decompose() if q.area() >= pole], m3.OpType.Add)
fol = fol - otw
for _ in range(3):
    fol = (czysc(fol, MIN_F, 9.0) ^ obrys) - otw
    fol = obrys - czysc(obrys - fol, MIN_W, 1.6) - otw
fol = ((czysc(fol, MIN_F - .1, 9.0) ^ obrys) - otw).simplify(0.015)
KONT = [np.asarray(p) for p in fol.to_polygons()]
def zapisz():
    L = ['0', 'SECTION', '2', 'HEADER', '9', '$ACADVER', '1', 'AC1009', '9', '$INSUNITS', '70', '4', '0', 'ENDSEC', '0', 'SECTION', '2', 'ENTITIES']
    for p in KONT:
        L += ['0', 'POLYLINE', '8', 'CIECIE', '66', '1', '70', '1', '10', '0.0', '20', '0.0', '30', '0.0']
        for x, y in p: L += ['0', 'VERTEX', '8', 'CIECIE', '10', f'{x - F.X0:.3f}', '20', f'{y - F.Y0:.3f}', '30', '0.0']
        L += ['0', 'SEQEND', '8', 'CIECIE']
    open(os.path.join(F.OUT, 'folia_tryby_mechanizm.dxf'), 'w', newline='\r\n').write('\n'.join(L + ['0', 'ENDSEC', '0', 'EOF', '']))
    w, h = F.X1 - F.X0, F.Y1 - F.Y0
    d = ' '.join('M' + ' L'.join(f'{x - F.X0:.3f} {F.Y1 - y:.3f}' for x, y in p) + ' Z' for p in KONT)
    open(os.path.join(F.OUT, 'folia_tryby_mechanizm.svg'), 'w', encoding='utf-8').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.3f}mm" height="{h:.3f}mm" viewBox="0 0 {w:.3f} {h:.3f}">\n<path d="{d}" fill="none" stroke="#ff0000" stroke-width="0.1"/>\n</svg>\n')
zapisz()
czesci = fol.decompose(); pola = sorted(q.area() for q in czesci)
cien = lambda c, w: sum(q.area() for q in (c - off(off(c, -w / 2), w / 2)).decompose() if q.area() > 0.4)      # bez zaokrągleń w narożach
pr = kr(20, ANT[0], -ANT[1]); an = CS.square([7, 19], True).translate([ANT[0], -ANT[1]])
print(f'folia: {len(czesci)} kawałków, najmniejszy {pola[0]:.1f} mm², konturów {len(KONT)}, punktów {sum(map(len, KONT))}; folii zostaje {fol.area() / obrys.area() * 100:.0f} %')
print('węższe niż 1 mm: folia', round(cien(fol, 1.0), 2), 'mm², wycięcia', round(cien(obrys - fol, 1.0), 2), 'mm²')
w_ = (obrys - fol); print('najwęższe miejsca wycięć (u, t, mm²):', [(round((b[0] + b[2]) / 2), round(-(b[1] + b[3]) / 2), round(q.area(), 1)) for q in (w_ - off(off(w_, -.5), .5)).decompose() if q.area() > 0.4 for b in [q.bounds()]])
print('folia / trzpienie:', round((fol ^ F.M.slice(F.Z0 + 0.02)).area(), 3), '| folia poza płytą:', round((fol - F.plyta).area(), 3), '| otwory wolne:', round((fol ^ otw).area(), 3))
print(f'przed anteną: folia na samej antenie {(fol ^ an).area():.1f} mm², w kole Ø40 wokół niej {(fol ^ pr).area() / pr.area() * 100:.0f} %')

# ---------------- podgląd ----------------
P = 5.6; ss = 2; f = lambda n: F.ImageFont.truetype(r'C:\Windows\Fonts\arialbd.ttf', n * ss)
W, H = int((F.X1 - F.X0) * P) + 80, int((F.Y1 - F.Y0) * P) * 2 + 330
im = Image.new('RGB', (W * ss, H * ss), '#f6f2e9'); d_ = ImageDraw.Draw(im)
def rys(y0, cs, kol, tlo):
    q = lambda p: [((40 + (x - F.X0) * P) * ss, (y0 + (F.Y1 - y) * P) * ss) for x, y in p]
    for p in sorted((np.asarray(p) for p in cs.to_polygons()), key=lambda p: -np.ptp(p[:, 0]) * np.ptp(p[:, 1])):
        a = np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]); d_.polygon(q(p), fill=kol if a > 0 else tlo)
PLYTA, CHR = '#3a2c20', '#d3dae0'; HF = int((F.Y1 - F.Y0) * P)
d_.text((40 * ss, 18 * ss), 'Folia chromowa: mechanizm zegarka: 293 × 97 mm, widok od przodu', font=f(28), fill='#2a241c')
y1 = 70; rys(y1, fol, CHR, PLYTA)
q = lambda u, t: ((40 + (u - F.X0) * P) * ss, (y1 + (F.Y1 + t) * P) * ss)
a, b_ = q(ESP[0], ESP[1]), q(ESP[0] + ESP[2], ESP[1] + ESP[3]); d_.rectangle([*a, *b_], outline='#1e6fd1', width=4 * ss)
a, b_ = q(ANT[0] - 3.5, ANT[1] - 9), q(ANT[0] + 3.5, ANT[1] + 9); d_.rectangle([*a, *b_], outline='#e53935', width=4 * ss)
d_.text((40 * ss, (y1 + HF + 10) * ss), 'jasne = folia, ciemne = wycięte (widać płytę) · niebieska ramka = ESP za płytą, czerwona = antena (tylko na rysunku)', font=f(20), fill='#2a241c')
y2 = y1 + HF + 165; im.crop((40 * ss, y1 * ss, int(40 + 150 * P) * ss, (y1 + HF) * ss)).save(sys.argv[1]) if len(sys.argv) > 1 else None
d_.text((40 * ss, (y1 + HF + 45) * ss), 'To samo z prawdziwymi trybami przed folią', font=f(22), fill='#2a241c'); rys(y2, fol, CHR, PLYTA)
import trimesh, glob
MIEDZ = ['#b8693a', '#a55a2e', '#c9a24a', '#b06a3c', '#8c6a3a', '#a55a2e', '#b8693a', '#c9a24a', '#a55a2e']
for k in UKL['kola']:
    s = trimesh.load(glob.glob(os.path.join(TU, 'stl', 'tryby', f"kolo_{k['nr']:02d}_*.stl"))[0]); s.merge_vertices()
    c = m3.Manifold(m3.Mesh(np.asarray(s.vertices, np.float32), np.asarray(s.faces, np.uint32)))
    c = max((c.slice(float(s.bounds[0, 2] + q * np.ptp(s.bounds[:, 2]))) for q in (.15, .3, .5, .8)), key=lambda x: x.area()).scale([1, -1]).translate([k['u'], -k['t']])
    mk = Image.new('L', im.size, 0); dm = ImageDraw.Draw(mk)                   # maska: przez ażur koła dalej widać folię
    for p in sorted((np.asarray(p) for p in c.to_polygons()), key=lambda p: -np.ptp(p[:, 0]) * np.ptp(p[:, 1])):
        a = np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]); dm.polygon([((40 + (x - F.X0) * P) * ss, (y2 + (F.Y1 - y) * P) * ss) for x, y in p], fill=255 if a > 0 else 0)
    im.paste(MIEDZ[k['nr']], (0, 0), mk)
im.resize((W, H), Image.LANCZOS).save(os.path.join(TU, 'podglad', 'folia_tryby_mechanizm.png'))
# kontrola zapisu: pole policzone z pliku DXF
w = open(os.path.join(F.OUT, 'folia_tryby_mechanizm.dxf')).read().split('\n'); A = 0; n = 0; pts = []
for i in range(0, len(w) - 1, 2):
    if (w[i], w[i + 1]) == ('0', 'VERTEX'): pts.append((float(w[i + 5]), float(w[i + 7])))
    if (w[i], w[i + 1]) == ('0', 'SEQEND'): p = np.array(pts); A += np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]) / 2; n += 1; pts = []
print(f'DXF: {n} zamkniętych linii, pole folii {A:.1f} mm² (w modelu {fol.area():.1f})')
