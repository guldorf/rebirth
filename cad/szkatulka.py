# REBIRTH — szkatułka z 6 bateriami, otwierana kółkiem zębatym (pomysł autora 2026-12-13; od 2026-12-14 koło-klucz wysuwa szufladka schowka z trybami — cad/szufladka.py).
# Wygląd (autor): starodawna, jak średniowieczna łamigłówka, która zagubiła się w czasie bardziej, niż wszyscy zakładali —
# deski, żelazne okucia z nitami, narożniki, rozeta z kołem zębatym na wieczku, fałszywa dziurka od klucza (zmyłka).
# Leży w mieszkaniu w mikrofalówce (fale ją „ściągnęły”, były zakłócenia — wyjaśni transmisja). W środku 6 kostek LUŹNO
# (2026-12-14, autor: bez rusztu; wnętrze = 6 kostek + 2,5 mm luzu na stronę i nad nimi), pod kostkami płytka z podpowiedzią
# rysunkiem do dna (niewidoczna, dopóki ktoś jej nie odwróci); pod wieczkiem bez wgłębienia (autor 2026-12-14), tylko zaślepki Ø20 na magnesy kółek.
#
# MAŁE KOŁO ZĘBATE (klucz) — pełne, z magnesem w środku (autor) — od 2026-12-14 wysuwa je szufladka schowka z trybami po totemach
# (wcześniej teleport, dostawa 1). Koło wsuwa
# się na płasko w szczelinę z przodu (w żelaznej płycie na dole); na końcu szczeliny w dnie jest niski stożek-oś z magnesem
# pod spodem — koło przejeżdża nad nim, magnesy ściągają je wgłębieniem na stożek i trzymają. Z przodu wystaje kilka zębów.
# ZAMEK: koło-klucz kręci w środku koło z wysoką piastą z gwintem; pod wieczkiem jest zaczep z wycinkiem gwintu, wkręcony
# w piastę. Gwint się nie cofa (mały skok), więc wieczka nie da się podnieść. Ok. 2,2 obrotu kluczem — wieczko samo
# unosi się o 5,5 mm (z przodu ok. 1 cm), zaczep wychodzi nad piastę i wieczko otwiera się do końca. Zamykanie: wieczko
# na dół, kręcić w drugą stronę, aż zaczep złapie gwint i dociągnie wieczko (do oporu).
#
# Części (cad/stl/szkatulka/) — autor: elementy w innym kolorze drukowane osobno i wklejane (gniazda 0,6 mm, luz 0,15):
#   BRĄZOWE (drewno):
#   szkatulka_korpus.stl  — 137 × 78 × 36 (+ zawias): 6 kostek 30 mm luzem (3 × 2, 2,5 mm luzu) i komora mechanizmu; stojąco, dnem do stołu
#   szkatulka_wieko.stl   — wieczko 6 mm z gniazdami okuć; wierzchem do góry
#   „ŻELAZO” (np. grafit / czarny / antyczny brąz), płasko, nity do góry — wkleić w gniazda:
#   szkatulka_okucia_przod.stl — 3 pasy, płyta ze szczeliną klucza, tarcza z fałszywą dziurką, 2 kółka ozdobne (jeden wydruk)
#   szkatulka_okucie_boku.stl  — ×2 (lewy i prawy bok)
#   szkatulka_wieko_okucia.stl — pasy, narożniki, rozeta z kołem i czterolistem, kółka, nity (jeden wydruk)
#   MECHANIZM (dowolny kolor, w środku):
#   szkatulka_kolo.stl    — koło z20 z piastą z gwintem (płasko, piastą do góry); kręci się na trzpieniu w dnie komory
#   szkatulka_mostek.stl  — płytka nad kołem (2 wkręty M3 × 8); szkatulka_zaczep.stl — zaczep pod wieczko, płytką do stołu
#                           (4 wkręty M2 × 8 po bokach gwintu + klej; płytka 28 mm w gnieździe 0,8 pod wieczkiem); od 2026-12-19 z 2 policzkami ze szczelinami
#   szkatulka_nakretka.stl — pełna nakrętka 360° (2 zwoje, luz 0,25), płasko; wisi na 2 sworzniach z filamentu 1,75 × 4,3 (klej tylko w uszach nakrętki)
#   MOSIĄDZ / ZŁOTY:
#   kolo_klucz.stl + kolo_klucz_logo.stl + kolo_klucz_dekiel.stl — klucz z20 moduł 1,25, Ø27,5 × 6,6 (autor 2026-12-14: bez połówek):
#                           koło 4,8 z gniazdem magnesu Ø9,9 × 2,9 OD SPODU (gniazdo 3,2) i logo na wierzchu — w drugim kolorze tylko
#                           podziałka, pierścień i wskazówki, bez tła (kolo_klucz + kolo_klucz_logo jako 1 obiekt, wierzchem do stołu);
#                           od spodu przyklejone cienkie koło 1,8 (kolo_klucz_dekiel, wierzchem do stołu) — zakrywa magnes, ma wgłębienie
#                           na oś; 2 kołki z filamentu 1,75 × 3 ustawiają zęby. Pod osią w dnie szkatułki drugi magnes 9,9 × 2,9 —
#                           biegunem tak, żeby PRZYCIĄGAŁ klucz logo do góry (odwrócony klucz jest odpychany).
#   szkatulka_logo.stl + szkatulka_logo_tarcza.stl — logo Ø32 na wieczko (złote koło + podziałka i wskazówki w drugim kolorze, bez tła; 1 obiekt)
#   szkatulka_podpowiedz.stl + szkatulka_podpowiedz_rysunek.stl — płytka 90 × 60 × 1,2 (jak 6 kostek, autor 2026-12-14) z rysunkiem
#                           WTOPIONYM 0,6 w spód (2 kolory jako 1 obiekt; druk rysunkiem do stołu): klapka slotów,
#                           na niej 3 tory z suwakami i fazami (KSIEZYC). Leży luzem na dnie pod kostkami, rysunkiem do dna.
#   szkatulka_kola_ozdobne.stl — 4 ruchome kółka na osiach-nitach (mosiądz, moduł 1,5): wieczko rozeta z18, przód z14 + z12 + z10
#   szkatulka_kolka_magnes.stl + szkatulka_kolka_dekielki.stl — 3 ZDEJMOWANE kółka z12 × 5,8 (autor 2026-12-14, jak w totemach):
#                           kółko 4,0 z gniazdem magnesu Ø9,9 × 2,9 od spodu + cienkie kółko 1,8 tego samego kształtu na cały spód
#                           (wgłębienie na stożek), bez księżyca; oba wierzchem do stołu. Siedzą na stożkach wieczka, pod każdym w wieczku
#                           drugi magnes od spodu, zakryty zaślepką: szkatulka_wieko_zaslepki.stl (3 × Ø20 × 1,0, gniazdo 1,1 — nie wystaje)
#   szkatulka_osie_kol.stl — 8 osi-nitów (żelazo, łbem do stołu): 4 krótsze do wieczka, 4 dłuższe do przodu; wcisnąć/wkleić w otwory Ø3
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
T, DNO, WT = 2.5, 2.0, 6.0             # ścianka, dno, wysokość korpusu (= spód wieczka), wieczko
NX, NY = 3, 2                                   # 6 kostek 30 mm leżą luzem (3 × 2), bez rusztu (autor 2026-12-14)
LUZ_B = 2.5                                     # autor 2026-12-14: razem 5 mm luzu (2,5 na stronę), też nad kostkami
BX, BY = NX * 30.0, NY * 30.0                   # blok 6 kostek 90 × 60
PL_T = 1.2                                      # płytka z podpowiedzią pod kostkami (90 × 60, rysunek do dna)
B0 = T + LUZ_B                                  # początek bloku (x)
PRZ = 1.8                                       # autor 2026-12-15: przednia ścianka komory baterii pogrubiona 1,8 do środka (zamiast piastek osi kółek)
MAG_X0 = B0 + BX + LUZ_B                        # koniec komory na baterie
H = DNO + PL_T + 30.0 + LUZ_B                   # wysokość korpusu (= spód wieczka)
PRZEGRODA, MW = 2.0, 30.5                       # przegroda, szerokość komory mechanizmu
L = MAG_X0 + PRZEGRODA + MW + T                 # 139,8
W = B0 + BY + LUZ_B + T
B0Y = T + PRZ + (W - 2 * T - PRZ - BY) / 2      # początek bloku (y): kostki na środku zwężonej komory (1,6 luzu na stronę)
# --- koła (moduł 1,25, z20 i z20) ---
MOD, Z = 1.25, 20
RT = MOD * Z / 2 + MOD                          # promień wierzchołków 13,75
ROZ = MOD * Z + 0.3                             # rozstaw osi 25,3
KX = MAG_X0 + PRZEGRODA + MW / 2                # oś klucza i koła w komorze (x)
WYST = 3.5                                      # zęby klucza wystają przed przód o tyle
KY = RT - WYST                                  # oś klucza od przodu (10,25)
NY_ = KY + ROZ                                  # oś koła z piastą (35,55)
KT = 6.6                                        # grubość klucza i koła
KD = 1.8                                        # klucz (autor 2026-12-14): koło 4,8 z magnesem od spodu + cienkie koło 1,8 przyklejone od spodu (zakrywa magnes)
MAG_D, MAG_H = 9.9, 2.9                         # magnes w kluczu (jak w totemach)
MAG_GN = MAG_H + 0.3                            # gniazdo magnesu: +0,3 na grubości (autor 2026-12-14 po wydruku: +0,1 do dotychczasowych 0,2)
KOL_R, KOL_D = 7.8, 1.9                         # 2 kołki z filamentu 1,75 ustawiają zęby cienkiego koła (na osi y)
OS_R, OS_H = 1.9, 1.0                           # stożek-oś w dnie szczeliny
WGL_R, WGL_H = 2.4, 1.3                         # wgłębienie w spodzie klucza
Z_SZ = 5.8                                      # dno szczeliny (spód kół)
SZ_H = KT + 0.6 + OS_H                          # szczelina (klucz przejeżdża nad osią)
Z_MOST, MOST_T = Z_SZ + SZ_H, 3.0               # mostek 12,4–15,4
# --- piasta z gwintem i zaczep ---
HUB_R, HUB_TOP = 8.0, H - 2.5
PS, GLS, LUZ_G = 2.5, 1.3, 0.2                  # skok, głębokość gwintu, luz zaczepu (autor 2026-12-16: 0,35 → 0,2, zaczep bliżej gwintu — mocniej trzyma)
GW_Z0 = HUB_TOP - 10.5                          # gwint na piaście od tej wysokości do góry
PODNIES = 5.5                                   # tyle wieczko unosi się przy otwieraniu (2,2 obrotu)
ZAC_Z0 = HUB_TOP - PODNIES                      # spód wycinka gwintu zaczepu (zamknięte) 28
ZAC_H, ZAC_KAT = 5.0, 37.0                      # wysokość i pół-kąt wycinka gwintu (przed piastą: przy podnoszeniu wieka po łuku odsuwa się od gwintu); autor 2026-12-15: ±37 (było ±20; ±40 ocierało 0,005 mm³)
ZAC_RZ, ZAC_PX, ZAC_PY0, ZAC_GN = 13.5, 14.0, -21.0, 0.8   # blok za gwintem do r 13,5; płytka ±14 od osi, od y −21 (względem osi piasty); gniazdo w wieczku 0,8
ZAC_WKR = ((-11.6, -17.0), (11.6, -17.0), (-11.6, -1.0), (11.6, -1.0))   # 4 × M2 po bokach gwintu (względem osi piasty)
OS_PIN_R, OS_PIN_TOP = 3.0, GW_Z0 - 1.5                # trzpień koła w dnie komory
# --- pływająca nakrętka (autor 2026-12-19: wycinek gwintu odpychał się od piasty i skakał → pełna nakrętka 360°) ---
# sztywna nakrętka w wieczku klinuje się (wieczko przechyla się przy otwieraniu ok. 7°), więc nakrętka wisi na sworzniu
# 2 krótkimi sworzniami z filamentu 1,75 w policzkach zaczepu po bokach piasty (oś wzdłuż x, 0,8 za osią piasty); w policzkach
# podłużne szczeliny (wieko przesuwa się względem nakrętki o ok. 0,85 mm w y). Przód nakrętki ma występ-ciężarek: po zejściu z piasty
# nakrętka przechyla się przodem w dół, aż tył oprze się o kieszeń w płytce (ogranicznik) — tył nie opada na gwint piasty.
NAK_R, NAK_LUZ = 10.2, 0.25                     # promień zewnętrzny nakrętki, luz gwintu na stronę
PIV_Y, PIV_Z = 0.8, ZAC_Z0 + ZAC_H / 2          # oś sworzni (względem osi piasty)
PIN_D, SZCZ = 1.75, 1.2                         # sworzeń z filamentu; szczelina ± w y (przesuw ok. 0,85)
UCH_X0, UCH_X1, POL_X0, POL_X1 = 9.4, 11.0, 11.3, 13.3   # uszy nakrętki ±x; policzki zaczepu od–do x
PIN_X0, PIN_X1 = 8.7, 13.0                      # sworzeń: od dna otworu w uchu do zewnętrznej strony policzka
KIES_R, KIES_G = 12.0, 1.6                      # kieszeń w spodzie płytki nad nakrętką = ogranicznik przechyłu (tył w górę do ok. 9,8°)
# --- zawias ---
ZAW_R, ZAW_Y, ZAW_Z, ZAW_N, ZAW_LUZ, PIN = 3.0, W + 3.0, H + 3.0, 7, 0.5, 2.2   # luz między knykciami 0,5 (autor 2026-12-14: +0,1, wieczko nie domykało się)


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


