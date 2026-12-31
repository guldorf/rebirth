# REBIRTH — klapka slotów na baterie (segment 1) z zamkiem na 3 suwaki i pokrętłem (autor 2026-12-13).
# Autor: na środku klapki pokrętło; gdy 3 suwaki stoją na dobrych fazach Księżyca, obrót pokrętła chowa 2 rygle — po jednym
# na DŁUGICH bokach klapki (autor: najpierw krótkie, potem długie — łatwiej) — i klapkę można zdjąć (za pokrętło).
# Segment wolno pogrubić, jeśli trzeba.
# Kombinacja z płytki w szkatułce (KSIEZYC w szkatulka.py): sierp · garbaty przed pełnią · pierwsza kwadra; tory bez numerów.
#
# Od 2026-12-23 (autor: „przerób”): segment 1 ma PEŁNY spód (dno 7,5 mm jak w próbce slotu), więc klapka jest cieńsza: 5,6 mm (było 8,6); od 2026-12-24 6,0 mm (grubsze zaczepy).
#
# Budowa (klapka 83,4 × 279,4 × 6,0, cała w sobie):
#   - obudowa: dno 1,0 + ścianki 2; w długich ściankach okienka na rygle; 4 słupki na wkręty M2 w narożnikach; listwy prowadzące
#   - warstwa rygli (2,4): płyta N (połowa klapki z torami) i płyta S przesuwają się W POPRZEK o 6 mm, w przeciwne strony;
#     płyta N ma rygiel w lewym długim boku, płyta S w prawym (wchodzą 4 mm w ramkę segmentu). Płyta N ma 3 kanały bramek:
#     okrągła piasta suwaka (z magnesem w środku — dlatego klapka może być cienka) jeździ w kanale wzdłuż klapki, a tylko przy
#     dobrej fazie ma odnogę w poprzek — płyta ruszy się, gdy WSZYSTKIE 3 piasty stoją w odnogach.
#   - nad nią tarcza z 2 czopami (r 6) w poprzecznych wycięciach języczków rygli (jarzmo): obrót pokrętła o 60° w prawo
#     chowa oba rygle naraz; w lewo i dalej w prawo pokrętło samo się zatrzymuje (rygiel opiera się o ściankę).
#   - 3 suwaki w torach wzdłuż klapki (połowa N, jak rzędy na płytce), w każdym magnes jak w totemach Ø9,9 × 2,9 wkładany od
#     spodu piasty; gracze ciągną je po wierzchu 3 kółkami z magnesem z wieczka szkatułki. 7 pozycji co 15 mm = 7 faz.
#   - pokrywa z wypełnieniem (tory suwaków, gniazdo tarczy), na wierzchu fazy Księżyca przy każdym torze i strzałka obrotu
#     (znaki zlicowane w drugim kolorze). Od 2026-12-24 (autor: „tak, na spód”) przykręcona 4 wkrętami M2 × 5
#     stożkowymi OD SPODU obudowy — wierzch bez otworów, do wkrętów jest dostęp dopiero po wyjęciu klapki.
#   - pokrętło Ø28 × 6 z podcięciem pod palce. Od 2026-12-29 (autor: trójkąt za słaby, pokrętło przekręcało się w miejscu) tarcza ma czop
#     Ø16, który wchodzi 4 mm w pokrętło jako sześciokąt z jednym ściętym rogiem; od spodu ściąga je piąty wkręt M2 × 8.
# 2026-12-25: UKŁAD OD NOWA (autor, rysunek: tory w pasie przy brzegu, z dala od złączy pogo — ich magnesy trzymałyby środkowy
#   suwak, a piny wystają ok. 1 mm): 3 tory JEDEN ZA DRUGIM wzdłuż jednego długiego boku (x = KX), po 7 faz co 10 mm. Płyta N idzie
#   przez całą klapkę: 2 zaczepy 40 mm w boku bez torów, a jej krawędź to „grzebień” — opiera się o piasty suwaków, wcięcie ma tylko
#   przy dobrej fazie. Płyta S ma 1 zaczep 20 mm, wychodzi w boku z torami między torem 1 i 2. Nad każdym złączem pogo otwór w dnie
#   obudowy i okno albo rowek 0,6 w płytach (na piny 1,6 mm wolnego). Klapka wchodzi w segment torami na stronę korytarza przewodów, dalej od zawiasu 1|5.
# Segment 1 = tacka segment1_zewn (z zawiasami, pełny spód 1 mm ze ścieżkami) i wierzch z 2 skręconych części: segment1_dno i segment1_ramka
#   (dno ze slotami + ramka klapki, razem 13,5 mm od spodu), skręcone 4 wkrętami M2 × 8 w krótkich końcach.
#
# Części (cad/stl/sloty/): klapka_obudowa, klapka_rygiel_n (z bramkami — inny dla innej kombinacji), klapka_rygiel_s,
#   klapka_tarcza, klapka_pokretlo, klapka_suwak (×3), klapka_wierzch + klapka_wierzch_znaki (wierzchem do stołu, 2 kolory
#   jako 1 obiekt), segment1_dno_baza + segment1_dno_sciezki (1 obiekt, licem do stołu), segment1_ramka (górą do stołu), segment1_zewn_baza + segment1_zewn_sciezki (1 obiekt, spodem do stołu).
# Uruchom: python cad/klapka_slotow.py [folder]  + podgląd cad/podglad/klapka_slotow.png
import os, sys, math
import numpy as np, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bateria import zapisz, raport

KSIEZYC = (2, 5, 3)                      # jak na płytce w szkatułce: rząd górny, środkowy, dolny = tor lewy, środkowy, prawy (0 nów … 6 pełnia)
# Autor 2026-12-24: „zrób segment 1 głębszy, grubszy, aby zaczepy były grubsze”, „powiększ co się da, aby zostało 5 mm luzu dla wieży”:
# klapka 6,0 mm (więcej nie: do wieży zostaje 5 mm), a sam zaczep (język rygla) sięga też przez dno klapki i jest dłuższy i szerszy.
RYG_T = 2.4                              # grubość płyt rygli (było 2,0)
# Autor 2026-12-31: „delikatnie cieńsze, bo ciężko chodzą, i zwęż narożniki, aby lepiej wchodziły”: płyty o 0,2 niższe od góry (okienka w obudowie
#   są drukowane mostem i trochę zwisają), zaczep o 0,2 wyższy od spodu, czoło ścięte. Reszta części (obudowa, wierzch, ramka) bez zmian.
RYG_LUZ = 0.2                            # o tyle wierzch płyt rygli jest niżej niż A1
ZAC_Z0 = 0.35                            # zaczep: spód (nad dnem segmentu) — grubość 2,85 (do 2026-12-31: 0,15 i 3,25)
ZAC_NAR, ZAC_G, ZAC_D = 2.5, 0.8, (1.6, 0.8)   # ścięcie czoła: narożniki w planie 45°, krawędź od wierzchu 45° (leży na stole), od spodu (długość, wysokość)
ZACZEPY = [(-1, 75.0, 20.0), (-1, -75.0, 20.0), (1, -47.0, 10.0)]   # bok (−1 = bez torów, płyta N; +1 = z torami, płyta S), środek y, pół szerokości
FX, FY, FT = 83.4 / 2, 279.4 / 2, 3.6 + RYG_T    # połowa szerokości, połowa długości, grubość klapki (6,0; było 5,6)
SK, SC = 1.0, 2.0                        # dno, ścianka obudowy
IX, IY = FX - SC, FY - SC                # wnętrze ±39,7 × ±137,7
A0, A1 = SK, SK + RYG_T                    # warstwa rygli
AR = A1 - RYG_LUZ                          # wierzch płyt i zaczepów
B0, C0 = A1 + 0.2, FT - 1.0                   # spód wypełnienia pokrywy / spód płyty pokrywy (wierzch FT)
SUW0, SUW1 = A1 + 0.1, FT - 1.2               # górna część suwaka (w torze pokrywy, 0,2 pod nią); piasta niżej, do dna obudowy
PIA_R, PIA_L = 5.75, 0.4                 # piasta z magnesem w warstwie rygli i jej luz w kanale
POK_R, POK_H = 14.0, 5.9                 # pokrętło Ø28 × 6 (autor 2026-12-24: „jak jest więcej luzu, możesz powiększyć pokrętło”; było Ø22 × 3)
POK_PROFIL = [(0, 0), (12.0, 0), (12.0, 0.8), (14.0, 2.8), (14.0, 4.5), (12.5, 5.9), (0, 5.9)]   # (r, z): podcięcie pod palce, faza u góry
SKOK = 6.0                               # ruch rygli
WYS_R = 4.0                              # rygiel wystaje poza klapkę w ramkę (było 3,0; schowany kończy się równo ze ścianką — da się włożyć)
RC, KAT = 6.0, 120.0                     # promień czopów tarczy; czop 1 zamknięte 120°, otwarte 60° (obrót 60° w prawo)
KX, TOR_Y, FAZA = 30.5, (-94.0, 0.0, 94.0), 10.0   # tory: wspólne x, środki y (lewy, środkowy, prawy), odstęp faz (było 15)
TOR_L = 3 * FAZA + 6.3                   # pół długości toru
def poz(i, k): return KX, TOR_Y[i] + (k - 3) * FAZA   # suwak i na fazie k (nów … pełnia)
GX = KX - PIA_R - PIA_L                  # krawędź grzebienia płyty N
POGO_Y = [38.0 * k for k in range(-3, 4)]  # złącza pod klapką (x = 0), otwory na piny: zarys pod 45°
POGO_OTW, POGO_ROW = (10.0, 4.6), 0.6    # otwór w dnie obudowy, głębokość rowka w płytach
KW = 7.6                                 # pół szerokości toru (autor 2026-12-19: zatrzaski — tor szerszy pod ramiona suwaka)
ZAB_Y, ZAB_G, RAM_G = 1.5, {1: 0.5, 2: 0.62}, {1: 1.1, 2: 1.2}      # klin ramienia: środek y od środka suwaka, głębokość w ściance toru, grubość ramienia (wersja 1 i 2)
WYC_R = 0.75                             # wycięcie w ściance toru przy każdej fazie (środek na ściance)
SLUP = [(sx * 32.0, sy * 134.5) for sx in (-1, 1) for sy in (-1, 1)]
WS_LEB, WS_D = 4.0, 2.2                   # łeb stożkowy (90°) i przelot w dnie obudowy
WS_Z, WS_G = 1.8, FT - 0.5                    # góra słupka obudowy / koniec otworu pod gwint w pokrywie (do lica zostaje 0,5)
SEGN = 96


