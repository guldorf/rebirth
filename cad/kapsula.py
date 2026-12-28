# REBIRTH — kapsuła z próbką do analizatora materii (krok „Baterie z pierwiastków”, talent Fizyk).
# Wersja 3 (2026-12-08, decyzja autora: v2 za duża → podstawa próbki o 30% węższa, kapsuła dopasowana): próbka
# 12,2 × 13,1 × 24 (wysokość jak w v2), magnes Ø6,9 × 2,2 (Ø9,9 w węższej podstawie się nie mieści), czytnik z gniazdem pod
# nową podstawę i SS49E bliżej magnesu; kapsuła Ø25,2 × 48,2 — szyjka w gwincie tylko trochę szersza niż rzut próbki.
# Próbkę i czytnik trzeba wydrukować od nowa. Reszta opisu (wersja 2) niżej.
# Wersja 2 (2026-12-06, po wydruku testowym autora): pigułka większa (Ø34), zakręcana (gwint 2 mm jak w zakrętce Dooma,
# luz 0,35 + 0,35), na korpusie **3 płaskie pola co 120°** z WIĘKSZYM znakiem promieniowania (wklęsłe 0,6 mm + wkładka
# w drugim kolorze). W środku **luźna komora**: próbka swobodnie się w niej przesuwa i stuka o ścianki — gracz słyszy,
# że coś jest w środku.
# Próbka: **krzywy, nieregularny stożek** (wypukła bryła: nierówny przekrój, przesunięty czubek, płaska ścianka-klucz),
# **w podstawie gniazdo na magnes Ø9,9 × 2,9 — ten sam co w Kogucie i Sowie**; od 2026-12-07 magnes zakrywa **DEKIELEK**
# (jak w Kogucie i Sowie): spodnie 1 mm próbki to osobna płytka o tym samym obrysie, przyklejana pod spód — magnesu nie widać,
# a obrys próbki (i gniazdo czytnika) bez zmian. Czytnik obniżony o 1 mm, żeby magnes był tak samo daleko od SS49E.
# Czytnik na stole (2026-12-06, wg autora): klocek z płytkim **gniazdem w kształcie podstawy próbki** — próbkę wstawia się
# **podstawą w dół** i da się ją wstawić **tylko w jednym ułożeniu** (nieregularny obrys + ścianka-klucz). Magnes leży
# wtedy tuż nad czujnikiem Halla SS49E (gniazdo od spodu, dokładnie pod osią magnesu): silny sygnał, zawsze ten sam biegun.
# Uruchom: python cad/kapsula.py  → cad/stl/kapsula/*.stl (każda część w pozycji do druku, spód w z = 0)
# Wymaga: pip install trimesh manifold3d
import numpy as np, manifold3d as m3, math, os, random, trimesh

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stl', 'kapsula')
os.makedirs(OUT, exist_ok=True)
SEG = 128
P, GL = 2.0, 1.1                 # gwint: skok, głębokość (jak zakrętka Dooma)
LUZ = 0.35                       # luz promieniowy na każdej części (razem 0,7 — Doom v2 z 0,8 chodził dobrze)
RO = 12.6                        # promień zewnętrzny pigułki (v2: 17, v1: 11,6)
RB = 7.8                         # wnętrze zakrętki (płytka wnęka nad próbką)
RG = 10.8                        # nominalny promień zewnętrzny gwintu (v2: 15,2)
LB = 16.5                        # prosta część korpusu (pod gwintem); stojąca próbka ma ok. 2,5 mm do zakrętki
LC = 6.0                         # wysokość kołnierza z gwintem (3 zwoje)
N_ZN = 3                         # pola ze znakiem: 3, co 120°
PLASKI = 1.7                     # spłaszczenie pod znak (płaskie pole ok. 12,5 mm szerokości)
ZNAK_R, ZNAK_G = 5.0, 0.6        # znak promieniowania: promień (v2: 6,8), głębokość
MAG_D, MAG_H, MAG_N = 6.9, 2.2, 1        # magnes Ø6,9 × 2,2 (v3: w węższej podstawie Ø9,9 się nie mieści)
MAG_GN_D = 7.25
DEK_T = 1.0                      # dekielek próbki (zakrywa magnes) — jak w totemach 1 mm
L_PR = 24.0                      # wysokość próbki-stożka (jak w v2)
LUZ_PR = 0.4                     # luz gniazda czytnika na próbkę (na stronę)
R_KOM = 8.6                      # promień luźnej komory pod szyjką (ścianka pod polem ze znakiem ok. 1,7 mm)
R_SZYJ = RG - LUZ - GL - 1.2      # szyjka w kołnierzu z gwintem (ścianka 1,2 do dna gwintu) → Ø16,3

