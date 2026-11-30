# REBIRTH — podglądy zamka (PNG) bez OpenSCAD: prosty renderer trójkątów (malarz + cieniowanie).
# Uruchomienie: python cad/zamek_podglad.py  → cad/podglad/zamek_*.png
import math, os, sys
from PIL import Image, ImageDraw
import zamek as Z
sys.stdout.reconfigure(encoding='utf-8')
OUT = os.path.join(Z.DIR, 'podglad')

def rot_z(tris, deg):
    a = math.radians(-deg); c, s = math.cos(a), math.sin(a)
    return [tuple((x * c - y * s, x * s + y * c, z) for x, y, z in t) for t in tris]
def move(tris, dx=0, dy=0, dz=0): return [tuple((x + dx, y + dy, z + dz) for x, y, z in t) for t in tris]
def flip(tris):  # widok od spodu: obrót o 180° wokół osi Y
    return [tuple((-x, y, -z) for x, y, z in t[::-1]) for t in tris]

def render(parts, name, alpha=0, beta=0, W=1400, H=1100, scale=5.0, cy=0.0, bg=(246, 243, 236), depth=0.035):
    a, b = math.radians(alpha), math.radians(beta)
    ca, sa, cb, sb = math.cos(a), math.sin(a), math.cos(b), math.sin(b)
    def cam(p):
        x, y, z = p
        x1, y1 = x * cb - y * sb, x * sb + y * cb            # obrót wokół Z
        y2, z2 = y1 * ca - z * sa, y1 * sa + z * ca           # pochylenie wokół X
        return x1, y2, z2
    L = (-0.35, 0.45, 0.82); ln = math.sqrt(sum(v * v for v in L)); L = tuple(v / ln for v in L)
    polys = []
    for tris, col in parts:
        for t in tris:
            P = [cam(p) for p in t]
            ux, uy, uz = (P[1][i] - P[0][i] for i in range(3)); vx, vy, vz = (P[2][i] - P[0][i] for i in range(3))
            n = (uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx)
            nl = math.sqrt(sum(v * v for v in n)) or 1
            if n[2] / nl <= 0: continue                        # tylne ściany
            sh = 0.45 + 0.55 * max(0, sum(n[i] / nl * L[i] for i in range(3)))
            polys.append((0, sum(p[2] for p in t) / 3, [(W / 2 + p[0] * scale, H / 2 - (p[1] - cy) * scale, p[2]) for p in P],
                          tuple(min(255, int(c * sh)) for c in col)))
    # z-bufor (bez błędów kolejności rysowania przy dużych trójkątach)
    import numpy as np
    zbuf = np.full((H, W), -1e9); rgb = np.zeros((H, W, 3), np.uint8); rgb[:] = bg
    top = max(q[1] for q in polys) if polys else 0
    for _, zw, pts, c in polys:
        (x0, y0, d0), (x1, y1, d1), (x2, y2, d2) = pts
        xmin, xmax = max(int(min(x0, x1, x2)), 0), min(int(max(x0, x1, x2)) + 1, W - 1)
        ymin, ymax = max(int(min(y0, y1, y2)), 0), min(int(max(y0, y1, y2)) + 1, H - 1)
        if xmin > xmax or ymin > ymax: continue
        den = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
        if abs(den) < 1e-9: continue
        xs, ys = np.meshgrid(np.arange(xmin, xmax + 1) + 0.5, np.arange(ymin, ymax + 1) + 0.5)
        a = ((y1 - y2) * (xs - x2) + (x2 - x1) * (ys - y2)) / den
        b = ((y2 - y0) * (xs - x2) + (x0 - x2) * (ys - y2)) / den
        g = 1 - a - b
        m = (a >= -1e-6) & (b >= -1e-6) & (g >= -1e-6)
        if not m.any(): continue
        z = a * d0 + b * d1 + g * d2
        sub = zbuf[ymin:ymax + 1, xmin:xmax + 1]
        m &= z > sub
        if not m.any(): continue
        f = max(0.5, 1 - depth * (top - zw)) if depth else 1
        sub[m] = z[m]
        rgb[ymin:ymax + 1, xmin:xmax + 1][m] = tuple(int(v * f) for v in c)
    img = Image.fromarray(rgb)
    img = img.resize((W // 2, H // 2), Image.LANCZOS)
    path = os.path.join(OUT, name); img.save(path); print(path)

GOLD = [(214, 178, 92), (201, 162, 74), (188, 148, 60)]
INK, WHITE, BRASS, DARK = (40, 38, 36), (236, 234, 228), (196, 150, 52), (70, 70, 68)
ring = [Z.ring_part(k) for k in range(3)]
cap, capin = Z.cap_part(); body, mark = Z.body_part()
back, slider, pin = Z.back_part(), Z.slider_part(), Z.pin_part()

# 1) złożony, od przodu (pierścienie w losowym ustawieniu)
R0 = [-Z.SLOT[k][(Z.SOL[k] + [5, 3, 7][k]) % Z.N[k]] for k in range(3)]
front = [(body, WHITE), (mark, (163, 45, 45)), (cap, INK), (capin, GOLD[0])]
for k in range(3): front += [(rot_z(ring[k][0], R0[k]), GOLD[k]), (rot_z(ring[k][1], R0[k]), INK)]
render(front, 'zamek_przod.png', scale=5.2)
# 2) w perspektywie, złożony
render(front + [(pin, DARK)], 'zamek_3d.png', alpha=-50, beta=-20, scale=5.0, cy=-8, depth=0.01)
# 3) rozłożony na części
ex = [(move(back, dz=-95), WHITE), (move(slider, dz=-40, dx=125, dy=-40), BRASS), (move(pin, dz=-40, dx=150, dy=-40), DARK),
      (body, WHITE), (mark, (163, 45, 45))]
for k in range(3): ex += [(move(ring[k][0], dz=30 + 24 * k), GOLD[k]), (move(ring[k][1], dz=30 + 24 * k), INK)]
ex += [(move(cap, dz=110), INK), (move(capin, dz=110), GOLD[0])]
render(ex, 'zamek_rozlozony.png', alpha=-58, beta=-25, W=1600, H=2000, scale=4.2, cy=-10, depth=0)
# 4) mechanizm: korpus bez pierścieni, zasuwka w kanale
render([(body, WHITE), (slider, BRASS), (pin, DARK)], 'zamek_mechanizm.png', alpha=-30, beta=-10, scale=5.0, cy=0, depth=0.03)
# 5) pierścień środkowy od spodu: rowek, bramka, dołki zatrzasku
render([(flip(ring[1][0]), GOLD[1])], 'zamek_pierscien_spod.png', scale=7.5, W=1100, H=1100, depth=0.08)
