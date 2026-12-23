# REBIRTH — obraz nieba na klapę schowka (296 × 104 mm), znacznik AR dla 5 planet. Trzy propozycje (autor 2026-12-23: „zaproponuj”).
# Układ wspólny: 12 pól po 30° (Baran z lewej … Ryby z prawej), w każdym gwiazdozbiór tego znaku; 5 poziomych torów = Merkury, Wenus, Mars, Jowisz, Saturn.
# Gwiazdozbiory: prawdziwe gwiazdy (RA, Dec), każdy wpasowany w swoje pole. Obraz NIE zdradza rozwiązania — planety dorysowuje telefon.
# Uruchom: python rekwizyty/generuj_niebo.py a|b|c [px na mm, domyślnie 12 = 305 dpi]  → rekwizyty/niebo/niebo_<x>.png + niebo_<x>_ar.png (podgląd z planetami)
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(D, 'niebo'); os.makedirs(OUT, exist_ok=True)
WAR = sys.argv[1]; PMM = float(sys.argv[2]) if len(sys.argv) > 2 else 12; SS = 2; S = PMM * SS
W, H = 296, 104; NX, NY = round(W * S), round(H * S)
rng = np.random.default_rng(2036)
F = r'C:\Windows\Fonts\\'
def font(mm, n='georgia.ttf'): return ImageFont.truetype(F + n, max(4, round(mm * S)))
ZN = [('Baran', '♈'), ('Byk', '♉'), ('Bliźnięta', '♊'), ('Rak', '♋'), ('Lew', '♌'), ('Panna', '♍'), ('Waga', '♎'), ('Skorpion', '♏'), ('Strzelec', '♐'), ('Koziorożec', '♑'), ('Wodnik', '♒'), ('Ryby', '♓')]
VS = ''
# gwiazdy: (RA h, Dec °, jasność 0–3), potem linie (numery gwiazd)
G = [
 ([(2.12,23.5,0),(1.91,20.8,1),(1.89,19.3,2),(2.83,27.3,2)], [(3,0),(0,1),(1,2)]),
 ([(4.60,16.5,0),(5.44,28.6,0),(5.63,21.1,1),(4.48,15.9,2),(4.33,15.6,2),(4.38,17.5,2),(4.48,19.2,2),(4.01,12.5,2),(3.79,24.1,1)], [(2,0),(0,3),(3,4),(4,5),(5,6),(6,1),(4,7),(5,8)]),
 ([(7.58,31.9,0),(7.76,28.0,0),(6.63,16.4,1),(7.34,22.0,2),(6.73,25.1,2),(6.38,22.5,2),(6.25,22.5,2),(7.07,20.6,2),(6.75,12.9,2),(7.19,30.2,2)], [(0,9),(9,4),(4,5),(5,6),(1,3),(3,7),(7,2),(2,8),(0,1)]),
 ([(8.97,11.9,1),(8.74,18.2,1),(8.72,21.5,1),(8.78,28.8,2),(8.28,9.2,0)], [(0,1),(1,2),(2,3),(1,4)]),
 ([(10.14,12.0,0),(10.12,16.8,2),(10.33,19.8,0),(10.28,23.4,2),(9.88,26.0,2),(9.76,23.8,1),(11.24,20.5,1),(11.24,15.4,2),(11.82,14.6,0)], [(0,1),(1,2),(2,3),(3,4),(4,5),(2,6),(6,8),(8,7),(7,6),(7,0)]),
 ([(13.42,-11.2,0),(12.69,-1.4,1),(12.93,3.4,2),(13.04,11.0,1),(13.58,-0.6,2),(12.33,-0.7,2),(11.84,1.8,2),(13.17,-5.5,2),(14.03,1.5,2),(14.77,1.9,2),(14.27,-6.0,2),(14.72,-5.7,2)], [(6,5),(5,1),(1,2),(2,3),(1,7),(7,0),(2,4),(4,8),(8,9),(0,10),(10,11),(4,0)]),
 ([(14.85,-16.0,0),(15.28,-9.4,0),(15.59,-14.8,1),(15.07,-25.3,1),(15.62,-28.1,2)], [(0,1),(1,2),(2,0),(0,3),(2,4)]),
 ([(16.49,-26.4,0),(16.09,-19.8,1),(16.01,-22.6,1),(15.98,-26.1,1),(16.35,-25.6,2),(16.60,-28.2,2),(16.84,-34.3,1),(16.86,-38.0,2),(16.91,-42.4,2),(17.20,-43.2,2),(17.62,-43.0,1),(17.79,-40.1,2),(17.71,-39.0,2),(17.56,-37.1,0)], [(1,2),(2,3),(2,4),(4,0),(0,5),(5,6),(6,7),(7,8),(8,9),(9,10),(10,11),(11,12),(12,13)]),
 ([(18.40,-34.4,0),(18.35,-29.8,1),(18.47,-25.4,1),(18.92,-26.3,0),(18.76,-27.0,2),(19.12,-27.7,2),(19.04,-29.9,1),(18.10,-30.4,1)], [(7,1),(1,0),(0,7),(1,2),(2,4),(4,1),(4,3),(3,5),(5,6),(6,4),(6,0)]),
 ([(20.30,-12.5,1),(20.35,-14.8,0),(20.77,-25.3,2),(20.86,-26.9,2),(21.44,-22.4,1),(21.78,-16.1,0),(21.67,-16.7,2),(21.37,-16.8,2),(21.10,-17.2,2)], [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(7,8),(8,1)]),
 ([(22.10,-0.3,0),(21.53,-5.6,0),(20.79,-9.5,2),(22.36,-1.4,2),(22.48,0.0,2),(22.59,-0.1,2),(22.88,-7.6,1),(22.83,-13.6,2),(22.91,-15.8,1),(22.28,-7.8,2)], [(2,1),(1,0),(0,3),(3,4),(4,5),(5,6),(6,7),(7,8),(0,9)]),
 ([(25.52,15.3,1),(25.76,9.2,2),(26.03,2.8,0),(25.69,5.5,2),(25.05,7.9,2),(24.81,7.6,2),(23.99,6.9,1),(23.67,5.6,2),(23.47,6.4,2),(23.29,3.3,1),(23.70,1.8,2),(23.45,1.3,2),(25.23,24.6,2),(25.32,27.3,2)], [(13,12),(12,0),(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(7,8),(8,9),(9,11),(11,10),(10,7)]),
]
def pole(k, x0, x1, y0, y1):
    """gwiazdy znaku k wpasowane w prostokąt (mm); wschód z lewej, jak na niebie"""
    P = np.array([(-ra * 15 * math.cos(math.radians(np.mean([s[1] for s in G[k][0]]))), -de) for ra, de, _ in G[k][0]])
    a, b = P.min(0), P.max(0); sx = (x1 - x0) / max(b[0] - a[0], 1e-6); sy = (y1 - y0) / max(b[1] - a[1], 1e-6); sx = min(sx, sy); sy = min(sy, 2.1 * sx)   # szerokie znaki lekko wyciągnięte w pionie, żeby wypełniły pole
    return (P - (a + b) / 2) * [sx, sy] + [(x0 + x1) / 2, (y0 + y1) / 2], [m for *_, m in G[k][0]], G[k][1]
def szum(okt, sx=1.0):
    a = np.zeros((NY, NX), np.float32); w = 0
    for n, m in okt:
        r = Image.fromarray(rng.random((max(2, round(n * H / W)) + 1, max(2, round(n * sx)) + 1)).astype(np.float32)); a += m * np.asarray(r.resize((NX, NY), Image.BICUBIC)); w += m
    return a / w
class Rys:
    def __init__(s, im): s.im = im; s.d = ImageDraw.Draw(im, 'RGBA' if im.mode == 'RGB' else None)
    def lin(s, p, w, c): s.d.line([(x * S, y * S) for x, y in p], fill=c, width=max(1, round(w * S)), joint='curve')
    def kol(s, x, y, r, c=None, o=None, w=0): s.d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=c, outline=o, width=max(1, round(w * S)) if o else 0)
    def pro(s, a, b, c, e, f=None, o=None, w=0, r=0): s.d.rounded_rectangle([a * S, b * S, c * S, e * S], r * S, fill=f, outline=o, width=max(1, round(w * S)) if o else 0)
    def nap(s, x, y, t, f, c, k='mm'): s.d.text((x * S, y * S), t, font=f, fill=c, anchor=k)
    def gw(s, x, y, r, c, n=4, wew=.32, ob=0):
        s.d.polygon([((x + (r if i % 2 == 0 else r * wew) * math.sin(ob + i * math.pi / n)) * S, (y - (r if i % 2 == 0 else r * wew) * math.cos(ob + i * math.pi / n)) * S) for i in range(2 * n)], fill=c)
    def rozs(s, t, f, x, y, c, odst):
        sz = [f.getlength(z) / S + odst for z in t]; x -= (sum(sz) - odst) / 2
        for z, q in zip(t, sz): s.nap(x, y, z, f, c, 'lm'); x += q