def walec(r, h, r2=None): return m3.Manifold.cylinder(h, r, r if r2 is None else r2, SEG)
def kula(r): return m3.Manifold.sphere(r, SEG)
def profil(s, rmin, rmax):
    fl = GL * math.tan(math.radians(30)); plaski = (P - 2 * fl) / 2
    s = s % P
    if s < plaski: return rmin
    if s < plaski + fl: return rmin + (rmax - rmin) * (s - plaski) / fl
    if s < 2 * plaski + fl: return rmax
    return rmax - (rmax - rmin) * (s - 2 * plaski - fl) / fl
def gwint(rmax, h):
    rmin = rmax - GL
    pts = [(profil(i / SEG * P, rmin, rmax) * math.cos(2 * math.pi * i / SEG), profil(i / SEG * P, rmin, rmax) * math.sin(2 * math.pi * i / SEG)) for i in range(SEG)]
    return m3.CrossSection([pts]).extrude(h, n_divisions=int(h / P * 48), twist_degrees=360.0 * h / P)
def trojlistek(r):              # znak promieniowania (2D): kropka w środku + 3 łopatki po 60°
    czesci = [m3.CrossSection.circle(r * 0.16, 48)]
    for k in range(3):
        a0 = math.radians(90 + 120 * k - 30); a1 = math.radians(90 + 120 * k + 30)
        luk = [(r * math.cos(a0 + (a1 - a0) * i / 24), r * math.sin(a0 + (a1 - a0) * i / 24)) for i in range(25)]
        wew = [(r * 0.3 * math.cos(a1 - (a1 - a0) * i / 8), r * 0.3 * math.sin(a1 - (a1 - a0) * i / 8)) for i in range(9)]
        czesci.append(m3.CrossSection([luk + wew]))
    return m3.CrossSection.batch_boolean(czesci, m3.OpType.Add)

# ---------- próbka: krzywy, nieregularny stożek (czubek na dole, płaska podstawa u góry) ----------
# przekrój na wysokości z: 8 wierzchołków o nierównych promieniach, skala rośnie od czubka do podstawy,
# środek przekroju przesuwa się (krzywy stożek); płaska ścianka-klucz od strony +x — wkłada się tylko w jednym ułożeniu
random.seed(36)
R_I = [0.7 * random.uniform(9.0, 10.5) for _ in range(8)]      # v3: podstawa o 30% węższa niż w v2 (te same losowe proporcje)
A_I = [2 * math.pi * i / 8 + math.radians(random.uniform(-9, 9)) for i in range(8)]
X_KLUCZ = 5.32                                                   # płaska ścianka: x ≤ 5,32 (v2: 7,6 × 0,7)
def skala(z): return 0.28 + 0.72 * z / L_PR
def srodek(z): return (2.1 * (1 - z / L_PR), -0.84 * (1 - z / L_PR))
def punkty_probki(luz=0.0, dz_gora=0.0):
    pts = []
    for z in (0.0, 3.0, 8.0, 14.0, 19.0, L_PR):
        cx, cy = srodek(z); s = skala(z)
        for i, (r, a) in enumerate(zip(R_I, A_I)):
            rr = r * s * (1 + 0.04 * math.sin(3 * i + z)) + luz
            zz = z - (luz if z == 0 else 0)
            pts.append([cx + rr * math.cos(a), cy + rr * math.sin(a), zz])
            if dz_gora: pts.append([cx + rr * math.cos(a), cy + rr * math.sin(a), zz + dz_gora])
    return np.array(pts)
