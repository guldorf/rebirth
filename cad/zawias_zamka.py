# REBIRTH — zawias PRZEDNIEGO sześciokąta (zamek z glifami) przy segmencie 2 + przejście na przewody do szkatułki rdzenia.
# Od 2026-12-24 (autor: „Najpierw test”) wymiary jak w pudełku 110 mm; poprzedni test (100 mm, bez przewodów) nieaktualny.
#
# Zamek jest dołożony NA ZEWNĄTRZ końców ścianek i ma 12 mm grubości, blat 6 mm. Żeby po rozłożeniu leżał PŁASKO na stole
# (zamkiem do stołu), oś obrotu leży ZO nad stołem i ZO od twarzy zamka. Krawędź zamka wystaje 2,2 mm poza ścianki, więc
# ZO ≤ 4,9 → ZO = 4,5 (1 mm odstępu od końca blatu). Wycięcia w zamku = koniec blatu „przemieciony” po kątach 0…90° z luzem 0,3,
# na całej szerokości zamka (obok segmentu 2 leżą końce segmentów 1 i 3).
# Oś: 2 kawałki filamentu 1,75 w otworze 2,2, wsuwane z OBU końców do oporu; środek zawiasu jest pusty — tam idą przewody.
# Knykcie zamka wypadają przed wkrętami segmentu 2 (x = 30 i 80) — po wyjęciu osi segment można rozkręcić.
#
# PRZEWODY (5 V, minus, dane diod, serwo fiolki — 4 żyły do Ø1,6) — wersja 3, 2026-12-25 (autor: „zawias z wieżą jest tak zrobiony,
# że przewodów w ogóle nie widać”): idą W OSI zawiasu, jak przy wieży, tylko bez rurki. Z wnęki segmentu 2 tunelem do pustego knykcia
# segmentu (otwór Ø5), wzdłuż osi do sąsiedniego knykcia zamka (rowek 5 mm, od góry zakryty pokrywą), dalej kieszeń i rowek 1,8 mm
# w podłodze korpusu pod pokrywą. Przy składaniu przewody tylko się skręcają o 90°, nie wydłużają. Kieszeń kończy się przed pierścieniami.
# (Wersja 1: przerwa bez knykci — widać przewody. Wersja 2: tunel pod daszkiem — widać je w szparze na rogu zamkniętego pudełka.)
#
# Tunel jak w prawdziwym segmencie: 3 mm ścianki + knykieć, dalej rowek otwarty od góry (w pudełku wnęka tacki pod wierzchem).
# Test = koniec segmentu (110 × 32), korpus (10 mm) i pokrywa (2 mm) zamka; pokrywa na 2 wkręty M2 × 8 (łeb stożkowy).
#   segment — spodem do stołu; korpus — tyłem do stołu, jak prawdziwy korpus; pokrywa — płasko. Podpory WYŁĄCZONE.
# Test OK (autor 2026-12-26) → zawias jest w pudełku: segment_2cz.py bierze koniec_segmentu(), szesciokaty_wzor.py ciecie_zamka() i droga_przewodow().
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
BLAT = [(8.0, 22.0), (38.0, 55.0), (88.0, 102.0)]    # knykcie segmentu; reszta to knykcie zamka
OS_X = (43.5, 67.5)                              # końce osi: filament od x = 0 do pierwszego i od x = W do drugiego
BR, SEG_X, ZAM_X = 2.5, (45.0, 55.0), (55.0, 65.5)   # otwór na przewody w osi: promień, komora w knykciu segmentu, rowek w knykciu zamka
KOL_L, KOL_R, KOL_W = 1.4, 3.0, 2.2              # kołnierz knykcia segmentu wchodzi w knykieć zamka i zasłania szczelinę 0,2 mm: długość, promienie
OKNO = (45.5, 53.5, 1.8, 4.4)                    # tunel w końcu segmentu: x, z (wnęka segmentu 2: z 1,6…4,4)
KAN = (56.5, 65.5)                               # kieszeń i rowek w korpusie (x)
Y_KON = HEX * math.sqrt(3) / 2 + Y_E - 80.3      # tu zaczyna się kieszeń pierścieni zamka
KIE_Y, KIE_Z = Y_KON - 2.0, 2.0                  # kieszeń na przewody w korpusie: dokąd (y), dno (od twarzy zamka)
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
    d += walec_x(KOL_R, SEG_X[1] - 1, SEG_X[1] + KOL_L)
    u = kropla_x(OTW / 2, -1, OS_X[0]) + kropla_x(OTW / 2, OS_X[1], W + 1) + kropla_x(BR, SEG_X[0], SEG_X[1] - 1) + walec_x(KOL_W, SEG_X[1] - 1.1, SEG_X[1] + KOL_L + 1)
    return d, u + pudlo(OKNO[0], OKNO[1], Y_B - gleb, 0, OKNO[2], OKNO[3])

