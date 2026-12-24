# REBIRTH — zawias PRZEDNIEGO sześciokąta (zamek z glifami) przy segmencie 2 + przejście na przewody do szkatułki rdzenia.
# Od 2026-12-24 (autor: „Najpierw test”) wymiary jak w pudełku 110 mm; poprzedni test (100 mm, bez przewodów) nieaktualny.
#
# Zamek jest dołożony NA ZEWNĄTRZ końców ścianek i ma 12 mm grubości, blat 6 mm. Żeby po rozłożeniu leżał PŁASKO na stole
# (zamkiem do stołu), oś obrotu leży ZO nad stołem i ZO od twarzy zamka. Krawędź zamka wystaje 2,2 mm poza ścianki, więc
# ZO ≤ 4,9 → ZO = 4,5 (1 mm odstępu od końca blatu). Wycięcia w zamku = koniec blatu „przemieciony” po kątach 0…90° z luzem 0,3,
# na całej szerokości zamka (obok segmentu 2 leżą końce segmentów 1 i 3).
# Oś: filament 1,75 w otworze 2,2, wsuwany od x = 0, z drugiej strony ślepy koniec 5 mm.
# Knykcie zamka wypadają przed wkrętami segmentu 2 (x = 30 i 80) — po wyjęciu osi segment można rozkręcić.
#
# PRZEWODY (5 V, minus, dane diod, serwo fiolki — 4 żyły do Ø1,6): z wnęki segmentu 2 oknem w jego końcu, środkiem zawiasu (przerwa
# 10 mm bez knykci), POD osią, do kieszeni w korpusie zamka i dalej rowkiem 1,8 mm w podłodze korpusu pod pokrywą.
# Kieszeń kończy się przed pierścieniami zamka (Ø160,6), rowek idzie w podłodze pod nimi (zostaje 1,2 mm).
#
# Test = koniec segmentu (110 × 32), korpus (10 mm) i pokrywa (2 mm) zamka; pokrywa na 2 wkręty M2 × 8 (łeb stożkowy).
#   segment — spodem do stołu; korpus — tyłem do stołu, jak prawdziwy korpus; pokrywa — płasko. Wszystko bez podpór.
# Gdy test będzie OK: koniec_segmentu() do cad/segment_2cz.py, ciecie_zamka() do cad/szesciokaty_wzor.py (korpus i pokrywa).
# Uruchom: python cad/zawias_zamka.py  → cad/stl/testy/zawias_zamka/ + cad/podglad/zawias_zamka.png
import os, sys, math
import numpy as np, manifold3d as m3, trimesh
from wymiary import W

TU = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(TU, 'stl', 'testy', 'zawias_zamka'); os.makedirs(OUT, exist_ok=True)
HEX = W + 6.0
TZ, TB, TP = 12.0, 6.0, 2.0  # grubość zamka, blatu i samej pokrywy
WYST = HEX * math.sqrt(3) / 2 - (W * math.sqrt(3) / 2 + TB / 2)
ZO, R, OTW, LUZ, LUZ_K, ZASL = 4.5, 4.5, 2.2, 0.3, 0.2, 5.0
Y_B, Y_E = -(TZ - ZO) - LUZ_K, -(ZO + WYST)      # koniec blatu i krawędź zamka (od osi zawiasu, pudełko otwarte)
X_L, X_P = -3.0, W + 3.0                         # krawędź zamka
BLAT = [(8.0, 22.0), (38.0, 50.0), (60.0, 72.0), (88.0, 102.0)]     # knykcie segmentu; reszta to knykcie zamka
KAN = (50.0, 60.0)                               # przerwa na przewody (x)
OKNO = (51.0, 59.0, 1.8, 4.4)                    # okno w końcu segmentu: x, z (wnęka segmentu 2: z 1,6…4,4)
Y_KON = HEX * math.sqrt(3) / 2 + Y_E - 80.3      # tu zaczyna się kieszeń pierścieni zamka
KIE_Y, KIE_Z = Y_KON - 2.0, 1.5                  # kieszeń na przewody w korpusie: dokąd (y), dno (od twarzy zamka)
WCI_Y = 3.0                                      # wcięcie w pokrywie nad przerwą: dokąd (y)
ROW_G = 1.8                                      # rowek w podłodze korpusu, pod pokrywą
GLEB = 32.0
WKR = [(20.0, 22.0), (W - 20.0, 22.0)]           # test: wkręty M2 × 8 pokrywy