klucz = lambda x: m3.Manifold.cube([60, 60, 120]).translate([x - 60, -30, -40])     # półprzestrzeń x ≤ x
pret = m3.Manifold.hull_points(punkty_probki()) ^ klucz(X_KLUCZ)
# próbka stoi na podstawie (z = 0), czubek u góry; gniazdo magnesu nad dekielkiem (z = DEK_T … DEK_T + 3,0)
pret = pret.rotate([180, 0, 0]).translate([0, 0, L_PR])
H_GN = MAG_H + 0.1
pret -= walec(MAG_GN_D / 2, H_GN).translate([0, 0, DEK_T])
srodek_mag = DEK_T + MAG_H / 2                                                                  # środek magnesu nad podstawą
baza2d = m3.CrossSection([[tuple(v) for v in q] for q in (m3.Manifold.hull_points(punkty_probki()) ^ klucz(X_KLUCZ)).rotate([180, 0, 0]).translate([0, 0, L_PR]).slice(0.02).to_polygons()])   # obrys podstawy
# najcieńsza ścianka wokół gniazda magnesu
q = max(baza2d.to_polygons(), key=lambda q: abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(q, list(q[1:]) + [q[0]]))))
q = [tuple(v) for v in q]
naj = min(abs(x1 * y2 - x2 * y1) / math.hypot(x2 - x1, y2 - y1) for (x1, y1), (x2, y2) in zip(q, q[1:] + q[:1])) - MAG_GN_D / 2

# ---------- korpus (oś Z; kopuła na dole, kołnierz z gwintem na górze) — z luźną komorą na próbkę ----------
Z1 = RO; Z2 = Z1 + LB; Z3 = Z2 + LC
LZ = LC + 0.5
LK = Z2 + LZ + RO                                                                            # długość kapsuły po zakręceniu
korpus = kula(RO).translate([0, 0, RO]) ^ walec(RO + 1, RO).translate([0, 0, 0])            # dolna półkula
korpus += walec(RO, LB).translate([0, 0, Z1])
korpus += gwint(RG - LUZ, LC).translate([0, 0, Z2]) ^ (walec(RG + 1, LC - 0.8).translate([0, 0, Z2]) + walec(RG + 1, 0.8, RG - GL - LUZ - 0.4).translate([0, 0, Z3 - 0.8]))   # fazka na końcu gwintu
# komora: walec R_KOM, na dnie stożek 45° (drukuje się kopułą do góry — bez podpór)
ZA = R_KOM + 1.8
Z_SZ = Z2 - (R_KOM - R_SZYJ)                                                                # przejście komora → szyjka (45°)
komora = walec(R_KOM, Z_SZ - ZA + 0.02).translate([0, 0, ZA]) + walec(0.01, R_KOM, R_KOM).translate([0, 0, ZA - R_KOM])
komora += walec(R_KOM, Z2 - Z_SZ + 0.02, R_SZYJ).translate([0, 0, Z_SZ]) + walec(R_SZYJ, Z3 - Z2 + 0.02).translate([0, 0, Z2])
korpus -= komora
# trzy płaskie pola ze znakiem, co 120°
YP = RO - PLASKI
ZS = Z1 + LB / 2                                                                             # środek pola ze znakiem
znak2d = trojlistek(ZNAK_R)
znaki = None
for k in range(N_ZN):
    kat = 90 + 120 * k                                                                       # pole 0 od strony +y
    korpus -= m3.Manifold.cube([3 * RO, 3 * RO, LB - 1]).translate([-1.5 * RO, YP, Z1 + 0.5]).rotate([0, 0, kat - 90])
    z = znak2d.extrude(ZNAK_G + 0.01).rotate([90, 0, 0]).translate([0, YP + 0.01, ZS]).rotate([0, 0, kat - 90])   # znak w płaszczyźnie pola
    znaki = z if znaki is None else znaki + z
znaki_w = znaki ^ korpus                                                                      # wkładki = część korpusu w obrysie znaku
korpus -= znaki
# ---------- zakrętka (oś Z; gwint wewnętrzny od z = 0, nad nim kopuła) ----------
zakr = walec(RO, LZ) + kula(RO).translate([0, 0, LZ]) ^ walec(RO + 1, LZ + RO)
zakr -= gwint(RG + LUZ, LC + 0.02).translate([0, 0, -0.01])
zakr -= walec(RG + LUZ + 0.5, 0.8, RG - GL).translate([0, 0, -0.01])                          # fazka wejścia
zakr -= walec(RB, 0.6).translate([0, 0, LC - 0.05]) + walec(RB, RB, 0.01).translate([0, 0, LC + 0.5])   # wnętrze: stożek 45°
# karby na chwyt (24 płytkie rowki na walcu zakrętki)
for k in range(24):
    a = 2 * math.pi * k / 24
    zakr -= m3.Manifold.cube([0.9, 1.2, LZ - 1.0], True).rotate([0, 0, math.degrees(a)]).translate([RO * math.cos(a), RO * math.sin(a), (LZ - 1.0) / 2 + 0.5])