def prost(x0, x1, y0, y1): return m3.CrossSection.square([x1 - x0, y1 - y0]).translate([x0, y0])
def kolo(r, x=0.0, y=0.0, n=SEGN): return m3.CrossSection.circle(r, n).translate([x, y])
def stadion(x0, y0, x1, y1, r):
    d = math.hypot(x1 - x0, y1 - y0)
    s = prost(0, d, -r, r).rotate(math.degrees(math.atan2(y1 - y0, x1 - x0))).translate([x0, y0]) if d > 0 else m3.CrossSection()
    return s + kolo(r, x0, y0, 32) + kolo(r, x1, y1, 32)
def ext(cs, z0, z1): return cs.extrude(z1 - z0).translate([0, 0, z0])
def kol(a, b): return (a ^ b).volume()


# ---------------- rygle ----------------
def _jezyczek():
    xc = RC * math.cos(math.radians(KAT))
    return prost(xc - 3.7, xc + 3.7, 2.3, 16.5), stadion(xc, 3.5 + 1.7, xc, 7.7 - 1.7, 1.7)   # języczek do tarczy, jarzmo (czop Ø3 jeździ w y 5,2…6)


def rygiel_n_2d(bramki=True):
    """płyta N w położeniu ZAMKNIĘTYM (zaczepy wysunięte w lewo, −x); otwiera się w +x"""
    j, wyc = _jezyczek()
    s = prost(-IX + 0.3, GX, 16.0, IY - 0.3) + prost(-IX + 0.3, GX, -IY + 0.3, -59.4) + prost(-IX + 0.3, -16.4, -59.5, 16.1)
    s += prost(10.6, GX, -34.7, 16.1) + prost(-6.7, GX, 8.3, 16.1) + j - wyc         # pas przy torze środkowym
    for sy in (-1, 1): s -= prost(-IX - 1, -28.5, *sorted((sy * 131.0, sy * (IY + 1)))) + prost(22.5, IX + 1, *sorted((sy * 131.0, sy * (IY + 1))))   # słupki wkrętów
    for y in POGO_Y:
        if abs(y) > 1 and abs(y + 38) > 1: s -= prost(-5.5 - SKOK, 5.5, y - 5.5, y + 5.5)   # okna na piny pogo
    if bramki:
        for i, k in enumerate(KSIEZYC):
            x, y = poz(i, k); s -= stadion(x, y, x - SKOK - 0.6, y, PIA_R + PIA_L)      # wcięcie przy dobrej fazie
    return s


def rygiel_s_2d():
    """płyta S zamknięta (zaczep w prawo, +x, między torem 1 i 2); otwiera się w −x"""
    j, wyc = _jezyczek(); (_, y, w) = ZACZEPY[2]
    return j.rotate(180) + prost(-4.0, 10.0, y - w, -16.0) + prost(-4.0, IX - 0.3, y - w, y + w) - wyc.rotate(180)


def rygle(dn=0.0, ds=0.0):
    """dn, ds = ile płyty się cofnęły (N w +x, S w −x)"""
    def klocek(y, w):                                                                        # cały zaczep jednym klockiem (żeby bryła była szczelna)
        a, b, q = -FX - WYS_R, -IX + 1.7, ZAC_NAR
        plan = m3.CrossSection([[(a, y - w + q), (a + q, y - w), (b, y - w), (b, y + w), (a + q, y + w), (a, y + w - q)]], m3.FillRule.NonZero)
        bok = [(a, ZAC_Z0 + ZAC_D[1]), (a + ZAC_D[0], ZAC_Z0), (b, ZAC_Z0), (b, AR), (a + ZAC_G, AR), (a, AR - ZAC_G)]          # (x, z)
        return ext(plan, ZAC_Z0, AR) ^ m3.CrossSection([bok], m3.FillRule.NonZero).extrude(2 * w + 2).rotate([90, 0, 0]).translate([0, y + w + 1, 0])
    n = ext(rygiel_n_2d(), A0, AR) + sum((klocek(y, w) for sx, y, w in ZACZEPY if sx < 0), m3.Manifold())
    s = ext(rygiel_s_2d(), A0, AR) + sum((klocek(-y, w).rotate([0, 0, 180]) for sx, y, w in ZACZEPY if sx > 0), m3.Manifold())
    n -= ext(prost(-5.5 - SKOK, 5.5, -5.5, 5.5), A0 - 1, A0 + POGO_ROW)                      # rowki na piny od spodu
    s -= ext(prost(-5.5, 5.5 + SKOK, -5.5, 5.5) + prost(-5.5, 5.5 + SKOK, -43.5, -32.5), A0 - 1, A0 + POGO_ROW)
    return n.translate([dn, 0, 0]), s.translate([-ds, 0, 0])


def pogo_piny(h=1.5):
    """miejsce, w którym mogą być piny (do kontroli): zarys pod 45° nad każdym złączem, h nad dnem segmentu"""
    return sum((ext(_BK.stadion(8.0, 2.6).rotate(45).translate([0, y]), 0, h) for y in POGO_Y), m3.Manifold())


