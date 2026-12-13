# REBIRTH — szkatułka z 6 bateriami, otwierana kółkiem zębatym z teleportu (pomysł autora 2026-12-13).
# Wygląd (autor): starodawna, jak średniowieczna łamigłówka, która zagubiła się w czasie bardziej, niż wszyscy zakładali —
# deski, żelazne okucia z nitami, narożniki, rozeta z kołem zębatym na wieczku, fałszywa dziurka od klucza (zmyłka).
# Leży w mieszkaniu w mikrofalówce (fale ją „ściągnęły”, były zakłócenia — wyjaśni transmisja). W środku 6 kostek
# i miejsce na list (na kostkach) albo kartę ze znacznikiem AR (wgłębienie pod wieczkiem).
#
# Teleport (dostawa 1, po antenie) przysyła 1 baterię i MAŁE KOŁO ZĘBATE — pełne, z magnesem w środku (autor). Koło wsuwa
# się na płasko w szczelinę z przodu (w żelaznej płycie na dole); na końcu szczeliny w dnie jest niski stożek-oś z magnesem
# pod spodem — koło przejeżdża nad nim, magnesy ściągają je wgłębieniem na stożek i trzymają. Z przodu wystaje kilka zębów.
# ZAMEK: koło-klucz kręci w środku koło z wysoką piastą z gwintem; pod wieczkiem jest zaczep z wycinkiem gwintu, wkręcony
# w piastę. Gwint się nie cofa (mały skok), więc wieczka nie da się podnieść. Ok. 2,2 obrotu kluczem — wieczko samo
# unosi się o 5,5 mm (z przodu ok. 1 cm), zaczep wychodzi nad piastę i wieczko otwiera się do końca. Zamykanie: wieczko
# na dół, kręcić w drugą stronę, aż zaczep złapie gwint i dociągnie wieczko (do oporu).
#
# Części (cad/stl/szkatulka/) — autor: elementy w innym kolorze drukowane osobno i wklejane (gniazda 0,6 mm, luz 0,15):
#   BRĄZOWE (drewno):
#   szkatulka_korpus.stl  — 131 × 67 × 34 (+ zawias): 6 kostek 30 mm (3 × 2) i komora mechanizmu; stojąco, dnem do stołu
#   szkatulka_wieko.stl   — wieczko 6 mm z gniazdami okuć; wierzchem do góry
#   „ŻELAZO” (np. grafit / czarny / antyczny brąz), płasko, nity do góry — wkleić w gniazda:
#   szkatulka_okucia_przod.stl — 3 pasy, płyta ze szczeliną klucza, tarcza z fałszywą dziurką, 2 kółka ozdobne (jeden wydruk)
#   szkatulka_okucie_boku.stl  — ×2 (lewy i prawy bok)
#   szkatulka_wieko_okucia.stl — pasy, narożniki, rozeta z kołem i czterolistem, kółka, nity (jeden wydruk)
#   MECHANIZM (dowolny kolor, w środku):
#   szkatulka_kolo.stl    — koło z20 z piastą z gwintem (płasko, piastą do góry); kręci się na trzpieniu w dnie komory
#   szkatulka_mostek.stl  — płytka nad kołem (2 wkręty M3 × 8); szkatulka_zaczep.stl — zaczep pod wieczko, płytką do stołu
#                           (2 wkręty M2 × 6 + klej); pogrubiony: słupek 12 × 5,5, płytka 3 mm, żebro, gwint 2 zwoje
#   MOSIĄDZ / ZŁOTY:
#   kolo_klucz.stl        — klucz z20 moduł 1,25, Ø27,5 × 5, pełny; w środku magnes Ø6,9 × 2,2 (PAUZA druku na 3,8 mm),
#                           na wierzchu wycięty symbol atomu (0,5 mm, można wypełnić farbą); w spodzie stożkowe wgłębienie na oś. Drugi magnes (biegunem tak, żeby PRZYCIĄGAŁ) od spodu szkatułki.
#   Zawias: oś z filamentu 1,75 (wkładana z lewej, po prawej zaślepka).
#
# Uruchom: python cad/szkatulka.py [folder]   (domyślnie cad/stl/szkatulka) + podgląd cad/podglad/szkatulka.png
import os, sys, math
import numpy as np, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bateria import zapisz, raport
from beben import kolo_zebate