# kontrola kapsuły: czy próbka przechodzi przez otwór (najmniejsze koło obejmujące jej rzut) i ile ma luzu w komorze
rzut = pret.to_mesh().vert_properties[:, :2]
def r_obj(c): return np.max(np.hypot(rzut[:, 0] - c[0], rzut[:, 1] - c[1]))
c = rzut.mean(0); krok = 2.0
while krok > 0.01:
    lep = min(((c[0] + dx, c[1] + dy) for dx in (-krok, 0, krok) for dy in (-krok, 0, krok)), key=r_obj)
    if r_obj(lep) < r_obj(c): c = lep
    else: krok /= 2
R_PRZEKR = r_obj(c)                                                                          # promień rzutu próbki
# próbka leżąca w komorze (do podglądu) — przechylona, opadnięta na dno
pr_w = pret.translate([-c[0], -c[1], 0]).rotate([0, 6, 0])
pr_w = pr_w.translate([0, 0, -pr_w.bounding_box()[2]])
for dz in np.arange(ZA - R_KOM, Z3, 0.25):
    if (pr_w.translate([0, 0, dz]) ^ korpus).volume() < 0.01: pr_w = pr_w.translate([0, 0, dz]); print("próbka w komorze (podgląd): z = %.1f" % dz); break
# najgorszy przypadek: próbka stoi prosto podstawą w dół na stożku dna — ile miejsca zostaje do zakrętki (wnęka zakrętki zaczyna się na Z3)
pr_p = pret.translate([-c[0], -c[1], 0])
for dz in np.arange(ZA - R_KOM, Z3, 0.1):
    if (pr_p.translate([0, 0, dz]) ^ korpus).volume() < 0.01: break
ZAPAS = Z3 + 0.5 - (dz + L_PR)

# ---------- czytnik na stole: klocek z płytkim gniazdem w kształcie podstawy próbki (wstawiana podstawą w dół) ----------
CZ_L, CZ_W = 64.0, 40.0
D_CZ = 4.5                                                                                   # od spodu magnesu do środka SS49E (magnes Ø6,9 × 2,2 → ok. 57 mT)
Z_CZ = 1.1                                                                                   # środek elementu SS49E nad spodem klocka
ZT = Z_CZ + D_CZ - DEK_T                                                                       # dno gniazda = podstawa próbki
GLEB = 6.0                                                                                   # głębokość gniazda (reszta próbki wystaje do chwytania)
CZ_H = ZT + GLEB
XS = -12.0                                                                                   # gniazdo po lewej, znak po prawej
plyta = m3.Manifold.cube([CZ_L, CZ_W, CZ_H]).translate([-CZ_L / 2, -CZ_W / 2, 0])
gn = lambda luz, h: baza2d.offset(luz, m3.JoinType.Round).extrude(h).translate([XS, 0, ZT])
plyta -= gn(LUZ_PR, GLEB + 1)
plyta -= gn(LUZ_PR + 0.8, 2) ^ m3.Manifold.cube([CZ_L, CZ_W, 2]).translate([-CZ_L / 2, -CZ_W / 2, CZ_H - 0.8])   # fazka na wejściu
# znak promieniowania obok gniazda (wklęsły) + wkładka
XZN = 16.0
zn_cz = trojlistek(11.0).extrude(ZNAK_G + 0.01).translate([XZN, 0, CZ_H - ZNAK_G])
zn_cz_w = zn_cz ^ plyta; plyta -= zn_cz
plyta -= walec(12.6, 0.6).translate([XZN, 0, CZ_H - 0.6]) - walec(12.0, 0.7).translate([XZN, 0, CZ_H - 0.65])   # obwódka
# czujnik: od spodu, dokładnie pod osią magnesu
X_CZ, Y_CZ = XS, 0.0
plyta -= m3.Manifold.cube([4.6, 3.4, 2.2]).translate([X_CZ - 2.3, Y_CZ - 1.7, -0.01])      # gniazdo SS49E (TO-92S 4 × 3 × 1,5)
plyta -= m3.Manifold.cube([X_CZ - 2.3 + CZ_L / 2 + 1, 3.0, 1.4]).translate([-CZ_L / 2 - 1, Y_CZ - 1.5, -0.01])   # kanał na przewody do krawędzi
# kontrola: próbka w gnieździe — właściwie (0), obrócona (> 0 = nie wejdzie)
pr_cz = lambda m, dz=0.0: m.translate([XS, 0, ZT + dz])
kol_ok = (pr_cz(pret) ^ plyta).volume()
def unies(k):                                                                                # o ile mm źle obrócona próbka zostaje nad dnem gniazda
    m = pret.rotate([0, 0, k])
    for dz in np.arange(0, GLEB + 0.5, 0.25):
        if (pr_cz(m, dz) ^ plyta).volume() < 0.01: return float(dz)
    return GLEB
