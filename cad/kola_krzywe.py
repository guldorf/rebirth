# REBIRTH — 6 kół zębatych w krzywych (SVG i DXF, mm): zarys zębów + otwór D na trzpień.
# Środek (piasta, ożebrowanie, magnes) modeluje autor.
# Ten sam zarys zęba co w kola.scad: ewolwenta, moduł 2, kąt przyporu 20°, luz 0,25 mm.
# Otwór D: Ø 5,2 (trzpień Ø 5), ścięcie 2,1 mm od osi (wałek ścięty do 2,0 + luz 0,1), ścięcie po stronie +X.
# Uruchomienie:  python cad/kola_krzywe.py   → pliki w cad/krzywe/
import math, os, sys
sys.stdout.reconfigure(encoding="utf-8")

M, PA, BL = 2.0, 20.0, 0.25
BORE, FLAT = 5.2, 2.1
Z = [24, 36, 20, 40, 28, 32]
TRZPIENIE = [[50, 35], [98, 71], [54, 105.6], [90, 153.6], [50, 208.6], [94, 249.4]]  # [d, y] jak w kola.scad
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'krzywe')

def invr(a):  # a w radianach
    return math.tan(a) - a

def zeby(z, flank=24, root=10):
    r = M * z / 2; rb = r * math.cos(math.radians(PA)); ra = r + M; rf = r - 1.25 * M
    half = math.pi / (2 * z) - BL / (4 * r)
    rs = max(rb, rf)
    th = lambda rho: half + invr(math.radians(PA)) - invr(math.acos(min(1.0, rb / rho)))
    step = 2 * math.pi / z
    pts = []
    for k in range(z):
        c = k * step
        a0 = c - step + th(rs); a1 = c - th(rs)          # wrąb: łuk stopy
        for i in range(root + 1):
            a = a0 + (a1 - a0) * i / root
            pts.append((rf * math.cos(a), rf * math.sin(a)))
        rhos = [rs + (ra - rs) * i / flank for i in range(flank + 1)]
        for rho in rhos:                                   # flanka w górę
            a = c - th(rho); pts.append((rho * math.cos(a), rho * math.sin(a)))
        for rho in reversed(rhos):                         # flanka w dół (wierzchołek: cięciwa, jak w STL)
            a = c + th(rho); pts.append((rho * math.cos(a), rho * math.sin(a)))
    out = []
    for p in pts:
        if not out or math.dist(p, out[-1]) > 1e-6:
            out.append(p)
    if math.dist(out[0], out[-1]) < 1e-6:
        out.pop()
    return out, r, ra, rf

def otwor_d(n=72):
    R = BORE / 2; a = math.acos(FLAT / R)
    return [(R * math.cos(t), R * math.sin(t)) for t in (a + (2 * math.pi - 2 * a) * i / n for i in range(n + 1))]

def obrot(pts, deg, dx=0, dy=0):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a)
    return [(x * c - y * s + dx, x * s + y * c + dy) for x, y in pts]

# ---------- SVG (oś Y w dół, więc odbijamy y) ----------
def svg_plik(nazwa, czesci, w, h, opis):
    L = ['<?xml version="1.0" encoding="UTF-8"?>',
         f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.2f}mm" height="{h:.2f}mm" viewBox="0 0 {w:.3f} {h:.3f}">',
         f'<title>{opis}</title>']
    for kontury, cx, cy, rp in czesci:
        L.append('<g id="kontur">')
        for k in kontury:
            d = 'M' + ' L'.join(f'{x:.4f},{h - y:.4f}' for x, y in k) + ' Z'
            L.append(f'<path d="{d}" fill="none" stroke="#000" stroke-width="0.1"/>')
        L.append('</g>')
        L.append(f'<g id="pomocnicze"><circle cx="{cx:.4f}" cy="{h - cy:.4f}" r="{rp:.4f}" fill="none" stroke="#00a0ff" stroke-width="0.05" stroke-dasharray="1 1"/>'
                 f'<path d="M{cx - 4:.4f},{h - cy:.4f} H{cx + 4:.4f} M{cx:.4f},{h - cy - 4:.4f} V{h - cy + 4:.4f}" stroke="#ff0000" stroke-width="0.05"/></g>')
    L.append('</svg>')
    open(os.path.join(OUT, nazwa), 'w', encoding='utf-8').write('\n'.join(L))

