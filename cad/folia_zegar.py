# REBIRTH — folia chromowa z wyciętymi kołami zegara (autor 2026-12-23: „mogę w niej wyciąć inne koła zębate lub elementy zegara…
# zwykłe zegarowe, nie z symbolami planet”; prześwity mają pomóc Wi-Fi). Wariant do cad/folia_trybow.py: te same otwory i obrys.
#
# Koło = brak folii (widać płytę), pola między ramionami = folia. Koło z przodu ma dookoła chromową obwódkę, więc widać, co jest na czym.
# Największe wycięcie leży dokładnie przed anteną ESP32-S3 (podstawka: u 146–212, t 60–99, antena w stronę wieży).
# Bez wskazówek i cyfr, żeby gracze nie wzięli ich za podpowiedź.
# Wynik: cad/folia/folia_tryby_zegar.dxf, .svg, cad/podglad/folia_tryby_zegar.png
import os, sys, math, json, io, contextlib
import numpy as np, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()): import folia_trybow as F
from PIL import Image, ImageDraw
TU = F.TU; CS = m3.CrossSection; NZ = m3.FillRule.NonZero; RND = m3.JoinType.Round
UKL = json.load(open(os.path.join(TU, 'tryby_uklad.json'), encoding='utf-8'))
MIN_F, MIN_W, OBW = 1.2, 1.2, 1.5              # najwęższy pasek folii, najwęższe wycięcie, chromowa obwódka między kołami
ESP = (146, 60, 66, 39); ANT = (ESP[0] + 66 - 3.5, ESP[1] + 19.5)       # podstawka: u, t, długość, szerokość; środek anteny
def kr(r, x=0, y=0, n=128): return CS.circle(r, n).translate([x, y])
def off(c, r): return c.simplify(0.006).offset(r, RND, 2.0, 32).simplify(0.006)
def suma(l): return CS.batch_boolean(l, m3.OpType.Add)
def pol(r, a): return [r * math.cos(a), r * math.sin(a)]
def zeby(R, z, h, ostre=False):
    """koło z zębami jak w zegarku: niskie, zaokrąglone; ostre = koło wychwytowe (zęby skośne)"""
    p = 2 * math.pi / z; w = [kr(R - h, n=180)]
    for k in range(z):
        a = k * p
        q = [pol(R - h - .4, a - p * .34), pol(R - h - .4, a + p * .30), pol(R, a + p * .42), pol(R, a + p * .30)] if ostre else \
            [pol(R - h - .4, a - p * .27), pol(R - h - .4, a + p * .27), pol(R - h * .35, a + p * .22), pol(R, a + p * .09), pol(R, a - p * .09), pol(R - h * .35, a - p * .22)]
        w.append(CS([np.array(q)], NZ))
    return suma(w)
def ramiona(R0, R1, n, w0, w1, luk=0.0):
    """pola (folia) między n ramionami: od piasty R0 do wieńca R1, ramię zwęża się w0 → w1; luk = wygięcie w radianach"""
    pas = CS()
    for k in range(n):
        a0 = 2 * math.pi * k / n; L, P_ = [], []
        for s in np.linspace(0, 1, 25):
            r = R0 - 1 + (R1 - R0 + 2) * s; a = a0 + luk * s * s; w = (w0 + (w1 - w0) * s) / 2; c, t = np.array(pol(r, a)), np.array([-math.sin(a), math.cos(a)])
            L.append(c + t * w); P_.append(c - t * w)
        pas += CS([np.array(P_ + L[::-1])], NZ)
    return off(off(kr(R1) - kr(R0) - pas, -1.2), 1.2)
