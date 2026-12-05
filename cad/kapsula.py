# REBIRTH — kapsuła z próbką do analizatora materii (krok „Baterie z pierwiastków”, talent Fizyk).
# Pigułka Ø23,2 × 43,7 mm zakręcana (gwint 2 mm jak w zakrętce Dooma, luz 0,35 + 0,35), na korpusie 2 płaskie pola
# ze znakiem promieniowania (wklęsłe 0,6 mm + wkładka w drugim kolorze). W środku „próbka”: nieregularny pręt
# (kryształ, wypukła bryła z losowych punktów) mieszczący się w sześcianie 20 mm, rozbierany na 2 części (czop na wcisk),
# w środku gniazdo na 1–2 magnesy Ø6,9 × 2,2 (oś wzdłuż pręta, środek magnesów w połowie długości pręta).
# Czytnik na stole: płytka z wnęką na leżącą kapsułę i tym samym znakiem, pod spodem gniazdo na czujnik Halla SS49E.
# Fizyka: magnes leży poziomo (oś wzdłuż kapsuły), a pod samym środkiem jego pole jest poziome — czujnik (mierzy pionową
# składową) siedzi więc PRZESUNIĘTY wzdłuż osi o ok. połowę odległości (najmocniejszy sygnał). Pręt może się obrócić
# i odwrócić końcami: obrót wokół osi nic nie zmienia, odwrócenie zmienia tylko biegun — SS49E (liniowy) widzi oba,
# zwykły A3144 tylko biegun S i jest za mało czuły na tę odległość.
# Uruchom: python cad/kapsula.py  → cad/stl/kapsula/*.stl (każda część w pozycji do druku, spód w z = 0)
# Wymaga: pip install trimesh manifold3d
import numpy as np, manifold3d as m3, math, os, random, trimesh

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stl', 'kapsula')
os.makedirs(OUT, exist_ok=True)
SEG = 128
P, GL = 2.0, 1.1                 # gwint: skok, głębokość (jak zakrętka Dooma)
LUZ = 0.35                       # luz promieniowy na każdej części (razem 0,7 — Doom v2 z 0,8 chodził dobrze)
RO = 11.6                        # promień zewnętrzny pigułki
RB = 7.2                         # otwór w środku (Ø14,4)
RG = 9.8                         # nominalny promień zewnętrzny gwintu
LB = 14.0                        # prosta część korpusu (pod gwintem)
LC = 6.0                         # wysokość kołnierza z gwintem (3 zwoje)
PLASKI = 1.6                     # spłaszczenie pod znak (płaskie pole ok. 11,8 mm szerokości)
ZNAK_R, ZNAK_G = 4.9, 0.6        # znak promieniowania: promień, głębokość
MAG_D, MAG_H, MAG_N = 6.9, 2.2, 2        # magnesy (jak w totemach), ile w pręcie
L_PR = 19.0                      # długość pręta (sześcian 20 mm)
CZOP_D, CZOP_H, LUZ_CZ = 8.0, 2.3, 0.15  # czop łączący części pręta (na wcisk)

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

# ---------- korpus (oś Z; kopuła na dole, kołnierz z gwintem na górze) ----------
Z1 = RO; Z2 = Z1 + LB; Z3 = Z2 + LC
korpus = kula(RO).translate([0, 0, RO]) ^ walec(RO + 1, RO).translate([0, 0, 0])            # dolna półkula
korpus += walec(RO, LB).translate([0, 0, Z1])
korpus += gwint(RG - LUZ, LC).translate([0, 0, Z2]) ^ (walec(RG + 1, LC - 0.8).translate([0, 0, Z2]) + walec(RG + 1, 0.8, RG - GL - LUZ - 0.4).translate([0, 0, Z3 - 0.8]))   # fazka na końcu gwintu
wnetrze = walec(RB, LB + LC + 1).translate([0, 0, Z1]) + walec(0.01, RB - 0.01, RB).translate([0, 0, Z1 - RB + 0.01])   # stożek 45° w kopule (bez podpór)
korpus -= wnetrze
# dwa płaskie pola ze znakiem (góra i dół leżącej kapsuły)
for sgn in (1, -1):
    korpus -= m3.Manifold.cube([3 * RO, 3 * RO, LB - 2]).translate([-1.5 * RO, (RO - PLASKI) if sgn > 0 else -(RO - PLASKI) - 3 * RO, Z1 + 1])
