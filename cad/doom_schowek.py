# REBIRTH — figurka Dr Dooma (kryjówka z wyblakłego zdjęcia) ze schowkiem od spodu.
# Podstawa figurki ma tylko ~5,7 mm wysokości, a nad nią są wąskie nogi, więc schowek siedzi w nowym cokole
# (przedłużenie okrągłej podstawy w dół o 14 mm, ten sam promień, ozdobny pierścień na łączeniu).
# Gwint 2 mm skoku (60°), luz 0,3 mm promieniowo; zakrętka z kubeczkiem i rowkiem na monetę.
# Zakrętka v2 (po wydruku próbnym 2026-12-03 — gwint za ciasny; figurki NIE drukujemy drugi raz): gwint zakrętki cieńszy
# o dodatkowe 0,2 mm (luz 0,5), gwintowany pierścień o połowę niższy (3,8 mm, ok. 2 zwoje), rowek na monetę głębszy o 0,5 mm.
# Wersja 3 (2026-12-03, figurka pękła przy odkręcaniu poprzedniej zakrętki — nowa figurka + zakrętka v2): GWINT W DRUGĄ
# STRONĘ (figurka i zakrętka), szczelina pod spodem zakrętki o połowę krótsza i węższa (11 × 1,2 mm) i NA WYLOT.
# Model figurki jest cudzy (MakerWorld, autor darkovy) — NIE trafia do repo, skrypt czyta go z dysku.
# Uruchom: python cad/doom_schowek.py "C:/.../Doom3MF(3).3mf" "C:/.../folder_wynikowy" [--tylko-zakretka]
#   → Doom_schowek_figurka.stl, Doom_schowek_zakretka.stl (spód w z = 0)
# Wymaga: pip install trimesh manifold3d
import numpy as np, manifold3d as m3, math, os, sys, re, zipfile, trimesh
ZRODLO, OUT = sys.argv[1], sys.argv[2]
_t = zipfile.ZipFile(ZRODLO).read([n for n in zipfile.ZipFile(ZRODLO).namelist() if n.startswith('3D/Objects/') and n.endswith('.model')][0]).decode('utf-8', 'ignore')
_tm = trimesh.Trimesh(np.array(re.findall(r'<vertex x="([-\d.eE]+)" y="([-\d.eE]+)" z="([-\d.eE]+)"', _t), dtype=float), np.array(re.findall(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"', _t), dtype=np.int64), process=True)
V = _tm.vertices.astype(np.float32); F = _tm.faces.astype(np.uint32)
FIG = m3.Manifold(m3.Mesh(vert_properties=V, tri_verts=F))
z0 = float(V[:, 2].min()); CX, CY = 0.0, 3.88          # środek okrągłej podstawy figurki
R_POD = 24.0                                            # promień podstawy (dolny stopień)
COKOL = 14.0                                            # o ile przedłużamy podstawę w dół
P, GL = 2.0, 1.1                                        # skok i głębokość gwintu (mm)
D_OTW = 38.0                                            # gwint w cokole: średnica zewnętrzna
LUZ = 0.3                                               # luz promieniowy gwintu (figurka)
L_GW = 8.0                                              # długość gwintu (4 zwoje)
LUZ_ZAK = 0.13                                          # wybrane przez autora po próbach 2026-12-22 (zakrętka z 5 kropkami); v2/v3 miała 0,5 — za luźno
H_ZAK = (L_GW - 0.4) / 2                                # zakrętka v2: gwintowany pierścień o połowę niższy (3,8 mm)
DNO_ZAK = 2.4                                           # dno kubeczka 2,4
SZCZ = (11.0, 1.2)                                      # v3: szczelina pod spodem 11 × 1,2 mm (było 22 × 2,4), na wylot
R_KOM = 17.5                                            # komora nad gwintem
SEG = 160

def profil(s, rmin, rmax):                              # promień gwintu w funkcji położenia osiowego s ∈ [0, P)
    fl = GL * math.tan(math.radians(30)); plaski = (P - 2 * fl) / 2
    s = s % P
    if s < plaski: return rmin
    if s < plaski + fl: return rmin + (rmax - rmin) * (s - plaski) / fl
    if s < 2 * plaski + fl: return rmax
    return rmax - (rmax - rmin) * (s - 2 * plaski - fl) / fl
def gwint(rmax, h):                                     # bryła gwintu (pełna w środku): przekrój r(θ) wyciągnięty ze skrętem
    rmin = rmax - GL
    pts = [((profil(i / SEG * P, rmin, rmax)) * math.cos(2 * math.pi * i / SEG), (profil(i / SEG * P, rmin, rmax)) * math.sin(2 * math.pi * i / SEG)) for i in range(SEG)]
    cs = m3.CrossSection([pts])
    return cs.extrude(h, n_divisions=int(h / P * 48), twist_degrees=360.0 * h / P)      # v3: kierunek odwrócony
def walec(r, h, r2=None): return m3.Manifold.cylinder(h, r, r if r2 is None else r2, SEG)
def w(obj, z): return obj.translate([CX, CY, z])

zb = z0 - COKOL                                         # nowy spód
# cokół: walec jak podstawa, z fazką 0,8 mm na dole; nachodzi 0,5 mm na podstawę figurki
cokol = w(walec(R_POD - 0.8, 0.8, R_POD), zb) + w(walec(R_POD, COKOL - 0.8 + 0.5), zb + 0.8)
cokol += w(m3.Manifold.cylinder(1.2, R_POD + 0.6, R_POD + 0.6, SEG), z0 - 2.4) - w(walec(R_POD - 1.0, 1.2), z0 - 2.4)   # ozdobny pierścień na łączeniu
bryla = FIG + cokol
# wycięcie: fazka wejścia, gwint wewnętrzny, komora, stożek 45° (sufit bez dużego mostu)
r_gw = D_OTW / 2
wyc = w(walec(r_gw + 0.6, 0.8, r_gw - GL), zb - 0.01)
wyc += w(gwint(r_gw + LUZ, L_GW + 0.02), zb - 0.01)
wyc += w(walec(R_KOM, 5.0), zb + L_GW)
wyc += w(walec(R_KOM, 4.8, R_KOM - 4.8), zb + L_GW + 5.0)          # sufit na wysokości z0 + 3,8
bryla = bryla - wyc
# zakrętka: gwint zewnętrzny, w środku kubeczek (więcej miejsca), na spodzie rowek na monetę
zak = w(gwint(r_gw - LUZ_ZAK, H_ZAK), zb)
zak = zak ^ w(walec(r_gw + 2, H_ZAK - 0.9) + w(walec(r_gw + 2, 0.9, r_gw - GL - 0.5), H_ZAK - 0.9).translate([-CX, -CY, 0]), zb)   # fazka na wejściu
zak = zak - w(walec(r_gw - GL - LUZ_ZAK - 1.6, L_GW), zb + DNO_ZAK)                                 # kubeczek: ścianka 1,6, dno 2,4
zak = zak - w(m3.Manifold.cube([SZCZ[0], SZCZ[1], 2 * (DNO_ZAK + 1)], True), zb)                    # szczelina na wylot przez dno (v3)
for nazwa, obj in [('bryla', bryla), ('zakretka', zak)]:
    print(nazwa, 'status', obj.status(), 'objętość cm3 %.1f' % (obj.volume() / 1000), 'genus', obj.genus())
kom = w(walec(R_KOM, 5.0), zb + L_GW) + w(walec(R_KOM, 4.8, R_KOM - 4.8), zb + L_GW + 5.0) + w(walec(r_gw - GL + LUZ, L_GW - H_ZAK), zb + H_ZAK) + w(walec(r_gw - GL - LUZ_ZAK - 1.6, H_ZAK - DNO_ZAK), zb + DNO_ZAK)
print('miejsce w schowku ok. %.1f cm3; komora Ø%.0f mm, wysokość wnętrza %.1f mm (od dna kubeczka); otwór kubeczka Ø%.1f mm' % (kom.volume() / 1000, 2 * R_KOM, L_GW + 9.8 - DNO_ZAK, 2 * (r_gw - GL - LUZ_ZAK - 1.6)))
print('zakrętka: gwint %.1f mm (%.1f zwoju), luz promieniowy %.2f + %.2f mm, zazębienie ok. %.2f mm' % (H_ZAK, H_ZAK / P, LUZ, LUZ_ZAK, GL - LUZ - LUZ_ZAK))
if '--tylko-zakretka' in sys.argv: bryla = None
for nazwa, obj in [('Doom_schowek_figurka', bryla), ('Doom_schowek_zakretka', zak)]:
    if obj is None: continue
    mm = obj.to_mesh(); t = trimesh.Trimesh(mm.vert_properties[:, :3], mm.tri_verts, process=False)
    t.apply_translation([0, 0, -t.bounds[0][2]]); t.export(os.path.join(OUT, nazwa + '.stl'))
    print(nazwa, (t.bounds[1] - t.bounds[0]).round(1), 'szczelny', t.is_watertight)