SEG = 96
# --- pudełko ---
T, DNO, H, WT = 2.5, 2.0, 34.0, 6.0             # ścianka, dno, wysokość korpusu (= spód wieczka), wieczko
KOM, PRZ, NX, NY = 30.6, 1.0, 3, 2              # gniazdo kostki 30 + luz, przegródki, 3 × 2 (autor: mała, głównie na baterie)
MAG_X0 = T + NX * KOM + (NX - 1) * PRZ          # koniec komory na kostki (97,8)
PRZEGRODA, MW = 2.0, 30.5                       # przegroda, szerokość komory mechanizmu
L = MAG_X0 + PRZEGRODA + MW + T                 # 139,8
W = T + NY * KOM + (NY - 1) * PRZ + T           # 68,8
KARTA = (86.0, 56.0, 0.8)                       # wgłębienie pod wieczkiem na kartę ze znacznikiem (wizytówka 85 × 55)
# --- koła (moduł 1,25, z20 i z20) ---
MOD, Z = 1.25, 20
RT = MOD * Z / 2 + MOD                          # promień wierzchołków 13,75
ROZ = MOD * Z + 0.3                             # rozstaw osi 25,3
KX = MAG_X0 + PRZEGRODA + MW / 2                # oś klucza i koła w komorze (x)
WYST = 3.5                                      # zęby klucza wystają przed przód o tyle
KY = RT - WYST                                  # oś klucza od przodu (10,25)
NY_ = KY + ROZ                                  # oś koła z piastą (35,55)
KT = 5.0                                        # grubość klucza i koła
MAG_D, MAG_H = 6.9, 2.2                         # magnesy w kluczu i pod osią
OS_R, OS_H = 1.9, 1.0                           # stożek-oś w dnie szczeliny
WGL_R, WGL_H = 2.4, 1.3                         # wgłębienie w spodzie klucza
KL_MAG_Z = 1.6                                  # magnes w kluczu od spodu → pauza druku na KL_MAG_Z + MAG_H
Z_SZ = 5.8                                      # dno szczeliny (spód kół)
SZ_H = KT + 0.6 + OS_H                          # szczelina (klucz przejeżdża nad osią)
Z_MOST, MOST_T = Z_SZ + SZ_H, 3.0               # mostek 12,4–15,4
# --- piasta z gwintem i zaczep ---
HUB_R, HUB_TOP = 8.0, H - 2.5
PS, GLS, LUZ_G = 2.5, 1.3, 0.35                 # skok, głębokość gwintu, luz zaczepu
GW_Z0 = HUB_TOP - 10.5                          # gwint na piaście od tej wysokości do góry
PODNIES = 5.5                                   # tyle wieczko unosi się przy otwieraniu (2,2 obrotu)
ZAC_Z0 = HUB_TOP - PODNIES                      # spód wycinka gwintu zaczepu (zamknięte) 28
ZAC_H, ZAC_KAT = 5.0, 20.0                      # wysokość i pół-kąt wycinka gwintu (przed piastą: przy podnoszeniu wieka po łuku odsuwa się od gwintu)
OS_PIN_R, OS_PIN_TOP = 3.0, GW_Z0 - 1.5                # trzpień koła w dnie komory
# --- zawias ---
ZAW_R, ZAW_Y, ZAW_Z, ZAW_N, ZAW_LUZ, PIN = 3.0, W + 3.0, H + 3.0, 7, 0.4, 2.2


def walec(r, h, x=0.0, y=0.0, z=0.0, seg=SEG): return m3.Manifold.cylinder(h, r, r, seg).translate([x, y, z])
def kolo2d(r, x=0.0, y=0.0, n=SEG): return m3.CrossSection.circle(r, n).translate([x, y])
def prost2d(x0, x1, y0, y1): return m3.CrossSection.square([x1 - x0, y1 - y0]).translate([x0, y0])
def pudlo(x0, x1, y0, y1, z0, z1): return m3.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def profil(s, rmin, rmax, P, GL):
    fl = GL * math.tan(math.radians(30)); pl = (P - 2 * fl) / 2; s = s % P
    if s < pl: return rmin
    if s < pl + fl: return rmin + (rmax - rmin) * (s - pl) / fl
    if s < 2 * pl + fl: return rmax
    return rmax - (rmax - rmin) * (s - 2 * pl - fl) / fl


def gwint(rmax, z1, P=PS, GL=GLS, n=96):
    """bryła gwintu od z = 0 do z1 (zawsze od 0 — wtedy piasta i zaczep mają zgodną fazę)"""
    rmin = rmax - GL
    pts = [(profil(i / n * P, rmin, rmax, P, GL) * math.cos(2 * math.pi * i / n), profil(i / n * P, rmin, rmax, P, GL) * math.sin(2 * math.pi * i / n)) for i in range(n)]
    return m3.CrossSection([pts]).extrude(z1, n_divisions=int(z1 / P * 24), twist_degrees=360.0 * z1 / P)