def kolo(typ, R, z=0, n=5, h=2.0, obr=0.0):
    """zwraca (wycięcie, obrys zewnętrzny)"""
    if typ == 'ramiona': o = zeby(R, z, h); c = o - ramiona(max(3.2, R * .24), R - h - max(1.7 if R < 10 else 2.6, R * .11), n, max(1.8, R * .13), max(1.4, R * .085))
    elif typ == 'luki': o = zeby(R, z, h); c = o - ramiona(max(3.4, R * .22), R - h - max(2.6, R * .12), n, max(2.2, R * .15), max(1.5, R * .10), 0.75)
    elif typ == 'wychwyt': o = zeby(R, z, h, True); c = o - ramiona(R * .26, R - h - 2.4, n, R * .13, R * .10)
    elif typ == 'bebenek':                                                    # bęben sprężyny: pełny, z małymi otworami i zapadką
        o = zeby(R, z, h); c = o - (kr(R * .70) - kr(R * .70 - 1.4))
        for k in range(n): c -= kr(R * .11, *pol(R * .44, 2 * math.pi * k / n))
    elif typ == 'balans':                                                     # balans: gładki wieniec ze śrubkami i sprężyna włosowa
        o = kr(R - 2.2, n=256)
        for k in range(z): o += CS.square([2.9, 2.4], True).translate([R - 1.2, 0]).rotate(360 * k / z)
        c = o - (kr(R - 5.2, n=256) - kr(R * .74 + 1.0, n=256))                     # wieniec
        for k in range(3): c += CS.square([R * .3, 2.6], True).translate([R * .80, 0]).rotate(120 * k + 30)
        wl = [pol(3.2 + (R * .74 - 5.0) * s, s * 2 * math.pi * (R * .74 - 5.0) / 3.3) for s in np.linspace(0, 1, 240)]
        wl = np.array(wl); tt = np.gradient(wl, axis=0); nn = np.stack([-tt[:, 1], tt[:, 0]], 1) / np.hypot(*tt.T)[:, None] * .75
        w = CS([np.concatenate([wl - nn, (wl + nn)[::-1]])], NZ)
        c = (c - kr(R * .74 - .8)) + w + kr(4.0)
        c -= kr(1.6)
    elif typ == 'antena':                                                     # wielkie koło przed anteną: prawie całe otwarte
        o = zeby(R, z, h); c = o
        for k in range(n): c -= kr(3.4, *pol(R * .72, 2 * math.pi * (k + .5) / n))
    return c.rotate(obr), o.rotate(obr)
# od spodu do wierzchu: (typ, u, t, R, zęby, ramiona, wys. zęba, obrót)
KOLA = [('luki', 14, 104, 25, 40, 5, 1.9, 0), ('ramiona', 77, 44, 24, 38, 5, 1.9, 10), ('ramiona', 112, 116, 24, 38, 6, 1.9, 0), ('ramiona', 166, 38, 24, 38, 5, 1.9, 20),
        ('luki', 236, 116, 23, 36, 5, 1.9, 0), ('ramiona', 290, 76, 25, 40, 6, 1.9, 0), ('wychwyt', 72, 113, 19, 18, 4, 3.4, 0), ('bebenek', 103, 73, 21, 34, 6, 1.9, 0),
        ('wychwyt', 229, 45, 19, 18, 5, 3.4, 8), ('antena', ANT[0] + 1, ANT[1] - 1, 33, 52, 10, 2.0, 0), ('balans', 166, 74, 21, 14, 3, 0, 0), ('ramiona', 146, 111, 14.5, 26, 4, 1.7, 0),
        ('ramiona', 7, 60, 21, 34, 5, 1.9, 0), ('luki', 44, 84, 18, 30, 4, 1.8, 15), ('ramiona', 258, 74, 15.5, 27, 4, 1.7, 0), ('luki', 182, 114, 15, 26, 5, 1.7, 0), ('ramiona', 197, 37, 13, 23, 4, 1.6, 0),
        ('ramiona', 122, 40, 15.5, 27, 4, 1.7, 10), ('wychwyt', 40, 36, 14, 14, 4, 2.8, 0), ('luki', 268, 113, 13, 23, 4, 1.6, 0), ('ramiona', 262, 37, 14, 25, 5, 1.6, 0),
        ('ramiona', 133.5, 78, 9.8, 18, 3, 1.5, 0), ('ramiona', 72, 80, 9.8, 18, 3, 1.5, 20)]
WYC = CS()
for typ, u, t, R, z, n, h, obr in KOLA:
    c, o = kolo(typ, R, z, n, h, obr); WYC = ((WYC - off(o, OBW).translate([u, -t])) + c.translate([u, -t])).simplify(0.006)
obrys = CS([F.OBR], NZ); otw = CS()
for x, y, d in F.kola: otw += kr(d / 2, x, y)
BRZEG = obrys - off(obrys, -2.5)                                             # nieprzerwana ramka folii na brzegu
def czysc(cs, w, pole):                                                      # usuwa paski węższe niż w i strzępy mniejsze niż pole
    cs = off(off(cs, -w / 2), w / 2); return CS.batch_boolean([q for q in cs.decompose() if q.area() >= pole], m3.OpType.Add)