def zlota(n0, n1, os_=0):     # szczotkowany mosiądz jako tablica
    y, x = np.mgrid[0:n0, 0:n1].astype(np.float32); u = (x / n1 if os_ else y / n0)
    return np.stack([np.interp(u, [0, .18, .5, .8, 1], v) for v in ([255, 246, 196, 150, 104], [236, 210, 148, 106, 70], [178, 128, 62, 36, 20])], 2)
PLN = [('Merkury', '☿', (196, 188, 172)), ('Wenus', '♀', (246, 222, 158)), ('Mars', '♂', (214, 96, 62)), ('Jowisz', '♃', (222, 172, 108)), ('Saturn', '♄', (206, 184, 126))]
SYM = 'seguisym.ttf'

if WAR == 'a':                # STARA MAPA NIEBA: pergamin, sepiowy sztych, arkady ze znakami
    INK, INK2, RED, GOLD = (58, 38, 20), (58, 38, 20, 120), (140, 42, 28), (176, 126, 40)
    n = szum([(6, 1), (18, .6), (60, .35), (220, .2)]); yy, xx = np.mgrid[0:NY, 0:NX].astype(np.float32); br = np.minimum(np.minimum(xx, NX - xx), np.minimum(yy, NY - yy)) / S
    c = np.array([236, 219, 180], np.float32) + (n[..., None] - .5) * np.array([60, 66, 74]); c -= np.clip(1 - br / 16, 0, 1)[..., None] ** 2 * np.array([70, 80, 84])
    c += rng.normal(0, 3.2, (NY, NX, 1)); r = Rys(Image.fromarray(c.clip(0, 255).astype('uint8')))
    X0, X1, Y0, Y1 = 9, 287, 9, 95; DX = (X1 - X0) / 12; TOR = [27 + i * 11.6 for i in range(5)]
    for a, w in ((3, .9), (4.6, .25), (8.2, .25)): r.pro(a, a, W - a, H - a, o=INK, w=w)
    for i in range(361):      # podziałka stopni w ramce
        x = X0 + i * (X1 - X0) / 360; l = 3.3 if i % 30 == 0 else 2.2 if i % 10 == 0 else 1.4 if i % 5 == 0 else .8
        r.lin([(x, 8.2), (x, 8.2 - l)], .22 if i % 10 else .4, INK); r.lin([(x, H - 8.2), (x, H - 8.2 + l)], .22 if i % 10 else .4, INK)
    for i in range(0, 360, 2):
        x = X0 + i * (X1 - X0) / 360; r.d.rectangle([x * S, 4.6 * S, (x + (X1 - X0) / 360) * S, 5.0 * S], fill=INK)
    for y in TOR: r.lin([(X0, y), (X1, y)], .16, (58, 38, 20, 90))
    for i in range(420):      # drobne gwiazdki sztychu
        x, y = rng.uniform(X0 + 1, X1 - 1), rng.uniform(16, 84); r.gw(x, y, rng.uniform(.25, .62), (58, 38, 20, 150), 4, .35)
    for k, (nz, g) in enumerate(ZN):
        a, b = X0 + k * DX, X0 + (k + 1) * DX; m = (a + b) / 2
        r.lin([(a, Y0), (a, Y1)], .35, INK) if k else None
        luk = [(m + (DX / 2 - .7) * math.cos(t), 21 - 8.5 * math.sin(t)) for t in np.linspace(math.pi, 0, 40)]
        r.lin([(a + .7, 82), *luk, (b - .7, 82)], .5, GOLD); r.lin([(a + 1.5, 82), *[(m + (q[0] - m) * .93, 21 - (21 - q[1]) * .92) for q in luk], (b - 1.5, 82)], .18, INK)
        for s_, sx in ((a, 1), (b, -1)):
            for j in range(9): r.lin([(s_ + sx * .4, 9 + j * .8), (s_ + sx * max(.5, 5.6 - j * .72), 9 + j * .8)], .13, INK2)
        P, M, L = pole(k, a + 3.6, b - 3.6, 26, 76)
        for i, j in L: r.lin([P[i], P[j]], .34, INK)
        for (x, y), mm in zip(P, M):
            R = (2.0, 1.5, 1.05)[mm]; r.kol(x, y, R * .8, (236, 219, 180)); r.gw(x, y, R, RED if mm == 0 else INK, 6 if mm == 0 else 5, .42)
        r.nap(m, 17.2, g + VS, font(5.2, SYM), RED); r.pro(a + .9, 83.2, b - .9, 94.0, f=(222, 200, 152, 170), o=INK, w=.22, r=1.4)
        f = font(3.5, 'georgiai.ttf'); r.nap(m, 87.0, nz, f, INK); r.nap(m, 91.5, f'{k * 30}° – {k * 30 + 30}°', font(2.0), INK)