def pudlo(x0, x1, y0, y1, z0, z1): return m3.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])
def walec_x(r, x0, x1, n=64): return m3.Manifold.cylinder(x1 - x0, r, r, n).rotate([0, 90, 0]).translate([x0, 0, ZO])
def kropla_x(r, x0, x1, w_gore=True):            # otwór osi bez podpór: szpic w stronę góry wydruku
    k = m3.CrossSection.circle(r, 32) + m3.CrossSection([[(-r * .7071, r * .7071), (0, r * 1.4142), (r * .7071, r * .7071), (0, 0)]])
    if not w_gore: k = k.rotate(180)
    return k.extrude(x1 - x0).transform([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, ZO]])
def obrot(man, deg): return man.translate([0, 0, -ZO]).rotate([deg, 0, 0]).translate([0, 0, ZO])   # + = składanie

def koniec_segmentu(gleb):
    """(dodać do segmentu, odjąć od segmentu) — koniec blatu w y = Y_B"""
    d = m3.Manifold()
    for x0, x1 in BLAT:
        d += walec_x(R, x0, x1) + pudlo(x0, x1, Y_B - 0.5, 0, 0, ZO) + pudlo(x0, x1, Y_B - 0.5, -R * 0.6, 0, TB)
    return d, kropla_x(OTW / 2, -1, W + 1) + pudlo(OKNO[0], OKNO[1], Y_B - gleb, Y_B + 0.5, OKNO[2], OKNO[3])

def ciecie_zamka():
    """odjąć od korpusu i pokrywy zamka: wycięcia zawiasu, oś, kieszeń na przewody"""
    s = pudlo(-30, W + 30, -60, Y_B + LUZ, -1, TB + LUZ)
    for x0, x1 in BLAT:
        a, b = x0 - LUZ, x1 + LUZ
        s += walec_x(R + LUZ, a, b) + pudlo(a, b, Y_B - 1, 0, -1, ZO) + pudlo(a, b, Y_B - 1, -R * .6 + LUZ, -1, TB + LUZ)
    c = m3.Manifold.batch_boolean([obrot(s, -d) for d in range(0, 91, 3)], m3.OpType.Add)
    c += kropla_x(OTW / 2, X_L - 5, X_P - ZASL, w_gore=False)
    return c + pudlo(KAN[0], KAN[1], Y_E - 1, WCI_Y, KIE_Z, TZ + 1) + pudlo(KAN[0], KAN[1], Y_E - 1, KIE_Y, KIE_Z, TZ - TP)

def czesci():
    d, u = koniec_segmentu(GLEB + 1); seg = pudlo(0, W, Y_B - GLEB, Y_B, 0, TB) + d - u
    t = math.tan(math.radians(30)); g = GLEB - Y_E
    obr = m3.CrossSection([[(X_L, Y_E), (X_P, Y_E), (X_P + g * t, GLEB), (X_L - g * t, GLEB)]]); c = ciecie_zamka()
    kor = obr.extrude(TZ - TP) - c - pudlo(KAN[0], KAN[1], KIE_Y - 0.1, GLEB + 1, TZ - TP - ROW_G, TZ)
    pok = obr.extrude(TP).translate([0, 0, TZ - TP]) - c
    for x, y in WKR:
        kor -= m3.Manifold.cylinder(7.5, 0.8, 0.8, 24).translate([x, y, TZ - TP - 7])
        pok -= m3.Manifold.cylinder(5, 1.15, 1.15, 32).translate([x, y, TZ - 4]) + m3.Manifold.cylinder(1.2, 1.0, 2.2, 32).translate([x, y, TZ - 1.19])
    czysc = lambda m: m3.Manifold.compose([q for q in m.as_original().simplify(0.01).decompose() if q.volume() > 0.5])
    return czysc(seg), czysc(kor), czysc(pok)

def zapisz(man, nazwa, odwroc=False):
    if odwroc: man = man.rotate([180, 0, 0])
    b = man.bounding_box(); me = man.translate([-b[0], -b[1], -b[2]]).to_mesh(); f = os.path.join(OUT, nazwa)
    trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], me.tri_verts, process=False).export(f); return trimesh.load(f).is_watertight