ZS = Z1 + LB / 2                                                                             # środek pola ze znakiem
znak2d = trojlistek(ZNAK_R)
znaki = None
YP = RO - PLASKI
for sgn in (1, -1):
    z = znak2d.extrude(ZNAK_G + 0.01).rotate([90, 0, 0])          # obrót wokół X: znak w płaszczyźnie XZ, grubość y ∈ [−G, 0]
    z = z.translate([0, YP + 0.01, ZS]) if sgn > 0 else z.translate([0, -YP + ZNAK_G, ZS])
    znaki = z if znaki is None else znaki + z
znaki_w = znaki ^ korpus                                                                      # wkładki = część korpusu w obrysie znaku
korpus -= znaki
# ---------- zakrętka (oś Z; gwint wewnętrzny od z = 0, nad nim kopuła) ----------
LZ = LC + 0.5
zakr = walec(RO, LZ) + kula(RO).translate([0, 0, LZ]) ^ walec(RO + 1, LZ + RO)
zakr -= gwint(RG + LUZ, LC + 0.02).translate([0, 0, -0.01])
zakr -= walec(RG + LUZ + 0.5, 0.8, RG - GL).translate([0, 0, -0.01])                          # fazka wejścia
zakr -= walec(RB, 0.6).translate([0, 0, LC - 0.05]) + walec(RB, RB, 0.01).translate([0, 0, LC + 0.5])   # wnętrze: stożek 45°
# karby na chwyt (24 płytkie rowki na walcu zakrętki)
for k in range(24):
    a = 2 * math.pi * k / 24
    zakr -= m3.Manifold.cube([0.9, 1.2, LZ - 1.0], True).rotate([0, 0, math.degrees(a)]).translate([RO * math.cos(a), RO * math.sin(a), (LZ - 1.0) / 2 + 0.5])

# ---------- próbka: nieregularny pręt (kryształ) ----------
random.seed(36)
pts = []
for z, (r0, r1) in [(0, (3.6, 4.4)), (1.5, (5.2, 6.0)), (5, (6.0, 6.7)), (9.5, (6.0, 6.6)), (13.5, (6.0, 6.7)), (17.2, (5.0, 5.9)), (L_PR, (3.4, 4.2))]:
    n = 9
    for i in range(n):
        a = 2 * math.pi * i / n + math.radians(random.uniform(-6, 6)) + z * 0.04
        r = random.uniform(r0, r1); pts.append([r * math.cos(a), r * math.sin(a), z])
pret = m3.Manifold.hull_points(np.array(pts))
# podział tak, żeby środek magnesów wypadł w połowie pręta
H_MAG = MAG_N * MAG_H + 0.2
ZP = L_PR / 2 + H_MAG / 2 + CZOP_H + 0.2                                                     # płaszczyzna podziału
gora, dol = pret.split_by_plane([0, 0, 1], ZP)
if gora.bounding_box()[2] < dol.bounding_box()[2]: gora, dol = dol, gora
gniazdo = walec(CZOP_D / 2 + LUZ_CZ, CZOP_H + 0.2).translate([0, 0, ZP - CZOP_H - 0.2]) + walec(MAG_D / 2 + 0.1, H_MAG + 0.01).translate([0, 0, ZP - CZOP_H - 0.2 - H_MAG])
dol -= gniazdo
gora += walec(CZOP_D / 2 - 0.3, CZOP_H + 0.01, CZOP_D / 2).translate([0, 0, ZP - CZOP_H])   # czop (zwężony na końcu)
# ścianka wokół gniazda: najbliższa krawędź przekroju
pr = max(dol.slice(ZP - 1.0).to_polygons(), key=lambda q: abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(q, list(q[1:]) + [q[0]]))))   # obrys zewnętrzny
pr = [tuple(v) for v in pr]
naj = min(abs(x1 * y2 - x2 * y1) / math.hypot(x2 - x1, y2 - y1) for (x1, y1), (x2, y2) in zip(pr, pr[1:] + pr[:1]))
srodek_mag = ZP - CZOP_H - 0.2 - H_MAG / 2

