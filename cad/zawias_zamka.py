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
# PRZEWODY (5 V, minus, dane diod, serwo fiolki — 4 żyły do Ø1,6): z wnęki segmentu 2 oknem w jego końcu, POD osią, do kieszeni
# w korpusie zamka i dalej rowkiem 1,8 mm w podłodze korpusu pod pokrywą. Od 2026-12-25 (autor po teście: „nie podoba mi się,
# pokazuje przewody, gdy jest rozłożony”) nad nimi jest DASZEK: środkowy knykieć segmentu (x 38–72) jest ciągły, a przewody idą
# tunelem 8 mm pod nim; dalej wchodzą pod żebro korpusu, więc z góry i z boków zawiasu nic nie widać. Od spodu dno 1,4 mm.
# Kieszeń kończy się przed pierścieniami zamka (Ø160,6), rowek idzie w podłodze pod nimi (zostaje 1,2 mm).
#
# Autor 2026-12-25: z długiego wąskiego tunelu (40 mm) w teście trudno wyjąć podpory → tunel jak w prawdziwym segmencie, 11 mm,
# dalej rowek otwarty od góry (w pudełku to wnęka tacki, zakrywa ją wierzch). Drukować z WYŁĄCZONYMI podporami (mostek 8 mm).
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
BLAT = [(8.0, 22.0), (38.0, 72.0), (88.0, 102.0)]     # knykcie segmentu; reszta to knykcie zamka
KAN = (50.6, 59.4)                               # kieszeń na przewody w korpusie (x)
OKNO = (51.0, 59.0, 1.8, 4.4)                    # okno w końcu segmentu: x, z (wnęka segmentu 2: z 1,6…4,4)
Y_KON = HEX * math.sqrt(3) / 2 + Y_E - 80.3      # tu zaczyna się kieszeń pierścieni zamka
KIE_Y, KIE_Z = Y_KON - 2.0, 1.5                  # kieszeń na przewody w korpusie: dokąd (y), dno (od twarzy zamka)
UST_Z, ZEB_Y = 3.7, 7.0                          # wlot do korpusu pod żebrem: strop (z); żebro (zasłania przewody) do y
DNO_K, STR_K, DASZ_Y, OSL = 1.4, 3.9, 0.6, -60.0 # tunel w knykciu: dno, strop; daszek nad osią do y; osłona od dołu do kąta
ZAGL, JEZ_Y = 5.2, 1.0                           # nad tunelem segment zagłębiony do z; w to miejsce wchodzi języczek zamka (od y), który zamyka szparę za daszkiem
ROW_G = 1.8                                      # rowek w podłodze korpusu, pod pokrywą
GLEB = 32.0
SC_KON = 3.0                                     # ścianka końca segmentu 2 (segment_2cz.KON): tunel w ściance i pod zawiasem ma razem ok. 11 mm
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
    x0, x1 = OKNO[:2]; prawa = pudlo(x0, x1, 0, R + 1, -1, TB + 5) - pudlo(x0, x1, -1, DASZ_Y, STR_K, TB + 5)
    k = [math.radians(-90 + (OSL + 90) * i / 12) for i in range(13)]; ri = ZO - DNO_K                      # osłona: łuk od spodu
    luk = m3.CrossSection([[((R + 1) * math.cos(a), (R + 1) * math.sin(a)) for a in k] + [(ri * math.cos(a), ri * math.sin(a)) for a in reversed(k)]], m3.FillRule.NonZero)
    prawa -= luk.extrude(x1 - x0).transform([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, ZO]])
    return d, kropla_x(OTW / 2, -1, W + 1) + pudlo(x0, x1, Y_B - gleb, Y_B + 0.4, OKNO[2], OKNO[3]) + pudlo(x0, x1, Y_B + 0.4, 0.01, DNO_K, STR_K) + (pudlo(x0 - LUZ, x1 + LUZ, Y_B, 0, ZAGL, TB + 5) - walec_x(R, x0 - 1, x1 + 1)) + prawa

def ciecie_zamka():
    """odjąć od korpusu i pokrywy zamka: wycięcia zawiasu, oś, kieszeń na przewody"""
    s = pudlo(-30, W + 30, -60, Y_B + LUZ, -1, TB + LUZ)
    for x0, x1 in BLAT:
        a, b = x0 - LUZ, x1 + LUZ
        s += walec_x(R + LUZ, a, b) + pudlo(a, b, Y_B - 1, 0, -1, ZO) + pudlo(a, b, Y_B - 1, -R * .6 + LUZ, -1, TB + LUZ)
    c = m3.Manifold.batch_boolean([obrot(s, -d) for d in range(0, 91, 3)], m3.OpType.Add)
    c -= pudlo(OKNO[0], OKNO[1], JEZ_Y, 2.5, ZO + 4.85, TZ - 0.15)
    c += kropla_x(OTW / 2, X_L - 5, X_P - ZASL, w_gore=False)
    return c + pudlo(KAN[0], KAN[1], 0, KIE_Y, KIE_Z, UST_Z) + pudlo(KAN[0], KAN[1], ZEB_Y, KIE_Y, KIE_Z, TZ - TP)