# ---------------- obudowa, tarcza, pokrętło, suwaki, pokrywa ----------------
def obudowa():
    o = ext(prost(-FX, FX, -FY, FY), 0, C0) - ext(prost(-IX, IX, -IY, IY), SK, C0 + 1)
    for sx, y, w_ in ZACZEPY:
        for x1, z1 in ((-IX + 1, A1 + 0.2), (-IX + 1.7 + SKOK + 0.4, SK + 0.01)):                 # okienka na zaczepy: przez ściankę i w dnie na drogę zaczepu
            w = ext(prost(-FX - 1, x1, -sx * y - w_ - 0.4, -sx * y + w_ + 0.4), -1, z1); o -= w if sx < 0 else w.rotate([0, 0, 180])
    o += ext(prost(-4.0, 22.0, -59.0, -57.4) + prost(11.2, 16.5, -36.6, -35.1), SK - 0.01, A1)   # listwy prowadzące płytę S (N prowadzą końce obudowy)
    for y in POGO_Y: o -= ext(_BK.stadion(*POGO_OTW).rotate(45).translate([0, y]), -1, SK + 0.01)   # otwory na piny pogo
    for (x, y) in SLUP:                                                     # niskie słupki: z dołu stożek pod łeb i przelot
        o += ext(kolo(3.0, x, y, 48), SK - 0.01, WS_Z)
        o -= ext(kolo(WS_D / 2, x, y, 32), -1, WS_Z + 1) + m3.Manifold.cylinder((WS_LEB - WS_D) / 2 + 0.01, WS_LEB / 2 + 0.01, WS_D / 2, 48).translate([x, y, -0.01])
    return o


def tarcza(kat, zeberka=True):
    """kat = położenie czopu 1 (30 zamknięte, −30 otwarte); obraca się cała z pokrętłem"""
    return tarcza0(zeberka).rotate([0, 0, kat - KAT])


# Połączenie tarcza–pokrętło OD NOWA (autor 2026-12-29: „pokrętło za luźno chodzi, przekręca się w miejscu, ten trójkąt w środku jest za
# słaby”). Trójkąt Ø6,4 trzymał na wysokości 0,4 mm. Teraz tarcza ma gruby czop Ø16, który przechodzi przez pokrywę i wchodzi 4 mm w głąb
# pokrętła jako SZEŚCIOKĄT z jednym ściętym rogiem (pasuje jednym sposobem). 10 cienkich żeberek przy rogach zgniata się przy wciskaniu i kasuje luz.
# Środkiem pokrętła idzie słupek z gwintem: ten sam wkręt M2 stożkowy od spodu ściąga całość. Otwór w pokrywie Ø17 zamiast Ø6,8.
OTW_R = 8.5                              # otwór w pokrywie (przykrywa go pokrętło, u spodu Ø24)
CZ_R, CZ_LUZ, CZ_ZEB = 8.0, 0.12, 0.2   # czop: promień (rogi sześciokąta), luz na stronę w pokrętle, wysokość żeberek
CZ_Z1, CZ_Z2, CZ_Z = 6.1, 7.2, 10.4      # do CZ_Z1 okrągły, do CZ_Z2 przechodzi w sześciokąt (druk bez podpór), koniec czopa = dno gniazda
TAR_Z = SUW1 - 0.2                       # wierzch kołnierza tarczy Ø19 (pod pokrywą)
SLP_R, SLP_L, SLP_Z0, SLP_Z1 = 2.6, 0.2, 4.0, 5.55   # słupek pokrętła: promień, luz, stożkowy koniec od–do
PIAS_R, PIAS_Z = 2.05, 2.5               # piasta w dół: promień, spód = łeb wkrętu (piny pogo sięgają z 1,5)
WT_R, WT_D = 1.85, 1.1                   # gniazdo łba stożkowego: promień u dołu, promień przelotu


def szesciokat(luz=0.0):                 # róg przy 0° ścięty
    s = m3.CrossSection([[(CZ_R * math.cos(math.radians(k)), CZ_R * math.sin(math.radians(k))) for k in range(0, 360, 60)]])
    return ((s ^ kolo(CZ_R - 0.25)) ^ prost(-9, CZ_R - 1.3, -9, 9)).offset(luz, m3.JoinType.Miter)


def czop(luz=0.0, z0=0.0, z1=CZ_Z):      # koło Ø16 → sześciokąt
    m = ext(kolo(CZ_R + luz), min(z0, CZ_Z1), CZ_Z1) + ext(szesciokat(luz), CZ_Z2 - 0.001, z1)
    return m + m3.Manifold.batch_hull([ext(kolo(CZ_R + luz), CZ_Z1 - 0.001, CZ_Z1), ext(szesciokat(luz), CZ_Z2 - 0.001, CZ_Z2)])


def slupek(luz=0.0, z1=CZ_Z + 0.01):     # środek pokrętła (luz > 0: otwór na niego w tarczy), koniec stożkowy
    r = SLP_R + luz
    return ext(kolo(r, n=64), SLP_Z1, z1) + m3.Manifold.cylinder(SLP_Z1 - SLP_Z0, 1.05 + luz, r, 64).translate([0, 0, SLP_Z0 + (0 if luz else 0.25)])


def tarcza0(zeberka=True):
    d = ext(kolo(9.5), B0, TAR_Z) + czop(z0=B0) + ext(kolo(PIAS_R, n=64), PIAS_Z, B0 + 0.01)
    d += m3.Manifold.cylinder(0.5, CZ_R + 0.4, CZ_R - 0.1, SEGN).translate([0, 0, TAR_Z - 0.01])   # skos pod kołnierzem (druk czopem w dół)
    if zeberka:
        ap = CZ_R * math.cos(math.pi / 6)
        for k in range(6):
            for y in (-2.6, 2.6):                                            # przy rogach, bo tam trzymają przed obrotem (poza ściętym rogiem)
                if (k, y) not in ((0, -2.6), (5, 2.6)): d += m3.Manifold.batch_hull([ext(prost(ap - 0.3, ap + e, y - 0.3, y + 0.3), q, q + 0.01) for q, e in ((CZ_Z2 + 0.2, CZ_ZEB), (CZ_Z - 0.9, CZ_ZEB), (CZ_Z - 0.3, -0.05))]).rotate([0, 0, 30 + 60 * k])
    d -= slupek(SLP_L, CZ_Z + 1) + ext(kolo(WT_D, n=32), PIAS_Z - 1, SLP_Z1)
    d -= m3.Manifold.cylinder(WT_R - WT_D, WT_R, WT_D, 48).translate([0, 0, PIAS_Z]) + ext(kolo(WT_R, n=48), PIAS_Z - 1, PIAS_Z + 0.001)
    d -= ext(kolo(20) - szesciokat(-0.35), CZ_Z - 0.3, CZ_Z + 1)                                      # stopień na 1. warstwę (ta strona leży na stole)
    for a in (KAT, KAT + 180):
        d += ext(kolo(1.5, RC * math.cos(math.radians(a)), RC * math.sin(math.radians(a)), 32), SK + 0.2, B0 + 0.01)
    return d


def szablon():
    """pomoc do przeróbki już wydrukowanej pokrywy: kołek w stary otwór Ø6,8, krążek Ø17 do odrysowania nowego otworu"""
    return ext(kolo(OTW_R), 0, 1.6) + ext(kolo(3.2, n=64), 1.59, 3.4) + m3.Manifold.cylinder(0.5, 3.2, 2.8, 64).translate([0, 0, 3.39])


def wkret_tarczy(l=8.0):                 # M2 stożkowy (rdzeń Ø1,6), łeb równo ze spodem piasty
    return m3.Manifold.cylinder(1.0, 1.8, 0.8, 32).translate([0, 0, PIAS_Z]) + ext(kolo(0.8, n=24), PIAS_Z, PIAS_Z + l)


def pok_rowki():
    return sum((kolo(1.3, (POK_R + 0.4) * math.cos(i * math.pi / 10), (POK_R + 0.4) * math.sin(i * math.pi / 10), 24) for i in range(20)), m3.CrossSection())


def pokretlo(kat=KAT):
    p = m3.CrossSection([POK_PROFIL], m3.FillRule.NonZero).revolve(SEGN).translate([0, 0, FT + 0.2]) - ext(pok_rowki(), FT, FT + POK_H + 1)
    p -= ext(stadion(3.0, 0, 10.5, 0, 1.0), FT + POK_H - 0.6, FT + POK_H + 1)   # wskaźnik (rowek)
    p -= czop(CZ_LUZ, z0=0) - slupek()                                    # gniazdo na czop tarczy (dno siada na czopie), w środku słupek z gwintem
    for i in range(3): p -= ext(kolo(CZ_R + CZ_LUZ + 0.1 * (i + 1)), 0, FT + 0.2 + 0.3 - 0.1 * i)   # fazka wejścia
    p += slupek() - ext(prost(-9, 9, -9, 9), CZ_Z + 0.005, 20)
    p -= ext(kolo(0.85, n=24), PIAS_Z, PIAS_Z + 8.2)                      # pod wkręt M2 × 8 stożkowy od spodu tarczy
    return p.rotate([0, 0, kat - KAT])