DZ_R = 2.6                                      # fałszywa dziurka: okrągła Ø5,2 na środku tarczy (autor 2026-12-20)
def dziurka(x, y):   # fałszywa dziurka od klucza — okrągły otworek (imitacja, że tu wchodzi klucz)
    return kolo2d(DZ_R, x, y, 48)


WGL_OK, GR_OK, LUZ_OK = 0.6, 1.4, 0.25             # okucia: 0,6 w gnieździe + 0,8 nad powierzchnią, luz gniazda (autor 2026-12-17: 0,15 → 0,25 — okucia i logo)
PASY_X = [(7.0, 15.0), (50.0, 57.5), (L - 15.0, L - 7.0)]   # pionowe pasy okuć (przód, wieko, tył); środkowy między logo a kółkami
DZ = (53.75, 18.0)                              # tarcza z fałszywą dziurką (na środkowym pasie)


def okucia_przod():
    """relief przodu (płaszczyzna x–z, wypukły 0,8): pasy z nitami, płyta zamka wokół szczeliny, tarcza z fałszywą dziurką"""
    o = m3.CrossSection()
    for (a, b) in PASY_X: o += prost2d(a, b, 0, H)
    o += prost2d(KX - RT - 4.5, KX + RT + 4.5, 2.0, Z_SZ + SZ_H + 3.2)              # żelazna płyta mechanizmu
    o += kolo2d(9.5, *DZ, 48)                                         # tarcza z fałszywą dziurką
    # dziurkę wycinamy NA KOŃCU — wcześniej środkowy pas (dodany przed tarczą) zakrywał ją i na wydruku jej nie było (2026-12-20)
    return (o ^ prost2d(0, L, 0, H)) - dziurka(*DZ)


def pas_bok(): return prost2d(W / 2 - 4, W / 2 + 4, 0, H)


def okucie(cs, nity):
    """płaska część okucia do druku (spód na stole, nity — półkule — na wierzchu)"""
    p = cs.extrude(GR_OK)
    for (x, y) in nity: p += nit(x, y).translate([0, 0, GR_OK - 0.01])
    return p


def okucia_przod_czesc():
    return okucie(okucia_przod() - prost2d(KX - RT - 0.5, KX + RT + 0.5, Z_SZ, Z_SZ + SZ_H), nity_przod())


def okucie_boku(): return okucie(pas_bok(), [(W / 2, z) for z in (5.0, H / 2, H - 5.0)])


def okucia_na_miejscu():
    """okucia przodu i boków w położeniu na korpusie (do kontroli i podglądu)"""
    o = okucia_przod_czesc().rotate([90, 0, 0]).translate([0, WGL_OK, 0])
    b = okucie_boku()
    return o + b.rotate([90, 0, 90]).translate([L - WGL_OK, 0, 0]) + b.rotate([90, 0, -90]).translate([WGL_OK, W, 0])


def nity_przod():
    pts = [((a + b) / 2, z) for (a, b) in PASY_X for z in (5.0, H / 2, H - 5.0)]
    pts += [(KX - RT - 2.5, 4.2), (KX + RT + 2.5, 4.2), (KX - RT - 2.5, Z_SZ + SZ_H + 1.2), (KX + RT + 2.5, Z_SZ + SZ_H + 1.2)]
    return pts


def deski(dl, wys, dx=0.0):   # rowki desek (wycinane 0,5): poziome co ~12 mm
    return sum((prost2d(-1, dl + 1, z - 0.4, z + 0.4) for z in np.arange(12.0, wys - 2, 12.0)), m3.CrossSection())


SLOJ_GL, SLOJ_W = 0.3, 0.5                      # tekstura drewna (autor): słoje wycięte 0,3 mm, linia 0,5 mm


def sloje(dl, wys, ziarno, deska=12.0):
    """tekstura drewna: w każdej desce 3 faliste słoje wzdłuż deski, omijające 0–1 sęk (słoje rozchylają się wokół sęka)"""
    rng = np.random.default_rng(ziarno)
    out = m3.CrossSection()
    pasy = list(np.arange(0.0, wys, deska)) + [wys]
    for z0, z1 in zip(pasy[:-1], pasy[1:]):
        if z1 - z0 < 4: continue
        sek = (rng.uniform(0.15, 0.85) * dl, (z0 + z1) / 2 + rng.uniform(-1, 1)) if rng.random() < 0.6 else None
        if sek: out += (m3.CrossSection.circle(1.0, 48).scale([3.2, 1.5]) - m3.CrossSection.circle(1.0, 48).scale([2.4, 0.8])).translate(list(sek))
        for k in range(3):
            y0 = z0 + (z1 - z0) * (k + 1) / 4 + rng.uniform(-0.6, 0.6)
            fa, la, am = rng.uniform(0, 6.3), rng.uniform(25, 60), rng.uniform(0.3, 0.8)
            xs = np.arange(-1.0, dl + 1.5, 1.5)
            ys = y0 + am * np.sin(2 * np.pi * xs / la + fa)
            if sek:   # rozchylenie wokół sęka
                d = 1 if y0 >= sek[1] else -1
                ys += d * 2.6 * np.exp(-((xs - sek[0]) / 6.0) ** 2) * np.exp(-abs(y0 - sek[1]) / 4.0)
            ys = np.clip(ys, z0 + 0.8, z1 - 0.8)
            gora = [(x, y + SLOJ_W / 2) for x, y in zip(xs, ys)]; dol = [(x, y - SLOJ_W / 2) for x, y in zip(xs[::-1], ys[::-1])]
            out += m3.CrossSection([dol + gora], m3.FillRule.NonZero)
    return out


def na_przod(cs, h):   # płaszczyzna x–z → ściana y = 0 (na zewnątrz w −y)
    return cs.extrude(h).rotate([90, 0, 0]).translate([0, 0.01, 0])


def okucia_wieka():
    o = m3.CrossSection()
    for (a, b) in PASY_X: o += prost2d(a, b, 0, W)
    for (cx, cy, sx, sy) in ((0, 0, 1, 1), (L, 0, -1, 1), (0, W, 1, -1), (L, W, -1, -1)):   # narożniki
        o += m3.CrossSection([[(cx, cy), (cx + sx * 14, cy), (cx, cy + sy * 14)]], m3.FillRule.Positive).offset(0.01)
    return o


def nity_wieka():
    return [((a + b) / 2, y) for (a, b) in PASY_X for y in (6.0, W / 2, W - 6.0)] + [(4.5, 4.5), (L - 4.5, 4.5), (4.5, W - 4.5), (L - 4.5, W - 4.5)]


# ---------------- ruchome kółka ozdobne (autor: „żeby można było przekręcać”) ----------------
# Osobne wydruki (mosiądz), moduł 1,5, grubość 2,4, otwór Ø3,5; każde na osi-nicie (żelazo: łeb Ø6,5 × 1,2, trzpień Ø3)
# wciśniętej/wklejonej w otwór Ø3,0. Na wieczku rozeta z18 (+ 3 zdejmowane kółka z magnesem); z przodu 1 samotne + para.
OZ_M, OZ_T, OZ_LUZ, OZ_OTW, OS_LEB = 1.5, 2.4, 0.3, 1.75, (3.25, 1.2)


def lancuch(start, kroki):
    """[(z, x, y)]: pierwszy na start, każdy następny zazębiony z poprzednim (rozstaw m·(z1+z2)/2 + 0,3) pod kątem kroku"""
    z0, x, y = start; out = [(z0, x, y)]
    for (z, kat) in kroki:
        zp, xp, yp = out[-1]; d = OZ_M * (zp + z) / 2 + 0.3
        out.append((z, xp + d * math.cos(math.radians(kat)), yp + d * math.sin(math.radians(kat))))
    return out


