# REBIRTH — zamek z 3 pierścieniami glifów (krok 1) na przednim sześciokącie. Generuje STL wszystkich części.
# Glify: cad/glify.json (z glyphs.pdf autora, skrypt glify_z_pdf.py). Pierścienie: 23 / 17 / 12 glifów.
#
# Jak działa (bez prądu):
#  - 3 pierścienie obracają się wokół środka, zatrzaskują się co glif (od 2026-12-25 po 3 sprężyste języczki na pierścień + dołki od spodu).
#  - Od spodu każdy pierścień ma okrągły rowek z JEDNĄ bramką (wycięciem do środka) pod właściwym glifem.
#  - Pod pierścieniami w kanale leży zasuwka z 3 bolcami (po jednym w rowku każdego pierścienia).
#    Sprężyna Ø4 dociska ją na zewnątrz, jej klinowy nosek siedzi 3,5 mm głęboko w wycięciu zawleczki (oś przy górnym narożniku).
#  - Gdy 3 właściwe glify stoją pod znacznikiem u góry, bramki są nad bolcami: pociągnięcie zawleczki
#    (skos w rowku) wpycha zasuwkę do środka i zawleczka wychodzi. W innym ustawieniu bolec opiera się o rowek.
#  - Pierścienie trzymają się nawzajem stożkowymi zakładkami 45°, a całość trzyma nakrętka-środek (2× M3 od tyłu).
#  - ZAWLECZKA = POCZĄTEK OSI SZÓSTEGO SZWU PUDEŁKA (przeróbka 2026-12-03): leży dokładnie na osi zawiasu górnego szwu
#    (górny wierzchołek sześciokąta osi, y = 100), od tyłu ma otwór Ø2,2 × 11 mm z lejkiem na filament 1,75 (oś szwu, ok. 31 cm,
#    przez wszystkie knykcie górnego szwu). Wyciągnięta zawleczka wyciąga za sobą filament → górny szew się rozpina
#    → pudełko się rozkłada. Sześciokąt zamka ma bok 106 (oś szwów: 100), żeby zakryć knykcie Ø6 i ścianki 6 mm.
#
# Układ: z = 0 tył (wnętrze pudełka), z = 12 przód. Sześciokąt o boku 100 mm, wierzchołek u góry (+Y).
# Uruchomienie:  python cad/zamek.py   → cad/wejscie/zamek_*.stl (do druku: potem druk_zamek.py → cad/stl/zamek/*.3mf) + cad/podglad/zamek_*.png
import json, math, os, struct, sys
import shapely
from shapely.geometry import Polygon, MultiPolygon, Point, box
from shapely.ops import unary_union
from shapely import affinity
sys.stdout.reconfigure(encoding='utf-8')