def suwak(x, y, zab=True, w=1):
    """zatrzaski (autor 2026-12-19; mocniejsze 2026-12-27: „bardziej klikały, są za luźne”): po bokach sprężyste ramiona 1,1 / 1,2 mm (było 1,0; przy −y
    złączone z korpusem) z klinem, który wypełnia wycięcie w ściance toru, więc suwak nie ma luzu na fazie. Klin wchodzi ZAB_G[w]
    (było 0,4, okrągły, z luzem 0,2 w każdą stronę). w = 1 mocniejszy, 2 najmocniejszy; tyle rowków na końcu suwaka. Pokrywa bez zmian."""
    s = ext(prost(-5.75, 5.75, -6, 0.3) + prost(-5.5, 5.5, 0.2, 1.0) + prost(-5.42, 5.42, 0.9, 6), SUW0, SUW1) + ext(kolo(PIA_R), SK + 0.1, SUW0 + 0.01)   # od y = 0,3 węższy: miejsce na ugięcie
    s -= ext(kolo(5.05), SK - 1, SUW1 - 0.3)                            # magnes od spodu, nad nim 0,3
    for xr in ((0.0,) if w == 1 else (-1.2, 1.2)): s -= ext(kolo(0.5, xr, 6.0, 16), SUW0 - 0.01, SUW1 + 1)   # znak wersji
    for sx in (-1, 1):
        ram = prost(*sorted((sx * (7.4 - RAM_G[w]), sx * 7.4)), -6.0, 2.45) + prost(*sorted((sx * 5.6, sx * 7.4)), -6.0, -5.0)
        if zab:
            g, b, c = ZAB_G[w], 0.74, 0.18                              # klin: głębokość, pół szerokości przy ściance, pół szerokości ściętego czubka
            kl = [(7.3, -b), (KW, -b), (KW + g, -c), (KW + g, c), (KW, b), (7.3, b)]
            ram += m3.CrossSection([[(sx * a, ZAB_Y + q) for a, q in (kl if sx > 0 else kl[::-1])]])
        s += ext(ram, SUW0, SUW1)
    return s.translate([x, y, 0])


def kanaly_2d(): return [prost(KX - KW, KX + KW, y - TOR_L, y + TOR_L) for y in TOR_Y]


def wyciecia_2d():
    return [kolo(WYC_R, KX + sx * KW, poz(i, k)[1] + ZAB_Y, 24) for i in range(3) for sx in (-1, 1) for k in range(7)]


def faza_2d(k, r, lw=0.6):
    o = kolo(r, n=48) - kolo(r - lw, n=48); fr = k / 6.0
    if fr <= 0: return o
    pol = kolo(r, n=48) ^ prost(0, r + 1, -r - 1, r + 1)
    el = lambda rx: m3.CrossSection.circle(1.0, 48).scale([max(rx, 0.01), r])
    return o + (pol - el(r * (1 - 2 * fr)) if fr < 0.5 else pol + el(r * (2 * fr - 1)))


# ---------- muszla ślimaka na wierzchu klapki (autor 2026-12-23) = podpowiedź Fibonacciego do kroku „tabliczki” ----------
# Na pustej połowie za pokrętłem, w kolorze faz Księżyca (ta sama wkładka klapka_wierzch_znaki). Komory rosną; bez cyfr —
# regułę („suma dwóch poprzednich”) podaje transmisja po totemach. (Krótko była na spodzie klapki i na spodzie Sowy.)
MUSZLA_R, MUSZLA_X, MUSZLA_Y = 33.0, -13.0, -77.0     # 2026-12-25 mniejsza (było 54): obok faz przy brzegu
def muszla_2d():
    obr, wz = 2.75, 2.75                         # liczba zwojów, ile razy promień rośnie na zwój
    r = lambda o: MUSZLA_R * wz ** (o - obr)
    p = lambda o, q=1.0: (q * r(o) * math.cos(2 * math.pi * o), q * r(o) * math.sin(2 * math.pi * o))
    s = m3.CrossSection()
    def lin(pts, w0, w1):
        nonlocal s
        for i in range(len(pts) - 1): s += stadion(*pts[i], *pts[i + 1], (w0 + (w1 - w0) * i / len(pts)) / 2)
    lin([p(o) for o in np.linspace(0.25, obr, 260)], 0.8, 1.7)                          # zewnętrzna krawędź muszli
    o = obr - 0.02                                                                         # ujście: łuk do poprzedniego zwoju
    def przegroda(o, w):
        a, b = np.array(p(o)), np.array(p(o - 1)); d = b - a; n = np.array([-d[1], d[0]])
        lin([tuple(a + d * u + n * 0.30 * math.sin(math.pi * u)) for u in np.linspace(0, 1, 16)], w, w * 0.8)
    przegroda(o, 1.7)
    k = 1.26
    while k < obr - 0.32: przegroda(k, 0.8 + 0.5 * (k - 1.26)); k += 0.083
    b = s.bounds(); return s.translate([-(b[0] + b[2]) / 2, -(b[1] + b[3]) / 2])


# Słonecznik po drugiej stronie pokrętła (autor 2026-12-25: „dodaj słonecznik po drugiej stronie, bo goło”) — też z Fibonacciego:
# 21 płatków i 55 ziaren ułożonych co złoty kąt (spirale jak w prawdziwym).
SLON_R, SLON_X, SLON_Y = 25.5, -13.0, 77.0
def slonecznik_2d():
    s = m3.CrossSection(); zk = math.pi * (3 - math.sqrt(5))
    for n in range(55):                                                      # ziarna Ø1,3 … Ø1,9
        r = 11.9 * math.sqrt((n + 0.5) / 55); s += kolo(0.65 + 0.3 * r / 11.9, r * math.cos(n * zk), r * math.sin(n * zk), 20)
    s += kolo(14.3, n=96) - kolo(13.4, n=96)
    a, b, w = 13.9, SLON_R, 2.55                                             # płatek: od, do, pół szerokości
    pl = [(a + (b - a) * t, w * math.sin(math.pi * t ** 0.8) ** 0.75 + 0.55 * (1 - t)) for t in np.linspace(0, 1, 24)]
    p = m3.CrossSection([pl[::-1] + [(x, -y) for x, y in pl]], m3.FillRule.NonZero)
    p = p - p.offset(-0.85, m3.JoinType.Round) + stadion(a + 2.4, 0, a + 5.9, 0, 0.35)   # obrys + żyłka
    for k in range(21): s += p.rotate(360.0 * k / 21)
    return s.offset(0.26, m3.JoinType.Round).offset(-0.26, m3.JoinType.Round)   # bez szpar cieńszych niż 0,5


def znaki_2d():
    s = m3.CrossSection()
    for i in range(3):
        s += stadion(KX, poz(i, 0)[1] - 3, KX, poz(i, 6)[1] + 3, 0.35)     # linia toru
        for k in range(7):
            x, y = poz(i, k)
            s += stadion(x - 1.2, y, x + 1.2, y, 0.35)                     # kreska pozycji
            s += faza_2d(k, 3.0).rotate(90).translate([x - 11.0, y])       # faza obok toru; klapka czytana długim bokiem poziomo, od nowiu (lewo) do pełni
    ra, rb = 17.0, 18.2                                                    # strzałka obrotu w prawo (60°)
    luk = m3.CrossSection([[(rb * math.cos(math.radians(a)), rb * math.sin(math.radians(a))) for a in np.linspace(120, 50, 30)]
                           + [(ra * math.cos(math.radians(a)), ra * math.sin(math.radians(a))) for a in np.linspace(50, 120, 30)]], m3.FillRule.NonZero)
    t = math.radians(50); c, sn = math.cos(t), math.sin(t)
    grot = m3.CrossSection([[(15.4 * c, 15.4 * sn), (19.8 * c, 19.8 * sn), (17.6 * math.cos(t - 0.17), 17.6 * math.sin(t - 0.17))]], m3.FillRule.NonZero)
    s += luk + grot + luk.rotate(180) + grot.rotate(180)
    return s + muszla_2d().translate([MUSZLA_X, MUSZLA_Y]) + slonecznik_2d().rotate(90).translate([SLON_X, SLON_Y])