# ---------------- wygląd: okucia, deski, rozeta ----------------
def nit(x, y, r=1.3): return m3.Manifold.sphere(r, 16).translate([x, y, 0]) ^ pudlo(x - 2, x + 2, y - 2, y + 2, 0, 2)


def ozdoba_kolo(r, z, szprychy=6):
    m = 2 * r / (z + 2)
    o = kolo_zebate(z, m, luz=0.0, n_ew=4) - kolo2d(r - 2.2 * m - 1.4)
    o += kolo2d(r * 0.3) - kolo2d(r * 0.14)
    for k in range(szprychy): o += prost2d(r * 0.25, r - 2.2 * m - 0.8, -1.0, 1.0).rotate(360 * k / szprychy + 15)
    return o


def czterolist(r):   # gotycki czterolist w kole
    c = kolo2d(r * 0.42, r * 0.38) + kolo2d(r * 0.42, -r * 0.38) + kolo2d(r * 0.42, 0, r * 0.38) + kolo2d(r * 0.42, 0, -r * 0.38)
    return c - c.offset(-1.4, m3.JoinType.Round)


def dziurka(x, y):   # fałszywa dziurka od klucza (kształt)
    return kolo2d(2.6, x, y + 2.5, 32) + m3.CrossSection([[(x - 1.4, y + 2.5), (x + 1.4, y + 2.5), (x + 2.4, y - 4.5), (x - 2.4, y - 4.5)]])


WGL_OK, GR_OK, LUZ_OK = 0.6, 1.4, 0.15             # okucia: 0,6 w gnieździe + 0,8 nad powierzchnią, luz gniazda
PASY_X = [(7.0, 15.0), (L / 2 - 26.0, L / 2 - 18.0), (L - 15.0, L - 7.0)]   # pionowe pasy okuć (przód, wieko, tył)


def okucia_przod():
    """relief przodu (płaszczyzna x–z, wypukły 0,8): pasy z nitami, płyta zamka wokół szczeliny, tarcza z fałszywą dziurką"""
    o = m3.CrossSection()
    for (a, b) in PASY_X: o += prost2d(a, b, 0, H)
    o += prost2d(KX - RT - 4.5, KX + RT + 4.5, 2.0, Z_SZ + SZ_H + 3.2)              # żelazna płyta mechanizmu
    o += kolo2d(9.5, 52.0, 20.0, 48) - dziurka(52.0, 20.0)                          # tarcza z fałszywą dziurką
    o += ozdoba_kolo(9.0, 12).translate([30.0, 22.0]) + ozdoba_kolo(6.0, 9).translate([88.0, 26.0])
    return o ^ prost2d(0, L, 0, H)


def pas_bok(): return prost2d(W / 2 - 4, W / 2 + 4, 0, H)


def okucie(cs, nity):
    """płaska część okucia do druku (spód na stole, nity — półkule — na wierzchu)"""
    p = cs.extrude(GR_OK)
    for (x, y) in nity: p += nit(x, y).translate([0, 0, GR_OK - 0.01])
    return p


def okucia_przod_czesc():
    return okucie(okucia_przod() - prost2d(KX - RT - 0.5, KX + RT + 0.5, Z_SZ, Z_SZ + SZ_H), nity_przod())


def okucie_boku(): return okucie(pas_bok(), [(W / 2, z) for z in (5.0, 18.0, 31.0)])


def okucia_na_miejscu():
    """okucia przodu i boków w położeniu na korpusie (do kontroli i podglądu)"""
    o = okucia_przod_czesc().rotate([90, 0, 0]).translate([0, WGL_OK, 0])
    b = okucie_boku()
    return o + b.rotate([90, 0, 90]).translate([L - WGL_OK, 0, 0]) + b.rotate([90, 0, -90]).translate([WGL_OK, W, 0])


def nity_przod():
    pts = [((a + b) / 2, z) for (a, b) in PASY_X for z in (5.0, 18.0, 31.0)]
    pts += [(KX - RT - 2.5, 4.2), (KX + RT + 2.5, 4.2), (KX - RT - 2.5, Z_SZ + SZ_H + 1.2), (KX + RT + 2.5, Z_SZ + SZ_H + 1.2)]
    return pts