def ciecie_zamka():
    """odjąć od korpusu i pokrywy zamka: wycięcia zawiasu, oś, kieszeń na przewody"""
    s = pudlo(-30, W + 30, -60, Y_B + LUZ, -1, TB + LUZ)
    for x0, x1 in BLAT:
        a, b = x0 - LUZ, x1 + LUZ
        s += walec_x(R + LUZ, a, b) + pudlo(a, b, Y_B - 1, 0, -1, ZO) + pudlo(a, b, Y_B - 1, -R * .6 + LUZ, -1, TB + LUZ)
    c = m3.Manifold.batch_boolean([obrot(s, -d) for d in range(0, 91, 3)], m3.OpType.Add)
    c += kropla_x(OTW / 2, X_L - 5, OS_X[0], w_gore=False) + kropla_x(OTW / 2, OS_X[1], X_P + 5, w_gore=False)
    c += pudlo(ZAM_X[0], ZAM_X[1], -BR, BR, KIE_Z, TZ - TP)                               # rowek w osi, otwarty do pokrywy
    c += walec_x(KOL_R + LUZ, ZAM_X[0], ZAM_X[0] + KOL_L + 0.4) + pudlo(ZAM_X[0], ZAM_X[0] + KOL_L + 0.4, -KOL_R - LUZ, KOL_R + LUZ, ZO, TZ - TP)   # miejsce na kołnierz
    for a, b in BLAT: c += pudlo(a - LUZ_K, b + LUZ_K, -R - LUZ, R + LUZ, ZO, TZ - TP)          # gniazda knykci otwarte do pokrywy: segment nakłada się od góry (kołnierz nie wejdzie z przodu)
    return c + pudlo(KAN[0], KAN[1], 0, KIE_Y, KIE_Z, TZ - TP)

# ---------- w pudełku (od 2026-12-26): przejście do układu segmentu 2 i zamka ----------
YC = Y_E + HEX * math.sqrt(3) / 2                # środek zamka (y od osi zawiasu)
SZK = YC - 23.0 - 62.0 * math.sqrt(3) / 2        # ścianka szkatułki rdzenia od strony segmentu (rdzen_szkatulka: PRZES, BOK)
BOCZ = (31.0, 6.0, 5.0)                          # kieszeń w bok, do wycięcia w ściance szkatułki: x od, y od, dno (od twarzy zamka)
DZ_X, DZ_Y = (33.5, 42.5), (SZK + 0.2, SZK + 3.2)   # otwór w pokrywie prosto pod wycięciem w ściance szkatułki (y szkatułki 12…22)

def na_zamek(m):
    """układ testu → układ zamka (przód w z = 12, segment 2 w kierunku 300°)"""
    c, s = math.cos(math.radians(300)), math.sin(math.radians(300)); u, v = math.cos(math.radians(210)), math.sin(math.radians(210))
    return m.transform([[u, -c, 0, -W / 2 * u + YC * c], [v, -s, 0, -W / 2 * v + YC * s], [0, 0, -1, TZ]])