def czesci():
    d, u = koniec_segmentu(SC_KON + 0.5); seg = pudlo(0, W, Y_B - GLEB, Y_B, 0, TB) + d - u
    seg -= pudlo(OKNO[0], OKNO[1], Y_B - GLEB - 1, Y_B - SC_KON, OKNO[2], TB + 1)      # za ścianką otwarte od góry, jak wnęka tacki segmentu 2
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
DR = 1.6; XP = (52.2, 54.1, 56.0, 57.8)
P = np.array([Y_B - 1.0, 2.7])
Q0 = np.array([5.2, 2.6]); ZA = [np.array(p) for p in ((7.6, 2.7), (9.4, 4.9), (KIE_Y - 1.2, 8.5), (KIE_Y + 0.5, 9.2))]   # wlot pod żebrem, potem kieszeń i rowek (układ zamka)
def droga(deg):
    a = math.radians(deg); ob = lambda p: np.array([p[0] * math.cos(a) - (p[1] - ZO) * math.sin(a), p[0] * math.sin(a) + (p[1] - ZO) * math.cos(a) + ZO]); Q = ob(Q0)
    r = 0.875 + DR / 2 + 0.05; C = np.array([0, ZO]); naj = None
    for i in range(1, 60):                                                   # najkrótsza droga stroną spodnią / zewnętrzną osi, ostatni odcinek nie przecina osi
        pts = [P] + [C + r * np.array([math.cos(k), math.sin(k)]) for k in np.linspace(-math.pi / 2 - .3, -math.pi / 2 - .3 + math.radians(2.5 * i), 24)] + [Q]
        e = Q - pts[-2]; k = np.clip(np.dot(C - pts[-2], e) / np.dot(e, e), 0, 1)
        if np.linalg.norm(pts[-2] + k * e - C) < r - 0.02: continue
        d = sum(np.linalg.norm(b - c) for b, c in zip(pts, pts[1:]))
        if naj is None or d < naj[0]: naj = (d, pts)
    return naj[0], naj[1] + [ob(p) for p in ZA]