fol = obrys - (WYC - BRZEG) - otw
for _ in range(3):
    fol = (czysc(fol, MIN_F, 7.0) ^ obrys) - otw                              # folia bez włosków i drobinek
    dz = czysc(obrys - fol, MIN_W, 14.0); fol = obrys - dz - otw               # wycięcia bez szparek
fol = (czysc(fol, MIN_F - .1, 7.0) ^ obrys) - otw
fol = fol.simplify(0.015)
KONT = [np.asarray(p) for p in fol.to_polygons()]
def zapisz():
    L = ['0', 'SECTION', '2', 'HEADER', '9', '$ACADVER', '1', 'AC1009', '9', '$INSUNITS', '70', '4', '0', 'ENDSEC', '0', 'SECTION', '2', 'ENTITIES']
    for p in KONT:
        L += ['0', 'POLYLINE', '8', 'CIECIE', '66', '1', '70', '1', '10', '0.0', '20', '0.0', '30', '0.0']
        for x, y in p: L += ['0', 'VERTEX', '8', 'CIECIE', '10', f'{x - F.X0:.3f}', '20', f'{y - F.Y0:.3f}', '30', '0.0']
        L += ['0', 'SEQEND', '8', 'CIECIE']
    open(os.path.join(F.OUT, 'folia_tryby_zegar.dxf'), 'w', newline='\r\n').write('\n'.join(L + ['0', 'ENDSEC', '0', 'EOF', '']))
    w, h = F.X1 - F.X0, F.Y1 - F.Y0
    d = ' '.join('M' + ' L'.join(f'{x - F.X0:.3f} {F.Y1 - y:.3f}' for x, y in p) + ' Z' for p in KONT)
    open(os.path.join(F.OUT, 'folia_tryby_zegar.svg'), 'w', encoding='utf-8').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.3f}mm" height="{h:.3f}mm" viewBox="0 0 {w:.3f} {h:.3f}">\n<path d="{d}" fill="none" stroke="#ff0000" stroke-width="0.1"/>\n</svg>\n')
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
d_.text((40 * ss, 18 * ss), 'Folia chromowa z kołami zegara: 293 × 97 mm, widok od przodu', font=f(28), fill='#2a241c')
y1 = 70; rys(y1, fol, CHR, PLYTA)
q = lambda u, t: ((40 + (u - F.X0) * P) * ss, (y1 + (F.Y1 + t) * P) * ss)
a, b_ = q(ESP[0], ESP[1]), q(ESP[0] + ESP[2], ESP[1] + ESP[3]); d_.rectangle([*a, *b_], outline='#1e6fd1', width=4 * ss)
a, b_ = q(ANT[0] - 3.5, ANT[1] - 9), q(ANT[0] + 3.5, ANT[1] + 9); d_.rectangle([*a, *b_], outline='#e53935', width=4 * ss)
d_.text((40 * ss, (y1 + HF + 10) * ss), 'jasne = folia, ciemne = wycięte (widać płytę) · niebieska ramka = ESP za płytą, czerwona = antena (tylko na rysunku)', font=f(20), fill='#2a241c')
y2 = y1 + HF + 165; d_.text((40 * ss, (y1 + HF + 45) * ss), 'To samo z prawdziwymi trybami przed folią', font=f(22), fill='#2a241c'); rys(y2, fol, CHR, PLYTA)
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
im.resize((W, H), Image.LANCZOS).save(os.path.join(TU, 'podglad', 'folia_tryby_zegar.png'))
# kontrola zapisu: pole policzone z pliku DXF
w = open(os.path.join(F.OUT, 'folia_tryby_zegar.dxf')).read().split('\n'); A = 0; n = 0; pts = []
for i in range(0, len(w) - 1, 2):
    if (w[i], w[i + 1]) == ('0', 'VERTEX'): pts.append((float(w[i + 5]), float(w[i + 7])))
    if (w[i], w[i + 1]) == ('0', 'SEQEND'): p = np.array(pts); A += np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]) / 2; n += 1; pts = []
print(f'DXF: {n} zamkniętych linii, pole folii {A:.1f} mm² (w modelu {fol.area():.1f})')