def pokrywa():
    w = ext(prost(-FX, FX, -FY, FY), C0, FT) + ext(prost(-IX + 0.2, IX - 0.2, -IY + 0.2, IY - 0.2), B0, C0 + 0.01)
    for c in kanaly_2d() + wyciecia_2d(): w -= ext(c, B0 - 1, C0)
    w -= ext(kolo(9.75), B0 - 1, C0) + ext(kolo(OTW_R), B0 - 1, FT + 1)
    for i in range(11):                                                      # odciążenie obok torów (żebra 2 mm)
        for x0, x1 in ((-37.5, -9.0), (-7.0, 20.8)):
            p = prost(x0, x1, -127.7 + i * 23.4, -127.7 + i * 23.4 + 21.4)
            if (p ^ kolo(12.0)).area() < 0.01: w -= ext(p, B0 - 1, C0 - 0.01)
    for (x, y) in SLUP: w += ext(kolo(3.0, x, y, 48), WS_Z + 0.1, C0) - ext(kolo(0.85, x, y, 24), WS_Z - 1, WS_G)   # słupki z otworem pod gwint, stoją na słupkach obudowy
    for (x, y) in SLUP: w -= ext(kolo(0.85, x, y, 24), WS_Z - 1, WS_G)
    zn = ext(znaki_2d() ^ prost(-FX, FX, -FY, FY), FT - 0.6, FT)
    return w - zn, zn


# ---------------- segment 1 ----------------
# 2 części jak segmenty 2–4 (autor 2026-12-21: spód pełny, bo widoczny z zewnątrz; 2026-12-23: „przerób”):
#   TACKA (segment1_zewn): ścianka 1 ze ścieżkami od spodu; w środku skóra 1 mm, pasy z zawiasami ze skosem, ścianki końców 3 mm.
#   WIERZCH (segment1_wewn): dno 7,5 z 7 slotami (jak próbka z luzem 0,17 — autor 2026-12-23: „złącze pogo dobrze wchodzi”) i ramka
#   klapki. Od 2026-12-24 dzielony na dno i ramkę (niżej, SKR), bez podpór.
# Złącze pogo po przekątnej 45° — jak w dekielku kostki; magnesy złącza dociągają kostkę. Przewody (14): kanał wzdłuż slotów,
# w poprzek przy końcu y = 300 i od 2026-12-24 (autor) PRZEZ zawias 1|5 (x = 0): wylot dołem, na wysokości osi zawiasu, prosto w okno
# zawiasu i kanał segmentu 5 (segment_5.py). Bok ramki jest pełny.
import bateria_kostka as _BK
from wymiary import W as SZ_W, D as DX, SR as SRO       # segment 110 mm od 2026-12-24: klapka i sloty bez zmian, na środku
SLOT_X, SLOT_DY = SRO, 38.0
SLOTY_Y = [150.0 + (k - 3) * SLOT_DY for k in range(7)]
LED_DX = 19.5                                   # odsunięcie kanału przewodów od slotów
ROW_X, ROW_W = SLOT_X + LED_DX, 12.0
SLOT_LUZ = _BK.ZL_LUZ + 0.02                    # 0,17
PAS_X, KON_Y, WB = 6.4, 3.0, 0.15               # pas z zawiasami, ścianka końca, luz wierzchu w tacce
KOR = (61.5 + DX, SZ_W - 10.0, 26.0, 274.5, 288.5, 6.1)     # korytarze (autor 2026-12-24: „zwiększ tą przestrzeń na przewody do maksimum”): x od–do wzdłuż slotów,
                                                # y początku, y od–do w poprzek (dalej są wkręty), sufit z (nad nim 0,8 bazy + 0,6 bieli)
ZEB = (82.5, 84.1, 11.0)                        # żebro w środku szerokiego korytarza: x od–do, pół długości (przerwy 16 mm przy slotach)
WYJ = (283.0, 297.0, 4.6)                       # wylot przewodów w stronę zawiasu 1|5: y od–do (= okno zawiasu w segment_5.py), sufit z

# Autor 2026-12-24: „rozbić na dwa elementy … wnęka cała wypełniona supportami i długo to trwa” → wierzch dzielony w z = DNO_P:
#   DNO (segment1_dno_baza + _sciezki, licem do stołu: korytarze i komory otwarte do góry) i RAMKA (górą do stołu: kieszenie otwarte do góry).
#   Skręcone 8 wkrętami M2 × 8 od spodu dna (łby schowane, zakrywa je tacka), 2 kołki Ø3 ustawiają ramkę. Bez podpór i bez kleju.
SKR = [(10.0, y) for y in (18.0, 110.0, 194.0, 256.0)] + [(SZ_W - 10.0, y) for y in (44.0, 126.0, 190.0, 262.0)]   # wkręty ramki (x, y), przy zaczepach
SKR_LEB, SKR_KON = 4.0, 12.2                    # wierzch łba (z) i koniec otworu w ramce; wkręt 8 mm sięga z 12,0
KOLKI_R = [(SRO, 6.6), (SRO, 293.4)]            # kołki ramki


def _profil(l):                                 # przekrój (x, z) wnętrza tacki: od z 3,6 skos 45° na zewnątrz (ramka stoi szeroko bez podpór)
    a = PAS_X + l; b = PAS_X - 2.4 + l
    return [(a, 0), (a, 3.6), (b, 6.0), (b, 9), (SZ_W - b, 9), (SZ_W - b, 6.0), (SZ_W - a, 3.6), (SZ_W - a, 0)]


def _wzdluz(pts, y0, y1): return m3.CrossSection([pts], m3.FillRule.NonZero).extrude(y1 - y0).rotate([90, 0, 0]).translate([0, y1, 0]) if y1 > y0 else m3.Manifold()


def _wkrety(tacka):
    import segment_2cz as S2
    return S2.wkrety(tacka)


def wneki_wierzchu():
    """co wyciąć w wierzchu: 7 slotów, kanał wzdłuż, w poprzek i wylot do zawiasu 1|5"""
    m = m3.Manifold()
    for y in SLOTY_Y: m += slot_pelny(SLOT_X, y, kanal_do=ROW_X, luz=SLOT_LUZ)
    x0, x1, y0, ya, yb, zs = KOR
    m += ext(prost(x0, x1, y0, yb), 0, zs) + ext(prost(8.0, x1, ya, yb), 0, zs) + ext(prost(8.0, 26.0, ya, WYJ[1]), 0, zs) + ext(prost(3.0, 26.0, *WYJ[:2]), 0, WYJ[2])
    for y in SLOTY_Y: m += ext(prost(SLOT_X + 5.0, x0 + 1, y - 7.0, y + 1.5), 0, 5.4)                 # szersze dojście od złącza (pod półką uszu)
    for x, y in SKR: m -= ext(prost(x - 4.5, x + 4.5, y - 4.0, y + 4.0), -1, 20)                       # słupki wkrętów ramki w korytarzu
    for y in SLOTY_Y[:-1]: m -= ext(prost(*ZEB[:2], y + SLOT_DY / 2 - ZEB[2], y + SLOT_DY / 2 + ZEB[2]), -1, 20)
    return m


def numery():                                   # 1–7 od spodu wierzchu, przy slotach (czytelne przy lutowaniu)
    from bateria import napis
    m = m3.Manifold()
    for k, y in enumerate(SLOTY_Y):
        m += ext(napis(str(k + 1), 9.0, 12.0).rotate(90).mirror([1, 0]).translate([28.0 + DX, y]), 0, SKORA + 0.1 + 0.6)
    return m


def otwory_ramki():
    m = m3.Manifold()
    for x, y in SKR:
        m += (ext(kolo(2.2, 0, 0, 40), 0, SKR_LEB) + m3.Manifold.cylinder(1.1, 2.0, 1.1, 40).translate([0, 0, SKR_LEB - 0.01])
              + ext(kolo(1.1, 0, 0, 32), SKR_LEB, DNO_P) + ext(kolo(0.85, 0, 0, 32), DNO_P - 0.01, SKR_KON)).translate([x, y, 0])
    return m