def przeslania(tr, o, d):                                                     # czy promień (o, d) trafia w któryś trójkąt (bez rtree)
    a, e1, e2 = tr[:, 0], tr[:, 1] - tr[:, 0], tr[:, 2] - tr[:, 0]; w = np.zeros(len(o), bool)
    for i in range(len(o)):
        h = np.cross(d[i], e2); det = (e1 * h).sum(1); ok = np.abs(det) > 1e-9; f = np.where(ok, 1 / np.where(ok, det, 1), 0)
        s = o[i] - a; u = f * (s * h).sum(1); q = np.cross(s, e1); v = f * (q @ d[i]); t = f * (e2 * q).sum(1)
        w[i] = bool((ok & (u >= 0) & (v >= 0) & (u + v <= 1) & (t > 1e-4)).any())
    return w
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
        for x in XP: kol = max(kol, (zyla(pts, x) ^ (obrot(Z, d) + B)).volume())
    print(f'przewody: długość w zawiasie {min(dl):.1f}…{max(dl):.1f} mm (zapas {max(dl) - min(dl):.1f}), największa kolizja z częściami {kol:.3f} mm³')
    print(f'kieszeń kończy się {Y_KON - KIE_Y:.1f} mm przed pierścieniami zamka; dno okna w segmencie {OKNO[2]} mm, strop {TB - OKNO[3]:.1f} mm')
    # widać przewody? promienie z punktów na żyłach w górę i na boki (do 75° od pionu), pudełko otwarte
    pts = droga(0)[1]; sc = trimesh.util.concatenate([trimesh.Trimesh(np.asarray(q.to_mesh().vert_properties)[:, :3], q.to_mesh().tri_verts) for q in (B, K, Pk)])
    pk = np.array([[x, p[0], p[1] + DR / 2] for x in np.linspace(XP[0], XP[-1], 3) for a, b in zip(pts, pts[1:-1]) for p in (a, (a + b) / 2)])
    kie = np.array([[math.sin(t) * math.cos(f), math.sin(t) * math.sin(f), math.cos(t)] for t in np.radians((0, 15, 30, 45, 60, 75)) for f in np.radians(range(0, 360, 30))])
    oo = np.repeat(pk, len(kie), 0) + np.tile(kie, (len(pk), 1)) * 0.02; dd = np.tile(kie, (len(pk), 1)); traf = przeslania(np.asarray(sc.triangles), oo, dd)
    print(f'otwarte: z {len(oo)} kierunków patrzenia (0–75° od pionu) przewód widać w {int((~traf).sum())}')
    # ---------- podgląd ----------
    from render3d import render
    from PIL import Image, ImageDraw, ImageFont
    fo = lambda n, r: ImageFont.truetype('C:/Windows/Fonts/' + n, r)
    ZL, SR, CI, BR = '#c9a24a', '#a9b4c0', '#7d6330', '#8a7356'; KOL = ('#d8433b', '#30343c', '#3f9b57', '#3c6fc4')
    im = Image.new('RGB', (1500, 1160), (246, 242, 233)); d = ImageDraw.Draw(im); f = fo('arial.ttf', 19); fb = fo('arialbd.ttf', 21)
    d.text((24, 14), 'Test zawiasu zamka, wersja 2: przewody schowane pod daszkiem', font=fo('arialbd.ttf', 27), fill=(40, 34, 24))
    def zyly(deg, w_glab):
        r = []; pts = droga(deg)[1]; a = math.radians(deg)
        kon = np.array([w_glab - ZA[-1][0], 0.0]); kon = np.array([kon[0] * math.cos(a), kon[0] * math.sin(a)])
        for x, k in zip(XP, KOL): r.append((zyla([P - [25, 0]] + pts + [pts[-1] + kon], x), k))
        return r
    def wklej(cz, xy, tyt, *a, **k): d.text((xy[0], xy[1] - 30), tyt, font=fb, fill=(40, 34, 24)); im.paste(render(cz, *a, **k), xy)
    wklej([(B, BR), (K, ZL)] + zyly(0, 34), (24, 96), '1. Otwarte, bez pokrywy: przewody wychodzą dopiero w korpusie', 0, 52, 720, 4.3, (55, 6, 6), 400)
    wklej([(B, BR), (K, ZL), (Pk, SR)] + zyly(0, 34), (760, 96), '2. Otwarte, z pokrywą (rowek w segmencie zakryje potem blat)', 0, 52, 720, 4.3, (55, 6, 6), 400)
    wklej([(B, BR), (obrot(K, 90), ZL), (obrot(Pk, 90), SR)], (24, 560), '3. Zamknięte: zamek stoi na końcu segmentu', -28, 24, 720, 4.0, (55, -8, 14), 330)
    # przekrój przez środek przewodu (x = 54,1)
    pole2 = lambda p: float((p[:, 0] * np.roll(p[:, 1], -1) - p[:, 1] * np.roll(p[:, 0], -1)).sum())
    def przekroj(deg, xy, s, tyt):
        d.text((xy[0], xy[1] - 30), tyt, font=fb, fill=(40, 34, 24)); ox, oy = xy[0] + 190, xy[1] + (118 if deg == 0 else 300)
        for m, k in ((B, BR), (obrot(K, deg), ZL), (obrot(Pk, deg), SR)):
            cs = m.rotate([0, -90, 0]).slice(54.1)                               # (−z, y) → rysunek (y, z)
            for p in sorted(cs.to_polygons(), key=lambda p: -abs(pole2(p))):
                pole = pole2(p); d.polygon([(ox + q[1] * s, oy + q[0] * s) for q in p], fill=k if pole > 0 else (246, 242, 233), outline=(60, 50, 36))
        pts = [P - [23, 0]] + droga(deg)[1]; d.line([(ox + p[0] * s, oy - p[1] * s) for p in pts], fill=(200, 60, 50), width=int(DR * s), joint='curve')
        r = .875 * s; d.ellipse([ox - r, oy - ZO * s - r, ox + r, oy - ZO * s + r], fill=(30, 30, 30))
    przekroj(0, (760, 560), 7.0, '4. Przekrój przez przewód (czerwony) — otwarte'); przekroj(90, (1130, 740), 7.0, '5. Przekrój — zamknięte')
    for i, l in enumerate(('czarna kropka = oś (filament 1,75), przewód idzie pod nią', f'długość przewodu w zawiasie zmienia się tylko o {max(dl) - min(dl):.1f} mm')): d.text((760, 1096 + 26 * i), l, font=f, fill=(70, 60, 44))
    d.multiline_text((24, 912), 'Składanie testu\n1. Przełóż 4 przewody (do Ø1,6 z izolacją) rowkiem i tunelem w segmencie, a potem\n   wlotem w krawędzi korpusu, aż wyjdą w kieszeni.\n2. Zetknij części i wsuń filament 1,75 od strony otworu, aż do oporu.\n   Przewody mają zostać pod filamentem.\n'
                     '3. Zostaw 3 mm luzu przewodów w kieszeni, ułóż je w rowku, nakryj pokrywą, 2 wkręty M2 × 8.\n4. Otwórz i zamknij kilka razy: zamek ma leżeć płasko,\n   a przewody nie mogą się napinać.', font=f, fill=(40, 34, 24), spacing=8)
    im.save(os.path.join(TU, 'podglad', 'zawias_zamka.png')); print('podgląd: cad/podglad/zawias_zamka.png')