# Wieczko (2026-12-14, autor): rozeta z18 na osi-nicie + 3 MAŁE KÓŁKA z12 ZDEJMOWANE — w środku magnes Ø9,9 × 2,9, siedzą
# na niskich stożkach (jak klucz na osi), pod każdym w wieczku drugi magnes; kręcą się razem z rozetą. Gracze zdejmują je
# i nimi przeciągają suwaki zamka klapki slotów (cad/klapka_slotow.py — w suwakach też Ø9,9 × 2,9).
ROZ_X = 92.0
KOLA_WIEKO = [(18, ROZ_X, W / 2)] + [lancuch((18, ROZ_X, W / 2), [(12, a)])[1] for a in (60, 180, 250)]   # 300° wypadał nad zaczepem wieka
PARY_WIEKO = [(0, 1), (0, 2), (0, 3)]
KOLA_MAG = {1, 2, 3}                             # indeksy zdejmowanych kółek z magnesem
KM_T, KM_WGL, KM_MAG, KM_DEK = 5.8, 1.3, (10.3, MAG_GN), 1.8   # grubość, wgłębienie na stożek, gniazdo magnesu, cienkie koło od spodu
ZASL, ZASL_T = (20.3, 1.1), 1.0                  # zaślepki magnesów w wieczku od spodu Ø20 × 1,0 (autor 2026-12-14); gniazdo Ø20,3 × 1,1 — zaślepka 0,1 w głębi, nie wystaje
KM_STOZ = (1.9, 1.0)                             # stożek na wieczku (jak oś klucza)
KOLA_PRZOD = [(14, 31.5, 17.0)] + lancuch((12, 74.0, 13.0), [(10, 40)])          # samotne + para (między pasem a płytą zamka)
PARY_PRZOD = [(1, 2)]


def kolko_2d(z):
    """kółko ozdobne: zęby jak prawdziwe, w środku szprychy i piasta z otworem"""
    rp = OZ_M * z / 2; rs = rp - 1.25 * OZ_M
    k = kolo_zebate(z, OZ_M, luz=0.1)
    if z >= 14:
        k -= kolo2d(rs - 1.5) - kolo2d(3.3)
        for i in range(5): k += prost2d(2.5, rs - 1.0, -0.9, 0.9).rotate(360 * i / 5 + 18)
    else:
        for i in range(4): k -= kolo2d(0.9, (rs - 2.0) * math.cos(math.pi * i / 2 + 0.4), (rs - 2.0) * math.sin(math.pi * i / 2 + 0.4), 24)
    return k - kolo2d(OZ_OTW, n=32)


def kolko_magnes(z, obrot=0.0, dekiel=True):
    """zdejmowane kółko z magnesem (autor 2026-12-14, jak w totemach): koło 4,0 z gniazdem magnesu Ø9,9 × 2,9 OD SPODU
    + cienkie koło 1,8 tego samego kształtu przyklejone od spodu (zakrywa cały spód), w nim wgłębienie na stożek. Bez księżyca.
    Spód w z = 0."""
    k = kolko_gora(z).translate([0, 0, KM_DEK])
    if dekiel: k += kolko_dekiel(z)
    return k.rotate([0, 0, obrot])


def kolko_gora(z):
    k = kolo_zebate(z, OZ_M, luz=0.1).extrude(KM_T - KM_DEK)
    return k - walec(KM_MAG[0] / 2, KM_MAG[1], 0, 0, -0.01)                                    # gniazdo magnesu od spodu


def kolko_dekiel(z):
    d = kolo_zebate(z, OZ_M, luz=0.1).extrude(KM_DEK)
    return d - m3.Manifold.cylinder(KM_WGL, KM_STOZ[0] + 0.5, 0.6, 32).translate([0, 0, -0.01])   # wgłębienie na stożek


def os_kolka(dl):   # oś-nit: łeb do stołu przy druku
    return (m3.Manifold.cylinder(OS_LEB[1], OS_LEB[0], OS_LEB[0] - 0.5, 40) + walec(1.5, dl + 0.01, 0, 0, OS_LEB[1] - 0.01, 24))


OS_WIEKO, OS_PRZOD = OZ_T + OZ_LUZ + 4.5, OZ_T + OZ_LUZ + T + 1.6   # długości trzpieni (przód: piastka od środka tylko 1,8 — kostki 2,5 mm od ściany)


def kolka_wieka(obrot=0.0):
    """kółka i osie na wieczku w położeniu (zamknięte wieko); obrot = kąt pierwszego koła (reszta wg przełożeń)"""
    k = m3.Manifold()
    for i, (z, x, y) in enumerate(KOLA_WIEKO):
        a = katy_lancucha(KOLA_WIEKO, PARY_WIEKO, obrot)[i]
        if i in KOLA_MAG:
            k += kolko_magnes(z, a).translate([x, y, H + WT + 0.2])                   # 0,2 nad wieczkiem (siedzi na stożku)
            continue
        k += kolko_2d(z).rotate(a).extrude(OZ_T).translate([x, y, H + WT])
        k += os_kolka(OS_WIEKO).rotate([180, 0, 0]).translate([x, y, H + WT + OZ_T + OZ_LUZ + OS_LEB[1]])
    return k


def katy_lancucha(kola, pary, a0):
    """kąty obrotu kół (stopnie): pierwsze a0, każde zazębione — odwrotnie i wg przełożenia, + faza dopasowana zębom"""
    katy = {0: a0}
    for (i, j) in pary:
        zi, xi, yi = kola[i]; zj, xj, yj = kola[j]
        th = math.degrees(math.atan2(yj - yi, xj - xi))
        katy[j] = -katy[i] * zi / zj + faza(zi, zj, th)
    for i in range(len(kola)): katy.setdefault(i, 0.0)
    return [katy[i] for i in range(len(kola))]


_FAZY = {}
def faza(z1, z2, th):
    """faza koła 2 (przy kole 1 w położeniu 0), przy której zęby się nie zachodzą — szukana numerycznie, co 0,5°"""
    kl = (z1, z2, round(th, 3))
    if kl not in _FAZY:
        d = OZ_M * (z1 + z2) / 2 + 0.3
        g1 = kolo_zebate(z1, OZ_M, luz=0.1); g2 = kolo_zebate(z2, OZ_M, luz=0.1)
        cx, cy = d * math.cos(math.radians(th)), d * math.sin(math.radians(th))
        _FAZY[kl] = min(np.arange(0, 360 / z2, 0.5), key=lambda f: (g1 ^ g2.rotate(f).translate([cx, cy])).area())
    return _FAZY[kl]


def kolka_przodu(obrot=0.0):
    k = m3.Manifold()
    katy = [obrot] + katy_lancucha(KOLA_PRZOD[1:], [(a - 1, b - 1) for (a, b) in PARY_PRZOD], obrot)
    for i, (z, x, y) in enumerate(KOLA_PRZOD):
        k += (kolko_2d(z).rotate(katy[i]).extrude(OZ_T) + m3.Manifold()).rotate([90, 0, 0]).translate([x, 0, y])   # z = 0..−2,4 → y 0…−2,4
        k += os_kolka(OS_PRZOD).rotate([-90, 0, 0]).translate([x, -(OZ_T + OZ_LUZ + OS_LEB[1]), y])
    return k.translate([0, -0.01, 0])


# ---------------- części ----------------
def szczelina_2d():
    r = RT + 0.5
    return prost2d(KX - r, KX + r, -2, KY) + kolo2d(r, KX, KY)


def korpus():
    k = pudlo(0, L, 0, W, 0, H)
    k -= pudlo(T, MAG_X0, T, W - T, DNO, H + 1)                                          # komora na kostki
    mx0, mx1 = MAG_X0 + PRZEGRODA, L - T
    k -= pudlo(mx0, mx1, T, W - T, Z_MOST, H + 1)                                        # komora mechanizmu nad mostkiem
    # wygląd: rowki desek (przód, tył, boki), okucia i nity na przodzie, pas na bokach
    k -= na_przod(deski(L, H), 0.5).translate([0, 0.5, 0])
    k -= na_przod(deski(L, H), 0.5).rotate([0, 0, 180]).translate([L, W - 0.5 + 0.5, 0])
    # tekstura drewna: słoje na przodzie, z tyłu i na bokach
    k -= na_przod(sloje(L, H, 1), SLOJ_GL + 0.01).translate([0, SLOJ_GL, 0])
    k -= na_przod(sloje(L, H, 2), SLOJ_GL + 0.01).rotate([0, 0, 180]).translate([L, W - SLOJ_GL, 0])
    sb = [sloje(W, H, z).extrude(SLOJ_GL + 0.01) for z in (3, 4)]
    k -= sb[0].rotate([90, 0, 90]).translate([L - SLOJ_GL, 0, 0]) + sb[1].rotate([90, 0, -90]).translate([SLOJ_GL, W, 0])
    bok = deski(W, H).extrude(0.5)
    k -= bok.rotate([90, 0, 90]).translate([L - 0.5, 0, 0]) + bok.rotate([90, 0, -90]).translate([0.5, W, 0])
    # gniazda na okucia drukowane osobno w drugim kolorze (wklejane): 0,6 w głąb, luz 0,15
    k -= na_przod(okucia_przod().offset(LUZ_OK, m3.JoinType.Round), WGL_OK + 0.1).translate([0, WGL_OK, 0])
    k += pudlo(T - 0.01, MAG_X0 + 0.01, T - 0.01, T + PRZ, DNO - 0.01, H)              # pogrubiona przednia ścianka komory baterii (autor 2026-12-15)
    k -= na_przod(dziurka(*DZ), T + PRZ + 1.0).translate([0, T + PRZ + 0.5, 0])     # fałszywa dziurka NA WYLOT (autor 2026-12-14)
    pb = pas_bok().offset(LUZ_OK, m3.JoinType.Round).extrude(WGL_OK + 0.1)
    k -= pb.rotate([90, 0, 90]).translate([L - WGL_OK, 0, 0]) + pb.rotate([90, 0, -90]).translate([WGL_OK, W, 0])
    # mechanizm w bloku (z DNO … Z_MOST): szczelina z osią i magnesem, komora koła z trzpieniem
    k -= szczelina_2d().extrude(SZ_H + 0.01).translate([0, 0, Z_SZ])
    k -= na_przod(prost2d(KX - RT - 0.5, KX + RT + 0.5, Z_SZ, Z_SZ + SZ_H), 2.0).translate([0, -0.9, 0])   # przez okucie
    k += m3.Manifold.cylinder(OS_H + 0.01, OS_R, 0.5, 32).translate([KX, KY, Z_SZ - 0.01])   # stożek-oś
    k -= walec(MAG_D / 2 + 0.2, Z_SZ - 0.8, KX, KY, -0.01)                               # magnes 9,9 × 2,9 od spodu (0,8 pod dnem; wkleić do góry)
    k -= walec(RT + 0.6, SZ_H + 0.2, KX, NY_, Z_SZ - 0.2)                                # komora koła
    k += walec(OS_PIN_R, OS_PIN_TOP - Z_SZ + 0.21, KX, NY_, Z_SZ - 0.2)                  # trzpień koła
    for (x, y) in ((mx0 + 4.5, W - T - 5), (mx1 - 4.5, W - T - 5)):                     # wkręty mostka M3
        k -= walec(1.3, 9, x, y, Z_MOST - 8.99)
    for (z, x, zz) in KOLA_PRZOD:                                                       # osie kółek ozdobnych: ślepe otwory w pogrubionej ściance
        k -= m3.Manifold.cylinder(T + 1.7, 1.5, 1.5, 24).rotate([-90, 0, 0]).translate([x, -0.1, zz])
    k += zawias(True)
    return k