def segment1_czesci():
    """(dno baza, dno ścieżki, ramka) w położeniu złożonym"""
    a, c = segment1_wewn_para(); D = prost(-5, SZ_W + 5, -5, 305); kk = lambda r, z0, z1: sum((ext(kolo(r, x, y, 40), z0, z1) for x, y in KOLKI_R), m3.Manifold())
    return (a ^ ext(D, 0, DNO_P)) - kk(1.65, DNO_P - 2.2, DNO_P + 1), c, (a ^ ext(D, DNO_P, 40)) + kk(1.45, DNO_P - 1.9, DNO_P + 0.5)


def segment1_wewn():
    w = _wzdluz(_profil(WB), KON_Y + WB, 300 - KON_Y - WB) ^ ext(prost(0, SZ_W, 0, 300), SKORA + 0.1, 6.0)
    w += ext(prost(3.5, SZ_W - 3.5, KON_Y + WB, 300 - KON_Y - WB), 6.05, DNO_P + FT) + ext(prost(6.6, SZ_W - 6.6, KON_Y + WB, 300 - KON_Y - WB), 5.9, 6.1)
    w -= ext(prost(8 + DX, 92 + DX, 10, 290), DNO_P, 30)
    for sx, y, w_ in ZACZEPY:                                                 # kieszenie zaczepów
        x0, x1 = (SRO - FX - WYS_R - 0.3, 9.0 + DX) if sx < 0 else (91.0 + DX, SRO + FX + WYS_R + 0.3)
        w -= ext(prost(x0, x1, 150 + y - w_ - 0.6, 150 + y + w_ + 0.6), DNO_P, DNO_P + A1 + 0.3)
    return w - wneki_wierzchu() - _wkrety(False) - numery() - otwory_ramki()


def _do_stl(m):
    import wieza as W
    return W.do_stl(m)                          # szczelny także po zapisie


def segment1_wewn_para():
    """(baza, białe ścieżki) — zlicowane kreski z niepełnymi zarysami podstaw baterii (autor 2026-12-24, segment1_wzor.py)"""
    import segment1_wzor as Z1
    w = segment1_wewn(); do_wyc, sc = Z1.relief(DNO_P)
    return w - do_wyc, sc if Z1.ZLICOWANE else sc ^ w


def segment1_zewn():
    """(baza, ścieżki od spodu)"""
    from scianka_wzor import wczytaj, plik_sc
    b, s, bw = (wczytaj(plik_sc(1, n)) for n in ('baza', 'sciezki_zewn', 'bialy_wewn'))
    kiesz = _wzdluz(_profil(0), KON_Y, 300 - KON_Y) ^ ext(prost(-1, SZ_W + 1, -1, 301), SKORA, 20)
    wyl = ext(prost(-1.0, 9.0, *WYJ[:2]), SKORA, 9.0)                            # wylot przewodów przez pas przy zawiasie 1|5
    b = (b + bw) - kiesz - _wkrety(True) - wyl
    for y in SLOTY_Y: b += podporki_uszu(SLOT_X, y)
    return b, s


def segment1():
    b, s = segment1_zewn(); return b + s + segment1_wewn()


# ---------- wersja z PEŁNYM spodem (autor 2026-12-21: „dół segmentu musi być pełny, bo od zewnątrz widoczny”) ----------
# Dno grubsze (DNO_P), od 2026-12-21 (autor) złącze wkładane OD ŚRODKA (od spodu górnej części, zanim przyklei się spód) —
# jak w baterii: uszy pod półką 2 mm pod czołem, złącza nie da się wyciągnąć od góry; pod uszami komora na lut, kanał przewodów
# W ŚRODKU dna do krawędzi; spód (1 mm) ma 2 podpórki pod uszy (kostka wciskana od góry nie wepchnie złącza w dół).
# Bez diody przy slocie (autor 2026-12-21: wystarczy, że zaświeci się bateria). Spód bez otworów.
DNO_P, LUT_H, SKORA = 7.5, 2.5, 1.0             # dno, komora pod złączem, pełny spód (autor: +1 mm na przewody — zawsze brakuje miejsca)
KAN_H = 3.0                                     # kanał przewodów w środku dna
def slot_pelny(xc, yc, kanal_do=None, luz=None):
    L = _BK.ZL_LUZ if luz is None else luz; H = DNO_P
    UW = 0.4                                   # dodatkowy luz na szerokość uszu
    st = lambda l, w: _BK.stadion(l, w).rotate(45)
    kor = st(_BK.ZL_L + 2 * L, _BK.ZL_W + 2 * L).extrude(_BK.ZL_H + 0.1).translate([xc, yc, H - _BK.ZL_H])          # korpus przez półkę do czoła
    ucho = st(_BK.ZL_UCHO_L + 2 * L, _BK.ZL_UCHO_W + 2 * L + UW).extrude(H - _BK.ZL_UCHO_Z - SKORA + 0.01).translate([xc, yc, SKORA - 0.01])   # uszy: od spodu do półki
    kan = ext(prost(xc, (kanal_do if kanal_do is not None else xc + LED_DX) + 2.0, yc - 2.5, yc + 2.5), SKORA, SKORA + KAN_H)   # kanał 5 × 3 w środku dna
    return kor + ucho + kan


def podporki_uszu(xc, yc):
    """2 podpórki na spodzie (od SKORA do dołu uszu) przy końcach uszu, poza korpusem złącza"""
    z1 = DNO_P - _BK.ZL_UCHO_Z - _BK.ZL_UCHO_T - 0.05
    m = m3.Manifold()
    for s in (-1, 1):
        d = s * (_BK.ZL_L / 2 + _BK.ZL_LUZ + 1.6)
        p = ext(prost(-0.8, 0.8, -1.3, 1.3), SKORA - 0.01, z1).translate([0, 0, 0])
        m += p.translate([d, 0, 0]).rotate([0, 0, 45]).translate([xc, yc, 0])
    return m


def proba_pelna(luz=None):
    """próbka slotu z pełnym spodem w 2 częściach (autor 2026-12-21: w całości podpory zostają w wąskim kanale):
    GÓRA = dno od SKORA w górę — drukowana wierzchem do stołu, wtedy komora i kanał są otwartymi rowkami (bez podpór);
    SPÓD = płytka SKORA mm (pełna); 2 kołki Ø3 ustawiają górę, klej. Zwraca (góra do druku, spód do druku)."""
    cala = ext(prost(-25, 25, -25, 25), 0, DNO_P) - slot_pelny(-6.0, 0.0, kanal_do=26.0, luz=luz)
    KOLKI = [(-19.0, 19.0), (19.0, -19.0)]
    gora = cala ^ ext(prost(-30, 30, -30, 30), SKORA, DNO_P + 1)
    for x, y in KOLKI: gora -= ext(kolo(1.7, x, y, 32), SKORA - 0.1, SKORA + 2.2)
    spod = ext(prost(-25, 25, -25, 25), 0, SKORA) + podporki_uszu(-6.0, 0.0)
    for x, y in KOLKI: spod += ext(kolo(1.45, x, y, 32), SKORA - 0.01, SKORA + 1.8)
    return gora.rotate([180, 0, 0]).translate([0, 0, DNO_P]), spod


def w_segmencie(m, dz=0.0): return m.translate([SRO, 150, DNO_P + dz])   # torami na stronę korytarza przewodów, dalej od zawiasu 1|5 (rysunek autora)