kol_obr = {k: unies(k) for k in (10, 20, 45, 90, 180)}
dno = ZT - 2.2                                                                               # materiał nad gniazdem czujnika

# siła sygnału: walec magnesu na osi (N35 ≈ Br 1,2 T); odwrócona próbka (czubkiem w dół) — dipol z daleka
R_M = MAG_D / 2
def b_os(z): return 1.2 / 2 * ((z + MAG_H) / math.hypot(R_M, z + MAG_H) - z / math.hypot(R_M, z))   # z = od ściany magnesu, T
Bz = b_os(D_CZ)
m_dip = 1.2 * math.pi * (R_M / 1e3) ** 2 * (MAG_H / 1e3) / (4e-7 * math.pi)
d_odw = ZT + L_PR - srodek_mag - Z_CZ
B_odw = 2e-7 * m_dip / (d_odw / 1e3) ** 3
print('pigułka Ø%.1f × %.1f mm, gwint %.0f mm, luz %.2f + %.2f; %d pola ze znakiem Ø%.1f' % (2 * RO, LK, LC, LUZ, LUZ, N_ZN, 2 * ZNAK_R))
bb = pret.bounding_box(); print('próbka-stożek: %.1f × %.1f × %.1f mm, jedna część; ścianka wokół gniazda magnesu min. %.2f mm' % (bb[3] - bb[0], bb[4] - bb[1], bb[5] - bb[2], naj))
print('komora: Ø%.1f, szyjka Ø%.1f, dł. %.1f mm (+ zakrętka); rzut próbki mieści się w kole Ø%.1f → przez szyjkę luz %.2f, w komorze %.2f mm na stronę; próbka stojąca podstawą w dół: do zakrętki zostaje %.1f mm' % (2 * R_KOM, 2 * R_SZYJ, Z3 - (ZA - R_KOM), 2 * R_PRZEKR, R_SZYJ - R_PRZEKR, R_KOM - R_PRZEKR, ZAPAS))
print('czytnik %.0f × %.0f × %.1f mm, gniazdo gł. %.0f mm (próbka wystaje %.0f mm); kolizja we właściwym ułożeniu %.2f mm³; obrócona o 10/20/45/90/180° zostaje nad dnem [mm]: %s' % (CZ_L, CZ_W, CZ_H, GLEB, L_PR - GLEB, kol_ok, kol_obr))
print('magnes Ø%.1f × %.1f w podstawie (gniazdo Ø%.2f × %.1f); SS49E %.1f mm pod magnesem, dno nad czujnikiem %.1f mm → ok. %.0f mT (%.0f mV na SS49E); próbka czubkiem w dół: ok. %.1f mT' % (MAG_D, MAG_H, MAG_GN_D, H_GN, D_CZ, dno, Bz * 1e3, Bz * 1e4 * 1.4, B_odw * 1e3))

def zapisz(nazwa, obj, obrot=None, zero=True):
    if obrot: obj = obj.rotate(obrot)
    mm = obj.to_mesh(); t = trimesh.Trimesh(mm.vert_properties[:, :3], mm.tri_verts, process=False)
    if zero: t.apply_translation([0, 0, -t.bounds[0][2]])
    t.export(os.path.join(OUT, nazwa + '.stl'))
    print(' ', nazwa, (t.bounds[1] - t.bounds[0]).round(1), 'szczelny', t.is_watertight)
    return t