def deski(dl, wys, dx=0.0):   # rowki desek (wycinane 0,5): poziome co ~12 mm
    return sum((prost2d(-1, dl + 1, z - 0.4, z + 0.4) for z in np.arange(12.0, wys - 2, 12.0)), m3.CrossSection())


def na_przod(cs, h):   # płaszczyzna x–z → ściana y = 0 (na zewnątrz w −y)
    return cs.extrude(h).rotate([90, 0, 0]).translate([0, 0.01, 0])


def okucia_wieka():
    o = m3.CrossSection()
    for (a, b) in PASY_X: o += prost2d(a, b, 0, W)
    rc = (L / 2 - 22.0 + 0.0, W / 2)
    o += ozdoba_kolo(20.0, 24).translate([48.0, W / 2]) + czterolist(13.0).translate([48.0, W / 2])
    o += ozdoba_kolo(10.0, 14).translate([100.0, W / 2 + 12.0]) + ozdoba_kolo(7.0, 10).translate([117.0, W / 2 - 6.0])
    for (cx, cy, sx, sy) in ((0, 0, 1, 1), (L, 0, -1, 1), (0, W, 1, -1), (L, W, -1, -1)):   # narożniki
        o += m3.CrossSection([[(cx, cy), (cx + sx * 14, cy), (cx, cy + sy * 14)]], m3.FillRule.Positive).offset(0.01)
    return o


def nity_wieka():
    return [((a + b) / 2, y) for (a, b) in PASY_X for y in (6.0, W / 2, W - 6.0)] + [(4.5, 4.5), (L - 4.5, 4.5), (4.5, W - 4.5), (L - 4.5, W - 4.5)]


# ---------------- części ----------------
def szczelina_2d():
    r = RT + 0.5
    return prost2d(KX - r, KX + r, -2, KY) + kolo2d(r, KX, KY)


def korpus():
    k = pudlo(0, L, 0, W, 0, H)
    k -= pudlo(T, MAG_X0, T, W - T, DNO, H + 1)                                          # komora na kostki
    mx0, mx1 = MAG_X0 + PRZEGRODA, L - T
    k -= pudlo(mx0, mx1, T, W - T, Z_MOST, H + 1)                                        # komora mechanizmu nad mostkiem
    for i in range(1, NX):
        x = T + i * KOM + (i - 1) * PRZ; k += pudlo(x, x + PRZ, T, W - T, DNO - 0.01, DNO + 12)
    k += pudlo(T, MAG_X0, T + KOM, T + KOM + PRZ, DNO - 0.01, DNO + 12)
    # wygląd: rowki desek (przód, tył, boki), okucia i nity na przodzie, pas na bokach
    k -= na_przod(deski(L, H), 0.5).translate([0, 0.5, 0])
    k -= na_przod(deski(L, H), 0.5).rotate([0, 0, 180]).translate([L, W - 0.5 + 0.5, 0])
    bok = deski(W, H).extrude(0.5)
    k -= bok.rotate([90, 0, 90]).translate([L - 0.5, 0, 0]) + bok.rotate([90, 0, -90]).translate([0.5, W, 0])
    # gniazda na okucia drukowane osobno w drugim kolorze (wklejane): 0,6 w głąb, luz 0,15
    k -= na_przod(okucia_przod().offset(LUZ_OK, m3.JoinType.Round), WGL_OK + 0.1).translate([0, WGL_OK, 0])
    k -= na_przod(dziurka(52.0, 20.0), 1.6).translate([0, 1.5, 0])                         # fałszywa dziurka (ciemna, głęboka)
    pb = pas_bok().offset(LUZ_OK, m3.JoinType.Round).extrude(WGL_OK + 0.1)
    k -= pb.rotate([90, 0, 90]).translate([L - WGL_OK, 0, 0]) + pb.rotate([90, 0, -90]).translate([WGL_OK, W, 0])
    # mechanizm w bloku (z DNO … Z_MOST): szczelina z osią i magnesem, komora koła z trzpieniem
    k -= szczelina_2d().extrude(SZ_H + 0.01).translate([0, 0, Z_SZ])
    k -= na_przod(prost2d(KX - RT - 0.5, KX + RT + 0.5, Z_SZ, Z_SZ + SZ_H), 2.0).translate([0, -0.9, 0])   # przez okucie
    k += m3.Manifold.cylinder(OS_H + 0.01, OS_R, 0.5, 32).translate([KX, KY, Z_SZ - 0.01])   # stożek-oś
    k -= walec(MAG_D / 2 + 0.1, Z_SZ - 0.8, KX, KY, -0.01)                               # magnes od spodu (0,8 pod dnem)
    k -= walec(RT + 0.6, SZ_H + 0.2, KX, NY_, Z_SZ - 0.2)                                # komora koła
    k += walec(OS_PIN_R, OS_PIN_TOP - Z_SZ + 0.21, KX, NY_, Z_SZ - 0.2)                  # trzpień koła
    for (x, y) in ((mx0 + 4.5, W - T - 5), (mx1 - 4.5, W - T - 5)):                     # wkręty mostka M3
        k -= walec(1.3, 9, x, y, Z_MOST - 8.99)
    k += zawias(True)
    return k