def na_segment(m): return m.rotate([0, 0, 180]).translate([W, Y_B, 0])        # układ testu → segment 2 (y = 0 to jego przedni koniec)

def droga_przewodow():
    """(odjąć od korpusu, odjąć od pokrywy) w układzie testu: z kieszeni zawiasu w bok i rowkiem pod szkatułkę rdzenia"""
    g = TZ - TP
    return pudlo(BOCZ[0], KAN[1], BOCZ[1], KIE_Y, BOCZ[2], g + 1) + pudlo(DZ_X[0] - 1, DZ_X[1] + 1, KIE_Y - 0.1, DZ_Y[1], g - ROW_G, g + 1), pudlo(*DZ_X, *DZ_Y, g - 1, TZ + 1)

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

# ---------- przewody: 4 żyły Ø1,6; w osi wiązka 2 × 2, część w zamku obrócona razem z nim ----------
DR = 1.6; KW = (225, 135, 315, 45)                                          # miejsca żył w wiązce (kąt)
def zyly_pts(deg, dal=None):
    a = math.radians(deg); ob = lambda p: np.array([p[0], p[1] * math.cos(a) - (p[2] - ZO) * math.sin(a), p[1] * math.sin(a) + (p[2] - ZO) * math.cos(a) + ZO]); r = DR / 2 * 1.42 + 0.02; w = []
    for j, k in enumerate(KW):
        q = math.radians(k); o = (r * math.cos(q), r * math.sin(q)); xs, xl = 46.5 + 1.95 * j, 58.0 + 2.0 * j
        p = [np.array(v) for v in ((xs, Y_B - 1.0, 3.1), (xs, -2.2, 3.1), (min(xs + 1.5, 53.3), o[0], ZO + o[1]), (54.6, o[0], ZO + o[1]))]
        z = [(56.7 + 0.3 * j, o[0], ZO + o[1]), (xl, 2.6, 6.2), (xl, KIE_Y - 1.2, 8.5), (xl, KIE_Y + 0.5, 9.2)] + ([(xl, dal, 9.2)] if dal else [])
        w.append(p + [ob(v) for v in z])
    return w
def zyla(pts):
    k = [m3.Manifold.sphere(DR / 2, 16).translate(list(p)) for p in pts]
    return m3.Manifold.batch_boolean([m3.Manifold.batch_hull([a, b]) for a, b in zip(k, k[1:])], m3.OpType.Add)