# do druku: korpus i zakrętka otwartym końcem na stole (kopuła u góry), wkładki znaku razem z korpusem (dwa pliki naraz → druga dysza)
zapisz('kapsula_korpus', korpus.translate([0, 0, -Z3]), [180, 0, 0])
# wkładki: ten sam obrót i to samo przesunięcie co korpus (zapisz() kładzie spód w z = 0, więc przesuwamy ręcznie)
kz = korpus.translate([0, 0, -Z3]).rotate([180, 0, 0]).bounding_box()[2]
mm = znaki_w.translate([0, 0, -Z3]).rotate([180, 0, 0]).translate([0, 0, -kz]).to_mesh()
trimesh.Trimesh(mm.vert_properties[:, :3], mm.tri_verts, process=False).export(os.path.join(OUT, 'kapsula_korpus_znak.stl'))
print('  kapsula_korpus_znak (%d wkładki, ten sam układ co korpus — wczytać razem)' % N_ZN)
zapisz('kapsula_zakretka', zakr)
plaster = m3.Manifold.cube([60, 60, DEK_T + 1]).translate([-30, -30, -1])
# ---------- kreski na próbce (autor 2026-12-28: „podobne jak na wieży, zwężające się ku górze”) ----------
# Białe ścieżki jak na wieży: prosto w górę, skok na sąsiedni tor, na zmianę wypukłe i wklęsłe. Tory zbiegają się do czubka, a szerokość
# maleje razem ze stożkiem (KR_W przy podstawie, najmniej KR_MIN). Wypukłe dopiero nad gniazdem czytnika (od z 6,8), niżej równo z licem.
KR_TOR, KR_W, KR_MIN, KR_GL, KR_REL = 10, 1.35, 0.5, 0.6, 0.25    # torów dookoła, szerokość u dołu i najmniejsza, wtopienie, ile ponad / pod lico
KRESKI = [([(0, 1.0), (0, 13.0), (1, 15.2), (1, 23.0)], 1), ([(1, 1.0), (1, 10.5)], -1), ([(2, 1.0), (2, 7.0), (3, 9.8), (3, 19.0)], 1),
          ([(3, 1.0), (3, 4.8)], -1), ([(4, 1.0), (4, 23.0)], -1), ([(5, 1.0), (5, 12.0), (6, 14.4), (6, 20.5)], 1), ([(6, 1.0), (6, 9.5)], -1),
          ([(7, 1.0), (7, 16.5)], 1), ([(8, 1.0), (8, 8.0), (9, 10.8), (9, 23.0)], -1), ([(9, 1.0), (9, 6.0)], 1),
          ([(2, 12.5), (2, 23.0)], -1), ([(0, 18.0), (0, 23.0)], -1), ([(8, 13.5), (8, 21.0)], 1)]      # ([(tor, wysokość)…], 1 wypukła / −1 wklęsła)
_przekroje = {}
def lico(z, a):                                                  # punkt lica próbki na wysokości z pod kątem a (od środka przekroju)
    k = round(z, 2)
    if k not in _przekroje: _przekroje[k] = np.concatenate([np.array(p) for p in (m3.Manifold.hull_points(punkty_probki()) ^ klucz(X_KLUCZ)).rotate([180, 0, 0]).translate([0, 0, L_PR]).slice(min(k, L_PR - 0.02)).to_polygons()])
    p = _przekroje[k]; cx, cy = srodek(L_PR - z); c = np.array([cx, -cy]); u = np.array([math.cos(a), math.sin(a)]); q = np.roll(p, -1, axis=0) - p
    m = u[0] * q[:, 1] - u[1] * q[:, 0]; m = np.where(abs(m) < 1e-9, 1e-9, m); w = p - c
    r = (w[:, 0] * q[:, 1] - w[:, 1] * q[:, 0]) / m; s = (w[:, 0] * u[1] - w[:, 1] * u[0]) / m
    return c, u, float(max(r[(r > 0) & (s >= -1e-6) & (s <= 1 + 1e-6)]))