def knykcie(parz):
    dl = (L - (ZAW_N - 1) * ZAW_LUZ) / ZAW_N
    return [(i * (dl + ZAW_LUZ), i * (dl + ZAW_LUZ) + dl) for i in range(ZAW_N) if (i % 2 == 0) == parz]


def zawias(korp):
    m = m3.Manifold()
    for (x0, x1) in knykcie(korp):
        c = m3.Manifold.cylinder(x1 - x0, ZAW_R, ZAW_R, 48).rotate([0, 90, 0]).translate([x0, ZAW_Y, ZAW_Z])
        c += pudlo(x0, x1, W - 0.01, ZAW_Y, ZAW_Z - 9, ZAW_Z) if korp else pudlo(x0, x1, W - 0.6, ZAW_Y, H, H + WT)
        m += c
    pin = m3.Manifold.cylinder(L + 2, PIN / 2, PIN / 2, 24).rotate([0, 90, 0]).translate([-1, ZAW_Y, ZAW_Z])
    if korp: pin -= pudlo(L - 5, L + 2, ZAW_Y - 3, ZAW_Y + 3, ZAW_Z - 3, ZAW_Z + 3)          # zaślepka 5 mm z prawej
    return m - pin




def wieko():
    w = pudlo(0, L, 0, W - 0.3, H, H + WT)
    w += zawias(False)
    w -= okucia_wieka().offset(LUZ_OK, m3.JoinType.Round).extrude(WGL_OK + 0.01).translate([0, 0, H + WT - WGL_OK])   # gniazdo okuć
    w -= deski(L, W).rotate(0).extrude(0.5).translate([0, 0, H + WT - 0.5]) - okucia_wieka().offset(0.6).extrude(1).translate([0, 0, H + WT - 0.7])
    kx0 = T + (MAG_X0 - T - KARTA[0]) / 2; ky0 = (W - KARTA[1]) / 2
    w -= pudlo(kx0, kx0 + KARTA[0], ky0, ky0 + KARTA[1], H - 0.01, H + KARTA[2])            # karta ze znacznikiem
    for dx in (-8.0, 8.0): w -= walec(0.8, 4.0, KX + dx, NY_ - HUB_R - 11.0, H - 0.01)      # wkręty M2 zaczepu
    return w


def wieko_okucia():
    return okucie(okucia_wieka(), nity_wieka()).translate([0, 0, H + WT - WGL_OK])


def mostek():
    mx0, mx1 = MAG_X0 + PRZEGRODA, L - T
    m = pudlo(mx0 + 0.2, mx1 - 0.2, T + 0.2, W - T - 0.2, Z_MOST, Z_MOST + MOST_T)
    m -= walec(HUB_R + 0.6, MOST_T + 1, KX, NY_, Z_MOST - 0.5)
    for (x, y) in ((mx0 + 4.5, W - T - 5), (mx1 - 4.5, W - T - 5)): m -= walec(1.7, MOST_T + 1, x, y, Z_MOST - 0.5)
    return m


def kolo():
    """koło z20 + piasta z gwintem zewnętrznym (od GW_Z0 do HUB_TOP), otwór na trzpień — w układzie wieży szkatułki"""
    k = kolo_zebate(Z, MOD, luz=0.15).extrude(KT).translate([0, 0, Z_SZ])
    k += walec(HUB_R - GLS, HUB_TOP - Z_SZ - 0.01, 0, 0, Z_SZ + 0.01)
    k += walec(HUB_R, GW_Z0 - Z_SZ - 0.01, 0, 0, Z_SZ + 0.01)
    k += gwint(HUB_R, HUB_TOP) ^ pudlo(-HUB_R - 1, HUB_R + 1, -HUB_R - 1, HUB_R + 1, GW_Z0 - 0.02, HUB_TOP)
    k -= m3.Manifold.cylinder(1.2, HUB_R - GLS + 1.2, HUB_R + 1, 48).translate([0, 0, HUB_TOP - 1.2])     # fazka wejścia zaczepu
    k -= walec(OS_PIN_R + 0.3, OS_PIN_TOP + 0.6 - Z_SZ, 0, 0, Z_SZ - 0.01)                               # na trzpień
    return k.translate([KX, NY_, 0])