elif WAR == 'b':              # NOC 2036: prawdziwe niebo z Drogą Mleczną nad górami i wieżą obserwatorium
    yy, xx = np.mgrid[0:NY, 0:NX].astype(np.float32); u, v = xx / NX, yy / NY
    c = np.stack([np.interp(v, [0, .45, .75, .9, 1], q) for q in ([7, 14, 38, 92, 150], [12, 26, 58, 92, 112], [38, 62, 98, 112, 104])], 2)
    n = szum([(8, 1), (20, .7), (55, .45), (160, .3)]); dr = np.exp(-((v - .16 - .52 * u - .05 * np.sin(u * 9)) / .16) ** 2)
    c += (dr * np.clip(n * 2.0 - .55, 0, 1.4))[..., None] * np.array([112, 104, 128]); c -= (dr * np.clip(.56 - n, 0, 1) * 2)[..., None] * np.array([50, 48, 50])
    r = Rys(Image.fromarray(c.clip(0, 255).astype('uint8')))
    for i in range(3600):
        x, y = rng.uniform(0, W), rng.uniform(0, 90); q = rng.random()
        if rng.random() > .45 + .55 * math.exp(-((y / H - .16 - .52 * x / W) / .2) ** 2): continue
        r.kol(x, y, .09 + .3 * q ** 7, (*[(255, 255, 255), (200, 216, 255), (255, 230, 196)][rng.integers(3)], int(110 + 145 * q)))
    X0, X1 = 6, 290; DX = (X1 - X0) / 12; TOR = [22 + i * 11 for i in range(5)]
    bl = Image.new('RGBA', r.im.size, (0, 0, 0, 0)); b2 = Rys(bl); PO = [pole(k, X0 + k * DX + 3.4, X0 + (k + 1) * DX - 3.4, 20, 66) for k in range(12)]
    for P, M, L in PO:
        for (x, y), mm in zip(P, M): b2.kol(x, y, (2.6, 1.9, 1.3)[mm], (170, 200, 255, 150))
    r.im.paste(bl.filter(ImageFilter.GaussianBlur(.9 * S)), (0, 0), bl.filter(ImageFilter.GaussianBlur(.9 * S))); r = Rys(r.im)
    for k, (P, M, L) in enumerate(PO):
        for i, j in L: r.lin([P[i], P[j]], .26, (190, 212, 255, 190))
        for (x, y), mm in zip(P, M):
            r.kol(x, y, (1.0, .75, .52)[mm], (255, 255, 255))
            if mm == 0: r.gw(x, y, 2.7, (255, 255, 255, 220), 4, .1)
        a = X0 + k * DX; m = a + DX / 2; r.nap(m, 13.2, ZN[k][1] + VS, font(4.6, SYM), (240, 206, 128)); r.rozs(ZN[k][0].upper(), font(1.95), m, 72.5, (214, 224, 246), .28)
        for y in np.arange(17, 70, 2.2): r.lin([(a, y), (a, y + .9)], .16, (190, 212, 255, 90)) if k else None
    for i in range(361):
        x = X0 + i * (X1 - X0) / 360; r.lin([(x, 8.4), (x, 8.4 - (2.4 if i % 30 == 0 else 1.5 if i % 10 == 0 else .8))], .18, (240, 206, 128, 230))
    r.lin([(X0, 8.4), (X1, 8.4)], .25, (240, 206, 128))
    def gory(y0, amp, kol, ziar, fr):
        g = np.random.default_rng(ziar); x = np.linspace(0, W, 700); y = np.full(700, float(y0))
        for f_ in fr: y -= amp / f_ * 3 * np.abs(np.interp(x, np.linspace(0, W, int(f_ * 4) + 1), g.random(int(f_ * 4) + 1)) - .25)
        r.d.polygon([(0, NY), *[(a * S, b * S) for a, b in zip(x, y)], (NX, NY)], fill=kol); return lambda q: float(np.interp(q, x, y))
    gory(92, 9, (62, 66, 96), 3, (2, 5, 11, 26)); gory(97, 7, (36, 40, 64), 8, (3, 7, 17, 40)); g3 = gory(101, 4.5, (14, 17, 30), 5, (3, 8, 20, 50))
    T_ = (14, 17, 30); wx = 218; wy = g3(wx) + 2       # dziesięciokątna wieża Ikceluga i obserwatorium
    r.d.polygon([(q[0] * S, q[1] * S) for q in ((wx - 3.4, wy), (wx - 2.6, 82), (wx + 2.6, 82), (wx + 3.4, wy))], fill=T_); r.pro(wx - 3.2, 80.6, wx + 3.2, 82.2, T_); r.d.polygon([((wx - 2.7) * S, 80.7 * S), (wx * S, 76.4 * S), ((wx + 2.7) * S, 80.7 * S)], fill=T_); r.lin([(wx, 77), (wx, 74.6)], .25, T_)
    for q in (84.5, 88, 91.5): r.pro(wx - .45, q, wx + .45, q + 1.5, (255, 206, 112))
    ox = 74; oy = g3(ox) + 1; r.pro(ox - 5, oy - 6, ox + 5, oy + 3, T_); r.d.pieslice([(ox - 5) * S, (oy - 11) * S, (ox + 5) * S, (oy - 1) * S], 180, 360, fill=T_); r.lin([(ox + .6, oy - 6.4), (ox + 5.6, oy - 12.4)], 1.1, T_); r.pro(ox - 3, oy - 3.4, ox - 1.8, oy - 1.8, (255, 206, 112))
    for i in range(210):
        x = rng.uniform(0, W); h = rng.uniform(1.6, 4.4); y = g3(x) + 1.2; r.d.polygon([((x - h * .22) * S, y * S), (x * S, (y - h) * S), ((x + h * .22) * S, y * S)], fill=T_)