def wstega(pts, r0, r1, od=0.0, szer=0.0):                                 # pas wzdłuż ścieżki: od lica + r0(z) do lica + r1(z)
    wez = []
    for (t0, z0), (t1, z1) in zip(pts[:-1], pts[1:]):
        n = max(1, math.ceil((z1 - z0) / 0.5)); wez += [(t0 + (t1 - t0) * i / n, z0 + (z1 - z0) * i / n) for i in range(n)]
    wez.append(pts[-1]); wez = [w for w in wez if w[1] >= od]; czlony = []
    for t_, z in wez:
        c, u, r = lico(z, 2 * math.pi * (t_ + 0.5) / KR_TOR); n = np.array([-u[1], u[0]]); b = max(KR_MIN, KR_W * skala(L_PR - z)) / 2 + szer / 2
        ro, ri = r + r1(z), max(r + r0(z), 0.15)
        czlony.append([(*(c + u * q + n * v), z + h) for q in (ri, ro) for v in (-b, b) for h in (0, 0.02)])
    return m3.Manifold.batch_boolean([m3.Manifold.hull_points(np.array(p + q)) for p, q in zip(czlony[:-1], czlony[1:])], m3.OpType.Add)
rampa = lambda z: KR_REL * min(1.0, max(0.0, (z - 6.8) / 1.0))
# cała bryła najpierw w jednym kawałku (rowki wycięte, wypukłe doklejone), potem jedno cięcie maską szerszą o 0,03 — bez cienkich błonek na brzegach
gora = pret - plaster
for pts, znak in KRESKI:
    if znak < 0: gora -= wstega(pts, lambda z: -KR_REL, lambda z: 2.0)
    elif pts[-1][1] > 7: gora += wstega(pts, lambda z: -KR_GL / 2, rampa, 6.8)
maska = m3.Manifold.batch_boolean([wstega(pts, lambda z, s=znak: -KR_GL - (KR_REL if s < 0 else 0), lambda z: 2.0, szer=0.06) for pts, znak in KRESKI], m3.OpType.Add)
maska ^= m3.Manifold.cube([60, 60, L_PR + 1]).translate([-30, -30, DEK_T + 0.6]); maska -= walec(MAG_GN_D / 2 + 0.3, H_GN + 0.3).translate([0, 0, DEK_T])
kreski, probka_baza = gora.split(maska)
drob = [q for q in probka_baza.decompose() if q.volume() < 1.0]
_w = pret.translate([-c[0], -c[1], 0]).rotate([0, 6, 0]).bounding_box()[2]; w_komorze = lambda m: m.translate([-c[0], -c[1], 0]).rotate([0, 6, 0]).translate([0, 0, pr_w.bounding_box()[2] - _w])   # to samo ułożenie co pr_w (montaż 3D)
probka_baza = max(probka_baza.decompose(), key=lambda q: q.volume())      # bez okruchów z krawędzi ścieżek
kreski = m3.Manifold.batch_boolean([q for q in kreski.decompose() if q.volume() > 0.3], m3.OpType.Add)
pk = probka_baza + kreski; r_max = float(np.max(np.hypot(*(pk.to_mesh().vert_properties[:, :2] - np.array(c)).T)))
zp = zapisz('probka', probka_baza)                      # podstawą do stołu (gniazdo magnesu otwarte od spodu), czubek do góry
zapisz('probka_kreski', kreski.translate([0, 0, -probka_baza.bounding_box()[2]]), zero=False)   # wczytać razem z probka (drugi filament)
print('  kreski: %d ścieżek, %.0f mm³, najcieńsze %.2f mm; baza ^ kreski %.3f, usunięte okruchy bazy %d; próbka z kreskami w czytniku: kolizja %.3f; części kresek %d; promień rzutu %.2f (szyjka kapsuły %.2f)' % (
    len(KRESKI), kreski.volume(), KR_MIN, (probka_baza ^ kreski).volume(), len(drob), (pr_cz(pk) ^ plyta).volume(), len(kreski.decompose()), r_max, R_SZYJ))