def zaczep():
    """wycinek gwintu wewnętrznego (przed piastą, −y) na słupku z płytką pod wieczko — zamknięte wieko"""
    a = math.radians(ZAC_KAT)
    klin = m3.CrossSection([[(0, 0), (-20 * math.sin(a), -20 * math.cos(a)), (20 * math.sin(a), -20 * math.cos(a))]], m3.FillRule.Positive)
    seg = ((kolo2d(HUB_R + 2.4) - kolo2d(HUB_R - GLS + LUZ_G)) ^ klin).extrude(ZAC_H).translate([0, 0, ZAC_Z0])
    seg -= gwint(HUB_R + LUZ_G, ZAC_Z0 + ZAC_H + 1)
    # słupek 12 × 5,5 + płytka 22 × 11,5 × 3 połączone ukośnym żebrem (hull) — autor: grubiej, żeby się nie złamał
    slupek = pudlo(-6.0, 6.0, -HUB_R - 7.0, -HUB_R - 1.5, ZAC_Z0 - 1.0, H)
    plytka = pudlo(-11.0, 11.0, -HUB_R - 13.0, -HUB_R - 1.5, H - 3.0, H)
    z = seg + m3.Manifold.batch_hull([slupek, plytka])
    for dx in (-8.0, 8.0): z -= walec(1.1, 4, dx, -HUB_R - 11.0, H - 3.5)                      # M2
    return z.translate([KX, NY_, 0])


def atom_2d(a=9.0, b=3.0, w=0.9, jadro=1.7):
    """symbol atomu (autor): jądro + 3 orbity-elipsy co 60°, bez napisu"""
    el = lambda aa, bb: m3.CrossSection.circle(1.0, 96).scale([aa, bb])
    s = kolo2d(jadro, n=32)
    for k in range(3): s += (el(a, b) - el(a - w, b - w)).rotate(60 * k + 90)
    return s


ATOM_GL = 0.5                                   # symbol wycięty na wierzchu klucza (nad magnesem zostaje 0,6)


def klucz(x=KX, y=KY, z=Z_SZ, magnes=True):
    k = kolo_zebate(Z, MOD, luz=0.15).extrude(KT)
    k -= atom_2d().extrude(ATOM_GL + 0.01).translate([0, 0, KT - ATOM_GL])                       # atom na wierzchu
    k -= m3.Manifold.cylinder(WGL_H + 0.01, WGL_R, 0.3, 32).translate([0, 0, -0.01])
    if magnes: k -= walec(MAG_D / 2 + 0.1, MAG_H + 0.1, 0, 0, KL_MAG_Z)
    return k.translate([x, y, z])


def kostki():
    out = m3.Manifold()
    for i in range(NX):
        for j in range(NY):
            x = T + i * (KOM + PRZ) + (KOM - 30) / 2; y = T + j * (KOM + PRZ) + (KOM - 30) / 2
            out += pudlo(x, x + 30, y, y + 30, DNO + 0.05, DNO + 30.05)
    return out


def obrot_wieka(m, kat): return m.translate([0, -ZAW_Y, -ZAW_Z]).rotate([-kat, 0, 0]).translate([0, ZAW_Y, ZAW_Z])
def obrot_kola(m, kat): return m.translate([-KX, -NY_, 0]).rotate([0, 0, kat]).translate([KX, NY_, 0])