def knykcie(parz):
    dl = (L - (ZAW_N - 1) * ZAW_LUZ) / ZAW_N
    return [(i * (dl + ZAW_LUZ), i * (dl + ZAW_LUZ) + dl) for i in range(ZAW_N) if (i % 2 == 0) == parz]


def zawias(korp):
    m = m3.Manifold()
    for (x0, x1) in knykcie(korp):
        c = m3.Manifold.cylinder(x1 - x0, ZAW_R, ZAW_R, 48).rotate([0, 90, 0]).translate([x0, ZAW_Y, ZAW_Z])
        c += pudlo(x0, x1, W - 0.01, ZAW_Y, ZAW_Z - 9, ZAW_Z) if korp else pudlo(x0, x1, W - 0.6, ZAW_Y, H + 0.1, H + WT)   # knykcie wieka 0,1 nad korpusem
        m += c
    pin = m3.Manifold.cylinder(L + 2, PIN / 2, PIN / 2, 24).rotate([0, 90, 0]).translate([-1, ZAW_Y, ZAW_Z])
    if korp: pin -= pudlo(L - 5, L + 2, ZAW_Y - 3, ZAW_Y + 3, ZAW_Z - 3, ZAW_Z + 3)          # zaślepka 5 mm z prawej
    return m - pin




def wieko():
    w = pudlo(0, L, 0, W - 0.4, H, H + WT)
    w += zawias(False)
    w -= okucia_wieka().offset(LUZ_OK, m3.JoinType.Round).extrude(WGL_OK + 0.01).translate([0, 0, H + WT - WGL_OK])   # gniazdo okuć
    w -= deski(L, W).rotate(0).extrude(0.5).translate([0, 0, H + WT - 0.5]) - okucia_wieka().offset(0.6).extrude(1).translate([0, 0, H + WT - 0.7])
    w -= sloje(L, W, 5).extrude(SLOJ_GL + 0.01).translate([0, 0, H + WT - SLOJ_GL])                                   # tekstura drewna
    # autor 2026-12-14: bez wgłębienia na kartę pod wieczkiem
    w -= zaczep_plyta_2d().offset(0.15, m3.JoinType.Round).translate([KX, NY_]).extrude(ZAC_GN + 0.01).translate([0, 0, H - 0.01])   # gniazdo płytki zaczepu
    for (dx, dy) in ZAC_WKR: w -= walec(0.8, 4.0, KX + dx, NY_ + dy, H + ZAC_GN - 0.01)       # 4 × M2 zaczepu
    for i, (z, x, y) in enumerate(KOLA_WIEKO):
        if i in KOLA_MAG:                                                                 # stożek + magnes od spodu wieczka
            w += m3.Manifold.cylinder(KM_STOZ[1] + 0.01, KM_STOZ[0], 0.5, 32).translate([x, y, H + WT - 0.01])
            w -= walec(ZASL[0] / 2, ZASL[1] + 0.01, x, y, H - 0.01)                           # gniazdo zaślepki Ø20 (autor 2026-12-14)
            w -= walec(KM_MAG[0] / 2, KM_MAG[1] + 0.01, x, y, H + ZASL[1] - 0.01)            # magnes, pod nim zaślepka
        else: w -= walec(1.5, 4.6, x, y, H + WT - 4.6, 24)                                   # oś rozety Ø3
    w -= logo_2d(LOGO_R)[0].offset(LUZ_OK, m3.JoinType.Round).translate([LOGO_X, W / 2]).extrude(WGL_OK + 0.01).translate([0, 0, H + WT - WGL_OK])   # gniazdo logo
    return w


def zaslepka(): return walec(ZASL[0] / 2 - 0.15, ZASL_T, seg=96)


def logo_czesci():
    """logo na wieczko: złote koło 1,4 mm (0,6 w gnieździe), w drugim kolorze zlicowane TYLKO podziałka, pierścień i wskazówki
    (autor 2026-12-14: bez tła) — 2 kolory, 1 obiekt; płasko"""
    k, _, zn = logo_2d(LOGO_R)
    return k.extrude(GR_OK) - zn.extrude(ATOM_GL + 0.01).translate([0, 0, GR_OK - ATOM_GL]), zn.extrude(ATOM_GL).translate([0, 0, GR_OK - ATOM_GL])


# ---------------- płytka z podpowiedzią księżycową (od 2026-12-14 pod kostkami, rysunkiem do dna) ----------------
# Autor 2026-12-13: w szkatułce podpowiedź do zamka klapki slotów — pokazuje otwarcie klapki. Od 2027-01-01
# klapka w pomniejszeniu: 3 tory w trójkącie jak na prawdziwej, na każdym zaznaczona pozycja suwaka i jego faza.
KSIEZYC = (2, 5, 3)                              # faza toru lewego, środkowego (wyżej), prawego (0 nów … 6 pełnia) — USTALONE (autor 2026-12-13)
PL_W, PL_H, PL_REL = BX, BY, 0.6                 # płytka jak 6 kostek (autor 2026-12-14), rysunek wtopiony 0,6 w spód (równo)
LW = 0.6                                         # grubość linii rysunku


def odcinek(x1, y1, x2, y2, w=LW):
    dl = math.hypot(x2 - x1, y2 - y1)
    return (prost2d(0, dl, -w / 2, w / 2).rotate(math.degrees(math.atan2(y2 - y1, x2 - x1))).translate([x1, y1])
            + kolo2d(w / 2, x1, y1, 12) + kolo2d(w / 2, x2, y2, 12))


def ramka(x0, y0, x1, y1, w=LW): return prost2d(x0 - w / 2, x1 + w / 2, y0 - w / 2, y1 + w / 2) - prost2d(x0 + w / 2, x1 - w / 2, y0 + w / 2, y1 - w / 2)


def faza_2d(k, r):
    """faza Księżyca k (0 nów … 6 pełnia), oświetlona prawa strona (przybywa): obwódka + jasna część"""
    o = kolo2d(r, n=48) - kolo2d(r - LW, n=48)
    fr = k / 6.0
    if fr <= 0: return o
    pol = kolo2d(r, n=48) ^ prost2d(0, r + 1, -r - 1, r + 1)
    el = lambda rx: m3.CrossSection.circle(1.0, 48).scale([max(rx, 0.01), r])
    jasna = pol - el(r * (1 - 2 * fr)) if fr < 0.5 else pol + el(r * (2 * fr - 1))
    return o + jasna


def strzalka(pts, w=LW, grot=1.8):
    s = m3.CrossSection()
    for (a, b) in zip(pts[:-1], pts[1:]): s += odcinek(*a, *b, w)
    (xa, ya), (xb, yb) = pts[-2], pts[-1]; ka = math.atan2(yb - ya, xb - xa)
    lw_ = lambda d: (xb + grot * math.cos(ka + d), yb + grot * math.sin(ka + d))
    tip = (xb + 0.8 * math.cos(ka), yb + 0.8 * math.sin(ka))
    return s + m3.CrossSection([[tip, lw_(math.radians(150)), lw_(math.radians(-150))]], m3.FillRule.NonZero)


def gwiazdka(u, v, r, wew):
    return m3.CrossSection([[(u + q * math.cos(math.radians(90 + 45 * i)), v + q * math.sin(math.radians(90 + 45 * i))) for i in range(8) for q in [(r, wew)[i % 2]]]], m3.FillRule.NonZero)


def chmura(u, v, kola, w=0.55):
    """obrys chmury z płaskim spodem na wysokości v; kola = [(x, y, r)] względem (u, v)"""
    c = sum((kolo2d(r, u + x, v + y, 64) for x, y, r in kola), m3.CrossSection()); x0, _, x1, _ = c.bounds()
    c = (c + prost2d(u + kola[1][0], u + kola[2][0], v, v + 1.5)) ^ prost2d(x0, x1, v, v + 30)
    return c - c.offset(-w, m3.JoinType.Round)


def podpowiedz_2d():
    """rysunek w układzie PATRZĄCEGO (u w prawo, v w górę = do przodu szkatułki, gdy wieczko otwarte); płytka 0…PL_W × 0…PL_H.
    Cała klapka slotów w pomniejszeniu: tory i pozycje suwaków wprost z klapka_slotow.poz, przy każdym torze jeden duży Księżyc; bez slotów
    i bez słonecznika (autor 2027-01-01). Styl „Księżycowa noc” (autor 2027-01-01, wybór z 2): promienie, gwiazdki, chmury, bez napisów."""
    import klapka_slotow as KL_
    assert tuple(KL_.KSIEZYC) == tuple(KSIEZYC), 'płytka i zamek klapki mają różne kombinacje'
    J = m3.JoinType.Round; C, Si = (lambda a: math.cos(math.radians(a))), (lambda a: math.sin(math.radians(a)))
    cx, kv = PL_W / 2, 30.0; m = (PL_W - 9.0) / (2 * KL_.FY); U = lambda y: cx - y * m           # +y klapki = lewo patrzącego
    t, fazy = m3.CrossSection(), []
    for i, k in enumerate(KSIEZYC):
        v, d = (41.5, 1) if KL_.TORY[i][0] > 0 else (18.5, -1); us = [U(KL_.poz(i, q)[1]) for q in range(7)]
        t += odcinek(us[0] - 1.2, v, us[6] + 1.2, v, 0.5)
        for u in us: t += odcinek(u, v - 0.9, u, v + 0.9, 0.5)
        f = (us[k], v + d * 6.6); fazy.append(f); t += kolo2d(1.35, us[k], v, 32) + faza_2d(k, 4.4).translate([*f])      # suwak na torze i jego faza
    t += kolo2d(3.2, cx, kv, 40) + ((kolo2d(5.4, cx, kv, 48) - kolo2d(4.8, cx, kv, 48)) ^ prost2d(cx - 6, cx + 6, kv + 0.6, kv + 6))   # pokrętło w prawo
    t += m3.CrossSection([[(cx + 3.8, kv + 1.0), (cx + 6.4, kv + 1.0), (cx + 5.1, kv - 1.2)]], m3.FillRule.NonZero)
    mu, mv = U(KL_.MUSZLA_Y), 41.5; sp = []                                # muszla: gdzie góra klapki
    for a in np.arange(0, 2.35 * 2 * math.pi, 0.18): q = 0.75 * math.exp(0.155 * a); sp.append((mu - q * math.cos(a), mv + q * math.sin(a)))
    for a, b in zip(sp[:-1], sp[1:]): t += odcinek(*a, *b, 0.6)
    s = ramka(1.6, 1.6, PL_W - 1.6, PL_H - 1.6); w = prost2d(3.6, PL_W - 3.6, 3.6, PL_H - 3.6)                   # ramka z wciętymi rogami
    for u, su in ((3.6, 1), (PL_W - 3.6, -1)):
        for v, sv in ((3.6, 1), (PL_H - 3.6, -1)): w -= kolo2d(7.0, u, v, 64); s += gwiazdka(u + su * 2.3, v + sv * 2.3, 2.4, 0.75)
    s += w - w.offset(-0.55, m3.JoinType.Miter)
    for u, v in fazy:                                                      # promienie wokół Księżyców
        for a in range(0, 360, 18):
            r = 6.5 if a % 36 else 7.1; g = odcinek(u + 5.2 * C(a), v + 5.2 * Si(a), u + r * C(a), v + r * Si(a), 0.5)
            if (g ^ t.offset(0.5, J)).area() < 1e-6 and 4.5 < v + 7.1 * Si(a) < PL_H - 4.5: s += g
    for u, v, kl, x0, x1 in ((20.0, 27.6, ((-6.2, 0.9, 2.3), (-2.2, 2.4, 3.3), (3.0, 1.7, 2.7), (6.8, 0.7, 1.9)), 8.5, 36.0), (70.5, 26.4, ((-6.8, 0.7, 1.9), (-3.0, 1.7, 2.7), (2.2, 2.4, 3.3), (6.2, 0.9, 2.3)), 55.5, 82.0)):
        s += chmura(u, v, kl) + odcinek(x0, v - 1.5, u + 3.5, v - 1.5, 0.5) + odcinek(u + 5.2, v - 1.5, x1, v - 1.5, 0.5) + odcinek(x0 + 5, v - 3.0, x1 - 6, v - 3.0, 0.5)     # chmury (bez napisów — autor 2027-01-01)
    zaj = (s + t).offset(0.8, J)
    for u, v, r in ((13, 49.5, 2.3), (9.6, 41.5, 1.5), (17.5, 44.2, 1.4), (23.5, 49.5, 1.7), (31, 47, 1.4), (37.5, 50.5, 1.9), (56.5, 50, 1.5), (57.5, 44.5, 1.4), (63, 52, 1.5),
                    (80.5, 46, 1.7), (79, 39, 1.4), (34.5, 32.0, 1.7), (9.3, 33.5, 1.4), (30.5, 35.5, 1.3), (57.0, 32.5, 1.7), (81.5, 32.5, 1.5), (61.5, 35.6, 1.3), (45, 21, 1.9), (41.2, 13.5, 1.4), (48.8, 13.0, 1.6), (45, 8.3, 1.4), (10.2, 14, 1.6), (33.5, 11, 1.6), (37, 8, 1.3), (79.7, 15, 1.4), (76, 8, 1.3)):
        g = gwiazdka(u, v, r, max(0.5, r * 0.32))
        if (g ^ zaj).area() < 1e-6: s += g
    s = (s + t) ^ prost2d(0, PL_W, 0, PL_H); s = s.offset(0.2, J).offset(-0.2, J)                                 # zalewa szpary < 0,4
    return s.offset(-0.205, J).offset(0.205, J).simplify(0.01)                            # ścina czubki cieńsze niż dysza 0,4, żeby slicer ich nie gubił