DIR = os.path.dirname(os.path.abspath(__file__))
# ---------------- parametry ----------------
SOL = [4, 9, 2]          # numery właściwych glifów (zew., środ., wewn.), liczone od góry zgodnie z zegarem; 0 = pierwszy
from wymiary import W as _W
HEX = _W + 6.0           # bok sześciokąta zamka (osie zawiasów pudełka leżą na sześciokącie o boku W = 110; ścianki i knykcie sięgają W + 3,5)
B = [80.0, 61.77, 43.23, 25.02]   # granice: kieszeń / zew|środ / środ|wewn / wewn|środek (z pliku glifów)
POCKET = 80.3            # promień kieszeni na pierścienie
GAP = 0.3                # SZCZELINA między ruchomymi częściami — wszędzie 0,3 mm (decyzja autora 2026-12-03)
C = GAP / 2              # odsunięcie każdej z dwóch sąsiednich części od wspólnej granicy (szczelina = 2C = GAP)
BOLT_R = 1.5             # bolce zasuwki
GROOVE_W = BOLT_R + GAP  # pół-szerokość rowka i bramki w pierścieniach
DR = 2.5                 # szerokość zakładki stożkowej 45°
Z0, ZA, ZT = 5.0, 8.0, 12.0          # spód pierścieni, początek stożka, przód
RG = [71.0, 52.0, 33.0]  # promień rowka (bolce zasuwki)
RD = [76.0, 56.5, 37.7]  # promień dołków zatrzasku
# Mocniejszy klik (autor 2026-12-25): po 3 języczki co ok. 120° zamiast jednego (pierścień nie przechyla się), wypustka 1,1 mm (było 0,7)
JEZ_T, WYP_H, WYP_R0, WYP_R1 = 1.0, 1.1, 1.4, 0.5     # (autor: przeskok wyczuwalny, ale lekki obrót → 1,0 zamiast 1,2) grubość języczka; wypustka: wysokość, promień u dołu i na czubku
DOL_H, DOL_LUZ, KROK_D = 1.3, 0.15, 0.1               # dołek: głębokość, luz promieniowy, plastry stożka
JEZ_POLA = [8, 6, 4]     # języczki boczne: o tyle pól od dolnego (23 / 17 / 12 glifów → 125°, 127°, 120°)
# Przegrody między glifami (autor 2026-12-25): wąskie wklęsłe paski na licu pierścieni
PRZEG_W, PRZEG_H, PRZEG_ODS = 1.0, 0.4, 2.0   # szerokość, głębokość, odstęp od obu krawędzi pierścienia (autor 2026-12-25)
TRAVEL = 3.5             # skok zasuwki
PIN_Y, PIN_R = _W, 2.5   # zawleczka Ø5 na osi górnego szwu pudełka (wierzchołek sześciokąta osi o boku W)
PIN_CORE = PIN_R - 0.6      # dno wycięcia na nosek zasuwki, od osi zawleczki
# Głęboki zaczep (autor 2026-12-24: pierścienie bez zmian, większe przesunięcie do odblokowania): zawleczka ma żebro w stronę
# zasuwki, a nosek zasuwki poza pierścieniami jest wyższy (miejsce z poszerzenia pudełka). Zaczep 3,5 mm zamiast 0,6.
ZAP = 3.5                   # zaczep = o tyle zasuwka musi się cofnąć (bramki w pierścieniach pozwalają na 4,2)
ZEB_X = 3.0                 # pół szerokości żebra zawleczki
NOS_Z0, NOS_Z1, NOS_ZS = 2.0 + GAP, 8.7, 5.5   # nosek zasuwki: spód, wierzch, czubek klina
NOS_Y0, KAN_Y0, KAN_Z1 = 88.5, 84.0, NOS_Z1 + GAP     # początek noska; wysoka część kanału: początek i sufit
KAN_Y1 = PIN_Y - 1.0        # koniec kanału
KROK_Z = 0.1                # plastry skosów
# Komora sprężyny (2026-12-27): sprężyna z długopisu Ø4 nie mieściła się w kanale wysokim na 3 mm. Teraz leży pod środkiem zamka:
# wąska komora w korpusie (z 2–5) + rowek od spodu środka (z 5–6,3) = 4,7 × 4,3 mm; pcha ją język zasuwki, bez trzpienia.
SPR_X, SPR_Y0, SPR_Y1, SPR_Z = 2.35, -1.0, 21.5, 6.3   # pół szerokości, oparcie sprężyny, koniec rowka w środku, strop
JEZYK_Y, JEZYK_Y1, KAN_Y00 = 17.0, 21.0, 22.5          # język zasuwki: czoło, koniec wysokiej części; początek szerokiego kanału
FIL_D, FIL_GL = 2.2, 11.0   # otwór od tyłu na filament 1,75 (oś szwu), głębokość — klej CA (autor 2026-12-29: „otwór wydaje się ciasny”; było 1,85, teraz jak w zawiasach)
FIL_LEJ = 0.6               # lejek na wejściu: o tyle szerszy na promieniu
GLYPH_DEPTH = 0.8        # głębokość wpustu glifów (drugi kolor)
GLYPH_GROW = 0.15        # pogrubienie kresek glifu na stronę (min. ok. 0,7 mm)
NSEG = 360