# ---------------- kontrole ----------------
def kontrole():
    print('== kontrola (mm³) ==')
    O, P = obudowa(), pokrywa()[0] + pokrywa()[1]
    fix = O + P
    zly = lambda kod: [suwak(*poz(i, k)) for i, k in enumerate(kod)]

    def stan(t):                         # t 0 zamknięte … 1 otwarte: kąt czopu, przesunięcia rygli
        a = KAT - 60 * t; dn = RC * math.cos(math.radians(a)) - RC * math.cos(math.radians(KAT))
        return a, dn

    # 1) dobra kombinacja: pełny obrót bez kolizji
    S3 = zly(KSIEZYC); mx = 0.0
    for t in np.linspace(0, 1, 13):
        a, dn = stan(t); n, s = rygle(dn, dn); D = tarcza(a); K = pokretlo(a)
        mx = max(mx, kol(n, O), kol(s, O), kol(n, s), kol(D, n), kol(D, s), kol(D, fix), kol(K, fix), kol(n, P), kol(s, P),
                 *[kol(q, n) for q in S3], *[kol(q, fix) for q in S3], *[kol(q, D) for q in S3])
    print(f'  dobra kombinacja, obrót 0…60°: rygle / obudowa, pokrywa, tarcza, suwaki: {mx:.3f}  (rygle cofają się o {stan(1)[1]:.1f} mm)')
    Wt = wkret_tarczy(); print(f'  wkręt tarczy: / tarcza {kol(Wt, tarcza(KAT)):.3f}, / rygle w ruchu {max(kol(Wt, m_) for t in np.linspace(0, 1, 13) for m_ in rygle(stan(t)[1], stan(t)[1])):.3f}, / obudowa {kol(Wt, O):.3f} | tarcza / pokrętło {kol(tarcza(KAT, False), pokretlo()):.3f}, z żeberkami {kol(tarcza(KAT), pokretlo()):.2f} (> 0 = wciska się bez luzu), obrócone o 3°: {kol(tarcza(KAT, False), pokretlo(KAT + 3)):.2f} (> 0 = trzyma)')
    pp = pogo_piny(); mp = max(max(kol(pp, m_) for m_ in (*rygle(stan(t)[1], stan(t)[1]), tarcza(stan(t)[0]), pokretlo(stan(t)[0]), wkret_tarczy(), O, P, *S3)) for t in np.linspace(0, 1, 7))
    print(f'  piny pogo (1,5 mm nad dnem) / wszystkie części klapki w całym obrocie: {mp:.3f}')
    # 2) złe kombinacje: płyta N staje najdalej po 2 mm (zaczepy siedzą 4 mm)
    kody = [(k1, k2, k3) for k1 in range(7) for k2 in range(7) for k3 in range(7)]
    zle = [k for k in kody if k != KSIEZYC]
    n06 = ext(rygiel_n_2d(), A0, AR).translate([2.0, 0, 0])
    pr = [[kol(n06, suwak(*poz(i, k))) for k in range(7)] for i in range(3)]     # kolizja kołka każdego toru przy każdej pozycji
    puszcza = [k for k in kody if all(pr[i][k[i]] < 1e-6 for i in range(3))]
    print(f'  złe kombinacje ({len(zle)}): ile puszcza rygiel o 2 mm: {len([k for k in puszcza if k != KSIEZYC])} | dobra puszcza: {KSIEZYC in puszcza}'
          f' | najmniejszy opór złej pozycji: {min(pr[i][k] for i in range(3) for k in range(7) if k != KSIEZYC[i]):.2f} mm³')
    # 3) suwaki jeżdżą po torach przy zamkniętym ryglu
    n, s = rygle(0, 0)
    mjazda = max(max(kol(suwak(x, y, False), n), kol(suwak(x, y, False), fix)) for i in range(3) for x, y in [poz(i, q_) for q_ in np.linspace(0, 6, 25)])
    na_fazie = max(kol(suwak(*poz(i, k), w=w_), P) for w_ in (1, 2) for i in range(3) for k in range(7))
    miedzy = [min(kol(suwak(*poz(i, k + 0.5), w=w_), P) for i in range(3) for k in range(6)) for w_ in (1, 2)]
    print(f'  zatrzaski: guzki na fazie / pokrywa {na_fazie:.3f} (0 = siedzą w wycięciach) | między fazami {[round(q, 2) for q in miedzy]} mm³ (> 0 = ramiona uginają się o {ZAB_G[1]} / {ZAB_G[2]})')
    print(f'  suwaki: jazda po torach (zamknięte) / rygiel, pokrywa: {mjazda:.3f} | pokrętło w lewo z zamkniętego: rygiel / obudowa '
          f'{kol(rygle(-0.8, -0.8)[0], O) + kol(rygle(-0.8, -0.8)[1], O):.2f} (> 0 = stoi)')
    wk = lambda r: sum((ext(kolo(r, x, y, 32), 0.2, 5.0) + m3.Manifold.cylinder(0.9, 1.9, 1.0, 32).translate([x, y, 0.02]) for x, y in SLUP), m3.Manifold())
    ruch = max(kol(m, wk(1.0)) for t_ in np.linspace(0, 1, 7) for m in rygle(stan(t_)[1], stan(t_)[1]))
    print(f'  wkręty M2 × 5 od spodu: / obudowa {kol(wk(1.0), O):.3f} | gwint trzyma w pokrywie {kol(wk(1.0), P):.2f} mm³ (> 0), rdzeń Ø1,6 / pokrywa {kol(wk(0.8) - ext(kolo(60), 0, 1.7), P):.3f} | / rygle w ruchu {ruch:.3f}'
          f' | obudowa / pokrywa {kol(O, P):.3f} | otworów w licu pokrywy: {len([q_ for q_ in (ext(prost(-FX, FX, -FY, FY), FT - 0.3, FT) - P - ext(kolo(OTW_R + 0.1), 0, 9)).decompose() if q_.volume() > 0.01])} (0 = gładki)')
    # 4) segment: zamknięta klapka w ramce, rygle w kieszeniach; podniesienie
    SG = segment1(); KL = O + P + pokretlo() + tarcza(KAT) + sum(S3, m3.Manifold())
    nz, sz = rygle(0, 0); nz, sz = w_segmencie(nz), w_segmencie(sz)
    print(f'  segment / klapka zamknięta: {kol(SG, w_segmencie(KL)):.3f} | rygle w kieszeniach: {kol(SG, nz) + kol(SG, sz):.3f}'
          f' | zamknięta podniesiona o 1 mm: {kol(SG, nz.translate([0, 0, 1])) + kol(SG, sz.translate([0, 0, 1])):.2f} (> 0 = trzyma)')
    a, dn = stan(1); no, so = rygle(dn, dn)
    mz = max(kol(SG, w_segmencie(KL + no + so, dz)) for dz in np.linspace(0, 12, 7))
    print(f'  otwarte (rygle schowane): wyjmowanie klapki do góry / segment: {mz:.3f}')
    # 5) segment z dwóch części, złącza pogo, zamknięte pudełko
    zb, zs = segment1_zewn(); ww = segment1_wewn(); zl = m3.Manifold()
    st = lambda l, w: _BK.stadion(l, w).rotate(45)
    for y in SLOTY_Y:
        zl += (st(_BK.ZL_L, _BK.ZL_W).extrude(_BK.ZL_H).translate([0, 0, DNO_P - _BK.ZL_H])
               + st(_BK.ZL_UCHO_L, _BK.ZL_UCHO_W).extrude(_BK.ZL_UCHO_T).translate([0, 0, DNO_P - _BK.ZL_UCHO_Z - _BK.ZL_UCHO_T])).translate([SLOT_X, y, 0])
    print(f'  segment: tacka / wierzch {kol(zb + zs, ww):.3f} | złącza pogo / wierzch {kol(zl, ww):.3f}, / tacka {kol(zl, zb):.3f} | części wierzchu: {len(ww.decompose())}, tacki: {len((zb + zs).decompose())}'
          f' | złącze ruszone w górę o 0,3: {kol(zl.translate([0, 0, 0.3]), ww):.2f}, w dół: {kol(zl.translate([0, 0, -0.3]), zb):.2f} (> 0 = trzyma)')
    wa, wc = segment1_wewn_para(); pods = sum((ext(prost(SRO - 15, SRO + 15, y - 15, y + 15), DNO_P - 2, DNO_P) for y in SLOTY_Y), m3.Manifold()); kr = ww - wa - wc
    print(f'  wzór wierzchu: baza / ścieżki {kol(wa, wc):.3f} | poza dawną bryłą {(wa + wc - ww).volume():.3f} | rowki {kr.volume():.2f} mm³ (0 = zlicowane), wierzch bieli {wc.bounding_box()[5]:.2f} przy licu {DNO_P}, spód bieli {wc.bounding_box()[2]:.2f} (korytarz przewodów do {KOR[5]})'
          f' | wzór pod podstawami baterii {kol(wc + kr, pods):.3f} | ścieżek: {len(wc.decompose())}, części bazy: {len(wa.decompose())}')
    dn, sc, ra = segment1_czesci(); wk = sum((ext(kolo(1.0, x, y, 32), SKR_LEB, SKR_LEB + 8) + ext(kolo(1.9, x, y, 32), SKR_LEB, SKR_LEB + 0.2) for x, y in SKR), m3.Manifold())
    print(f'  dno / ramka {kol(dn + sc, ra):.3f}, ubytek przy podziale {(wa + wc - dn - sc - ra).volume():.2f} mm³ (luz kołków), części {len(dn.decompose())} + {len(ra.decompose())} | wkręty M2 × 8 / dno {kol(wk, dn):.3f}, gwint w ramce {kol(wk, ra):.1f} mm³ (> 0), / tacka {kol(wk, zb):.3f}, / złącza {kol(wk, zl):.3f}'
          f' | klapka / ramka i dno {kol(w_segmencie(obudowa() + pokrywa()[0]) + w_segmencie(rygle(0, 0)[0] + rygle(0, 0)[1]), dn + sc + ra):.3f}')
    for nz, cz_ in (('dno', (dn + sc).rotate([180, 0, 0])), ('ramka', ra.rotate([180, 0, 0]))):                # nawisy w położeniu druku: strop szerszy niż 2 × r bez podparcia
        z0, z1 = cz_.bounding_box()[2], cz_.bounding_box()[5]; naj = 0.0; gdzie = 0
        for i in range(1, int((z1 - z0) / 0.2)):
            z = z0 + 0.1 + 0.2 * i; nw = cz_.slice(z) - cz_.slice(z - 0.2).offset(0.25, m3.JoinType.Round); r = 0.0
            while r < 20 and nw.offset(-(r + 0.25), m3.JoinType.Round).area() > 0.01: r += 0.25
            if r > naj: naj, gdzie = r, z - z0
        print(f'  druk bez podpór, {nz}: najszerszy strop w powietrzu {2 * naj:.1f} mm (na wysokości {gdzie:.1f})')
    bb = SG.bounding_box(); print(f'  zaczepy: {AR - ZAC_Z0:.2f} × {[round(2 * z_[2]) for z_ in ZACZEPY]} mm, wchodzą {WYS_R:.0f} mm; ramka nad zaczepem {FT - A1 - 0.3:.2f} mm'); print(f'  segment 1: {bb[3]-bb[0]:.1f} × {bb[4]-bb[1]:.1f} × {bb[5]-bb[2]:.1f} mm (ramka {DNO_P + FT:.1f} mm od spodu)')