if __name__ == '__main__':
    tu = os.path.dirname(os.path.abspath(__file__))
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(tu, 'stl', 'szkatulka')
    os.makedirs(out, exist_ok=True)
    for f in ('szkatulka_sruba.stl', 'szkatulka_nakretka.stl', 'szkatulka_wieko_ozdoby.stl'):    # poprzednia wersja
        if os.path.exists(os.path.join(out, f)): os.remove(os.path.join(out, f))
    K, Wk, Wo, M, N, ZC, KL = korpus(), wieko(), wieko_okucia(), mostek(), kolo(), zaczep(), klucz()
    OK = okucia_na_miejscu()
    for n, m in [('szkatulka_korpus', K), ('szkatulka_wieko', Wk.translate([0, 0, -H])), ('szkatulka_wieko_okucia', Wo.translate([0, 0, -H])),
                 ('szkatulka_okucia_przod', okucia_przod_czesc()), ('szkatulka_okucie_boku', okucie_boku()),
                 ('szkatulka_kolo', N.translate([-KX, -NY_, -Z_SZ])), ('szkatulka_mostek', M.translate([0, 0, -Z_MOST])),
                 ('szkatulka_zaczep', ZC.rotate([180, 0, 0]).translate([0, 0, H]).translate([-KX, NY_, 0])),
                 ('kolo_klucz', KL.translate([-KX, -KY, -Z_SZ]))]:
        raport(n, m); zapisz(m, os.path.join(out, n + '.stl'))

    def kol(a, b): return round((a ^ b).volume(), 3)
    print('\n== kontrola (mm³) ==')
    print('  mostek / korpus:', kol(M, K), '| koło / korpus, mostek:', kol(N, K), kol(N, M), '| zaczep / korpus, mostek, wieko:', kol(ZC, K), kol(ZC, M), kol(ZC, Wk))
    mk = max(kol(obrot_kola(N, -a + 180 / Z), KL.translate([-KX, -KY, 0]).rotate([0, 0, a]).translate([KX, KY, 0])) for a in np.arange(0, 360 / Z + 0.1, 1.0))
    print('  klucz / koło przy obrocie o 1 ząb (co 1°):', mk, '| klucz / korpus, mostek:', kol(KL, K), kol(KL, M))
    mw = max(kol(klucz(KX, y, Z_SZ + OS_H + 0.05), K + M) for y in np.arange(-RT - 2, KY + 0.01, 1.0))
    print('  wsuwanie klucza nad osią / korpus + mostek:', mw, f'| odstęp magnesów {KL_MAG_Z + 0.8:.1f} mm; oś wchodzi we wgłębienie na {OS_H} mm')
    bb = KL.bounding_box(); print(f'  zęby wystają przed ścianę o {-bb[1]:.1f} mm (przed płytę okucia o {-bb[1] - 0.8:.1f})')
    # zamek: zamknięte — zaczep w gwincie; otwieranie: wieko podnosi się o PODNIES, koło obraca się o PODNIES/PS obrotów
    r_zac = math.hypot(ZAW_Y - NY_, ZAW_Z - (ZAC_Z0 + ZAC_H / 2))
    najg = 0.0
    for dz in np.arange(0, PODNIES + 0.01, 0.5):
        th = math.degrees(dz / r_zac)
        zc = obrot_wieka(ZC, th)
        best = min(kol(obrot_kola(N, a), zc) for a in np.arange(0, 360, 2.0))
        najg = max(najg, best)
    print(f'  otwieranie zamka: wieko w górę o {PODNIES} mm ({PODNIES / PS:.1f} obrotu koła) — zaczep / koło przy dopasowanym obrocie, najgorzej: {najg}')
    trzyma = kol(obrot_wieka(ZC, 1.5), N)
    print(f'  zamknięte, bez kręcenia: wieko podniesione o 1,5° zahacza o gwint: {trzyma} mm³ (> 0 = trzyma)')
    th0 = math.degrees(PODNIES / r_zac) + 0.5
    N_k = obrot_kola(N, 360 * PODNIES / PS)
    mo = max(kol(obrot_wieka(Wk + Wo + ZC, th0 + a), K + N_k + M) for a in range(0, 106, 5))
    print(f'  po wyjściu zaczepu: wieko {th0:.1f}° → {th0 + 105:.0f}° / korpus, koło, mostek: {mo}')
    print('  okucia przodu i boków / korpus:', kol(OK, K), '| wystają ponad ścianę:', round(-OK.bounding_box()[1] - 1.3, 2), 'mm (bez nitów)')
    print('  kostki / korpus:', kol(kostki(), K), '| zamknięte wieko / korpus:', kol(Wk, K), '| okucia / wieko:', kol(Wo, Wk))
    bb = (K + Wk + Wo + OK).bounding_box(); print(f'  szkatułka: {bb[3] - bb[0]:.1f} × {bb[4] - bb[1]:.1f} × {bb[5] - bb[2]:.1f} mm')

    # ---------------- podgląd ----------------
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon as Pg
    BR, BR2, ZE, ZL, TLO = '#6e4526', '#8a5a30', '#3b3a38', '#c9a24a', '#120f0b'
    fig, axs = plt.subplots(2, 2, figsize=(15, 9.5), facecolor=TLO)
    def rys(ax, cs, **kw):
        for poly in cs.to_polygons(): ax.add_patch(Pg(np.asarray(poly), closed=True, **kw))
    def osie(ax, t):
        ax.set_facecolor(TLO); ax.set_aspect('equal'); ax.axis('off'); ax.set_title(t, color=ZL, fontsize=10)
    ax = axs[0, 0]; osie(ax, 'przód: żelazne okucia, fałszywa dziurka, zęby klucza w płycie na dole')
    rys(ax, prost2d(0, L, 0, H), fc=BR, ec='none')
    rys(ax, deski(L, H), fc='#4a2e18', ec='none')
    rys(ax, prost2d(0, L, H, H + WT), fc=BR2, ec='none')
    rys(ax, okucia_przod(), fc=ZE, ec='#1c1b1a', lw=0.6)
    rys(ax, dziurka(52.0, 20.0), fc='#0b0908', ec='none')
    rys(ax, prost2d(KX - RT - 0.5, KX + RT + 0.5, Z_SZ, Z_SZ + SZ_H), fc='#0b0908', ec='none')
    rys(ax, KL.rotate([-90, 0, 0]).project() ^ prost2d(0, L, Z_SZ - 1, Z_SZ + KT + 1), fc=ZL, ec='#7a5c20', lw=0.5)
    for (x, z) in nity_przod(): ax.add_patch(plt.Circle((x, z), 1.3, fc='#5a5855', ec='#1c1b1a', lw=0.4))
    ax.set_xlim(-5, L + 5); ax.set_ylim(-3, H + WT + 5)
    ax = axs[0, 1]; osie(ax, 'wieko z góry: okucia, rozeta z kołem i czterolistem, nity')
    rys(ax, prost2d(0, L, 0, W), fc=BR2, ec='none')
    rys(ax, deski(L, W), fc='#5a3820', ec='none')
    rys(ax, okucia_wieka(), fc=ZE, ec='#1c1b1a', lw=0.6)
    for (x, y) in nity_wieka(): ax.add_patch(plt.Circle((x, y), 1.3, fc='#5a5855', ec='#1c1b1a', lw=0.4))
    ax.set_xlim(-5, L + 5); ax.set_ylim(-5, W + 10)
    ax = axs[1, 0]; osie(ax, 'w środku (bez wieka i mostka): 6 kostek, klucz na osi, koło z piastą, zaczep')
    rys(ax, K.slice(Z_SZ + 2.5), fc=BR, ec='#3a2412', lw=0.4)
    rys(ax, kostki().slice(DNO + 10), fc='#7fd1ff', ec='none', alpha=0.7)
    rys(ax, OK.slice(20), fc=ZE, ec='none')
    rys(ax, KL.slice(Z_SZ + 2.5), fc=ZL, ec='#7a5c20', lw=0.5)
    rys(ax, atom_2d().translate([KX, KY]), fc='#5a4210', ec='none')
    rys(ax, N.slice(Z_SZ + 2.5), fc='#d8b15a', ec='#7a5c20', lw=0.5)
    rys(ax, ZC.slice(ZAC_Z0 + 2), fc=ZE, ec='#888', lw=0.5)
    ax.plot([KX, KX], [-3, KY], color='#f4f2ea', lw=1, ls='--')
    ax.set_xlim(-5, L + 5); ax.set_ylim(-8, W + 10)
    ax = axs[1, 1]; osie(ax, 'przekrój bokiem (przód z lewej): klucz na osi z magnesem, koło z piastą, zaczep wieka w gwincie')
    cut = lambda m: m.rotate([0, 0, 90]).rotate([-90, 0, 0]).slice(-KX).mirror([1, 0])
    for m, c in ((K, BR), (Wk, BR2), (Wo, ZE), (M, '#5a381c'), (N, '#d8b15a'), (ZC, '#9a9894'), (KL, ZL)):
        try: rys(ax, cut(m), fc=c, ec='#2a1a0c', lw=0.3)
        except Exception: pass
    ax.set_xlim(-8, ZAW_Y + 6); ax.set_ylim(-3, H + WT + 6)
    fig.suptitle('szkatułka z 6 bateriami „zagubiona w czasie”: koło z teleportu w szczelinę → ok. 2 obroty → wieko samo się unosi i puszcza',
                 color=ZL, fontsize=11)
    plt.tight_layout(); fig.savefig(os.path.join(tu, 'podglad', 'szkatulka.png'), dpi=75, facecolor=TLO); plt.close(fig)
    print('ok')