def podpowiedz_czesci():
    """płytka 90 × 60 × 1,2 z rysunkiem WTOPIONYM w spód (0,6, równo — płytka leży płasko); druk spodem (rysunkiem) do stołu,
    2 kolory jako 1 obiekt. Rysunek odbity, żeby po odwróceniu płytki czytał się dobrze."""
    rys_ = podpowiedz_2d().mirror([1, 0]).translate([PL_W, 0])
    return prost2d(0, PL_W, 0, PL_H).extrude(PL_T) - rys_.extrude(PL_REL + 0.01).translate([0, 0, -0.01]), rys_.extrude(PL_REL)


def podpowiedz_na_miejscu():
    """luzem na dnie komory, pod kostkami, rysunkiem do dna"""
    p, rr = podpowiedz_czesci()
    return (p + rr).translate([B0, B0Y, DNO + 0.02])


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
    k -= walec(OS_PIN_R + 0.15, OS_PIN_TOP + 0.6 - Z_SZ, 0, 0, Z_SZ - 0.01)                              # na trzpień (autor 2026-12-17: luz 0,3 → 0,15 — mniej luzu w zamku)
    k = max(k.decompose(), key=lambda c: c.volume())                                                    # bez zerowych okruchów siatki
    return k.translate([KX, NY_, 0])


def zaczep_plyta_2d():
    """obrys płytki zaczepu (względem osi piasty): przed piastą + 2 uszy obejmujące piastę z boków"""
    return (prost2d(-ZAC_PX, ZAC_PX, ZAC_PY0, -HUB_R - 1.5) + prost2d(-ZAC_PX, -HUB_R - 1.2, ZAC_PY0, 2.5)
            + prost2d(HUB_R + 1.2, ZAC_PX, ZAC_PY0, 2.5))


def zaczep():
    """płytka (obrys i 4 × M2 bez zmian — pasuje do starego gniazda w wieczku) + 2 policzki ze szczelinami na sworznie
    pływającej nakrętki, po bokach piasty; nad nakrętką kieszeń 1,2 (ogranicznik). Zamknięte wieko; z jak w szkatułce, xy od osi piasty."""
    z = zaczep_plyta_2d().extrude(3.0 + ZAC_GN).translate([0, 0, H - 3.0])
    z -= walec(KIES_R, KIES_G + 0.01, 0, 0, H - 3.0 - 0.01)                                  # kieszeń nad nakrętką i piastą
    rs = (PIN_D + 0.15) / 2
    for s in (-1, 1):
        x0, x1 = sorted((s * POL_X0, s * POL_X1))
        pol = pudlo(x0, x1, PIV_Y - SZCZ - rs - 1.0, PIV_Y + SZCZ + rs + 1.0, PIV_Z - rs - 1.6, H - 3.0 + 0.01)
        rura = lambda yy: m3.Manifold.cylinder(x1 - x0 + 2, rs, rs, 24).rotate([0, 90, 0]).translate([x0 - 1, yy, PIV_Z])
        z += pol - m3.Manifold.batch_hull([rura(PIV_Y - SZCZ), rura(PIV_Y + SZCZ)])
    for (dx, dy) in ZAC_WKR: z -= walec(1.1, 3.0 + ZAC_GN + 1.0, dx, dy, H - 3.5)              # M2 × 8
    return z.translate([KX, NY_, 0])


def nakretka():
    """pełna nakrętka 360° (2 zwoje) z 2 uszami na sworznie po bokach i występem-ciężarkiem z przodu"""
    n = walec(NAK_R, ZAC_H, 0, 0, ZAC_Z0)
    n += pudlo(-6.5, 6.5, -15.4, -8.3, ZAC_Z0, ZAC_Z0 + ZAC_H - 0.5)                         # ciężarek z przodu
    for s in (-1, 1):
        x0, x1 = sorted((s * UCH_X0, s * UCH_X1))
        n += pudlo(x0, x1, PIV_Y - 2.2, PIV_Y + 2.2, ZAC_Z0, ZAC_Z0 + ZAC_H)
    n -= walec(HUB_R - GLS + NAK_LUZ, ZAC_H + 2, 0, 0, ZAC_Z0 - 1)
    n -= gwint(HUB_R + NAK_LUZ, ZAC_Z0 + ZAC_H + 1) ^ walec(HUB_R + NAK_LUZ + 0.1, ZAC_H + 2, 0, 0, ZAC_Z0 - 1)
    n -= m3.Manifold.cylinder(0.8, HUB_R + NAK_LUZ, HUB_R - GLS + NAK_LUZ, 48).translate([0, 0, ZAC_Z0 - 0.01])   # fazka wejścia od spodu
    for s in (-1, 1):                                                                         # otwory na sworznie (klej)
        n -= m3.Manifold.cylinder(4.0, 0.925, 0.925, 24).rotate([0, 90, 0]).translate([PIN_X0 if s > 0 else -PIN_X0 - 4.0, PIV_Y, PIV_Z])
    return n.translate([KX, NY_, 0])


def sworzen():
    """2 sworznie z filamentu 1,75 × 4,3"""
    p = m3.Manifold.cylinder(PIN_X1 - PIN_X0, PIN_D / 2, PIN_D / 2, 24).rotate([0, 90, 0])
    return (p.translate([PIN_X0, PIV_Y, PIV_Z]) + p.translate([-PIN_X1, PIV_Y, PIV_Z])).translate([KX, NY_, 0])


def poza_wieka(dz):
    """kąt wieka, przy którym oś sworznia (na wieku) jest dz wyżej niż przy zamkniętym, i przesunięcie sworznia w y względem nakrętki"""
    py, pz = NY_ + PIV_Y - ZAW_Y, PIV_Z - ZAW_Z
    def pkt(k):
        r = math.radians(k); return py * math.cos(r) + pz * math.sin(r), -py * math.sin(r) + pz * math.cos(r)
    lo, hi = 0.0, 30.0
    for _ in range(50):
        mid = (lo + hi) / 2
        if pkt(mid)[1] - pz < dz: lo = mid
        else: hi = mid
    return lo, pkt(lo)[0] - py


LOGO_H, LOGO_M = 3, 35                          # godzina na logo = jak w rekwizyty/generuj_wizytowke.js (ZEGARY.logo)


def logo_2d(R):
    """logo z wizytówki Chronos Ekspres (generuj_wizytowke.js, jednostki 0–100, koło R 49): złote koło zębate z16,
    biała tarcza r 36, czarny pierścień, 12 kresek, wskazówki na 3:35. Zwraca (koło, tarcza_biała, znaki) w mm, R = promień zębów.
    Dwa kolory (autor 2026-12-14): w drugim kolorze zlicowane tylko znaki — podziałka, pierścień, wskazówki — bez tła; od 2026-12-19 kontury 0,85 mm (godzinowa 1,2)."""
    s = R / 49.0
    pk = lambda rr, a: (rr * s * math.sin(a), rr * s * math.cos(a))
    pts = []
    for i in range(16):
        a, d = 2 * math.pi * i / 16, 2 * math.pi / 16
        for rr, aa in ((41, a - d * 0.5), (41, a - d * 0.27), (49, a - d * 0.17), (49, a + d * 0.17), (41, a + d * 0.27)): pts.append(pk(rr, aa))
    kolo = m3.CrossSection([pts[::-1]], m3.FillRule.NonZero)
    def kreska(r1, r2, a, w):
        (x1, y1), (x2, y2) = pk(r1, a), pk(r2, a)
        dl = math.hypot(x2 - x1, y2 - y1)
        return (prost2d(0, dl, -w / 2, w / 2).rotate(math.degrees(math.atan2(y2 - y1, x2 - x1))).translate([x1, y1])
                + kolo2d(w / 2, x1, y1, 16) + kolo2d(w / 2, x2, y2, 16))
    # autor 2026-12-15: za cienkie (0,5–1,0) → 1,0–1,8; autor 2026-12-19 po wydruku: za grube → kontury 0,85 mm
    LW = 0.85
    zn = kolo2d(34.5 * s + LW / 2) - kolo2d(34.5 * s - LW / 2)                                      # pierścień 0,85
    for i in range(12):
        zn += kreska(25 if i % 3 else 22, 29, 2 * math.pi * i / 12, LW)                            # kreski 0,85 (główne dłuższe)
    ga = ((LOGO_H % 12) + LOGO_M / 60) * math.pi / 6; ma = LOGO_M * math.pi / 30
    zn += kreska(0, 14.2, ga, 1.2) + kreska(0, 22.7, ma, LW) + kolo2d(1.0, n=24)              # godzinowa 1,2, minutowa 0,85, środek Ø2
    biala = kolo2d(36 * s) - zn
    return kolo, biala, zn