# ---------- DXF R12 (mm): KONTUR = zęby + otwór D, POMOCNICZE = koło podziałowe i krzyżyk osi ----------
def dxf_plik(nazwa, czesci):
    E = []
    def g(*pary):
        for kod, v in pary:
            E.append(str(kod)); E.append(str(v))
    for kontury, cx, cy, rp in czesci:
        for k in kontury:
            g((0, 'POLYLINE'), (8, 'KONTUR'), (66, 1), (70, 1))
            for x, y in k:
                g((0, 'VERTEX'), (8, 'KONTUR'), (10, f'{x:.4f}'), (20, f'{y:.4f}'))
            g((0, 'SEQEND'), (8, 'KONTUR'))
        g((0, 'CIRCLE'), (8, 'POMOCNICZE'), (10, f'{cx:.4f}'), (20, f'{cy:.4f}'), (40, f'{rp:.4f}'))
        g((0, 'LINE'), (8, 'POMOCNICZE'), (10, f'{cx - 4:.4f}'), (20, f'{cy:.4f}'), (11, f'{cx + 4:.4f}'), (21, f'{cy:.4f}'))
        g((0, 'LINE'), (8, 'POMOCNICZE'), (10, f'{cx:.4f}'), (20, f'{cy - 4:.4f}'), (11, f'{cx:.4f}'), (21, f'{cy + 4:.4f}'))
    head = ['0', 'SECTION', '2', 'HEADER', '9', '$INSUNITS', '70', '4', '0', 'ENDSEC',
            '0', 'SECTION', '2', 'TABLES', '0', 'TABLE', '2', 'LAYER', '70', '2',
            '0', 'LAYER', '2', 'KONTUR', '70', '0', '62', '7', '6', 'CONTINUOUS',
            '0', 'LAYER', '2', 'POMOCNICZE', '70', '0', '62', '5', '6', 'CONTINUOUS',
            '0', 'ENDTAB', '0', 'ENDSEC', '0', 'SECTION', '2', 'ENTITIES']
    open(os.path.join(OUT, nazwa), 'w', encoding='ascii').write('\n'.join(head + E + ['0', 'ENDSEC', '0', 'EOF']) + '\n')

os.makedirs(OUT, exist_ok=True)
dh = otwor_d()
uklad, rot_prev = [], 0.0
for i, z in enumerate(Z, 1):
    pts, r, ra, rf = zeby(z)
    m = ra + 2                                             # margines 2 mm
    czesc = [([obrot(pts, 0, m, m), obrot(dh, 0, m, m)], m, m, r)]
    opis = f'Koło {i}: z = {z}, moduł 2, Ø podziałowa {2 * r:.0f} mm, Ø wierzchołków {2 * ra:.0f} mm, Ø stóp {2 * rf:.0f} mm, otwór D Ø {BORE} / {FLAT}'
    svg_plik(f'kolo_{i}.svg', czesc, 2 * m, 2 * m, opis)
    dxf_plik(f'kolo_{i}.dxf', czesc)
    print(opis)
    # układ na ściance schowka (x = wzdłuż, y = w górę ścianki). Obrót koła tak, żeby ząb trafiał we wrąb:
    # w kierunku φ do sąsiada ułamki podziałki obu kół (od najbliższego zęba) sumują się do 0,5.
    # Uwaga: na ściance ścięcia otworów D nie muszą wtedy patrzeć w jedną stronę (pozycję startową ustalają trzpienie).
    d, y = TRZPIENIE[i - 1]
    if i == 1:
        rot = 0.0
    else:
        pd, py = TRZPIENIE[i - 2]; zp = Z[i - 2]
        phi = math.degrees(math.atan2(d - pd, y - py))
        f = ((phi - rot_prev) % (360 / zp)) / (360 / zp)
        rot = phi + 180 - (0.5 - f) * 360 / z
    rot_prev = rot
    uklad.append(([obrot(pts, rot, y, d), obrot(dh, rot, y, d)], y, d, r))

W, H = 300, 173.2
svg_plik('kola_uklad.svg', uklad, W, H, 'Układ 6 kół na ściance schowka 300 × 173,2 mm, zęby zazębione')
dxf_plik('kola_uklad.dxf', uklad)
print('Zapisano w', OUT)