def przeslania(tr, o, d):                                                     # czy promień (o, d) trafia w któryś trójkąt (bez rtree)
    a, e1, e2 = tr[:, 0], tr[:, 1] - tr[:, 0], tr[:, 2] - tr[:, 0]; w = np.zeros(len(o), bool)
    for i in range(len(o)):
        h = np.cross(d[i], e2); det = (e1 * h).sum(1); ok = np.abs(det) > 1e-9; f = np.where(ok, 1 / np.where(ok, det, 1), 0)
        s = o[i] - a; u = f * (s * h).sum(1); q = np.cross(s, e1); v = f * (q @ d[i]); t = f * (e2 * q).sum(1)
        w[i] = bool((ok & (u >= 0) & (v >= 0) & (u + v <= 1) & (t > 1e-4)).any())
    return w

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); B, K, Pk = czesci()
    for f in os.listdir(OUT): os.remove(os.path.join(OUT, f)) if f.startswith('zawias_zamka_') else None
    for n, m, o in (('segment', B, False), ('korpus', K, True), ('pokrywa', Pk, False)):
        ok = zapisz(m, f'zawias_zamka_{n}.stl', o); bb = m.bounding_box(); print(f'{n:8s} szczelny {ok}, kawałków {len(m.decompose())}, {bb[3]-bb[0]:.1f} × {bb[4]-bb[1]:.1f} × {bb[5]-bb[2]:.1f} mm'); assert ok and len(m.decompose()) == 1
    Z = K + Pk; naj = max((obrot(Z, d) ^ B).volume() for d in range(91)); print(f'obrót 0…90°: największa kolizja {naj:.4f} mm³'); assert naj < 1e-3
    os_ = walec_x(0.875, X_L, OS_X[0], 24) + walec_x(0.875, OS_X[1], X_P, 24); print('oś: kolizja', round((os_ ^ (Z + B)).volume(), 3))
    bz, bc = Z.bounding_box(), obrot(Z, 90).bounding_box(); print(f'otwarty: zamek leży na z = {bz[2]:.2f}; zamknięty: {bc[1] - Y_B:.2f} mm od końca segmentu, poniżej spodu o {-bc[2]:.2f} mm')
    kol, dl = 0, []
    for d in range(0, 91, 15):
        w = zyly_pts(d); cal = obrot(Z, d) + B; kol = max([kol] + [(zyla(p) ^ cal).volume() for p in w]); dl.append([sum(np.linalg.norm(b - a) for a, b in zip(p, p[1:])) for p in w])
    dl = np.array(dl); zm = float((dl.max(0) - dl.min(0)).max()); print(f'przewody: największa kolizja {kol:.3f} mm³, długość zmienia się o {zm:.1f} mm; wiązka Ø{DR * 2.42:.1f} w otworze Ø{2 * BR}, w kołnierzu Ø{2 * KOL_W}; oś: {OS_X[0] - X_L:.0f} i {X_P - OS_X[1]:.0f} mm')
    print('nakładanie segmentu od góry: kolizja', round(max((B.translate([0, 0, h / 2]) ^ K).volume() for h in range(25)), 3))
    print(f'kieszeń kończy się {Y_KON - KIE_Y:.1f} mm przed pierścieniami zamka; ścianka knykcia wokół przewodów {R - BR:.1f} mm')
    # czy widać przewody? promienie z powierzchni żył we wszystkie strony; rowek testu zakryty jak wierzchem segmentu 2
    blat = pudlo(OKNO[0] - 1, OKNO[1] + 1, Y_B - GLEB - 3, Y_B - SC_KON, 4.4, TB) + pudlo(OKNO[0] - 1, OKNO[1] + 1, Y_B - GLEB - 3, Y_B - GLEB, 0, TB); kon_ = pudlo(KAN[0] - 1, KAN[1] + 1, GLEB, GLEB + 2, 0, TZ)
    kula = np.array([[math.sin(t) * math.cos(f), math.sin(t) * math.sin(f), math.cos(t)] for t in np.radians(range(0, 181, 20)) for f in np.radians(range(0, 360, 24))])
    for d in (0, 45, 90):
        tr = np.concatenate([np.asarray(q.vert_properties)[:, :3][np.asarray(q.tri_verts)] for q in (m.to_mesh() for m in (B, blat, obrot(K, d), obrot(Pk, d), obrot(kon_, d)))]).astype(float)
        w = zyly_pts(d); o = np.array([(a * (1 - t) + b * t) + n * (DR / 2 + 0.01) for p in (w[0], w[3]) for a, b in zip(p, p[1:]) for t in (0.2, 0.8) for n in kula]); dd = np.tile(kula, (len(o) // len(kula), 1))
        print(f'  zawias pod {d}°: z {len(o)} kierunków przewód widać w {int((~przeslania(tr, o, dd)).sum())}')
    # ---------- podgląd ----------
    from render3d import render
    from PIL import Image, ImageDraw, ImageFont
    fo = lambda n, r: ImageFont.truetype('C:/Windows/Fonts/' + n, r)
    ZL, SR, BR_ = '#c9a24a', '#a9b4c0', '#8a7356'; KOL = ('#d8433b', '#30343c', '#3f9b57', '#3c6fc4')
    im = Image.new('RGB', (1500, 1160), (246, 242, 233)); d = ImageDraw.Draw(im); f = fo('arial.ttf', 19); fb = fo('arialbd.ttf', 21)
    d.text((24, 14), 'Test zawiasu zamka, wersja 3: przewody w osi, jak przy wieży', font=fo('arialbd.ttf', 27), fill=(40, 34, 24))
    def zyly(deg, dal): return [(zyla([p[0] - [0, 24, 0]] + p), k) for p, k in zip(zyly_pts(deg, dal), KOL)]
    def wklej(cz, xy, tyt, *a, **k): d.text((xy[0], xy[1] - 30), tyt, font=fb, fill=(40, 34, 24)); im.paste(render(cz, *a, **k), xy)
    wklej([(B, BR_), (K, ZL)] + zyly(0, 34), (24, 96), '1. Otwarte, bez pokrywy: przewody w osi i w korpusie', 0, 52, 720, 4.3, (55, 6, 6), 400)
    wklej([(B, BR_), (K, ZL), (Pk, SR)] + zyly(0, 34), (760, 96), '2. Otwarte, z pokrywą (rowek w segmencie zakryje potem blat)', 0, 52, 720, 4.3, (55, 6, 6), 400)
    wklej([(B, BR_), (obrot(K, 90), ZL), (obrot(Pk, 90), SR)], (24, 540), '3. Zamknięte: zamek stoi na końcu segmentu', -28, 24, 720, 4.0, (55, -8, 14), 330)
    # przekrój poziomy przez oś (z = 4,5): widać tunel, puste knykcie i końce osi
    d.text((760, 530), '4. Przekrój poziomy przez oś zawiasu (otwarte)', font=fb, fill=(40, 34, 24)); s_, ox, oy = 4.5, 760 + 27 * 4.5, 750
    pole2 = lambda p: float((p[:, 0] * np.roll(p[:, 1], -1) - p[:, 1] * np.roll(p[:, 0], -1)).sum())
    for m, k in ((B, BR_), (K, ZL)):
        for p in sorted(m.slice(3.6).to_polygons(), key=lambda p: -abs(pole2(p))): d.polygon([(ox + q[0] * s_, oy - q[1] * s_) for q in p if True], fill=k if pole2(p) > 0 else (246, 242, 233), outline=(60, 50, 36))
    for a, b in ((X_L, OS_X[0]), (OS_X[1], X_P)): d.line([(ox + a * s_, oy), (ox + b * s_, oy)], fill=(30, 30, 30), width=8)
    for p, k in zip(zyly_pts(0, 30.0), KOL): d.line([(ox + q[0] * s_, oy - q[1] * s_) for q in [p[0] - [0, 24, 0]] + p], fill=k, width=7, joint='curve')
    for i, l in enumerate(('czarne = oś: 2 kawałki filamentu 1,75, każdy od swojej strony', 'kolorowe = przewody; przy zamykaniu tylko się skręcają')): d.text((760, 960 + 26 * i), l, font=f, fill=(70, 60, 44))
    d.multiline_text((24, 890), 'Składanie testu\n1. Przełóż 4 przewody (do Ø1,6) rowkiem i tunelem w segmencie, tak żeby\n   wyszły bokiem środkowego zawiasu.\n2. Połóż korpus zamkiem do stołu i nałóż segment od góry. Przewody\n   wpadną w rowek korpusu.\n'
                     '3. Wsuń filament 1,75 z obu stron, do oporu (ok. 46 mm z każdej).\n4. Ułóż przewody w kieszeni i rowku, nakryj pokrywą, 2 wkręty M2 × 8.\n5. Otwórz i zamknij kilka razy: ma chodzić lekko i leżeć płasko.', font=f, fill=(40, 34, 24), spacing=7)
    im.save(os.path.join(TU, 'podglad', 'zawias_zamka.png')); print('podgląd: cad/podglad/zawias_zamka.png')