def atom_2d(a=9.0, b=3.3, w=0.9, jadro=2.0):
    """symbol atomu (autor): jądro + 3 orbity-elipsy co 60°, bez napisu (tylko na górnej połówce)"""
    el = lambda aa, bb: m3.CrossSection.circle(1.0, 96).scale([aa, bb])
    s = kolo2d(jadro, n=48)
    for k in range(3): s += (el(a, b) - el(a - w, b - w)).rotate(60 * k + 90)
    return s


ATOM_GL = 0.6                                   # wkład (drugi kolor, zlicowany) — 3 warstwy po 0,2
LOGO_KL_R = 10.0 * 49 / 36                      # logo na kluczu: tarcza r 10 (koło logo = sam klucz)
LOGO_X, LOGO_R = 32.5, 16.0                      # logo na wieczku (zamiast czterolistu)


def klucz_gora(z_logo=True):
    """klucz (autor 2026-12-14: bez połówek): koło 4,8 mm, od spodu gniazdo magnesu i 2 kołki, na wierzchu logo
    (podziałka, pierścień i wskazówki w drugim kolorze, zlicowane, bez tła). z = 0 spód (strona magnesu)."""
    h = KT - KD
    p = kolo_zebate(Z, MOD, luz=0.15).extrude(h)
    p -= walec(MAG_D / 2 + 0.1, MAG_GN, 0, 0, -0.01)
    for s in (-1, 1): p -= walec(KOL_D / 2, 1.7 + 0.01, 0, s * KOL_R, -0.01, seg=24)
    if z_logo: p -= atom_wklad().translate([0, 0, h - ATOM_GL])
    return p


def klucz_dekiel():
    """cienkie koło 1,8 mm pod spód klucza (zakrywa magnes): wgłębienie na stożek-oś od spodu, 2 otwory na kołki od góry. z = 0 spód."""
    d = kolo_zebate(Z, MOD, luz=0.15).extrude(KD)
    d -= m3.Manifold.cylinder(WGL_H + 0.01, WGL_R, 0.3, 32).translate([0, 0, -0.01])
    for s in (-1, 1): d -= walec(KOL_D / 2, 1.2 + 0.01, 0, s * KOL_R, KD - 1.2, seg=24)
    return d


def atom_wklad(): return logo_2d(LOGO_KL_R)[2].extrude(ATOM_GL)        # logo na kluczu: znaki w drugim kolorze (bez tła)


def klucz(x=KX, y=KY, z=Z_SZ, magnes=True):
    """złożony klucz: cienkie koło + koło z magnesem (zęby w tej samej fazie, ustawione kołkami)"""
    k = klucz_dekiel() + klucz_gora().translate([0, 0, KD])
    if not magnes: k += walec(MAG_D / 2 + 0.1, MAG_GN, 0, 0, KD)
    return k.translate([x, y, z])


def kostki():
    out = m3.Manifold()
    for i in range(NX):
        for j in range(NY):
            x = B0 + i * 30.0; y = B0Y + j * 30.0
            out += pudlo(x + 0.02, x + 29.98, y + 0.02, y + 29.98, DNO + PL_T + 0.05, DNO + PL_T + 30.05)
    return out


def obrot_wieka(m, kat): return m.translate([0, -ZAW_Y, -ZAW_Z]).rotate([-kat, 0, 0]).translate([0, ZAW_Y, ZAW_Z])
def obrot_kola(m, kat): return m.translate([-KX, -NY_, 0]).rotate([0, 0, kat]).translate([KX, NY_, 0])


# ---------------- zaślepka spodu (autor 2026-12-17) ----------------
# Płyta na cały spód 1,0 mm (przyklejona, szkatułka wyżej o 1 mm), zakrywa magnes pod osią klucza. Wzór: tryby maszyny
# (obrys zębów, piasta, ramiona) przenikające się z gwiazdozbiorami (gwiazdy + linie) — wtopiony 0,6 w spód w drugim kolorze.
# Druk wzorem do stołu, baza + wzór jako 1 obiekt. Rysunek stały (ziarno), wzór 1,5 mm od krawędzi.
SPOD_T, SPOD_WGL, SPOD_KR, SPOD_LIN = 1.0, 0.6, 1.5, 0.8
SPOD_TRYBY = [(20, 2.0, 28, 30, 8), (12, 2.0, 63, 55, 0), (26, 1.6, 101, 33, 4), (10, 1.8, 123, 61, 15), (8, 2.0, 63, 13, 10)]   # z, moduł, x, y, obrót
SPOD_GWIAZDY = [  # gwiazdozbiory w polu L × W (gwiazdy w wierzchołkach łamanych), przecinają tryby
    [(6, 61), (16, 66), (28, 59), (40, 64), (48, 55), (44, 45)],
    [(78, 6), (86, 15), (83, 26), (96, 35), (108, 41), (118, 36)],
    [(46, 38), (56, 31), (71, 40), (69, 52), (82, 63)],
    [(104, 64), (112, 54), (125, 49), (127, 35), (121, 20), (128, 7)],
    [(6, 6), (14, 16), (9, 27), (20, 36)],
]

def _odcinek(ax, ay, bx, by, w):
    dl = math.hypot(bx - ax, by - ay); nx, ny = -(by - ay) / dl * w / 2, (bx - ax) / dl * w / 2
    return m3.CrossSection([[(ax + nx, ay + ny), (ax - nx, ay - ny), (bx - nx, by - ny), (bx + nx, by + ny)]])

def spod_wzor_2d():
    import random
    cs = m3.CrossSection()
    for z, m, x, y, ob in SPOD_TRYBY:                                   # tryby: obrys zębów + piasta + 5 ramion
        kz = kolo_zebate(z, m, luz=0.0)
        cs += (kz - kz.offset(-SPOD_LIN, m3.JoinType.Miter)).rotate(ob).translate([x, y])
        r_in = m * z / 2 - 1.25 * m - SPOD_LIN
        cs += (kolo2d(r_in) - kolo2d(r_in - SPOD_LIN)).translate([x, y])
        cs += (kolo2d(3.2) - kolo2d(3.2 - SPOD_LIN)).translate([x, y])
        for k in range(5):
            a = math.radians(ob + 72 * k); cs += _odcinek(x + 2.8 * math.cos(a), y + 2.8 * math.sin(a), x + (r_in - 0.3) * math.cos(a), y + (r_in - 0.3) * math.sin(a), SPOD_LIN)
    rnd = random.Random(1217)
    for lin in SPOD_GWIAZDY:                                            # gwiazdozbiory: linie + gwiazdy różnej wielkości
        for (ax, ay), (bx, by) in zip(lin[:-1], lin[1:]): cs += _odcinek(ax, ay, bx, by, SPOD_LIN)
        for x, y in lin: cs += kolo2d(rnd.uniform(1.2, 2.1), x, y, 32)
    for _ in range(26):                                                 # luźne gwiazdy tła
        cs += kolo2d(rnd.uniform(0.45, 0.7), rnd.uniform(3, L - 3), rnd.uniform(3, W - 3), 16)
    return cs ^ prost2d(SPOD_KR, L - SPOD_KR, SPOD_KR, W - SPOD_KR)

def spod():
    """zaślepka spodu: (baza, wzór) — z = 0 lico (wzorem do stołu), z = SPOD_T przyklejona do spodu szkatułki"""
    p = pudlo(0, L, 0, W, 0, SPOD_T)
    wz = spod_wzor_2d().extrude(SPOD_WGL + 0.01).translate([0, 0, -0.01]) ^ p
    return p - wz, wz