else:                         # MOSIĘŻNE PLANETARIUM: 5 torów i 12 znaków, ten sam świat co zegar z trybami
    n = szum([(14, 1), (60, .5), (240, .4)]); yy, xx = np.mgrid[0:NY, 0:NX].astype(np.float32)
    c = np.array([16, 24, 46], np.float32) + (n[..., None] - .5) * np.array([26, 32, 48]) + 26 * np.exp(-((xx / NX - .5) / .4) ** 2 - ((yy / NY - .45) / .5) ** 2)[..., None] * np.array([.5, .8, 1.3])
    r = Rys(Image.fromarray(c.clip(0, 255).astype('uint8')))
    for i in range(1500): r.kol(rng.uniform(0, W), rng.uniform(0, H), .07 + .22 * rng.random() ** 6, (230, 236, 255, int(rng.uniform(70, 230))))
    X0, X1 = 25, 289; DX = (X1 - X0) / 12; TOR = [22.5 + i * 11.6 for i in range(5)]
    def mos(rysuj, cien=.7, os_=0, blok=None):  # kształt wycięty z mosiądzu, z cieniem i jasną fazką
        global r
        m = Image.new('L', r.im.size, 0); rysuj(Rys(m)); bb = m.getbbox(); q = round(3 * S); bb = (max(0, bb[0] - q), max(0, bb[1] - q), min(NX, bb[2] + q), min(NY, bb[3] + q)); m = m.crop(bb); w, h = m.size
        sh = Image.new('L', m.size, 0); sh.paste(m, (round(.5 * S), round(.7 * S))); sh = sh.filter(ImageFilter.GaussianBlur(cien * S)).point(lambda z: int(z * .75)); r.im.paste((2, 4, 10), bb[:2], sh)
        z = zlota(h, w, os_) if blok is None else np.tile(zlota(round(blok * S), 1), (h // round(blok * S) + 1, w, 1))[:h]
        z = z + rng.normal(0, 7, (h, 1, 1)); e = np.asarray(m, np.float32) - np.asarray(m.transform(m.size, Image.AFFINE, (1, 0, .16 * S, 0, 1, .16 * S)), np.float32); z = z + (e / 255 * 85)[..., None]
        r.im.paste(Image.fromarray(z.clip(0, 255).astype('uint8')), bb[:2], m); r = Rys(r.im)
    def kolo(q, x, y, R, nz, szp):
        p = []
        for i in range(nz):
            t = 2 * math.pi * i / nz; s_ = math.pi / nz
            for rr, d_ in ((.88, -.55), (1, -.27), (1, .27), (.88, .55)): p.append(((x + R * rr * math.sin(t + d_ * s_)) * S, (y - R * rr * math.cos(t + d_ * s_)) * S))
        q.d.polygon(p, fill=255); q.kol(x, y, R * .7, 0)
        for i in range(szp): t = 2 * math.pi * i / szp; q.lin([(x, y), (x + R * .75 * math.sin(t), y - R * .75 * math.cos(t))], R * .14, 255)
        q.kol(x, y, R * .24, 255); q.kol(x, y, R * .07, 0)
    for k in range(12):       # gwiazdozbiory grawerowane pod torami
        P, M, L = pole(k, X0 + k * DX + 3, X0 + (k + 1) * DX - 3, 20, 73)
        for i, j in L: r.lin([P[i], P[j]], .3, (126, 158, 214, 190))
        for (x, y), mm in zip(P, M): r.gw(x, y, (2.1, 1.6, 1.15)[mm], (214, 228, 255), 4, .3); r.kol(x, y, (.65, .5, .4)[mm], (255, 255, 255))
    def rama(q): q.pro(1.5, 1.5, W - 1.5, H - 1.5, 255, r=3); q.pro(4, 4, W - 4, H - 4, 0, r=1.6)
    mos(rama, .6)
    def slup(q):
        for k in range(13): q.pro(X0 + k * DX - .28, 10, X0 + k * DX + .28, 81, 255)
    mos(slup, .4, 0)
    for i, y in enumerate(TOR): mos(lambda q: q.pro(X0 - 5, y - .55, X1, y + .55, 255, r=.5), .5)
    def tab(q):
        q.pro(X0 - .3, 81, X1 + .3, 97.5, 255, r=1); q.pro(X0 - .3, 6.5, X1 + .3, 12, 255, r=1)
    mos(tab, .6)
    for i, (nz, g) in enumerate(PLN and ZN):
        m = X0 + (i + .5) * DX; r.nap(m, 86.4, g + VS, font(5.4, SYM), (44, 28, 8)); r.rozs(nz.upper(), font(1.95, 'georgiab.ttf'), m, 93.3, (44, 28, 8), .22)
    for i in range(361):
        x = X0 + i * (X1 - X0) / 360; r.lin([(x, 12), (x, 12 - (3.6 if i % 30 == 0 else 2.4 if i % 10 == 0 else 1.2))], .16 if i % 10 else .3, (44, 28, 8))
    for i, (y, R, nz) in enumerate(zip(TOR, (5.6, 6.6, 5.2, 6.8, 5.8), (18, 22, 16, 24, 19))): mos(lambda q: kolo(q, 13.2 + (1.6 if i % 2 else -1.0), y, R, nz, 4 + i % 3), .5)
    mos(lambda q: kolo(q, 12.4, 88.6, 8.4, 28, 6), .5)
    for x, y in ((5.5, 5.5), (W - 5.5, 5.5), (5.5, H - 5.5), (W - 5.5, H - 5.5)): r.kol(x, y, 1.5, (52, 92, 190), (12, 20, 60), .2); r.lin([(x - .9, y - .5), (x + .9, y + .5)], .3, (10, 18, 56))

im = r.im.resize((round(W * PMM), round(H * PMM)), Image.LANCZOS); im.save(os.path.join(OUT, f'niebo_{WAR}.png'), dpi=(PMM * 25.4,) * 2)
# podgląd „w telefonie”: planety na torach — PRZYKŁADOWE położenia, nie rozwiązanie
ar = r.im.copy(); gl = Image.new('RGBA', ar.size, (0, 0, 0, 0)); q = Rys(gl)
MIEJ = [(20, 0), (75, 1), (312, 2), (220, 3), (133, 4)]; XY = [(X0 + l / 360 * (X1 - X0), TOR[i]) for l, i in MIEJ]
for (x, y), (_, _, c_) in zip(XY, PLN): q.kol(x, y, 6.2, (*c_, 200))
gl = gl.filter(ImageFilter.GaussianBlur(1.7 * S)); ar.paste(gl, (0, 0), gl); q = Rys(ar)
for i, ((x, y), (nz, zn, c_)) in enumerate(zip(XY, PLN)):
    if i == 4: q.d.ellipse([(x - 7.6) * S, (y - 1.9) * S, (x + 7.6) * S, (y + 1.9) * S], outline=(236, 214, 160), width=round(.8 * S))
    for t in range(24): f_ = 1 - t / 24; q.kol(x - 1.2 * (1 - f_), y - 1.2 * (1 - f_), 4.2 * f_, tuple(int(min(255, z * (.55 + .62 * (1 - f_)))) for z in c_))
    q.nap(x, y, zn + VS, font(4.0, SYM), (24, 16, 8))
ar.resize((round(W * 6), round(H * 6)), Image.LANCZOS).save(os.path.join(OUT, f'niebo_{WAR}_ar.png')); print(WAR, im.size)