# ---------------- podgląd ----------------
def podglad(plik):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.path import Path as MPath; from matplotlib.patches import PathPatch
    TLO = '#120f0b'
    def rys(ax, cs, **kw):
        ps = [np.asarray(p) for p in cs.to_polygons() if len(p) > 2]
        if not ps: return
        v = np.concatenate([np.vstack([p, p[:1]]) for p in ps]); c = np.concatenate([[1] + [2] * (len(p) - 1) + [79] for p in ps])
        ax.add_patch(PathPatch(MPath(v[:, ::-1] * [1, -1], c), **kw))    # oś y klapki w prawo
    fig, axs = plt.subplots(2, 1, figsize=(13, 8.4), facecolor=TLO)
    for ax, tyt in zip(axs, ('wierzch: 3 tory wzdłuż (suwaki pod spodem, ciągnięte magnesem), fazy przy każdym torze, pokrętło 60° w prawo',
                             'w środku: płyta N (2 zaczepy, wcięcia tylko przy dobrych fazach), płyta S (1 zaczep między torami), tarcza z czopami; białe = miejsce na piny pogo')):
        ax.set_facecolor(TLO); ax.set_aspect('equal'); ax.axis('off'); ax.set_title(tyt, color='#d9c48a', fontsize=10)
        ax.set_xlim(-FY - 8, FY + 8); ax.set_ylim(-FX - 8, FX + 8)
    a0 = axs[0]
    rys(a0, prost(-FX, FX, -FY, FY), fc='#3a2a1a', ec='none'); rys(a0, znaki_2d(), fc='#d9c48a', ec='none')
    rys(a0, kolo(POK_R) - pok_rowki(), fc='#b08a48', ec='none'); rys(a0, stadion(3.0, 0, 10.5, 0, 1.0), fc='#2a1d10', ec='none')
    for i, k in enumerate(KSIEZYC): rys(a0, kolo(4.95, *poz(i, k)), fc='#8a8f96', ec='none', alpha=0.55)
    a1 = axs[1]
    rys(a1, prost(-FX, FX, -FY, FY) - prost(-IX, IX, -IY, IY), fc='#4a3a28', ec='none')
    for (x, y) in SLUP: rys(a1, kolo(3.0, x, y), fc='#4a3a28', ec='none')
    rn, rs = (m_.slice(AR - 0.9) for m_ in rygle(0, 0)); rys(a1, rn, fc='#7a5a2e', ec='#d9c48a', lw=0.4); rys(a1, rs, fc='#a5622e', ec='#d9c48a', lw=0.4)
    for y in POGO_Y: rys(a1, _BK.stadion(8.0, 2.6).rotate(45).translate([0, y]), fc='#ffffff', ec='none')
    rys(a1, kolo(9.5) - (kolo(CZ_R) - szesciokat()), fc='#b08a48', ec='none', alpha=0.85)
    for a in (KAT, KAT + 180): rys(a1, kolo(1.5, RC * math.cos(math.radians(a)), RC * math.sin(math.radians(a))), fc='#f0e0a0', ec='none')
    for i, k in enumerate(KSIEZYC):
        for q in range(7): rys(a1, kolo(PIA_R, *poz(i, q)) - kolo(PIA_R - 0.4, *poz(i, q)), fc='#5f6f7a', ec='none')
        rys(a1, kolo(PIA_R, *poz(i, k)), fc='#8fa3b0', ec='none')
    plt.tight_layout(); fig.savefig(plik, dpi=80, facecolor=TLO); plt.close(fig)


if __name__ == '__main__':
    tu = os.path.dirname(os.path.abspath(__file__))
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(tu, 'stl', 'sloty')
    os.makedirs(out, exist_ok=True)
    W_, Z_ = pokrywa()
    n, s = rygle(0, 0)
    obr = lambda m: m.rotate([180, 0, 0])               # wierzchem do stołu
    czesci = [('klapka_obudowa', obudowa(), None), ('klapka_rygiel_n', obr(n), None), ('klapka_rygiel_s', obr(s), None),
              ('klapka_tarcza', obr(tarcza(KAT)), None), ('klapka_pokretlo', obr(pokretlo()), None),
              ('klapka_szablon_otworu', szablon(), None),
              ('klapka_suwak', obr(suwak(0, 0)), None), ('klapka_suwak_mocniejszy', obr(suwak(0, 0, w=2)), None),
              ('klapka_wierzch', obr(W_), -FT), ('klapka_wierzch_znaki', obr(Z_), -FT),
              *((f'segment1_{n_}', _do_stl(m_.rotate([180, 0, 0]).translate([0, 300, h_])), 0) for n_, m_, h_ in zip(('dno_baza', 'dno_sciezki', 'ramka'), segment1_czesci(), (DNO_P, DNO_P, DNO_P + FT))), ('segment1_zewn_baza', segment1_zewn()[0], None), ('segment1_zewn_sciezki', segment1_zewn()[1], None),
              ('test_slotu_pogo_pelny_gora', proba_pelna()[0], None),
              ('test_slotu_pogo_pelny_spod', proba_pelna()[1], None),
              ('test_slotu_pogo_pelny_luz017_gora', proba_pelna(_BK.ZL_LUZ + 0.02)[0], None),   # autor 2026-12-21: o 0,02 luźniej niż poprzednia (0,15 → 0,17, uszy też)
              ('test_slotu_pogo_pelny_luz017_spod', proba_pelna(_BK.ZL_LUZ + 0.02)[1], None)]   # próbka 1 slotu: dno 4 mm z gniazdem, okienkiem diody i rowkiem
    for nazwa, m, dz in czesci: raport(nazwa, m); zapisz(m, os.path.join(out, nazwa + '.stl'), dz=dz)
    kontrole()
    podglad(os.path.join(tu, 'podglad', 'klapka_slotow.png'))
    print('ok')