if __name__ == '__main__':
    tu = os.path.dirname(os.path.abspath(__file__))
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(tu, 'stl', 'szkatulka')
    os.makedirs(out, exist_ok=True)
    for f in ('szkatulka_sruba.stl', 'szkatulka_wieko_ozdoby.stl'):    # poprzednia wersja
        if os.path.exists(os.path.join(out, f)): os.remove(os.path.join(out, f))
    K, Wk, Wo, M, N, ZC, KL = korpus(), wieko(), wieko_okucia(), mostek(), kolo(), zaczep(), klucz()
    OK = okucia_na_miejscu()
    for n, m in [('szkatulka_korpus', K), ('szkatulka_wieko', Wk.translate([0, 0, -H])), ('szkatulka_wieko_okucia', Wo.translate([0, 0, -H])),
                 ('szkatulka_okucia_przod', okucia_przod_czesc()), ('szkatulka_okucie_boku', okucie_boku()),
                 ('szkatulka_kolo', N.translate([-KX, -NY_, -Z_SZ])), ('szkatulka_mostek', M.translate([0, 0, -Z_MOST])),
                 ('szkatulka_zaczep', ZC.rotate([180, 0, 0]).translate([0, 0, H]).translate([-KX, NY_, 0])),
                 ('szkatulka_nakretka', nakretka().translate([-KX, -NY_, -ZAC_Z0])),
                 ('kolo_klucz', klucz_gora().rotate([180, 0, 0])), ('kolo_klucz_dekiel', klucz_dekiel().rotate([180, 0, 0]))]:
        raport(n, m); zapisz(m, os.path.join(out, n + '.stl'))
    kz = m3.Manifold(); x0 = 0.0
    for i, (z, _, _) in enumerate(KOLA_WIEKO + KOLA_PRZOD):
        if i in KOLA_MAG: continue
        rz = OZ_M * z / 2 + OZ_M; kz += kolko_2d(z).extrude(OZ_T).translate([x0 + rz, 0, 0]); x0 += 2 * rz + 3
    raport('szkatulka_kola_ozdobne', kz); zapisz(kz, os.path.join(out, 'szkatulka_kola_ozdobne.stl'))
    km = m3.Manifold(); kd = m3.Manifold()
    for j, i in enumerate(sorted(KOLA_MAG)):
        z = KOLA_WIEKO[i][0]; dx = j * (OZ_M * z + 6)
        km += kolko_gora(z).rotate([180, 0, 0]).translate([dx, 0, 0]); kd += kolko_dekiel(z).rotate([180, 0, 0]).translate([dx, 0, 0])   # oba wierzchem do stołu
    zs = m3.Manifold()
    for j in range(len(KOLA_MAG)): zs += zaslepka().translate([j * (ZASL[0] + 4.0), 0, 0])   # osobno (Ø20 co 24,3 — nie zlepione)
    raport('szkatulka_wieko_zaslepki', zs); zapisz(zs, os.path.join(out, 'szkatulka_wieko_zaslepki.stl'))
    sb, sw = spod()
    for n, m in (('szkatulka_spod_baza', sb), ('szkatulka_spod_wzor', sw)): raport(n, m); zapisz(m, os.path.join(out, n + '.stl'))
    print('  zaślepka spodu / magnes pod osią klucza (zakryty):', round((pudlo(0, L, 0, W, 0, SPOD_T) ^ walec(MAG_D / 2 + 0.2, 0.2, KX, KY, 0.2)).volume(), 2) > 0,
          '| wzór', round(sw.volume() / SPOD_WGL / (L * W) * 100, 1), '% spodu | baza / wzór', round((sb ^ sw).volume(), 3))
    raport('szkatulka_kolka_magnes', km); zapisz(km, os.path.join(out, 'szkatulka_kolka_magnes.stl'))
    raport('szkatulka_kolka_dekielki', kd); zapisz(kd, os.path.join(out, 'szkatulka_kolka_dekielki.stl'))
    oz = m3.Manifold()
    for i in range(len(KOLA_WIEKO) - len(KOLA_MAG)): oz += os_kolka(OS_WIEKO).translate([i * 9.0, 0, 0])
    for i in range(len(KOLA_PRZOD)): oz += os_kolka(OS_PRZOD).translate([i * 9.0, 10.0, 0])
    raport('szkatulka_osie_kol', oz); zapisz(oz, os.path.join(out, 'szkatulka_osie_kol.stl'))
    at = atom_wklad().translate([0, 0, KT - KD - ATOM_GL]).rotate([180, 0, 0])   # w tym samym układzie co kolo_klucz (wierzch klucza na stole)
    raport('kolo_klucz_logo', at); zapisz(at, os.path.join(out, 'kolo_klucz_logo.stl'), dz=-(KT - KD))
    pp, pr = podpowiedz_czesci()
    for n, m in (('szkatulka_podpowiedz', pp), ('szkatulka_podpowiedz_rysunek', pr)): raport(n, m); zapisz(m, os.path.join(out, n + '.stl'), dz=0.0)
    lz, lb = logo_czesci()
    for n, m in (('szkatulka_logo', lz), ('szkatulka_logo_tarcza', lb)): raport(n, m); zapisz(m, os.path.join(out, n + '.stl'), dz=0.0)
    for f in ('kolo_klucz_atom.stl', 'kolo_klucz_dol.stl', 'kolo_klucz_gora.stl'):
        if os.path.exists(os.path.join(out, f)): os.remove(os.path.join(out, f))

    def kol(a, b): return round((a ^ b).volume(), 3)
    print('\n== kontrola (mm³) ==')
    print('  zawias: luz między knykciami', ZAW_LUZ, '| knykcie wieka 0,1 nad korpusem | wieko obniżone o 0,1 / korpus poza krawędzią:',
          kol(Wk.translate([0, 0, -0.1]), K - pudlo(-5, L + 5, -5, W + 0.001, H - 0.3, H + 0.01)), '| dziurka na wylot:', kol(na_przod(dziurka(*DZ), 0.2).translate([0, T + PRZ - 0.1 + 0.2, 0]), K) == 0)
    print('  mostek / korpus:', kol(M, K), '| koło / korpus, mostek:', kol(N, K), kol(N, M), '| zaczep / korpus, mostek, wieko:', kol(ZC, K), kol(ZC, M), kol(ZC, Wk))
    mk = max(kol(obrot_kola(N, -a + 180 / Z), KL.translate([-KX, -KY, 0]).rotate([0, 0, a]).translate([KX, KY, 0])) for a in np.arange(0, 360 / Z + 0.1, 1.0))
    print('  klucz / koło przy obrocie o 1 ząb (co 1°):', mk, '| klucz / korpus, mostek:', kol(KL, K), kol(KL, M))
    mw = max(kol(klucz(KX, y, Z_SZ + OS_H + 0.05), K + M) for y in np.arange(-RT - 2, KY + 0.01, 1.0))
    print('  wsuwanie klucza nad osią / korpus + mostek:', mw, f'| oś wchodzi we wgłębienie na {OS_H} mm')
    m = walec(MAG_D / 2, MAG_H, 0, 0, KD + 0.05)
    print('  magnes 9,9 × 2,9 / klucz:', kol(m, klucz(0, 0, 0)), f'| gniazdo {MAG_GN:.1f} na magnes {MAG_H} | nad magnesem {KT - KD - MAG_GN:.1f} mm (logo {ATOM_GL})',
          f'| dno cienkiego koła nad wgłębieniem {KD - WGL_H:.1f} mm | odstęp magnesów klucz–dno {KD + 0.8:.1f} mm',
          '| logo / magnes i kołki:', kol(atom_wklad().translate([0, 0, KT - ATOM_GL]), walec(MAG_D / 2 + 0.1, MAG_GN, 0, 0, KD) + walec(KOL_D / 2, 1.8, 0, KOL_R, KD) + walec(KOL_D / 2, 1.8, 0, -KOL_R, KD)))
    gm = walec(KM_MAG[0] / 2 - 0.2, MAG_H, 0, 0, KM_DEK + 0.05)
    print('  kółko z magnesem: magnes / kółko', kol(gm, kolko_magnes(12)), f'| nad magnesem {KM_T - KM_DEK - KM_MAG[1]:.1f} mm | dno nad stożkiem {KM_DEK - KM_WGL:.1f} mm',
          f'| zaślepki Ø{ZASL[0] - 0.3:.0f} × {ZASL_T} w gnieździe {ZASL[1]} (0,1 w głębi), nad magnesem w wieczku zostaje {WT - ZASL[1] - KM_MAG[1]:.1f} mm',
          '| zaślepki / wieko:', kol(sum((zaslepka().translate([x, y, H + ZASL[1] - ZASL_T]) for i, (z, x, y) in enumerate(KOLA_WIEKO) if i in KOLA_MAG), m3.Manifold()), Wk))
    bb = KL.bounding_box(); print(f'  zęby wystają przed ścianę o {-bb[1]:.1f} mm (przed płytę okucia o {-bb[1] - 0.8:.1f})')
    # zamek: zamknięte — zaczep w gwincie; otwieranie: wieko podnosi się o PODNIES, koło obraca się o PODNIES/PS obrotów
    NK, SW = nakretka(), sworzen()
    najg = [0.0, 0.0, 0.0]; przes = 0.0
    for dz in np.arange(0, PODNIES + 0.01, 0.5):
        k, dy = poza_wieka(dz); przes = max(przes, abs(dy))
        zc = obrot_wieka(ZC + Wk, k); nk = NK.translate([0, 0, dz]); sw = SW.translate([0, dy, dz])
        najg[0] = max(najg[0], min(kol(obrot_kola(N, a), nk) for a in np.arange(0, 360, 3.0)))
        najg[1] = max(najg[1], kol(nk, zc)); najg[2] = max(najg[2], kol(sw, zc))
    print(f'  otwieranie (nakrętka pływająca, {PODNIES} mm = {PODNIES / PS:.1f} obrotu): nakrętka / koło {najg[0]} | nakrętka / zaczep+wieko {najg[1]} | sworzeń / szczelina {najg[2]} (przesuw {przes:.2f} z ±{SZCZ})')
    print('  zamknięte: nakrętka / koło, zaczep, wieko, korpus, mostek:', kol(NK, N), kol(NK, ZC), kol(NK, Wk), kol(NK, K), kol(NK, M), '| sworzeń / nakrętka (klej):', kol(SW, NK))
    trzyma = kol(obrot_wieka(ZC, 1.0), SW)
    print(f'  zamknięte, bez kręcenia: wieko podniesione o 1° — szczelina naciska na sworzeń: {trzyma} mm³ (> 0 = trzyma)')
    th0, dy0 = poza_wieka(PODNIES)
    N_k = obrot_kola(N, 360 * PODNIES / PS)
    piv = (NY_ + PIV_Y + dy0, PIV_Z + PODNIES)
    def przechyl(m, e): return m.translate([0, -piv[0], -piv[1]]).rotate([e, 0, 0]).translate([0, piv[0], piv[1]])   # tył w górę o e°
    e_max = math.degrees(math.asin(KIES_G / (NAK_R - PIV_Y))) - th0
    nr = NK.translate([0, 0, PODNIES]); sr = SW.translate([0, dy0, PODNIES])
    mp = max(kol(przechyl(nr, e), K + N_k + M) for e in np.arange(0, e_max + 0.01, 0.5))
    print(f'  zejście nakrętki: wieko {th0:.1f}°, nakrętka przechyla się przodem w dół do {e_max:.1f}° (ogranicznik) / piasta, korpus, mostek: {mp}')
    lid = Wk + Wo + ZC
    mo = max(kol(obrot_wieka(lid, th0 + a) + obrot_wieka(przechyl(nr + sr, e_max), a), K + N_k + M) for a in range(0, 106, 5))
    mo = max(mo, kol(obrot_wieka(lid, th0), K + N_k + M))
    print(f'  po zejściu: wieko {th0:.1f}° → {th0 + 105:.0f}° z wiszącą nakrętką / korpus, koło, mostek: {mo}')
    print('  okucia przodu i boków / korpus:', kol(OK, K), '| wystają ponad ścianę:', round(-OK.bounding_box()[1] - 1.3, 2), 'mm (bez nitów)')
    print('  kostki / korpus:', kol(kostki(), K), '| zamknięte wieko / korpus:', kol(Wk, K), '| okucia / wieko:', kol(Wo, Wk))
    # kółka ozdobne: zazębienie przy obrocie, kolizje z okuciami, nitami, korpusem i wiekiem
    def zaz(kola, pary):
        mx = 0.0
        for (i, j) in pary:
            zi, xi, yi = kola[i]; zj, xj, yj = kola[j]; th = math.degrees(math.atan2(yj - yi, xj - xi)); f = faza(zi, zj, th)
            gi, gj = kolo_zebate(zi, OZ_M, luz=0.1), kolo_zebate(zj, OZ_M, luz=0.1)
            for a in np.arange(0, 360 / zi + 0.1, 1.0):
                mx = max(mx, (gi.rotate(a).translate([xi, yi]) ^ gj.rotate(-a * zi / zj + f).translate([xj, yj])).area())
        return round(mx, 4)
    def obrysy(kola): return [kolo2d(OZ_M * z / 2 + OZ_M + 0.3, x, y) for (z, x, y) in kola]
    def nachodza(kola, pary):
        o = obrysy(kola); s = 0.0
        for i in range(len(o)):
            for j in range(i + 1, len(o)):
                if (i, j) not in pary and (j, i) not in pary: s += (o[i] ^ o[j]).area()
        return round(s, 3)
    nw = sum((kolo2d(1.6, x, y) for (x, y) in nity_wieka()), m3.CrossSection()); npz = sum((kolo2d(1.6, x, y) for (x, y) in nity_przod()), m3.CrossSection())
    ow, op = sum(obrysy(KOLA_WIEKO), m3.CrossSection()), sum(obrysy(KOLA_PRZOD), m3.CrossSection())
    print('  kółka ozdobne — zazębienie przy obrocie (mm²): wieko', zaz(KOLA_WIEKO, PARY_WIEKO), '| przód', zaz(KOLA_PRZOD, PARY_PRZOD),
          '| niezazębione nachodzą: wieko', nachodza(KOLA_WIEKO, PARY_WIEKO), 'przód', nachodza(KOLA_PRZOD, PARY_PRZOD))
    lg = kolo2d(LOGO_R + 0.3, LOGO_X, W / 2)
    print('  logo na wieczku / okucia, nity, kółka:', round((lg ^ (okucia_wieka() + nw + ow)).area(), 3), '| logo / wieko (złożone):', kol(logo_czesci()[0].translate([LOGO_X, W / 2, H + WT - WGL_OK]), Wk))
    print('  kółka / okucia i nity: wieko', round((ow ^ (okucia_wieka() + nw)).area(), 3), '| przód', round((op ^ (okucia_przod() + npz + prost2d(KX - RT - 1, KX + RT + 1, 0, H))).area(), 3),
          '| poza obrysem: wieko', round((ow - prost2d(0, L, 0, W)).area(), 3), 'przód', round((op - prost2d(0, L, 0, H)).area(), 3))
    KW, KP = kolka_wieka(), kolka_przodu()
    print('  kółka + osie / wieko, korpus:', kol(KW, Wk), kol(KW, K), '| przód / korpus:', kol(KP, K), '| osie przodu / kostki:', kol(KP, kostki()))
    PP = podpowiedz_na_miejscu()
    mo2 = max(kol(obrot_wieka(KW, th0 + a), K + KP) for a in range(0, 106, 5))
    print('  otwieranie wieka z kółkami i płytką / korpus:', mo2, '| płytka / wieko, korpus, kostki, zaczep:', kol(PP, Wk), kol(PP, K), kol(PP, kostki()), kol(PP, ZC),
          f'| nad kostkami zostaje {H - DNO - PL_T - 30.05:.2f} mm')
    wx, wy, wz = MAG_X0 - T, W - 2 * T - PRZ, H - DNO
    print(f'  WNĘTRZE komory baterii: {wx:.1f} × {wy:.1f} × {wz:.1f} mm ; 6 kostek luzem {BX:.0f} × {BY:.0f} × 30 na płytce {PL_T}')
    print(f'  luz: {(MAG_X0 - T - BX):.1f} mm wzdłuż, {(W - 2 * T - PRZ - BY):.1f} mm w poprzek, {H - DNO - PL_T - 30:.1f} mm nad kostkami; wolna objętość ok. {(wx * wy * wz - 6 * 27000) / 1000:.0f} cm³')
    bb = (K + Wk + Wo + OK).bounding_box(); print(f'  szkatułka: {bb[3] - bb[0]:.1f} × {bb[4] - bb[1]:.1f} × {bb[5] - bb[2]:.1f} mm')

    # ---------------- podgląd ----------------
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon as Pg
    BR, BR2, ZE, ZL, TLO = '#6e4526', '#8a5a30', '#3b3a38', '#c9a24a', '#120f0b'
    fig, axs = plt.subplots(2, 2, figsize=(15, 9.5), facecolor=TLO)
    from matplotlib.path import Path as MPath
    from matplotlib.patches import PathPatch
    def rys(ax, cs, **kw):   # jedna ścieżka z otworami (even-odd), żeby otwory były widać
        ps = [np.asarray(p) for p in cs.to_polygons() if len(p) > 2]
        if not ps: return
        v = np.concatenate([np.vstack([p, p[:1]]) for p in ps]); c = np.concatenate([[MPath.MOVETO] + [MPath.LINETO] * (len(p) - 1) + [MPath.CLOSEPOLY] for p in ps])
        kw.pop('closed', None); ax.add_patch(PathPatch(MPath(v, c), **kw))
    def osie(ax, t):
        ax.set_facecolor(TLO); ax.set_aspect('equal'); ax.axis('off'); ax.set_title(t, color=ZL, fontsize=10)
    ax = axs[0, 0]; osie(ax, 'przód: okucia, fałszywa dziurka, ruchome kółka (para + 1), zęby klucza w płycie')
    rys(ax, prost2d(0, L, 0, H), fc=BR, ec='none')
    rys(ax, deski(L, H), fc='#4a2e18', ec='none')
    rys(ax, sloje(L, H, 1), fc='#55351c', ec='none')
    rys(ax, prost2d(0, L, H, H + WT), fc=BR2, ec='none')
    rys(ax, okucia_przod(), fc=ZE, ec='#1c1b1a', lw=0.6)
    rys(ax, dziurka(*DZ), fc='#0b0908', ec='none')
    rys(ax, prost2d(KX - RT - 0.5, KX + RT + 0.5, Z_SZ, Z_SZ + SZ_H), fc='#0b0908', ec='none')
    rys(ax, KL.rotate([-90, 0, 0]).project() ^ prost2d(0, L, Z_SZ - 1, Z_SZ + KT + 1), fc=ZL, ec='#7a5c20', lw=0.5)
    for (x, z) in nity_przod(): ax.add_patch(plt.Circle((x, z), 1.3, fc='#5a5855', ec='#1c1b1a', lw=0.4))
    kp = [0.0] + katy_lancucha(KOLA_PRZOD[1:], [(a - 1, b - 1) for (a, b) in PARY_PRZOD], 0.0)
    for (z, x, y), a in zip(KOLA_PRZOD, kp):
        rys(ax, kolko_2d(z).rotate(a).translate([x, y]), fc='#c9a24a', ec='#6a4c14', lw=0.5); ax.add_patch(plt.Circle((x, y), OS_LEB[0], fc='#4a4846', ec='#1c1b1a', lw=0.4))
    ax.set_xlim(-5, L + 5); ax.set_ylim(-3, H + WT + 5)
    ax = axs[0, 1]; osie(ax, 'wieko z góry: logo, okucia, rozeta z18 + 3 zdejmowane kółka z magnesem (do suwaków klapki slotów)')
    rys(ax, prost2d(0, L, 0, W), fc=BR2, ec='none')
    rys(ax, deski(L, W), fc='#5a3820', ec='none')
    rys(ax, sloje(L, W, 5), fc='#6e4526', ec='none')
    rys(ax, okucia_wieka(), fc=ZE, ec='#1c1b1a', lw=0.6)
    for (x, y) in nity_wieka(): ax.add_patch(plt.Circle((x, y), 1.3, fc='#5a5855', ec='#1c1b1a', lw=0.4))
    lk, _, lz = logo_2d(LOGO_R); rys(ax, lk.translate([LOGO_X, W / 2]), fc='#c9a24a', ec='#6a4c14', lw=0.5); rys(ax, lz.translate([LOGO_X, W / 2]), fc='#f4f2ea', ec='none')
    for i, ((z, x, y), a) in enumerate(zip(KOLA_WIEKO, katy_lancucha(KOLA_WIEKO, PARY_WIEKO, 0.0))):
        if i in KOLA_MAG:                                                  # zdejmowane kółko z magnesem: pełne, gładkie (magnes od spodu)
            rys(ax, kolo_zebate(z, OZ_M, luz=0.1).rotate(a).translate([x, y]), fc='#d8b15a', ec='#6a4c14', lw=0.5)
            continue
        rys(ax, kolko_2d(z).rotate(a).translate([x, y]), fc='#c9a24a', ec='#6a4c14', lw=0.5); ax.add_patch(plt.Circle((x, y), OS_LEB[0], fc='#4a4846', ec='#1c1b1a', lw=0.4))
    ax.set_xlim(-5, L + 5); ax.set_ylim(-5, W + 10)
    ax = axs[1, 0]; osie(ax, 'w środku (bez wieka i mostka): 6 kostek, klucz z logo na osi, koło z piastą, zaczep')
    rys(ax, K.slice(Z_SZ + 2.5), fc=BR, ec='#3a2412', lw=0.4)
    rys(ax, kostki().slice(DNO + 10), fc='#7fd1ff', ec='none', alpha=0.7)
    rys(ax, OK.slice(20), fc=ZE, ec='none')
    rys(ax, KL.slice(Z_SZ + 2.5), fc=ZL, ec='#7a5c20', lw=0.5)
    rys(ax, logo_2d(LOGO_KL_R)[2].translate([KX, KY]), fc='#f4f2ea', ec='none')
    rys(ax, N.slice(Z_SZ + 2.5), fc='#d8b15a', ec='#7a5c20', lw=0.5)
    rys(ax, ZC.slice(ZAC_Z0 + 2), fc=ZE, ec='#888', lw=0.5)
    rys(ax, nakretka().slice(ZAC_Z0 + 2), fc='#b9b6ae', ec='#666', lw=0.5)
    ax.plot([KX, KX], [-3, KY], color='#f4f2ea', lw=1, ls='--')
    BI = '#f4f2ea'
    ax.text(T + 1, -6, f'wnętrze {MAG_X0 - T:.0f} × {W - 2 * T - PRZ:.1f} × {H - DNO:.1f} mm — 6 kostek luzem (przednia ścianka pogrubiona), pod nimi płytka z podpowiedzią', color=BI, fontsize=8)
    ax.set_xlim(-5, L + 5); ax.set_ylim(-10, W + 6)
    ax = axs[1, 1]; osie(ax, 'przekrój bokiem (przód z lewej): klucz na osi z magnesem, koło z piastą, zaczep wieka w gwincie')
    cut = lambda m: m.rotate([0, 0, 90]).rotate([-90, 0, 0]).slice(-KX).mirror([1, 0])
    for m, c in ((K, BR), (Wk, BR2), (Wo, ZE), (M, '#5a381c'), (N, '#d8b15a'), (ZC, '#9a9894'), (KL, ZL)):
        try: rys(ax, cut(m), fc=c, ec='#2a1a0c', lw=0.3)
        except Exception: pass
    ax.set_xlim(-8, ZAW_Y + 6); ax.set_ylim(-3, H + WT + 6)
    fig.suptitle('szkatułka z 6 bateriami „zagubiona w czasie”: koło-klucz z szufladki w szczelinę → ok. 2 obroty → wieko samo się unosi i puszcza',
                 color=ZL, fontsize=11)
    plt.tight_layout(); fig.savefig(os.path.join(tu, 'podglad', 'szkatulka.png'), dpi=75, facecolor=TLO); plt.close(fig)
    fig, ax = plt.subplots(figsize=(8.6, 5.9), facecolor=TLO); osie(ax, 'płytka pod kostkami (spód, tak ją widać po odwróceniu): klapka slotów z 3 torami, przy każdym faza suwaka')
    rys(ax, prost2d(0, PL_W, 0, PL_H), fc='#3a2a1a', ec='none'); rys(ax, podpowiedz_2d(), fc='#d9c48a', ec='none')
    ax.set_xlim(-2, PL_W + 2); ax.set_ylim(-2, PL_H + 2)
    plt.tight_layout(); fig.savefig(os.path.join(tu, 'podglad', 'szkatulka_podpowiedz.png'), dpi=90, facecolor=TLO); plt.close(fig)
    print('ok')