def circle(r, x=0, y=0, n=NSEG): return Point(x, y).buffer(r, quad_segs=max(8, n // 4))
def ring(r0, r1): return circle(r1).difference(circle(r0))
def hexagon(s=HEX): return Polygon([(s * math.cos(math.radians(90 + 60 * k)), s * math.sin(math.radians(90 + 60 * k))) for k in range(6)])
def polar(r, ang):  # ang: stopnie od godziny 12, zgodnie z zegarem
    a = math.radians(ang); return (r * math.sin(a), r * math.cos(a))
def radial_slot(r0, r1, w, ang):
    s = box(-w / 2, r0, w / 2, r1); return affinity.rotate(s, -ang, origin=(0, 0))

# ---------------- glify ----------------
G = json.load(open(os.path.join(DIR, 'glify.json'), encoding='utf-8'))
glyphs = [[g for g in G['glify'] if g['pierscien'] == k] for k in range(3)]
N = [len(g) for g in glyphs]
def faza(k):
    n = N[k]; a = [g['kat'] for g in glyphs[k]]
    return math.degrees(math.atan2(sum(math.sin(math.radians(x * n)) for x in a), sum(math.cos(math.radians(x * n)) for x in a))) / n
SLOT = [[(faza(k) + i * 360 / N[k]) % 360 for i in range(N[k])] for k in range(3)]   # kąty pól (posortowane jak glify)
def przegrody(k):   # paski w połowie między sąsiednimi glifami, zaokrąglone końce PRZEG_ODS od krawędzi pierścienia
    r0, r1 = B[k + 1] + C + PRZEG_ODS + PRZEG_W / 2, (POCKET - GAP if k == 0 else B[k] - C) - PRZEG_ODS - PRZEG_W / 2
    return unary_union([shapely.LineString([polar(r0, a + 180 / N[k]), polar(r1, a + 180 / N[k])]).buffer(PRZEG_W / 2, quad_segs=6) for a in SLOT[k]])
def wyp_r(h): return WYP_R0 + (WYP_R1 - WYP_R0) * min(max(h, 0) / WYP_H, 1)   # promień wypustki na wysokości h nad podłogą
def katy_jez(k): return [180 + j * 360 / N[k] for j in (0, JEZ_POLA[k], -JEZ_POLA[k])]   # od godziny 12, zgodnie z zegarem
def glyph_shape(k):
    band = ring(B[k + 1] + C + 0.6, B[k] - C - 0.6)
    shp = unary_union([Polygon(p['zew'], p['dziury']) for g in glyphs[k] for p in g['poly']])
    return shp.buffer(GLYPH_GROW).intersection(band)

# ---------------- siatka: płyty (2D kształt × [z0, z1]) ----------------
def tri2d(poly):
    out = []
    for t in shapely.constrained_delaunay_triangles(poly).geoms:
        (a, b, c) = list(t.exterior.coords)[:3]
        if (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]) < 0: b, c = c, b
        out.append((a, b, c))
    return out
REC = []   # (kształt, z0, z1) ostatnio budowanej części — do sprawdzania kolizji
def slab(shape, z0, z1):
    tris = []
    REC.append((shape, z0, z1))
    geoms = [g for g in getattr(shape, 'geoms', [shape]) if g.geom_type == 'Polygon']
    for p in geoms:
        if p.is_empty or p.area < 1e-6: continue
        p = shapely.geometry.polygon.orient(p, 1.0)
        for a, b, c in tri2d(p):
            tris.append(((a[0], a[1], z1), (b[0], b[1], z1), (c[0], c[1], z1)))
            tris.append(((a[0], a[1], z0), (c[0], c[1], z0), (b[0], b[1], z0)))
        for rg in [p.exterior] + list(p.interiors):
            pts = list(rg.coords)
            for (ax, ay), (bx, by) in zip(pts, pts[1:]):
                tris.append(((ax, ay, z0), (bx, by, z0), (bx, by, z1)))
                tris.append(((ax, ay, z0), (bx, by, z1), (ax, ay, z1)))
    return tris
# Pliki STL to tylko wejście dla szesciokaty_wzor.py i druk_zamek.py; do druku idą cad/stl/zamek/1…8 *.3mf (autor 2026-12-29)
def stl(name, tris):
    path = os.path.join(DIR, 'wejscie', name)
    with open(path, 'wb') as f:
        f.write(b'REBIRTH zamek'.ljust(80, b' ')); f.write(struct.pack('<I', len(tris)))
        for a, b, c in tris:
            ux, uy, uz = b[0] - a[0], b[1] - a[1], b[2] - a[2]; vx, vy, vz = c[0] - a[0], c[1] - a[1], c[2] - a[2]
            n = (uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx); l = math.sqrt(sum(x * x for x in n)) or 1
            f.write(struct.pack('<12fH', n[0] / l, n[1] / l, n[2] / l, *a, *b, *c, 0))
    return path

# ---------------- profile stożkowych zakładek ----------------
STEPS = 10
def cone_r(Bk, z, side):   # side=+1: część zewnętrzna pary (krawędź wewn.), -1: część wewnętrzna pary (krawędź zew., nawis 45°)
    t = min(max(z - ZA, 0), DR)
    return Bk - DR + t + side * C
def zones():
    dz = DR / STEPS
    return [(ZA + i * dz, ZA + (i + 1) * dz) for i in range(STEPS)]

def ring_part(k):
    """Pierścień k (0 zew., 1 środ., 2 wewn.): lista trójkątów korpusu i wpustu glifów."""
    def rin(z, z1): return cone_r(B[k + 1], z1, +1)          # krawędź wewnętrzna: bierzemy górę stopnia (bezpiecznie)
    def rout(z, z1): return POCKET - GAP if k == 0 else cone_r(B[k], z, -1)   # zewnętrzna: dół stopnia
    sol = SLOT[k][SOL[k]]
    groove = ring(RG[k] - GROOVE_W, RG[k] + GROOVE_W)
    gate = radial_slot(RG[k] - TRAVEL - GROOVE_W - 0.4, RG[k], 2 * GROOVE_W, sol)
    def dolki(h): return unary_union([circle(wyp_r(h) + DOL_LUZ, *polar(RD[k], a + 180), n=24) for a in SLOT[k]])
    zd = Z0 + DOL_H
    gl = glyph_shape(k)
    tris = []
    def ann(z0, z1): return ring(rin(z0, z1), rout(z0, z1))
    for i in range(round(DOL_H / KROK_D)):
        z0 = Z0 + i * KROK_D; tris += slab(ann(z0, z0 + KROK_D).difference(groove).difference(gate).difference(dolki(z0 - Z0)), z0, z0 + KROK_D)
    tris += slab(ann(zd, 7.4).difference(groove).difference(gate), zd, 7.4)
    tris += slab(ann(7.4, ZA), 7.4, ZA)
    for z0, z1 in zones(): tris += slab(ann(z0, z1), z0, z1)
    tris += slab(ann(ZA + DR, ZT - GLYPH_DEPTH), ZA + DR, ZT - GLYPH_DEPTH)
    lico = ann(ZT - GLYPH_DEPTH, ZT).difference(gl)
    assert przegrody(k).distance(gl) > 0.8, 'przegroda za blisko glifu'
    tris += slab(lico, ZT - GLYPH_DEPTH, ZT - PRZEG_H); tris += slab(lico.difference(przegrody(k)), ZT - PRZEG_H, ZT)
    inlay = slab(gl.buffer(-0.02), ZT - GLYPH_DEPTH, ZT)
    return tris, inlay

LOGO_R = 22.0            # koło zębate z logo Chronos na środku zamka (autor 2026-12-27: „bez wskazówek, tylko tryby”): promień zębów, do krawędzi ok. 2,9 mm
def logo_chronos(R=LOGO_R):
    """złoty tryb z logo (z16, proporcje z rekwizyty/generuj_wizytowke.js: zęby 49, wręby 41, środek 33,5), bez tarczy, kresek i wskazówek; środek czarny"""
    s, d = R / 49.0, 2 * math.pi / 16; pts = []
    for i in range(16):
        a = i * d
        for rr, aa in ((41, a - d * .5), (41, a - d * .27), (49, a - d * .17), (49, a + d * .17), (41, a + d * .27)): pts.append((rr * s * math.sin(aa), rr * s * math.cos(aa)))
    return Polygon(pts).difference(circle(33.5 * s))

def cap_part():
    tris = []
    holes = unary_union([circle(2.0, 10, 0, 32), circle(2.0, -10, 0, 32)])         # wkładki M3 (Ø4) od spodu
    emb = logo_chronos()
    def disk(z0, z1): return circle(cone_r(B[3], z0, -1))
    row = box(-SPR_X, -SPR_Y1, SPR_X, SPR_Y1)                                       # rowek na sprężynę od spodu; w obie strony, więc środek pasuje też obrócony o 180°
    tris += slab(disk(Z0, ZA).difference(holes).difference(row), Z0, SPR_Z) + slab(disk(Z0, ZA).difference(holes), SPR_Z, ZA)
    for z0, z1 in zones():
        s = disk(z0, z1)
        tris += slab(s.difference(holes) if z1 <= Z0 + 5.5 else s, z0, z1)
    tris += slab(disk(ZA + DR, 0), ZA + DR, ZT - GLYPH_DEPTH)
    tris += slab(disk(ZT, 0).difference(emb), ZT - GLYPH_DEPTH, ZT)
    inlay = slab(emb.buffer(-0.02), ZT - GLYPH_DEPTH, ZT)
    return tris, inlay

SCREWS = [polar(90, a) for a in (60, 120, 180, 240, 300)]      # narożniki (poza górnym, tam zawleczka)
def finger(k, kat=180):   # sprężysty języczek zatrzasku pod pierścieniem k (dolny: kotwica z lewej, wypustka w (0, -RD)), obrócony na kąt
    y = -RD[k]; body = box(-18, y - 2.5, 3, y + 2.5); slot = box(-18, y - 3.5, 4, y + 3.5).difference(box(-19, y - 2.5, 3, y + 2.5))
    return tuple(affinity.rotate(q, 180 - kat, origin=(0, 0)) for q in (body, slot))
JEZ = [(k, a) for k in range(3) for a in katy_jez(k)]
def otwor_zawleczki():   # otwór Ø5,6 z rowkiem na żebro
    return circle(PIN_R + GAP, 0, PIN_Y, 48).union(box(-ZEB_X - GAP, PIN_Y - PIN_CORE - ZAP - GAP, ZEB_X + GAP, PIN_Y))
def body_part():
    hx = hexagon()
    channel = box(-5.0 - GAP, KAN_Y00, 5.0 + GAP, KAN_Y1).union(box(-SPR_X, SPR_Y0, SPR_X, KAN_Y00 + 0.5))
    pin = otwor_zawleczki(); wysoki = box(-5.0 - GAP, KAN_Y0, 5.0 + GAP, KAN_Y1)
    capholes = unary_union([circle(1.7, 10, 0, 24), circle(1.7, -10, 0, 24)])
    inserts = unary_union([circle(2.0, x, y, 32) for x, y in SCREWS])
    fb = unary_union([finger(k, a)[0] for k, a in JEZ]); fs = unary_union([finger(k, a)[1] for k, a in JEZ])
    tris = []
    base = hx.difference(channel).difference(pin).difference(capholes).difference(inserts)
    tris += slab(base.difference(fb).difference(fs), 2.0, 5.0 - JEZ_T)                  # pod języczkami pusto (mogą się ugiąć)
    tris += slab(base.difference(fs), 5.0 - JEZ_T, 5.0)
    for i in range(round(WYP_H / KROK_D)):                                     # wypustki zatrzasku (stożki)
        tris += slab(unary_union([circle(wyp_r((i + 1) * KROK_D), *polar(RD[k], a), 24) for k, a in JEZ]), 5.0 + i * KROK_D, 5.0 + (i + 1) * KROK_D)
    top = hx.difference(circle(POCKET)).difference(pin)
    marker = Polygon([(0, 80.9), (-2.3, 84.9), (2.3, 84.9)])
    tris += slab(top.difference(inserts).difference(wysoki), 5.0, 8.0)
    tris += slab(top.difference(wysoki), 8.0, KAN_Z1)
    tris += slab(top, KAN_Z1, ZT - GLYPH_DEPTH)
    tris += slab(top.difference(marker), ZT - GLYPH_DEPTH, ZT)
    inlay = slab(marker.buffer(-0.02), ZT - GLYPH_DEPTH, ZT)
    return tris, inlay

def back_part():
    s = hexagon().difference(otwor_zawleczki())
    s = s.difference(unary_union([circle(1.7, x, y, 24) for x, y in SCREWS] + [circle(1.7, 10, 0, 24), circle(1.7, -10, 0, 24)]))
    return slab(s, 0.0, 2.0)

def nos_y(z):     # koniec noska zasuwki na wysokości z: klin 45° z obu stron, czubek w dnie wycięcia zawleczki
    return PIN_Y - PIN_CORE - max(0.0, abs(z - NOS_ZS) - 0.2)
def zeb(z):       # jak daleko od osi sięga żebro zawleczki (w stronę zasuwki) na wysokości z
    r = min(PIN_CORE + ZAP, PIN_CORE + max(0.0, abs(z - NOS_ZS) - 0.35))       # wycięcie V na nosek, luz 0,15 wzdłuż osi
    dol = NOS_ZS - 0.35 - ZAP - 0.3
    return min(r, PIN_CORE + ZAP - max(0.0, dol - z))                            # skos na tylnym końcu: wciskana sama odsuwa zasuwkę
def slider_part():   # w pozycji zamkniętej (nosek w wycięciu zawleczki)
    zd, zg = NOS_Z0, 5.0 - GAP                                                 # kanał z = 2,0 … 5,0 → szczelina 0,3 z tyłu i z przodu
    tris, n = [], round((NOS_Z1 - NOS_Z0) / KROK_Z)
    for i in range(n):
        z0, z1 = NOS_Z0 + i * KROK_Z, NOS_Z0 + (i + 1) * KROK_Z
        tris += slab(box(-5.0, 28.0 if z1 < zg + 1e-6 else NOS_Y0, 5.0, min(nos_y(z0), nos_y(z1))), z0, z1)
    for r in RG: tris += slab(circle(BOLT_R, 0, r, 32), zg, 6.8)                 # bolce
    tris += slab(box(-2.0, JEZYK_Y, 2.0, 28.0), zd, zg) + slab(box(-2.0, JEZYK_Y, 2.0, JEZYK_Y1), zg, SPR_Z - 0.4)   # język pchający sprężynę
    return tris

def pin_part():      # zawleczka Ø5 z żebrem i wycięciem V na nosek zasuwki, uchwyt z przodu; od tyłu otwór na filament osi szwu
    t = []
    n = round(ZT / KROK_Z); fil = lambda f: circle(FIL_D / 2 + f, 0, PIN_Y, 32); lej = lambda i: round(max(0.0, FIL_LEJ - i * KROK_Z), 4)
    def przekroj(r):   # koło Ø5 + żebro o zasięgu r, ucięte na r (w wycięciu V także koło)
        return circle(PIN_R, 0, PIN_Y, 48).union(box(-ZEB_X, PIN_Y - r, ZEB_X, PIN_Y)).intersection(box(-9, PIN_Y - r, 9, PIN_Y + 9))
    poprz, od, f0 = None, 0.0, 0.0
    for i in range(n + 1):                                       # równe plastry łączone w jeden
        r = None if i == n else round(min(zeb(i * KROK_Z), zeb((i + 1) * KROK_Z)), 4)
        if (r, lej(i)) != (poprz, f0) or i == n:
            if poprz is not None:
                for a, b in ((od, min(i * KROK_Z, FIL_GL)), (max(od, FIL_GL), i * KROK_Z)):
                    if b > a + 1e-6: t += slab(przekroj(poprz).difference(fil(f0)) if b <= FIL_GL + 1e-6 else przekroj(poprz), a, b)
            poprz, od, f0 = r, i * KROK_Z, lej(i)
    t += slab(box(-4.5, PIN_Y - 7.0, 4.5, PIN_Y + 1.5), ZT, ZT + 4)   # uchwyt (w dół, żeby nie wystawał za narożnik)
    return t

if __name__ == '__main__':
    os.makedirs(os.path.join(DIR, 'wejscie'), exist_ok=True)
    parts = {}
    for k, name in enumerate(['zew', 'srod', 'wewn']):
        body, inl = ring_part(k)
        parts[f'zamek_pierscien_{name}.stl'] = body; parts[f'zamek_pierscien_{name}_glify.stl'] = inl
    cb, ci = cap_part(); parts['zamek_srodek.stl'] = cb; parts['zamek_srodek_wpust.stl'] = ci
    bb, bi = body_part(); parts['zamek_korpus.stl'] = bb; parts['zamek_korpus_znacznik.stl'] = bi
    parts['zamek_pokrywa_tylna.stl'] = back_part()
    parts['zamek_zasuwka.stl'] = slider_part()
    parts['zamek_zawleczka.stl'] = pin_part()
    for n, t in parts.items(): stl(n, t); print(f'{n}: {len(t)} trójkątów')
    print('Pierścienie:', N, 'glifów; rozwiązanie (numery od góry):', SOL,
          '; kąty bramek:', [round(SLOT[k][SOL[k]], 1) for k in range(3)])