# ---------- przewody: naciągnięta żyła Ø1,6 od okna segmentu, pod osią, do końca kieszeni ----------
DR = 1.6
P = np.array([Y_B - 1.0, 2.7])
Q0 = np.array([KIE_Y - 1.0, TZ - TP - ROW_G - 0.4])                          # początek rowka (układ zamka)
def droga(deg):
    a = math.radians(deg); q = Q0 - [0, ZO]; Q = np.array([q[0] * math.cos(a) - q[1] * math.sin(a), q[0] * math.sin(a) + q[1] * math.cos(a) + ZO])
    r = 0.875 + DR / 2 + 0.05; C = np.array([0, ZO]); naj = None
    for i in range(1, 60):                                                   # najkrótsza droga stroną spodnią / zewnętrzną osi
        pts = [P] + [C + r * np.array([math.cos(k), math.sin(k)]) for k in np.linspace(-math.pi / 2 - .3, -math.pi / 2 - .3 + math.radians(2.5 * i), 24)] + [Q]
        d = sum(np.linalg.norm(b - c) for b, c in zip(pts, pts[1:])); 
        if naj is None or d < naj[0]: naj = (d, pts)
    return naj
def zyla(pts, x):
    k = [m3.Manifold.sphere(DR / 2, 16).translate([x, p[0], p[1]]) for p in pts]
    return m3.Manifold.batch_boolean([m3.Manifold.batch_hull([a, b]) for a, b in zip(k, k[1:])], m3.OpType.Add)

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); B, K, Pk = czesci()
    for f in os.listdir(OUT): os.remove(os.path.join(OUT, f)) if f.startswith('zawias_zamka_') else None
    for n, m, o in (('segment', B, False), ('korpus', K, True), ('pokrywa', Pk, False)):
        ok = zapisz(m, f'zawias_zamka_{n}.stl', o); bb = m.bounding_box(); print(f'{n:8s} szczelny {ok}, kawałków {len(m.decompose())}, {bb[3]-bb[0]:.1f} × {bb[4]-bb[1]:.1f} × {bb[5]-bb[2]:.1f} mm'); assert ok and len(m.decompose()) == 1
    Z = K + Pk; naj = max((obrot(Z, d) ^ B).volume() for d in range(91)); print(f'obrót 0…90°: największa kolizja {naj:.4f} mm³'); assert naj < 1e-3
    os_ = walec_x(0.875, X_L, X_P - ZASL, 24); print('oś: kolizja', round((os_ ^ (Z + B)).volume(), 3))
    bz, bc = Z.bounding_box(), obrot(Z, 90).bounding_box(); print(f'otwarty: zamek leży na z = {bz[2]:.2f}; zamknięty: {bc[1] - Y_B:.2f} mm od końca segmentu, poniżej spodu o {-bc[2]:.2f} mm')
    dl = []; kol = 0
    for d in range(0, 91, 5):
        l, pts = droga(d); dl.append(l)
        for x in (52.0, 54.0, 56.0, 58.0): kol = max(kol, (zyla(pts, x) ^ (obrot(Z, d) + B)).volume())
    print(f'przewody: długość w zawiasie {min(dl):.1f}…{max(dl):.1f} mm (zapas {max(dl) - min(dl):.1f}), największa kolizja z częściami {kol:.3f} mm³')
    print(f'kieszeń kończy się {Y_KON - KIE_Y:.1f} mm przed pierścieniami zamka; dno okna w segmencie {OKNO[2]} mm, strop {TB - OKNO[3]:.1f} mm')
    # ---------- podgląd ----------
    from render3d import render
    from PIL import Image, ImageDraw, ImageFont
    fo = lambda n, r: ImageFont.truetype('C:/Windows/Fonts/' + n, r)
    ZL, SR, CI, BR = '#c9a24a', '#a9b4c0', '#7d6330', '#8a7356'; KOL = ('#d8433b', '#30343c', '#3f9b57', '#3c6fc4')
    im = Image.new('RGB', (1500, 1160), (246, 242, 233)); d = ImageDraw.Draw(im); f = fo('arial.ttf', 19); fb = fo('arialbd.ttf', 21)
    d.text((24, 14), 'Test zawiasu zamka: pudełko 110 mm, środkiem przechodzą 4 przewody do rdzenia', font=fo('arialbd.ttf', 27), fill=(40, 34, 24))
    def zyly(deg, w_glab):
        r = []; pts = droga(deg)[1]; a = math.radians(deg)
        kon = np.array([w_glab - Q0[0], 0.0]); kon = np.array([kon[0] * math.cos(a), kon[0] * math.sin(a)])
        for x, k in zip((52.0, 54.0, 56.0, 58.0), KOL): r.append((zyla([P - [25, 0]] + pts + [pts[-1] + kon], x), k))
        return r
    def wklej(cz, xy, tyt, *a, **k): d.text((xy[0], xy[1] - 30), tyt, font=fb, fill=(40, 34, 24)); im.paste(render(cz, *a, **k), xy)
    wklej([(B, BR), (K, ZL)] + zyly(0, 34), (24, 96), '1. Otwarte, bez pokrywy: przewody w kieszeni i rowku', 0, 52, 720, 4.3, (55, 6, 6), 400)
    wklej([(B, BR), (K, ZL), (Pk, SR)] + zyly(0, 34), (760, 96), '2. Otwarte, z pokrywą na 2 wkrętach', 0, 52, 720, 4.3, (55, 6, 6), 400)
    wklej([(B, BR), (obrot(K, 90), ZL), (obrot(Pk, 90), SR)], (24, 560), '3. Zamknięte: zamek stoi na końcu segmentu', -28, 24, 720, 4.0, (55, -8, 14), 330)
    # przekrój przez środek przewodu (x = 54)
    pole2 = lambda p: float((p[:, 0] * np.roll(p[:, 1], -1) - p[:, 1] * np.roll(p[:, 0], -1)).sum())
    def przekroj(deg, xy, s, tyt):
        d.text((xy[0], xy[1] - 30), tyt, font=fb, fill=(40, 34, 24)); ox, oy = xy[0] + 190, xy[1] + (118 if deg == 0 else 300)
        for m, k in ((B, BR), (obrot(K, deg), ZL), (obrot(Pk, deg), SR)):
            cs = m.rotate([0, -90, 0]).slice(54.0)                               # (−z, y) → rysunek (y, z)
            for p in sorted(cs.to_polygons(), key=lambda p: -abs(pole2(p))):
                pole = pole2(p); d.polygon([(ox + q[1] * s, oy + q[0] * s) for q in p], fill=k if pole > 0 else (246, 242, 233), outline=(60, 50, 36))
        pts = [P - [23, 0]] + droga(deg)[1]; d.line([(ox + p[0] * s, oy - p[1] * s) for p in pts], fill=(200, 60, 50), width=int(DR * s), joint='curve')
        r = .875 * s; d.ellipse([ox - r, oy - ZO * s - r, ox + r, oy - ZO * s + r], fill=(30, 30, 30))
    przekroj(0, (760, 560), 7.0, '4. Przekrój przez przewód (czerwony) — otwarte'); przekroj(90, (1130, 740), 7.0, '5. Przekrój — zamknięte')
    for i, l in enumerate(('czarna kropka = oś (filament 1,75), przewód idzie pod nią', f'długość przewodu w zawiasie zmienia się tylko o {max(dl) - min(dl):.1f} mm')): d.text((24, 1096 + 26 * i), l, font=f, fill=(70, 60, 44))
    d.multiline_text((24, 925), 'Składanie testu\n1. Przełóż 4 przewody (do Ø1,6 z izolacją) przez okno w końcu segmentu.\n2. Zetknij części i wsuń filament 1,75 od strony otworu, aż do oporu.\n   Przewody mają zostać pod filamentem.\n'
                     '3. Ułóż przewody w kieszeni i rowku, nakryj pokrywą, 2 wkręty M2 × 8.\n4. Otwórz i zamknij kilka razy: zamek ma leżeć płasko, a przewody nie mogą się napinać.', font=f, fill=(40, 34, 24), spacing=8)
    im.save(os.path.join(TU, 'podglad', 'zawias_zamka.png')); print('podgląd: cad/podglad/zawias_zamka.png')
