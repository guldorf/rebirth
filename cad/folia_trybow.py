# REBIRTH — folia chromowa na płytę z trybami (autor 2026-12-23): plik wektorowy do wycięcia, 1 : 1 w mm.
# Otwory czytane wprost z cad/stl/tryby/plyta.stl (przód płyty, trzpienie do nas) i powiększone o 1 mm (średnica).
# Trzpień ma Ø4, ale u nasady stożek Ø5,6 (0,8 mm wysoki) — otwór jest większy o 1 mm od tej nasady, inaczej folia nie przylgnie.
# Wynik: cad/folia/folia_tryby.dxf, folia_tryby.svg, cad/podglad/folia_tryby.png
import os, math
import numpy as np, trimesh, manifold3d as m3
from PIL import Image, ImageDraw, ImageFont
TU = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(TU, 'folia'); os.makedirs(OUT, exist_ok=True)
WIEKSZE, CIENIEJ = 1.0, 0.5                    # otwory + 1 mm na średnicy, obrys 0,5 mm do środka z każdej strony
t = trimesh.load(os.path.join(TU, 'stl', 'tryby', 'plyta.stl')); t.merge_vertices()
M = m3.Manifold(m3.Mesh(np.asarray(t.vertices, np.float32), np.asarray(t.faces, np.uint32)))
def okregi(cs, znak):                          # okręgi z konturów przekroju: (x, y, średnica)
    o = []
    for p in cs.to_polygons():
        p = np.asarray(p); a = 0.5 * np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1])
        c = (p.min(0) + p.max(0)) / 2; r = np.hypot(*(p - c).T)
        if a * znak > 0 and np.ptp(r) < 0.1: o.append((float(c[0]), float(c[1]), 2 * float(r.max())))
    return o
Z0 = 3.0                                        # przód płyty
plyta = M.slice(Z0 - 0.3); otw = okregi(plyta, -1); trzp = okregi(M.slice(Z0 + 0.02), 1); czub = okregi(M.slice(Z0 + 2), 1)
b = plyta.bounds(); X0, Y0, X1, Y1 = b[0] + CIENIEJ, b[1] + CIENIEJ, b[2] - CIENIEJ, b[3] - CIENIEJ
kola = [(x, y, round(d, 1) + WIEKSZE) for x, y, d in trzp + otw]
# obrys z wycięciem na przewody slotów (dolna krawędź, u 276,5–285,5, 10 mm w głąb)
N0, N1, NG = 276.5 - CIENIEJ, 285.5 + CIENIEJ, b[1] + 10.0 + CIENIEJ
OBR = [(X0, Y0), (N0, Y0), (N0, NG), (N1, NG), (N1, Y0), (X1, Y0), (X1, Y1), (X0, Y1)]
S = lambda x, y: (x - X0, y - Y0)
def dxf(plik):
    L = ['0', 'SECTION', '2', 'HEADER', '9', '$ACADVER', '1', 'AC1009', '9', '$INSUNITS', '70', '4', '0', 'ENDSEC', '0', 'SECTION', '2', 'ENTITIES']
    pts = [S(*p) for p in OBR]
    L += ['0', 'POLYLINE', '8', 'CIECIE', '66', '1', '70', '1', '10', '0.0', '20', '0.0', '30', '0.0']
    for x, y in pts: L += ['0', 'VERTEX', '8', 'CIECIE', '10', f'{x:.3f}', '20', f'{y:.3f}', '30', '0.0']
    L += ['0', 'SEQEND', '8', 'CIECIE']
    for x, y, d in kola:
        x, y = S(x, y); L += ['0', 'CIRCLE', '8', 'CIECIE', '10', f'{x:.3f}', '20', f'{y:.3f}', '30', '0.0', '40', f'{d / 2:.3f}']
    open(plik, 'w', newline='\r\n').write('\n'.join(L + ['0', 'ENDSEC', '0', 'EOF', '']))
def svg(plik):
    w, h = X1 - X0, Y1 - Y0; g = lambda x, y: (x - X0, Y1 - y)
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.3f}mm" height="{h:.3f}mm" viewBox="0 0 {w:.3f} {h:.3f}">\n<g fill="none" stroke="#ff0000" stroke-width="0.1">\n'
    s += '<path d="M' + ' L'.join(f'{x:.3f} {y:.3f}' for x, y in (g(*p) for p in OBR)) + ' Z"/>\n'
    for x, y, d in kola: x, y = g(x, y); s += f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{d / 2:.3f}"/>\n'
    open(plik, 'w', encoding='utf-8').write(s + '</g>\n</svg>\n')
dxf(os.path.join(OUT, 'folia_tryby.dxf')); svg(os.path.join(OUT, 'folia_tryby.svg'))
# kontrola: folia nie zachodzi na nic, co wystaje z płyty, i nie wychodzi poza płytę
fol = m3.CrossSection([OBR], m3.FillRule.NonZero)
for x, y, d in kola: fol -= m3.CrossSection.circle(d / 2, 96).translate([x, y])
print(f'folia {X1 - X0:.1f} × {Y1 - Y0:.1f} mm; trzpienie {len(trzp)}: przy nasadzie {sorted({round(d, 1) for *_, d in trzp})}, wyżej {sorted({round(d, 1) for *_, d in czub})}; otwory płyty {sorted(round(d, 1) for *_, d in otw)}')
print('folia / trzpienie:', round((fol ^ M.slice(Z0 + 0.02)).area(), 3), '| folia poza płytą:', round((fol - plyta).area(), 3), '| otwory w folii:', {round(d, 1): sum(1 for k in kola if round(k[2], 1) == round(d, 1)) for *_, d in kola})
P = 5.2; f = lambda n: ImageFont.truetype(r'C:\Windows\Fonts\arialbd.ttf', n)
im = Image.new('RGB', (int((X1 - X0) * P) + 80, int((Y1 - Y0) * P) + 170), '#f6f2e9'); d_ = ImageDraw.Draw(im); q = lambda x, y: (40 + (x - X0) * P, 90 + (Y1 - y) * P)
d_.text((40, 25), f'Folia chromowa na płytę z trybami: {X1 - X0:.0f} × {Y1 - Y0:.0f} mm, widok od przodu (trzpienie do nas)', font=f(30), fill='#2a241c')
d_.polygon([q(*p) for p in OBR], fill='#cfd6dc', outline='#c62828')
for i, (x, y, d) in enumerate(kola):
    cx, cy = q(x, y); r = d / 2 * P; d_.ellipse((cx - r, cy - r, cx + r, cy + r), fill='#f6f2e9', outline='#c62828', width=2)
    d_.text((cx, cy + r + 13), f'Ø{d:.1f}'.replace('.', ','), font=f(17), fill='#1e5fa8' if i < len(trzp) else '#6b6255', anchor='mm')
d_.text((40, im.height - 50), 'niebieskie = trzpienie trybów, szare = silnik i wkręty; wycięcie u dołu = przewody slotów', font=f(22), fill='#2a241c')
im.save(os.path.join(TU, 'podglad', 'folia_tryby.png'))