zapisz('probka_dekielek', pret ^ plaster)               # 1 mm, ten sam obrys co podstawa — przykleić pod spód (zakrywa magnes)
print('  dekielek próbki: %.1f mm, kolizja z próbką %.3f mm³' % (DEK_T, ((pret - plaster) ^ (pret ^ plaster)).volume()))
zapisz('czytnik', plyta)
zapisz('czytnik_znak', zn_cz_w, zero=False)              # wczytać razem z czytnikiem (druga dysza)

# ---------- podgląd: cad/podglad/kapsula.jpg ----------
def podglad(plik):
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    def mesz(ax, m, kol, alfa=1.0):
        me = m.to_mesh(); v = np.asarray(me.vert_properties)[:, :3]; f = np.asarray(me.tri_verts); tri = v[f]
        n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-9
        sw = np.clip(0.35 + 0.65 * (n @ np.array([0.4, -0.5, 0.75])), 0.15, 1); c = np.array(matplotlib.colors.to_rgb(kol))
        ax.add_collection3d(Poly3DCollection(tri, facecolors=np.c_[c * sw[:, None], np.full(len(sw), alfa)], linewidths=0))
    fig = plt.figure(figsize=(16, 8), facecolor='#120f0b')
    ax = fig.add_subplot(1, 3, 1, projection='3d', facecolor='#120f0b'); ax.set_axis_off()
    pol = korpus ^ m3.Manifold.cube([60, 60, 80]).translate([-60, -30, -5])             # przekrój: połowa korpusu
    mesz(ax, pol, '#e0b020'); mesz(ax, znaki_w ^ m3.Manifold.cube([60, 60, 80]).translate([-60, -30, -5]), '#1a1a1a')
    mesz(ax, pr_w, '#6fd3ff'); mesz(ax, zakr.translate([0, 0, Z3 + 14]) ^ m3.Manifold.cube([60, 60, 80]).translate([-60, -30, Z3]), '#e0b020', 0.9)
    ax.set_xlim(-25, 25); ax.set_ylim(-25, 25); ax.set_zlim(0, 75); ax.set_box_aspect((1, 1, 1.5)); ax.view_init(12, -60)
    ax.set_title('przekrój: próbka luźno w komorze (grzechocze)', color='#c9a24a', fontsize=11)
    ax = fig.add_subplot(1, 3, 2, projection='3d', facecolor='#120f0b'); ax.set_axis_off()
    mesz(ax, korpus, '#e0b020'); mesz(ax, znaki_w, '#1a1a1a'); mesz(ax, zakr.translate([0, 0, Z3 + 12]), '#e0b020')
    ax.set_xlim(-25, 25); ax.set_ylim(-25, 25); ax.set_zlim(0, 75); ax.set_box_aspect((1, 1, 1.5)); ax.view_init(14, 30)
    ax.set_title('kapsuła Ø%.0f × %.1f mm, 3 pola ze znakiem' % (2 * RO, LK), color='#c9a24a', fontsize=11)
    ax = fig.add_subplot(1, 3, 3, projection='3d', facecolor='#120f0b'); ax.set_axis_off()
    tn = m3.Manifold.cube([80, 40, 60]).translate([-40, Y_CZ, -5])                       # przekrój czytnika przez oś magnesu
    mesz(ax, plyta ^ tn, '#e0b020'); mesz(ax, zn_cz_w, '#1a1a1a')
    mesz(ax, pr_cz(pret) ^ tn, '#6fd3ff')
    mesz(ax, walec(MAG_D / 2, MAG_H).translate([XS, 0, ZT + DEK_T]) ^ tn, '#b0b0b8')
    mesz(ax, m3.Manifold.cube([4, 3, 1.5]).translate([X_CZ - 2, Y_CZ - 1.5, 0.35]) ^ tn, '#30d060')
    ax.set_xlim(-34, 34); ax.set_ylim(-34, 34); ax.set_zlim(-5, 45); ax.set_box_aspect((1, 1, 0.74)); ax.view_init(18, -62)
    ax.set_title('czytnik: próbka podstawą w dół, 1 ułożenie, pod magnesem SS49E', color='#c9a24a', fontsize=11)
    plt.tight_layout(); fig.savefig(plik, dpi=90, facecolor=fig.get_facecolor()); plt.close(fig)
try:
    podglad(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'podglad', 'kapsula.jpg')); print('podgląd: cad/podglad/kapsula.jpg')
except ImportError: print('(brak matplotlib — podgląd pominięty)')