# ---------- czytnik na stole: płytka z wnęką na leżącą kapsułę ----------
CZ_L, CZ_W, CZ_H, WNEKA = 84.0, 40.0, 6.0, 3.0
LK = Z2 + LZ + RO                                                                            # długość kapsuły po zakręceniu
X0 = -CZ_L / 2 + 6                                                                          # początek wnęki (kapsuła od x = X0)
caps = (walec(RO + 0.4, LK - 2 * RO) + kula(RO + 0.4) + kula(RO + 0.4).translate([0, 0, LK - 2 * RO])).rotate([0, 90, 0]).translate([X0 + RO, 0, CZ_H - WNEKA + RO + 0.4])
plyta = m3.Manifold.cube([CZ_L, CZ_W, CZ_H]).translate([-CZ_L / 2, -CZ_W / 2, 0])
plyta -= caps
# znak promieniowania obok wnęki (wklęsły) + wkładka
XZN = X0 + LK + 2 + 9.5
zn_cz = trojlistek(8.0).extrude(ZNAK_G + 0.01).translate([XZN, 0, CZ_H - ZNAK_G])
zn_cz_w = zn_cz ^ plyta; plyta -= zn_cz
plyta -= walec(9.4, 0.6).translate([XZN, 0, CZ_H - 0.6]) - walec(8.8, 0.7).translate([XZN, 0, CZ_H - 0.65])   # obwódka
# czujnik: pod dnem wnęki, przesunięty od środka kapsuły wzdłuż osi o połowę odległości od magnesu
X_SRODEK = X0 + LK / 2
os_z = CZ_H - WNEKA + RO + 0.4
Z_CZ = 1.1                                                                                   # środek elementu SS49E nad spodem płytki
d = os_z - Z_CZ; DX = d / 2
X_CZ = X_SRODEK + DX
plyta -= m3.Manifold.cube([4.6, 3.4, 2.2]).translate([X_CZ - 2.3, -1.7, -0.01])            # gniazdo SS49E (TO-92S 4 × 3 × 1,5) od spodu
plyta -= m3.Manifold.cube([CZ_L / 2 - (X_CZ - 2.3) + 1, 3.0, 1.4]).translate([X_CZ + 2.3 - 0.5, -1.5, -0.01])   # kanał na przewody do krawędzi

# siła sygnału: dipol (2 magnesy N35 ≈ Br 1,2 T)
m_dip = 1.2 * MAG_N * math.pi * (MAG_D / 2e3) ** 2 * (MAG_H / 1e3) / (4e-7 * math.pi)
r = math.hypot(d, DX) / 1e3; Bz = 1e-7 * m_dip * 3 * (DX / 1e3) * (d / 1e3) / r ** 5
print('pigułka Ø%.1f × %.1f mm, wnętrze Ø%.1f × %.1f mm (prosta część), gwint %.0f mm, luz %.2f + %.2f' % (2 * RO, LK, 2 * RB, Z2 + LC - Z1 + 0.5, LC, LUZ, LUZ))
bb = pret.bounding_box(); print('pręt: %.1f × %.1f × %.1f mm (mieści się w 20 mm: %s); ścianka przy gnieździe ≥ %.2f mm' % (bb[3] - bb[0], bb[4] - bb[1], bb[5] - bb[2], max(bb[3] - bb[0], bb[4] - bb[1], bb[5] - bb[2]) <= 20, naj - CZOP_D / 2 - LUZ_CZ))
print('magnesy: %d × Ø%.1f × %.1f, środek %.1f mm od końca pręta (połowa: %.1f)' % (MAG_N, MAG_D, MAG_H, srodek_mag, L_PR / 2))
print('czytnik %.0f × %.0f × %.0f mm, wnęka %.0f mm; SS49E %.1f mm od środka wnęki wzdłuż osi (odl. pionowa do magnesu %.1f mm) → pole pionowe ok. %.1f mT (%.0f mV na SS49E)' % (CZ_L, CZ_W, CZ_H, WNEKA, DX, d, Bz * 1e3, Bz * 1e4 * 1.4))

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
print('  kapsula_korpus_znak (2 wkładki, ten sam układ co korpus — wczytać razem)')
zapisz('kapsula_zakretka', zakr)
zapisz('probka_dol', dol)
zapisz('probka_gora', gora, [180, 0, 0])
zapisz('czytnik', plyta)
zapisz('czytnik_znak', zn_cz_w, zero=False)              # wczytać razem z czytnikiem (druga dysza)
