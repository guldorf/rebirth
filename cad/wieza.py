# REBIRTH — wieża w 3 pierścieniach (decyzje autora 2026-12-13).
#   1 DOLNY   0 … 109  bęben z oknem w ścianie 0 (teleport), 2 × 18650 PIONOWO w narożnikach 4|5 i 5|6, korba (ściana 8, 85),
#                      śrubokręt (ściana 5 kołnierz / ściana 0 śruba, 92), USB-C (ściana 4) zasłonięte kluczem zasilania (pogo, 2026-12-16)
#   2 ŚRODKOWY 109 … 186  9 segmentów przesuwanych góra–dół (ściany 0, 2–9), za każdym ślizg z garbem i mikroprzełącznik;
#                      półka kryptexu (cad/kryptex_klapka.py) leży na półeczkach przy ścianach
#   3 GÓRNY  186 … 255 + dach 4  ściany 1–6 (7, 8, 9, 0 = klapka kryptexu, osobny plik), zawias klapki na ścianie 6,
#                      dach z gniazdem anteny (złoty kielich, osobno), czujnik Halla pod dnem kielicha
# Łączenia pierścieni: wkręty M3 × 12 od DOŁU (przelot w niższym pierścieniu, Ø2,6 pod wkręt w wyższym) w uszach w narożnikach.
# Najpierw 3 + 2 (wkręty od spodu pierścienia 2), potem całość na pierścień 1, potem 1 do podstawy (wkręty od góry).
# Wysokości z = od dołu korpusu (jak w docs/model.html). Kąt 0° = ściana 0 (patrzy na planszę), dalej w prawo.
# Wygląd (autor): srebrno-złota z dodatkiem białego jak zewnętrzna strona stołu. Od 2026-12-14 (autor: H2D, dwie dysze)
# białe paski idą PO SKOSIE 30° od pionu (autor 2026-12-22; wcześniej pionowo): 1 mm, dwa razy mniej, kropki na końcach +10 %,
# skoki pod 45° na sąsiedni tor; przechodzą przez krawędzie ścian (niektóre przez 2–3), 4 biegną w jednej linii z pierścienia 1 do 3.
# Pierścień 1 — ściany 0, 2–9; pierścień 3 — ściany 2–6; klapka kryptexu — 7, 8, 9, 0 (zapisuje ją kryptex_klapka.py). Omijają okno, otwory, ścianę LED i zawias klapki;
# wtopione 0,6 w lico (przechodzą też przez klucz-zaślepkę USB na ścianie 4). Na dachu te same cieńsze paski, dwa razy mniej.
# Pasek LED (ściana 1) w aluminiowym profilu 14,4 × 8,2 na całą wysokość (autor 2026-12-17): profil wpuszczony w ścianę
# na 4,7 mm (do środka wchodzi 1,7 — dalej nie pozwala bęben Ø90, luz 2 mm), na zewnątrz wystaje 3,5 → obudowany listwą
# (policzki 1,6 mm równo z dyfuzorem), od listwy ściana łagodnie schodzi do narożników (grzbiet) — nieforemna wieża. Profil wklejany od zewnątrz; przewody wychodzą dołem do środka.
# Pliki: cad/stl/wieza/ — pierścienie (baza srebrno-złota + białe części wczytać RAZEM jako 1 obiekt), segment, ślizgi,
#   wkładki LED, kielich anteny, test prowadnicy segmentu.
# Uruchom: python cad/wieza.py → STL + kontrole kolizji + podgląd cad/podglad/wieza.png
import io, os, sys, math, random
import numpy as np, manifold3d as m3, trimesh
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kryptex_klapka as KK
import kryptex as KX
import functools
import antena as AN
import bateria_kostka as BK
from scianka_wzor import _odl_odc

TU = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(TU, 'stl', 'wieza')
D = math.radians
kat, kolo, wielokat, hull = KK.kat, KK.kolo, KK.wielokat, KK.hull
AP, GR, AIN, C18 = KK.AP, KK.GR, KK.AIN, KK.C18
BOK = 2 * AP * math.tan(math.pi / 10)
dziesieciokat = KK.dziesieciokat

# --- pierścienie ---
Z1, Z2, KORP, DACH = 109.0, 186.0, 255.0, 4.0       # łączenia (pod nakrętką śruby, która sięga 108) i góra korpusu
# --- ściany (jak docs/model.html) ---
SC_KOGUT, SC_SRUBA, SC_KORBA, SC_USB, SC_LED = 0, 5, 8, 4, 1
OKNO = (18.3, 5.5, 65.5)                            # okno bębna: ±u, v0, v1 (bęben Ø90 z 4 kieszeniami — cad/beben.py; ogon Koguta 18,1)
OKNA_IMIT = (2, 6, 8)                               # fałszywe wnęki bębna (autor 2026-12-23): takie same okna, za nimi wkładki z cad/wneki_imitacje.py
OKNO_SC = 3.2                                       # dolne rogi okien ścięte (zakrywają uszy łączeń w fałszywych wnękach; tak samo w prawdziwym oknie)
KORBA_V, KORBA_R = 85.0, 6.3
SRUBA_V, SRUBA_R0 = 92.0, AN.OTW_D / 2              # ściana 0: otwór Ø11,6 na śrubę
SRUBA_R5 = AN.RURA_D / 2 + 2.0 + 0.15               # ściana 5: tuleja złotego kołnierza Ø20
USB = (5.0, 6.0, 9.5)
# --- klucz zasilania + zaślepka USB (autor 2026-12-16): jedna część w ścianie 4, zlicowana ze ścianą ---
# górą: trzpień z połówką magnetycznego złącza pogo 2-pin (z polami) — klucz zwiera 2 piny = włącznik całej gry (5 V z IP5328P);
# dołem: lico zasłania gniazdo USB-C (po wyjęciu klucza: wnęka 3 mm, w jej dnie otwór USB w płytce, gniazdo przyklejone za nią)
USB_U = -9.5                                         # środek gniazda USB-C na ścianie 4 (u); USB = (±u, v0, v1)
KL_U, KL_V0, KL_W, KL_H = -9.5, 2.5, 16.0, 37.5     # lico: środek u, dół v, szerokość, wysokość
ST_V0, ST_W, ST_H = 15.0, 10.0, 24.0                # trzpień ze złączem (dłuższy bok pionowo)
KL_L, KL_LUZ, KL_R = 10.0, 0.15, 1.5                 # długość klucza (lico → czoło złącza), luz na stronę, promień narożników
KL_CAP, KL_SC, KL_POL = 1.6, 1.2, 0.6                # lico nad wnęką, ścianka trzpienia, półka pod wkładkę
KL_OFF = 0.35                                        # klucz węższy o 0,35 na stronę (razem 0,5 luzu): trzyma się tylko na magnesach złącza, nie na wcisk (autor 2026-12-19, po 2 wydrukach za ciasno)
USB_PL = (GR + 0.1, GR + 1.3)                        # płytka z otworem USB za licem (g)
PROF_W, PROF_G = 14.4, 8.2                           # profil aluminiowy LED: szerokość × głębokość (autor 2026-12-17)
LED_U, LED_V0, LED_V1 = PROF_W / 2 + 0.2, 6.0, 249.0  # kanał ±7,4 (luz 0,2 na stronę), od 6 do 249
PROF_GIN = 4.7                                       # dno profilu 4,7 od lica (ściana 3 → 1,7 do środka; bęben Ø90 mija o 2 mm)
PROF_OUT = PROF_GIN - PROF_G                         # dyfuzor 3,5 przed licem ściany
LED_UK, LED_ZASL = LED_U + 1.6, 1.6                  # listwa: policzki 1,6 mm (±9,0), zaślepka u dołu 1,6
LED_WARGA_V0 = 74.0                                  # warga −u (od strony bębna) zaczyna się nad bębnem
# --- segmenty (tor 111–183 jak w modelu) ---
TOR_U, TOR_V0, TOR_V1, TOR_G = 19.0, 111.0, 183.0, 1.5
TOR_G6 = 1.9                                        # ściana 6 (przy pleksie trybów w zamkniętym pudełku): segment wchodzi 0,4 głębiej
SEG_W, SEG_H, SEG_T = 37.0, 40.0, 1.5
SKOK = 30.8
SZYJ_U, SZYJ_V0, SZYJ_V1 = 1.6, 14.0, 26.0          # szyjka segmentu przez szczelinę (u ±1,6, v od dołu segmentu)
SZCZ_U = 2.0                                        # szczelina w dnie toru ±2
SZCZ_V0 = TOR_V0 + 0.6 + SZYJ_V0                    # dół segmentu w dolnej pozycji = 111,6
SEG_V_DOL = SZCZ_V0 - SZYJ_V0
SZCZ_V1 = SEG_V_DOL + SKOK + SZYJ_V1
SL_U, SL_V0, SL_V1, SL_G0, SL_T = 6.0, 2.0, 38.0, GR + 0.3, 2.5   # ślizg za ścianą
GARB = (24.0, 27.5, 29.0, 32.5, 8.8, GR + 0.3, 9.5)  # garb: v0, v szczytu od–do, v1 (od dołu segmentu), zasięg u, głębokość g
MIKRO = (11.0, 17.5, 163.0, 175.8, GR + 2.0, GR + 7.8)   # obrys mikroprzełącznika: u0, u1, v0, v1, g0, g1 (strona +u)
PODK = (10.0, 18.6, 160.0, 182.0, GR, GR + 2.0)          # podkładka pod mikroprzełącznik (klej na gorąco — ustawia się przy garbie)
POLKA_Z0 = KK.PL_Z0
# --- uszy łączeń ---
USZY = {0: (54, 90, 234, 270), Z1: (90, 126, 234, 270), Z2: (54, 126, 198)}
USZY_R, USZY_T, USZY_OTW, USZY_PIL, USZY_KAN = 6.0, 3.0, 1.7, 1.3, 3.2
# --- ogniwa 18650 w koszykach (pionowo, narożniki 4|5 i 5|6) ---
KOSZ = (21.0 + 0.6, 19.5 + 0.6)                     # koszyk 1 × 18650 (ok. 77 × 21 × 19,5) + luz
KOSZ_SC, KOSZ_Z = 2.0, ((2.0, 12.0), (58.0, 68.0))
KOSZ_NAR = (162, 198)                                # stare miejsca w narożnikach — już tylko do wycięć w płytach bębna (beben_dol, beben_gora bez zmian)
KOSZ2, KOSZ2_P, KOSZ2_SC, KOSZ2_H = (40.4, 21.2), (6.25, -44.25, 11.0), 1.6, 60.0   # od 2026-12-23 (autor: wnęki osobno) oba koszyki obok siebie za ścianą 5: pole, (x, y, obrót), ramka
# --- dach ---
KIEL_D, KIEL_DW, KIEL_H, KIEL_DNO = 14.2, 12.4, 6.0, 0.8   # otwór w dachu Ø14,2; kielich: Ø zewn. 22 nad dachem 6 mm
# --- białe ---
WGL = 0.6
SC_P3 = (1, 2, 3, 4, 5, 6)                           # ściany pierścienia 3 ze ścieżkami (reszta = klapka kryptexu)
SZER, KROK = 1.0, 4.6                                 # pasek 1 mm (autor 2026-12-22: o połowę cieńsze; było 2,0)
KROPKA = 0.95 * 1.1                                  # promień kropki na końcu = KROPKA · SZER (autor 2026-12-22: +10 %)
SKOS = 30.0                                          # odchylenie pasków od pionu (autor 2026-12-22); „/” patrząc od zewnątrz
# obszar: (ile pasków, łączna długość mm, zgięć) — autor 2026-12-22: +10 % gęściej i +30 % zgięć względem pierwszej skośnej wersji
# (48 / 2465 / 44 i 20 / 690 / 8); 'K' = klapka kryptexu (ściany 7, 8, 9, 0), ta sama gęstość co pierścień 3
CEL = {1: (53, 2710, 64), 3: (22, 760, 12), 'K': (17, 590, 12)}
SEG = 64


def os_sciany(i):
    n = kat(D(36 * i)); t = np.array([n[1], -n[0]])
    return n, t

def na_scianie(i, man):
    """bryła w układzie ściany (x = u, y = v = z wieży, z = g od zewnętrznej strony ściany w głąb) → wieża"""
    n, t = os_sciany(i)
    M = np.array([[t[0], 0, -n[0], AP * n[0]], [t[1], 0, -n[1], AP * n[1]], [0, 1, 0, 0]], dtype=np.float64)
    return man.transform(M)

def prost_sc(i, u0, u1, v0, v1, g0, g1):
    return na_scianie(i, m3.Manifold.cube([u1 - u0, v1 - v0, g1 - g0]).translate([u0, v0, g0]))

def walec_sc(i, u, v, r, g0, g1, n=SEG):
    return na_scianie(i, m3.Manifold.cylinder(g1 - g0, r, r, n).translate([u, v, g0]))

def pryzma(cs, z0, z1): return cs.extrude(z1 - z0).translate([0, 0, z0])

WN = lambda z0, z1: pryzma(dziesieciokat(AIN + 0.5), z0, z1)          # wnętrze (+ 0,5 w ścianę — żeby się zrosło)

def rura(z0, z1): return pryzma(dziesieciokat(AP) - dziesieciokat(AIN), z0, z1)


# ---------------- uszy łączeń ----------------
def ucho(c_kat, J, gora, otw):
    """gora=True: ucho niższego pierścienia pod łączeniem J (żebro w dół); False: ucho wyższego nad J (żebro w górę).
    otw='przelot' (Ø3,4 + kanał Ø6,4 na łeb po stronie żebra) albo 'pilot' (Ø2,6 przez ucho i żebro)."""
    b = kat(D(c_kat)); V = AIN / C18 * b
    wach = dziesieciokat(AIN + 0.5) ^ kolo(USZY_R, V)
    z0, z1 = (J - USZY_T, J) if gora else (J, J + USZY_T)
    zt = z0 - USZY_R if gora else z1 + USZY_R
    sliver = kolo(0.4, V - 0.2 * b, 12)
    m = m3.Manifold.batch_hull([pryzma(wach, z0, z1), pryzma(sliver, zt - 0.01, zt) if gora else pryzma(sliver, zt, zt + 0.01)])
    m ^= WN(min(z0, zt) - 1, max(z1, zt) + 1)
    Hc = V - 3.6 * b
    lo, hi = min(z0, zt) - 1, max(z1, zt) + 1
    if otw == 'przelot':
        m -= pryzma(kolo(USZY_OTW, Hc, 24), lo, hi)
        m -= pryzma(kolo(USZY_KAN, Hc, 32), zt - 1, z0) if gora else pryzma(kolo(USZY_KAN, Hc, 32), z1, zt + 1)
    else:
        m -= pryzma(kolo(USZY_PIL, Hc, 24), lo, hi)
    return m


# ---------------- pierścień 1 ----------------
def wiel(pts):
    cs = wielokat(pts)
    return cs if cs.area() > 0 else wielokat(pts[::-1])

def koszyk_2d(c_kat):
    er = kat(D(c_kat)); et = np.array([er[1], -er[0]])
    wt, wr = KOSZ[0] + 2 * KOSZ_SC, KOSZ[1] + 2 * KOSZ_SC
    rc = (AIN - wt / 2 * math.sin(D(18))) / C18 - wr / 2 + 0.4
    C = rc * er
    rect = lambda a, b: wiel([C + sa * a * et + sb * b * er for sa, sb in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    wew = rect(KOSZ[0] / 2, KOSZ[1] / 2)
    return (rect(wt / 2, wr / 2) - wew) ^ dziesieciokat(AIN + 0.5), wew, C

def koszyki_2d():
    """(ramka, pole na 2 koszyki obok siebie) — za ścianą 5, żeby fałszywe wnęki 6 i 8 nie stały obok siebie"""
    x, y, a = KOSZ2_P
    wew = m3.CrossSection.square(list(KOSZ2), True).rotate(a).translate([x, y])
    rama = wew.offset(KOSZ2_SC, m3.JoinType.Miter) - m3.CrossSection.circle(45.0 + 3.6, 128).translate([0, AIN - 1.5 - 45.0]) - wew   # bęben Ø90 i jego płyta dolna
    return rama ^ dziesieciokat(AIN + 0.5), wew

def otwory_wspolne(i, z0, z1):
    """kanał profilu LED w ścianie 1 (±7,4, od dyfuzora do dna profilu) w zakresie pierścienia"""
    v0, v1 = max(LED_V0, z0 - 1), min(LED_V1, z1 + 1)
    if v1 <= v0: return m3.Manifold()
    return prost_sc(SC_LED, -LED_U, LED_U, v0, v1, PROF_OUT - 1, PROF_GIN)

def listwa_led(z0, z1):
    """grzbiet ściany 1 (autor 2026-12-17, szkic): od profilu (dyfuzor 3,5 przed licem, policzki ±9,0) ściana łagodnie
    schodzi do obu narożników (±20, równo z licem) — na całą wysokość korpusu. Od środka policzki kanału do dna profilu;
    pod profilem przelot na przewody paska do środka wieży."""
    va, vb = z0, z1
    if vb <= va: return m3.Manifold()
    pol = AP * math.tan(math.pi / 10)                      # pół ściany (narożnik)
    cs = m3.CrossSection([[(-pol, 0.8), (pol, 0.8), (LED_UK, PROF_OUT), (-LED_UK, PROF_OUT)]], m3.FillRule.NonZero)
    cs += m3.CrossSection.square([2 * LED_UK, 0.8 - PROF_OUT]).translate([-LED_UK, PROF_OUT])
    m = na_scianie(SC_LED, cs.extrude(vb - va).rotate([90, 0, 0]).translate([0, vb, 0]))
    ca, cb = max(va, LED_V0 - LED_ZASL), min(vb, LED_V1 + 2.0)                 # policzki od środka tylko przy profilu
    if cb > ca: m += prost_sc(SC_LED, -LED_UK, LED_UK, ca, cb, 0.5, PROF_GIN)
    # wargi od środka (autor 2026-12-17): tył profilu opiera się o nie, więc nie wpadnie do wieży — 1,6 mm zakładki, 1,2 grubości;
    # od strony +u na całej długości, od strony −u dopiero nad bębnem (od 74), bo niżej bęben (luz 2 mm)
    for s, w0 in ((1, LED_V0), (-1, LED_WARGA_V0)):
        wa, wb = max(va, w0), min(vb, LED_V1)
        if wb > wa: m += prost_sc(SC_LED, *sorted((s * (LED_U - 1.6), s * LED_UK)), wa, wb, PROF_GIN - 0.01, PROF_GIN + 1.2)
    m -= prost_sc(SC_LED, -5.0, 5.0, 2.0, LED_V0 + 0.01, 1.0, PROF_GIN + 1)   # przewody paska: spod profilu do środka
    return m

def profil_led():
    """sam profil (do kontroli kolizji): 14,4 × 8,2, od 6 do 249"""
    return prost_sc(SC_LED, -PROF_W / 2, PROF_W / 2, LED_V0, LED_V1, PROF_OUT, PROF_GIN - 0.01)

def zaokr(w, h, r, c=(0.0, 0.0)):
    return m3.CrossSection.square([w - 2 * r, h - 2 * r], True).offset(r, m3.JoinType.Round, 2.0, 24).translate(list(c))

KL_C = (KL_U, KL_V0 + KL_H / 2)
ST_C = (KL_U, ST_V0 + ST_H / 2)

def stadion_v(l, w):
    """stadion (zaokrąglone końce) wzdłuż v na osi trzpienia — jak bateria_kostka.stadion, obrócony"""
    return BK.stadion(l, w).rotate(90).translate(list(ST_C))

def klucz_otwor():
    """otwór na lico w ścianie 4 (do płytki USB) + kanał trzpienia do czoła złącza z pinami (układ ściany: u, v, g od lica)"""
    L = KL_LUZ
    return na_scianie(SC_USB, zaokr(KL_W + 2 * L, KL_H + 2 * L, KL_R + L, KL_C).extrude(USB_PL[0] + 1).translate([0, 0, -1])
                      + zaokr(ST_W + 2 * L, ST_H + 2 * L, KL_R + L, ST_C).extrude(KL_L + 1).translate([0, 0, -1]))

def klucz_uchwyt():
    """blok od środka ściany 4, od dołu pierścienia (druk stojąco bez podpór): na dole płytka z otworem USB i wnęka na gniazdo
    USB-C (otwarta do środka wieży, gniazdo przyklejone do płytki), nad nią kanał trzpienia, w jego dnie gniazdo połówki złącza
    z pinami — od 2026-12-19 (autor) WKŁADANA OD ŚRODKA WIEŻY: korpus złącza przechodzi przez otwór do kanału (czoło równo
    z dnem kanału), uszy opierają się o półkę 2 mm za czołem; za uszami otwarte do środka wieży (przewody, klej)"""
    L = KL_LUZ
    u0, u1 = KL_U - KL_W / 2 - L - 2.0, KL_U + KL_W / 2 + L + 2.0
    v1 = ST_V0 + ST_H + L + 2.0
    g1 = KL_L + BK.ZL_H + 1.5
    m = prost_sc(SC_USB, u0, u1, 0.0, v1, GR - 0.3, g1) ^ WN(-1, v1 + 1)
    m -= prost_sc(SC_USB, u0 + 1.6, u1 - 1.6, 1.2, ST_V0 - L - 1.6, USB_PL[1], g1 + 1)          # wnęka na gniazdo USB-C
    m -= prost_sc(SC_USB, USB_U - USB[0], USB_U + USB[0], USB[1], USB[2], -1, USB_PL[1] + 0.5)   # otwór USB w płytce
    Z = KL_L
    kor = stadion_v(BK.ZL_L + 2 * BK.ZL_LUZ, BK.ZL_W + 2 * BK.ZL_LUZ).extrude(BK.ZL_H + 0.01).translate([0, 0, Z])
    ucho = stadion_v(BK.ZL_UCHO_L + 2 * BK.ZL_LUZ, BK.ZL_UCHO_W + 2 * BK.ZL_LUZ + 0.4).extrude(g1 - Z - BK.ZL_UCHO_Z + 1).translate([0, 0, Z + BK.ZL_UCHO_Z])
    return m - na_scianie(SC_USB, kor + ucho)

def klucz_zasilania():
    """klucz-zaślepka (układ ściany: z = g, lico z = 0 równo ze ścianą): płyta lica 3 mm (zasłania też USB) + trzpień do 10 mm
    z gniazdem na wkładkę ze złączem; przy prawej krawędzi lica skośny rowek na paznokieć (zaczep do podważenia)"""
    o = KL_OFF
    k = zaokr(KL_W - 2 * o, KL_H - 2 * o, KL_R - o, KL_C).extrude(GR) + zaokr(ST_W - 2 * o, ST_H - 2 * o, KL_R - o, ST_C).extrude(KL_L - GR + 0.01).translate([0, 0, GR - 0.01])
    k -= zaokr(ST_W - 2 * (KL_SC + KL_POL), ST_H - 2 * (KL_SC + KL_POL), 0.6, ST_C).extrude(KL_L).translate([0, 0, KL_CAP])
    k -= zaokr(ST_W - 2 * KL_SC, ST_H - 2 * KL_SC, 0.6, ST_C).extrude(BK.ZL_H + 1).translate([0, 0, KL_L - BK.ZL_H])
    ue = KL_U + KL_W / 2 - o
    # rowek na paznokieć: 1,2 szer., 12 dł., wchodzi skośnie (45°) pod lico w stronę krawędzi — paznokieć zahacza o nawis i wyciąga klucz
    vr = KL_C[1] - 6.0
    fz = m3.Manifold.batch_hull([m3.Manifold.cube([1.4, 12.0, 0.1]).translate([ue - 3.6, vr, -0.1]),
                                 m3.Manifold.cube([1.2, 12.0, 0.1]).translate([ue - 2.0, vr, 1.5])])
    return k - fz

def klucz_wklad():
    """wkładka ze złączem (połówka z polami, czołem równo z końcem trzpienia — jak w dekielku baterii): złącze wkłada się od tyłu,
    uszy na półce 2 mm od czoła; za nim mostek z drutu między dwoma polami (lut); wkładka wklejona w trzpień"""
    L = BK.ZL_LUZ; z0 = KL_L - BK.ZL_H
    w = zaokr(ST_W - 2 * KL_SC - 0.2, ST_H - 2 * KL_SC - 0.2, 0.5, ST_C).extrude(BK.ZL_H).translate([0, 0, z0])
    w -= stadion_v(BK.ZL_L + 2 * L, BK.ZL_W + 2 * L).extrude(BK.ZL_H + 1).translate([0, 0, z0 - 0.5])
    w -= stadion_v(BK.ZL_UCHO_L + 2 * L, BK.ZL_UCHO_W + 2 * L + 0.4).extrude(BK.ZL_H - BK.ZL_UCHO_Z + 0.5).translate([0, 0, z0 - 0.5])
    return w

def okno_wneki(i):
    """okno bębna: ±18,3 × 5,5–65,5 ze ściętymi dolnymi rogami — jednakowe w ścianie 0 i w fałszywych wnękach"""
    u, v0, v1 = OKNO
    return m3.Manifold.batch_hull([prost_sc(i, -u + OKNO_SC, u - OKNO_SC, v0, v0 + 0.01, -1, GR + 1), prost_sc(i, -u, u, v0 + OKNO_SC, v1, -1, GR + 1)])


def pierscien1():
    m = rura(0, Z1)
    for i in (SC_KOGUT,) + OKNA_IMIT: m -= okno_wneki(i)
    m -= walec_sc(SC_KOGUT, 0, SRUBA_V, SRUBA_R0, -1, GR + 1)
    m -= walec_sc(SC_SRUBA, 0, SRUBA_V, SRUBA_R5, -1, GR + 1)
    m -= walec_sc(SC_KORBA, 0, KORBA_V, KORBA_R, -1, GR + 1)
    m += pryzma(koszyki_2d()[0], 0.0, KOSZ2_H)
    for c in USZY[0]: m += ucho(c, 0.0, False, 'przelot')
    for c in USZY[Z1]: m += ucho(c, Z1, True, 'przelot')
    m += listwa_led(0, Z1)
    m -= otwory_wspolne(SC_LED, 0, Z1)
    m += klucz_uchwyt()
    m -= klucz_otwor()
    return sciecie(m)


# ---------------- róg przy pleksie trybów ----------------
# W zamkniętym pudełku róg 5|6 leżącej wieży wypada 0,36 mm od pleksy 3 mm (stary wzór dawał błędnie 2,2). Autor ma pleksę 3 mm
# (2026-12-24), więc ścinamy ten jeden róg płaszczyzną równoległą do pleksy: LUZ_PLEKSA od niej, na całej wysokości wieży.
LUZ_PLEKSA = 1.2
def sciecie(m, luz=LUZ_PLEKSA):
    # wartości zamrożone 2026-12-24: tak wypadała pleksa w pudełku o boku 100. Od pudełka 110 mm ścięcie nie jest potrzebne,
    # ale wieża zostaje bez zmian (autor: „wieżę zostaw jak jest”).
    nx, ny, c0 = -0.8902068729845688, -0.45555649846208496, 64.3240626633889
    return m.trim_by_plane((-ny, -nx, 0.0), -(c0 - luz))


# ---------------- pierścień 2 ----------------
SCIANY_SEG = [0, 2, 3, 4, 5, 6, 7, 8, 9]

def poleczka(i):
    s = KK.STRONA_MIKRO[i] if i in KK.STRONA_MIKRO else 1
    u0, u1 = (-16.0, -KK.WYC_U - 0.2) if s > 0 else (KK.WYC_U + 0.2, 16.0)   # od narożnika 3 mm wolne: tam stoi mikroprzełącznik sąsiedniej ściany
    z1 = POLKA_Z0; z0 = z1 - 4.0; g1 = GR + 6.0
    plyta = prost_sc(i, u0, u1, z0, z1, GR - 0.3, g1)
    lisc = prost_sc(i, u0, u1, z0 - (g1 - GR) - 0.01, z0 - (g1 - GR), GR - 0.3, GR + 0.2)
    return m3.Manifold.batch_hull([plyta, lisc]) ^ WN(z0 - 20, z1)

def pierscien2():
    m = rura(Z1, Z2)
    for i in range(10): m += pryzma(KK.naroze_2d(i) ^ dziesieciokat(AIN + 0.5), Z1, Z2)   # żebra w narożnikach
    for i in SCIANY_SEG:
        s = KK.STRONA_MIKRO[i]
        m -= prost_sc(i, -TOR_U, TOR_U, TOR_V0, TOR_V1, -1, TOR_G6 if i == 6 else TOR_G)   # tor 1,5 mm
        m += prost_sc(i, *(PODK[:2] if s > 0 else (-PODK[1], -PODK[0])), PODK[2], PODK[3], PODK[4] - 0.2, PODK[5])
        m -= prost_sc(i, -SZCZ_U, SZCZ_U, SZCZ_V0 - 0.4, SZCZ_V1 + 0.4, -1, GR + 1)      # szczelina na szyjkę
        m += poleczka(i)
    m += poleczka(SC_LED)
    for c in USZY[Z1]: m += ucho(c, Z1, False, 'pilot')
    for c in USZY[Z2]: m += ucho(c, Z2, True, 'przelot')
    m += listwa_led(Z1, Z2)
    m -= otwory_wspolne(SC_LED, Z1, Z2)
    return sciecie(m)


# ---------------- pierścień 3 + dach ----------------
def pierscien3():
    sc2 = KK.pas([1, 2, 3, 4, 5, 6]) - KK.kolo(KK.E, KK.H)
    m = pryzma(sc2, Z2, KORP)
    for z0, z1 in KK.zakresy(KK.ZW_N, KK.KL_Z0, KK.KL_Z1, 0):
        m += pryzma(KK.knykiec_2d(6), z0 if z0 > KK.KL_Z0 + 0.1 else Z2, z1 if z1 < KK.KL_Z1 - 0.1 else KORP)   # dolny knykieć od samego stołu
    m -= pryzma(kolo(KK.PIN / 2, KK.H, 24), KK.KL_Z0 + KK.ZASL, KORP + 1)              # oś zawiasu: filament od góry, przez dach
    for c in USZY_DACHU: m += ucho(c, KORP, True, 'przelot')
    for c in USZY[Z2]: m += ucho(c, Z2, False, 'pilot')
    m += listwa_led(Z2, KORP)
    m -= otwory_wspolne(SC_LED, Z2, KORP)
    for z in (Z2, Z2 + 32): m += prost_sc(SC_LED, -LED_UK, LED_UK, z, z + 4, PROF_GIN, PROF_GIN + 1.6)   # łączniki za profilem: słupek przy klapce nie stoi sam (dach jest osobno)
    return sciecie(m)

# Dach osobno (autor 2026-12-29: filament duo, wszystkie części wieży drukowane tak, jak stoją — nieobrócone). Pierścień 3 z dachem trzeba by
# było drukować do góry nogami albo z podporami w całym środku. Dach leży spodem na stole, trzymają go 3 wkręty M3 × 6 od środka + klej.
USZY_DACHU = (54, 126, 198)
def dach():
    m = pryzma(dziesieciokat(AP), KORP, KORP + DACH)
    m -= pryzma(kolo(KK.PIN / 2, KK.H, 24), KORP - 1, KORP + DACH + 1)                # oś zawiasu klapki wkładana od góry
    m -= pryzma(kolo(KIEL_D / 2, (0, 0), 48), KORP - 1, KORP + DACH + 1)              # gniazdo kielicha anteny
    for c in USZY_DACHU: b = kat(D(c)); m -= pryzma(kolo(USZY_PIL, (AIN / C18 - 3.6) * b, 24), KORP - 1, KORP + 3.2)   # wkręty od spodu, nie przebijają
    return sciecie(m)

KIEL_CZ, KIEL_LUZ = 6.7, 0.2      # głębokość trójkątnego gniazda (czop anteny 6,6: antena stoi barkiem na płaskim wierzchu), luz na stronę
def kielich():
    """złoty kielich anteny: tuleja w dachu (Ø14), nad dachem kołnierz Ø22 × 6. Od 2026-12-28 (autor: „tylko trójkąt wejdzie, w innej
    pozycji nie będzie można wcisnąć”) wierzch jest płaski i ma sam trójkątny otwór jak w segmentach: wchodzi tylko CZOP anteny, więc
    magnes z czopu stoi ok. 2,5 mm od SS49E. Czujnik leży płasko w kieszeni od spodu (KIEL_DNO nad nim), nóżki wychodzą rowkiem w bok
    i w dół. Druk do góry nogami (wierzchem do stołu), bez podpór."""
    import antena_test as at
    H = DACH + KIEL_H; z0 = H - KIEL_CZ                                        # dno gniazda; niżej KIEL_DNO i kieszeń czujnika
    k = m3.Manifold.cylinder(DACH, KIEL_D / 2 - 0.1, KIEL_D / 2 - 0.1, 48) + m3.Manifold.cylinder(KIEL_H, 11, 10.2, 64).translate([0, 0, DACH])
    tr = at.trojkat(at.TR, at.TR_R, KIEL_LUZ).simplify(0.01); k -= tr.extrude(KIEL_CZ + 1).translate([0, 0, z0])
    for n in range(4): k -= tr.offset(0.15 * (n + 1), m3.JoinType.Round, circular_segments=24).simplify(0.01).extrude(1.0).translate([0, 0, H - 0.6 + 0.15 * n])   # fazka wejścia
    k -= m3.CrossSection.square([4.7, 1.8 + 5.4]).translate([-2.35, -1.8]).extrude(z0 - KIEL_DNO + 1).translate([0, 0, -1])   # kieszeń SS49E (4,1 × 3,0 × 1,6) i miejsce na zagięte nóżki
    return k.translate([0, 0, KORP])


# ---------------- białe ścieżki ----------------
def sciezki_gen(s0, s1, tory, ziarno, n_prob=10, dl_min=25, dl_max=200, okres=None):
    """tory wzdłuż s (poziomo), skoki pod 45° na sąsiedni tor (jak scianka_wzor.sciezki, osie zamienione: (s, v))"""
    najl, najd = None, -1
    for proba in range(n_prob):
        rnd = random.Random(ziarno * 1000 + proba); linie = []
        for _ in range(400):
            i = rnd.randrange(len(tory))
            a = s0 if rnd.random() < 0.2 else rnd.uniform(s0, s1 - dl_min)
            b = s1 if rnd.random() < 0.2 else rnd.uniform(a + dl_min, min(s1, a + dl_max))
            pts = [(a, tory[i])]; s = a
            for _ in range(rnd.choice([1, 2, 2, 3])):
                if b - s - KROK - 8 <= 0: break
                sj = rnd.uniform(s + 4, b - KROK - 4); kier = rnd.choice([-1, 1])
                if not 0 <= i + kier < len(tory): break
                pts += [(sj, tory[i]), (sj + KROK, tory[i + kier])]; i += kier; s = sj + KROK
            pts.append((b, tory[i]))
            seg = list(zip(pts[:-1], pts[1:]))
            if all(_odl_odc(p, q, c, d) >= KROK - 0.05 for (p, q) in seg for l in linie for (c, d) in zip(l[:-1], l[1:])):
                linie.append(pts)
        dl = sum(math.dist(p, q) for l in linie for p, q in zip(l[:-1], l[1:]))
        if dl > najd: najd, najl = dl, linie
    return najl

def zakazy_sciany(i, pier):
    """strefy bez ścieżek na ścianie i (układ u, v): ('p', u0, u1, v0, v1) albo ('k', u, v, r) — z odstępem 2,5 + pół ścieżki"""
    z = []
    if i == SC_LED: z.append(('p', -99, 99, -99, 999))        # ściana 1 = grzbiet z profilem LED, bez ścieżek
    if pier == 1:
        if i == SC_KOGUT: z += [('p', -OKNO[0], OKNO[0], OKNO[1], OKNO[2]), ('k', 0.0, SRUBA_V, SRUBA_R0)]
        if i == SC_SRUBA: z.append(('k', 0.0, SRUBA_V, SRUBA_R5))
        if i == SC_KORBA: z.append(('k', 0.0, KORBA_V, KORBA_R + 3.0))      # oś korby + podkładka
    if pier == 3 and i == 6:                                                # knykcie zawiasu klapki w narożniku 6|7
        uh = float(np.dot(KK.H, os_sciany(6)[1])); z.append(('p', uh - KK.E - 3.0, 99, -99, 999))
    if pier == 3 and i == 7:                                                # ten sam zawias od strony klapki
        uh = float(np.dot(KK.H, os_sciany(7)[1])); z.append(('p', -99, uh + KK.E + 3.0, -99, 999))
    return z

ZAKRESY_V = {1: (5.0, Z1 - 5.0), 3: (Z2 + 5.0, KORP - 5.0)}
S_ZAKR = {1: (1.5 * BOK, 10.5 * BOK), 3: (1.5 * BOK, 6.5 * BOK), 'K': (6.5 * BOK, 10.5 * BOK)}   # obwód rozwinięty: s = i·BOK + u, ściany 2…9, 0 (= 10); szew na ścianie 1 (LED)
SC_KL = (7, 8, 9, 0)

def sciezki_2d(linie):
    """paski (listy punktów albo (punkty, kropka na początku, kropka na końcu)) → rzut 2D"""
    cs = []
    for l in linie:
        pts, k0, k1 = l if isinstance(l[1], bool) else (l, True, True)
        for a, b in zip(pts[:-1], pts[1:]):
            cs.append(m3.CrossSection.batch_hull([m3.CrossSection.circle(SZER / 2, 24).translate(a), m3.CrossSection.circle(SZER / 2, 24).translate(b)]))
        for p, k in ((pts[0], k0), (pts[-1], k1)):
            if k: cs.append(m3.CrossSection.circle(SZER * KROPKA, 24).translate(p))
    return m3.CrossSection.batch_boolean(cs, m3.OpType.Add)

ZIARNO = 25                                          # wybrane z 60 losowań: najbliżej CEL

@functools.lru_cache(None)
def siatka():
    """siatka 1 mm na rozwiniętym obwodzie (s, v): współrzędne i maska wolnych miejsc (poza strefami zakazu, odstęp 2,5 + pół paska)"""
    S, V = np.meshgrid(np.arange(0, 12 * BOK, 1.0), np.arange(0, KORP + 1, 1.0), indexing='ij')
    o = 2.5 + SZER / 2; wolne = (S > 1.5 * BOK + 3) & (S < 10.5 * BOK - 3)
    for ii in range(2, 11):
        for pier, maska in ((1, V < Z1 + 1), (3, V > Z2 - 1)):
            for q in zakazy_sciany(ii % 10, pier):
                if q[0] == 'p': zle = (S > ii * BOK + max(q[1], -BOK / 2) - o) & (S < ii * BOK + min(q[2], BOK / 2) + o) & (V > q[3] - o) & (V < q[4] + o)
                else: zle = np.hypot(S - ii * BOK - q[1], V - q[2]) < q[3] + o
                wolne &= ~(zle & maska)
    return S, V, wolne

def dlugosc(pts): return sum(math.dist(a, b) for a, b in zip(pts[:-1], pts[1:]))

def _losuj(ziarno):
    rnd = random.Random(ziarno); S, V, wolne = siatka()
    d = np.array([-math.sin(D(SKOS)), math.cos(D(SKOS))]); w = np.array([d[1], -d[0]])
    wyn = {1: [], 3: [], 'K': []}; stan = {'odl': np.full(S.shape, 999.0)}
    probki = lambda pts: np.concatenate([np.linspace(a, b, max(2, int(math.dist(a, b)) + 1)) for a, b in zip(pts[:-1], pts[1:])])
    def pasuje(ob, pts, k0, k1, odst):
        z0, z1 = ZAKRESY_V[1 if ob == 1 else 3]; P = probki(pts)
        if P[:, 1].min() < (z0 if k0 else 0) - 0.01 or P[:, 1].max() > (z1 if k1 else KORP) + 0.01: return False
        if P[:, 0].min() < S_ZAKR[ob][0] or P[:, 0].max() > S_ZAKR[ob][1]: return False
        i, j = np.rint(P[:, 0]).astype(int), np.rint(P[:, 1]).astype(int)
        return bool(wolne[i, j].all() and stan['odl'][i, j].min() >= odst)
    def dodaj(ob, pts, k0, k1):
        wyn[ob].append(([tuple(map(float, p)) for p in pts], k0, k1)); o = stan['odl']
        for a, b in zip(pts[:-1], pts[1:]):
            ab = b - a; k = np.clip(((S - a[0]) * ab[0] + (V - a[1]) * ab[1]) / (ab @ ab), 0, 1)
            o = np.minimum(o, np.hypot(a[0] + k * ab[0] - S, a[1] + k * ab[1] - V))
        stan['odl'] = o
    def pasek(p0, dl, skoki, kierunki=(-1, 1)):
        """łamana od p0 wzdłuż skosu, długość dl, tyle skoków o jeden tor w bok (każdy skok = 2 zgięcia)"""
        pts, a, b = [np.array(p0, float)], 0.0, 0.0
        for k in range(skoki):
            zost = skoki - k - 1; do = dl - 5 - KROK - zost * (KROK + 5)
            if do < a + 5: break
            aj = rnd.uniform(a + 5, a + 5 + (do - a - 5) / (zost + 1) * 1.3 if zost else do); kier = rnd.choice(kierunki)
            pts.append(pts[0] + aj * d + b * w); b += kier * KROK; a = aj + KROK; pts.append(pts[0] + a * d + b * w)
        pts.append(pts[0] + dl * d + b * w); return pts
    # 1. w jednej linii przez pierścień 1 i 3 albo klapkę (na łączeniach bez kropek — wyglądają, jakby szły pod segmentami)
    for ob, ile in ((3, 3), ('K', 2)):
        for _ in range(3000):
            if not ile: break
            dol = np.array([rnd.uniform(*S_ZAKR[ob]), Z2 - 0.05]); gora = dol - d * ((Z2 - Z1 - 0.1) / d[1])
            if not S_ZAKR[1][0] < gora[0] < S_ZAKR[1][1]: continue
            a = pasek(gora - rnd.uniform(45, 105) * d, 0, 0)[:1]; a = [a[0], gora]; b = [dol, dol + rnd.uniform(28, 66) * d]
            if pasuje(1, a, True, False, 24.0) and pasuje(ob, b, False, True, 24.0): dodaj(1, a, True, False); dodaj(ob, b, False, True); ile -= 1
    # 2. przez 3 ściany (pierścień 1), 3. długie, 4. krótkie
    v0, v1 = ZAKRESY_V[1]; pelna1 = (v1 - v0) / d[1]; ile = 6
    for _ in range(3000):
        if not ile: break
        dl = rnd.uniform(0.9, 1.0) * pelna1
        pts = pasek((rnd.uniform(*S_ZAKR[1]), v0 if rnd.random() < 0.5 else rnd.uniform(v0, v1 - dl * d[1])), dl, rnd.choice([1, 2, 3]), (-1,))
        if ile_scian((pts,)) >= 3 and pasuje(1, pts, True, True, 11.0): dodaj(1, pts, True, True); ile -= 1
    for ob in (1, 3, 'K'):
        v0, v1 = ZAKRESY_V[1 if ob == 1 else 3]; pelna = (v1 - v0) / d[1]; n = CEL[ob][0]
        for cel, zakr, skoki, odstepy in ((round((0.3 if ob == 1 else 0.4) * n), (0.65 * pelna, 0.95 * pelna), (1, 1, 2, 2) if ob == 1 else (0, 1, 1, 2), (12.0, 10.0, 8.5)), (n, (15.5, 0.4 * pelna), (0, 0, 1), (9.0, 7.5, 6.5, 5.6))):
            for odst in odstepy:
                for _ in range(900):
                    if len(wyn[ob]) >= cel: break
                    dl = rnd.uniform(*zakr); p0 = (rnd.uniform(*S_ZAKR[ob]), v0 if rnd.random() < 0.3 else rnd.uniform(v0, v1 - dl * d[1])); pts = pasek(p0, dl, rnd.choice(skoki))
                    if pasuje(ob, pts, True, True, odst): dodaj(ob, pts, True, True)
    # 5. przedłużanie w wolne miejsca (prosto albo ze zgięciem), aż będzie długość i liczba zgięć z CEL
    for ob in (1, 3, 'K'):
        for _ in range(500):
            n, dl, zg = miara(wyn[ob])
            if dl >= CEL[ob][1] and zg >= CEL[ob][2]: break
            k = rnd.randrange(n); pts, k0, k1 = wyn[ob][k]; koniec = rnd.random() < 0.5
            if not (k1 if koniec else k0): continue
            zn = 1 if koniec else -1; p = np.array(pts[-1 if koniec else 0])
            if zg < CEL[ob][2]: q = p + zn * KROK * d + rnd.choice([-1, 1]) * KROK * w; nowe = [q, q + zn * rnd.uniform(5, 9) * d]
            else: nowe = [p + zn * rnd.uniform(3, 8) * d]
            seg = [p] + nowe
            if not pasuje(ob, seg, True, True, 0): continue
            inne = np.concatenate([probki([np.array(x) for x in l[0]]) for o in wyn for m, l in enumerate(wyn[o]) if (o, m) != (ob, k)])
            if ((probki(seg)[:, None] - inne[None]) ** 2).sum(-1).min() < 5.6 ** 2: continue
            nowe = [tuple(map(float, x)) for x in nowe]
            if len(nowe) == 1: pts = pts[:-1] + nowe if koniec else nowe + pts[1:]
            else: pts = pts + nowe if koniec else nowe[::-1] + pts
            wyn[ob][k] = (pts, k0, k1)
    return wyn

def miara(L): return len(L), round(sum(dlugosc(l[0]) for l in L)), sum(len(l[0]) - 2 for l in L)

def blad(w):
    """odległość układu od celów CEL (liczba, długość, zgięcia)"""
    e = 0.0
    for ob, c in CEL.items():
        m = miara(w[ob]); e += 8 * abs(m[0] - c[0]) / c[0] + abs(m[1] - c[1]) / c[1] + 2 * max(0, c[2] - m[2]) / c[2] + 0.5 * max(0, m[2] - c[2]) / c[2]
    return e

@functools.lru_cache(None)
def sciezki_skos():
    """skośne paski na całym obwodzie naraz: przechodzą przez krawędzie ścian (część przez 2–3 ściany).
    Zwraca {obszar: [(punkty, kropka na początku, kropka na końcu)]}"""
    return _losuj(ZIARNO)

def ile_scian(l): return int(round(max(p[0] for p in l[0]) / BOK) - round(min(p[0] for p in l[0]) / BOK)) + 1

# relief (autor 2026-12-23): białe paski raz lekko WYPUKŁE, raz lekko WKLĘSŁE; skos 30° bez zmian, przekrój i zgięcia
# ZAOKRĄGLONE (wałeczek / rowek z łuku) — druk bez podpór
REL_H = 0.3                                          # ile wystaje / ile jest zagłębione
REL_R = 0.6                                          # pół szerokości przy licu ściany (pasek 1,2 mm)
REL_K = 1.2                                          # kropki na końcach: promień przy licu
REL_ZG = 2.0                                         # zaokrąglenie zgięć: ile mm przed i za załamaniem zaczyna się łuk
_RL = (REL_R ** 2 + REL_H ** 2) / (2 * REL_H)        # promień łuku przekroju
LUK = [(h, math.sqrt(_RL ** 2 - (_RL - REL_H + h) ** 2)) for h in (0.0, 0.08, 0.15, 0.21, 0.26, 0.29)]   # (wysokość nad licem, pół szerokości)

def zaokr_zgiecia(pts):
    """łamana z zaokrąglonymi zgięciami"""
    out = [tuple(pts[0])]
    for a, b, c in zip(pts[:-2], pts[1:-1], pts[2:]):
        d1, d2 = math.dist(a, b), math.dist(b, c); t = min(REL_ZG, d1 * 0.45, d2 * 0.45)
        p = [b[k] + (a[k] - b[k]) * t / d1 for k in (0, 1)]; q = [b[k] + (c[k] - b[k]) * t / d2 for k in (0, 1)]
        out += [tuple((1 - s) ** 2 * p[k] + 2 * s * (1 - s) * b[k] + s * s * q[k] for k in (0, 1)) for s in (0, 0.25, 0.5, 0.75, 1)]
    return out + [tuple(pts[-1])]

@functools.lru_cache(None)
def typy_paskow():
    """{obszar: ['wyp' | 'wkl', …]} — na przemian z sąsiadami. Zawsze wklęsłe: na ścianie 0 (na niej wieża leży na blacie)
    i na kluczu zasilania (druk licem do stołu). Paski w jednej linii przez pierścień 1 i 3 / klapkę mają ten sam typ."""
    LIN = sciezki_skos(); wez = {}
    pary = {('K', k): (1, 3 + k) for k in range(2)}; pary.update({(3, k): (1, k) for k in range(3)})
    for ob in (1, 3, 'K'):
        for k, l in enumerate(LIN[ob]): wez.setdefault(pary.get((ob, k), (ob, k)), []).append(l[0])
    P = {q: np.concatenate([np.linspace(a, b, max(2, int(math.dist(a, b) / 2) + 1)) for l in ls for a, b in zip(l[:-1], l[1:])]) for q, ls in wez.items()}
    typ, us = {}, SC_USB * BOK + KL_U
    for q, p in P.items():
        klucz = (np.abs(p[:, 0] - us) < KL_W / 2 + 3) & (p[:, 1] < KL_V0 + KL_H + 3)
        if p[:, 0].max() > 9.5 * BOK - 2.5 or klucz.any(): typ[q] = -1
    for q in sorted((q for q in P if q not in typ), key=lambda q: (P[q][:, 0].mean(), P[q][:, 1].mean())):
        g = 0.0
        for r, z in typ.items():
            d = math.sqrt(((P[q][::3, None] - P[r][None, ::3]) ** 2).sum(-1).min()); g += z / max(d, 4.0) ** 2
        typ[q] = 1 if g <= 0 else -1
    return {ob: ['wyp' if typ[pary.get((ob, k), (ob, k))] > 0 else 'wkl' for k in range(len(LIN[ob]))] for ob in (1, 3, 'K')}

def bryla_paska(l, przekroj):
    """pasek jako bryła w układzie (s, v, g): przekroj = [(g, pół szerokości, promień kropki), …]"""
    pts, k0, k1 = l; pts = zaokr_zgiecia(pts); cz = []
    pl = lambda r, p, g: m3.Manifold.cylinder(0.001, r, r, 24).translate([p[0], p[1], g])
    for a, b in zip(pts[:-1], pts[1:]): cz.append(m3.Manifold.batch_hull([pl(r, p, g) for g, r, _ in przekroj for p in (a, b)]))
    for p, k in ((pts[0], k0), (pts[-1], k1)):
        if k: cz.append(m3.Manifold.batch_hull([pl(r, p, g) for g, _, r in przekroj]))
    return m3.Manifold.batch_boolean(cz, m3.OpType.Add)

def przekroje(d=0.0):
    """(wypukły, wkładka wklęsłego, rowek we wkładce)"""
    R, K = REL_R + d, REL_K + d; k_ = REL_K - REL_R
    return ([(WGL, R, K)] + [(-h - 0.02, r + d, r + d + k_) for h, r in LUK],      # 0,02: załamanie tuż nad licem, nie w licu (inaczej okruchy w STL)
            [(WGL + REL_H, R, K), (-0.5, R, K)],
            [(-0.4, R - 0.03, K - 0.03)] + [(h + 0.02, r + d - 0.03, r + d + k_ - 0.03) for h, r in LUK])

@functools.lru_cache(None)
def sciezki_scian():
    """relief pasków: bryly = {obszar: (wypukłe, wkładki wklęsłych, rowki)} dla pierścieni 1, 3 i klapki ('K'); lok = to samo w układzie ściany
    {(pierścień, ściana): (…)}; rzuty = {(pierścień, ściana): {'wyp': CrossSection, 'wkl': …}} do rysunku"""
    LIN, TYP = sciezki_skos(), typy_paskow(); rzuty, lok = {}, {}; bryly = {}
    for ob, sciany, z0, z1 in ((1, (0, 2, 3, 4, 5, 6, 7, 8, 9), 0.0, Z1), (3, (2, 3, 4, 5, 6), Z2, KORP), ('K', SC_KL, KK.KL_Z0, KK.KL_Z1)):
        suma = [[], [], []]
        for i in sciany:
            ii = i if i > 1 else i + 10; d = 0.005 * (ii % 2)       # co druga ściana 5 µm grubiej: na narożniku punkty dwóch ścian nie zlewają się po zapisie do STL
            wyc = m3.Manifold.cube([BOK + 0.4, z1 - z0, 6.0]).translate([(ii - 0.5) * BOK - 0.2, z0, -3.0]); cz = [[], [], []]; rz = {'wyp': [], 'wkl': []}
            for l, ty in zip(LIN[ob], TYP[ob]):
                ss = [p[0] for p in l[0]]
                if max(ss) < (ii - 0.5) * BOK - 2 or min(ss) > (ii + 0.5) * BOK + 2: continue
                pr = przekroje(d); rz[ty].append((zaokr_zgiecia(l[0]), l[1], l[2]))
                if ty == 'wyp': cz[0].append(bryla_paska(l, pr[0]))
                else: cz[1].append(bryla_paska(l, pr[1])); cz[2].append(bryla_paska(l, pr[2]))
            m = tuple((m3.Manifold.batch_boolean(c, m3.OpType.Add) ^ wyc).translate([-ii * BOK, 0, 0]) if c else m3.Manifold() for c in cz)
            pier = 1 if ob == 1 else 3; lok[(pier, i)] = m
            pole = m3.CrossSection.square([BOK, z1 - z0]).translate([(ii - 0.5) * BOK, z0])
            rzuty[(pier, i)] = {k: (sciezki_2d(v) ^ pole).translate([-ii * BOK, 0]) for k, v in rz.items() if v}
            for k in range(3):
                if m[k].volume() > 0: suma[k].append(na_scianie(i, m[k]))
        bryly[ob] = tuple(m3.Manifold.batch_boolean(s, m3.OpType.Add) if s else m3.Manifold() for s in suma)
    return bryly, rzuty, lok

def do_stl(m):
    """bryła, która po zapisie do STL (float32) i wczytaniu zostaje szczelna: punkty bliższe niż siatka 1–10 µm sklejone,
    zdegenerowane trójkąty i pary przeciwnych trójkątów usunięte; gdy się nie da — bez zmian"""
    me = m.to_mesh(); V0, F0 = np.asarray(me.vert_properties)[:, :3].astype(np.float64), np.asarray(me.tri_verts)
    for siatka in (0.0, 0.001, 0.002, 0.003, 0.005, 0.01):
        V = np.round(V0 / siatka) * siatka if siatka else V0
        V, nr = np.unique(V.astype(np.float32), axis=0, return_inverse=True); F = nr.reshape(-1)[F0]
        F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 2] != F[:, 0])]
        _, kl, ile = np.unique(np.sort(F, axis=1), axis=0, return_inverse=True, return_counts=True); F = F[ile[kl.reshape(-1)] == 1]
        kr = np.sort(F[:, [0, 1, 1, 2, 2, 0]].reshape(-1, 2), axis=1)
        if (np.unique(kr, axis=0, return_counts=True)[1] == 2).all():
            k = m3.Manifold(m3.Mesh(V.astype(np.float32), F.astype(np.uint32)))
            if k.status() == m3.Error.NoError and abs(k.volume() - m.volume()) < 1.0: return k
    return m

def zloz(P, relief, rog=False):
    """(baza, biały) z kształtu P i reliefu (wypukłe, wkładki, rowki)"""
    wyp, wkl, row = relief
    baza, bialy = P - wyp - wkl, wyp + ((wkl ^ P) - row)          # rowek leży cały we wkładce, bazy nie trzeba nim ciąć drugi raz
    if rog: baza, bialy = sciecie(baza), sciecie(bialy)            # pierścienie: ścięty róg 5|6
    return tuple(m3.Manifold.compose([c for c in m.decompose() if c.volume() >= 0.5]) for m in (baza, bialy))

def sciezki_dachu():
    R = AP - 4.0; tory = [k * KROK for k in range(-12, 13)]
    linie = sciezki_gen(-R, R, tory, 77, n_prob=12, dl_min=18, dl_max=70)
    pole = dziesieciokat(AP - 3.5)
    def dobra(l):
        for p, q in zip(l[:-1], l[1:]):
            for t in np.linspace(0, 1, max(2, int(math.dist(p, q)))):
                x, y = p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])
                if math.hypot(x, y) < 14.5 or math.hypot(x - KK.H[0], y - KK.H[1]) < 5.0: return False
                if any(abs(x * math.sin(D(36 * i)) + y * math.cos(D(36 * i))) > AP - 6.0 for i in range(10)): return False
        return True
    linie = [l for l in linie if dobra(l)]                         # dwa razy mniej, potem +10 % i więcej zgięć (autor 2026-12-22):
    linie = linie[::2] + sorted(linie[1::2], key=len)[-1:]         # co drugi + najbardziej pogięty z pominiętych
    # dach drukuje się na stole, więc paski tylko wklęsłe (jak na kluczu): wkładka i rowek
    G = KORP + DACH                                                # g = 0 na dachu, w głąb w dół
    wkl, row = (m3.Manifold.batch_boolean([bryla_paska((l, True, True), p) for l in linie], m3.OpType.Add).mirror([0, 0, 1]).translate([0, 0, G]) for p in przekroje()[1:])
    return (m3.Manifold(), wkl, row), linie


# ---------------- segment, ślizg, wkładki LED ----------------
def segment():
    """segment: płytka 37 × 40 × 1,5 (lico do stołu, z = 0 = lico), szyjka 3,2 × 12 do ślizgu (wchodzi 1 mm w ślizg)"""
    s = m3.Manifold.cube([SEG_W, SEG_H, SEG_T]).translate([-SEG_W / 2, 0, 0])
    s += m3.Manifold.cube([2 * SZYJ_U, SZYJ_V1 - SZYJ_V0, SL_G0 - SEG_T + 1.0]).translate([-SZYJ_U, SZYJ_V0, SEG_T - 0.01])
    return s

# paski zasłaniające szczelinę (autor 2027-01-01: „przesuwam segment i widać prześwit w wieży”): jadą razem ze ślizgiem, po 17,8 w górę i w dół.
# Na trzech ścianach dolny pasek trzeba skrócić nożyczkami przy nacięciu, bo niżej coś stoi za ścianą: 0 nakrętka śrubokręta, 5 jego kołnierz, 8 korba.
PAS_U, PAS_T, PAS_V = 4.0, 0.8, (-17.8, 57.8)
PAS_CIECIE = {0: -3.1, 5: round(SRUBA_V + AN.RURA_D / 2 + 2.0 + 0.5 - SEG_V_DOL, 1), 8: -14.1}   # v dolnego końca po skróceniu


def paski(strona=1, dol=None):
    a, b = PAS_V; f = 0.5                            # końce ścięte od strony ściany, żeby nie zaczepiały o łączenia pierścieni
    p = m3.CrossSection([[(a, f), (a + f, 0), (b - f, 0), (b, f), (b, PAS_T), (a, PAS_T)]], m3.FillRule.NonZero).extrude(2 * PAS_U)   # (v, g) wzdłuż u
    p = p.transform(np.array([[0, 0, 1, -PAS_U], [1, 0, 0, 0], [0, 1, 0, SL_G0]], float))
    for i, v in PAS_CIECIE.items():
        if KK.STRONA_MIKRO[i] == strona:
            for s in (-1, 1): p -= m3.Manifold.cylinder(PAS_T + 1, 0.9, 0.9, 4).translate([s * PAS_U, v, SL_G0 - 0.5])
    return p if dol is None else p.trim_by_plane([0, 1, 0], dol)


def slizg(strona=1, cof=0.0, dol=None):
    """ślizg za ścianą (układ segmentu: u, v od dołu segmentu, g od lica); garb po stronie mikroprzełącznika.
    cof: o ile mm garb cofnięty od mikroprzełącznika (próbki, autor 2027-01-01: rolka za bardzo wystaje, garb nie przechodzi);
    dol: dolny pasek skrócony do tej wysokości (PAS_CIECIE)"""
    v0, va, vb, v1, ug, g0, g1 = GARB; ub = SL_U - 0.5 - cof
    s = m3.Manifold.cube([2 * SL_U, SL_V1 - SL_V0, SL_T]).translate([-SL_U, SL_V0, SL_G0])
    if cof:                                          # bok pod rolką też cofnięty; zostaje warga 1,2 przy ścianie (prowadzi, rolka jej nie sięga)
        s -= m3.Manifold.cube([SL_U, SL_V1 - SL_V0 + 2, SL_T]).translate([max(ub + 0.5, SZYJ_U + 1.4), SL_V0 - 1, SL_G0 + 1.2])
    prof = wiel([(ub, v0), (ug - cof, va), (ug - cof, vb), (ub, v1)])
    l = -3.0 if cof else 0.5
    s += prof.extrude(g1 - g0).translate([0, 0, g0]) + m3.Manifold.cube([ub + 0.5 - l, v1 - v0, g1 - g0]).translate([l, v0, g0])
    # kieszeń na szyjkę wycinana NA KOŃCU: do 2027-01-01 podstawa garbu zasypywała jej róg (ząbek 1,3 × 2,2, segment nie wchodził).
    # Od 2027-01-01 NA WYLOT (autor: łatwiej skleić) — klej od tyłu, szyjka wchodzi 1 mm
    s -= m3.Manifold.cube([2 * SZYJ_U + 0.4, SZYJ_V1 - SZYJ_V0 + 0.4, 12]).translate([-SZYJ_U - 0.2, SZYJ_V0 - 0.2, SL_G0 - 1])
    s = s if strona > 0 else s.mirror([1, 0, 0])
    return s + (paski(strona, dol) - m3.Manifold.cube([2 * SZYJ_U + 0.4, SL_V1 - SL_V0, 9]).translate([-SZYJ_U - 0.2, SL_V0, SL_G0 - 1]))

def slizg_druk(L, cof=0.0):
    """ślizg tak, jak się go drukuje: wieża w druku jest odbita, więc 'L' = odbity ślizg strony +1 (ściany 0, 2, 4, 6–9), 'P' = odbity strony −1 (3, 5)"""
    return slizg(1 if L == 'L' else -1, cof).mirror([1, 0, 0])

def segment_w_wiezy(i, gora):
    v = SEG_V_DOL + (SKOK if gora else 0)
    return na_scianie(i, segment().translate([0, v, 0])), na_scianie(i, slizg(KK.STRONA_MIKRO[i], 0, PAS_CIECIE.get(i)).translate([0, v, 0]))



# ---------------- zapis ----------------
# Autor 2026-12-24 („Tak, odbij pliki”): pasek LED ma być po stronie nieba, korba i klapka kryptexu po stronie trybów. Geometria wieży jest
# liczona jak dotąd (ściany 1, 2, 3… w lewo od ściany 0), a ODBITA dopiero przy zapisie: w druku ściany 1, 2, 3… idą w PRAWO, patrząc z planszy.
# Nie odbijać: gwintów śrubokrętu, cyfr kryptexu, gwiazdozbiorów, bębna z kieszeniami (działa tak samo w odbitej wieży).
def odbij(m): return m.mirror([1, 0, 0])


def zapisz(m, nazwa, obrot=False):
    if obrot: m = m.rotate([180, 0, 0])
    b = m.bounding_box(); m = m.translate([-(b[0] + b[3]) / 2, -(b[1] + b[4]) / 2, -b[2]])
    me = m.to_mesh()
    t = trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False)
    t.export(os.path.join(OUT, nazwa))
    bb = m.bounding_box()
    print(f'  {nazwa:30s} {bb[3]-bb[0]:6.1f} × {bb[4]-bb[1]:6.1f} × {bb[5]-bb[2]:6.1f} mm  {m.volume()/1000:6.1f} cm³  '
          f'genus {m.genus()}  szczelny {t.is_watertight}')
    return t


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    os.makedirs(OUT, exist_ok=True)
    print('budowa pierścieni…')
    P1, P2, P3, DA = pierscien1(), pierscien2(), pierscien3(), dach()
    BS, LS, LOK = sciezki_scian(); BD, linie_d = sciezki_dachu()
    R3 = BS[3]
    (P1b, B1), (P3b, B3) = zloz(P1, BS[1], True), zloz(P3, R3, True)
    print('baza / biały, część wspólna (mm³): pierścień 1', round((P1b ^ B1).volume(), 3), '| pierścień 3', round((P3b ^ B3).volume(), 3),
          '| braki poza rowkami', round((P1 - P1b - B1 - BS[1][2]).volume(), 3), round((P3 - P3b - B3 - R3[2]).volume(), 3),
          '| wypukłe ponad lico', round((B1 - dziesieciokat(AP).extrude(KORP)).volume()), 'mm³')
    KIEL = kielich()

    print('pliki (cad/stl/wieza):')
    # białe części zapisane w tym samym układzie co baza (żeby w slicerze się nałożyły): przesunięcie jak baza
    def para(baza, biale, nazwa, obrot):
        baza, biale = odbij(baza), odbij(biale)
        bb = (baza.rotate([180, 0, 0]) if obrot else baza).bounding_box()
        d = [-(bb[0] + bb[3]) / 2, -(bb[1] + bb[4]) / 2, -bb[2]]
        for m, n in ((baza, nazwa + '_baza.stl'), (biale, nazwa + '_bialy.stl')):
            mm = do_stl((m.rotate([180, 0, 0]) if obrot else m).translate(d))
            me = mm.to_mesh()
            t = trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False)
            t.export(os.path.join(OUT, n)); b = mm.bounding_box()
            print(f'  {n:30s} {b[3]-b[0]:6.1f} × {b[4]-b[1]:6.1f} × {b[5]-b[2]:6.1f} mm  {mm.volume()/1000:6.1f} cm³  szczelny {t.is_watertight}, po wczytaniu z pliku {trimesh.load(os.path.join(OUT, n)).is_watertight}')
    # pierścienie 1 i 3 oraz klucz zasilania drukuje się z wieza_v2 (wieza_pionowa.py); stare pliki stąd usunięte 2026-12-25
    zapisz(do_stl(odbij(P2)), 'wieza_2_srodek.stl')
    zapisz(KIEL, 'kielich_anteny.stl', obrot=True)
    zapisz(segment(), 'segment.stl')
    zapisz(slizg_druk('P'), 'slizg_P.stl'); zapisz(slizg_druk('L'), 'slizg_L.stl')
    for k in (1, 2, 3):                                   # mleczne wkładki zastąpił profil aluminiowy (2026-12-17)
        if os.path.exists(os.path.join(OUT, f'wkladka_led_{k}.stl')): os.remove(os.path.join(OUT, f'wkladka_led_{k}.stl'))
    # test prowadnicy: wycinek pierścienia 2 przy ścianie 4 (mikroprzełącznik po stronie +u) + segment i ślizg_P
    klin = wiel([(0, 0), 75 * kat(D(144 - 26)), 75 * kat(D(144)), 75 * kat(D(144 + 26))])
    TEST = P2 ^ pryzma(klin, Z1 - 1, Z2 + 1)
    zapisz(do_stl(odbij(TEST)), 'test_prowadnicy.stl')          # po odbiciu mikroprzełącznik po stronie −u → slizg_L
    # testy (autor 2026-12-19): wycinek ściany 1 z kanałem profilu LED (30 mm, z wargami) i wycinek ściany 4 z uchwytem klucza zasilania
    klin1 = wiel([(0, 0), 75 * kat(D(36 - 20)), 75 * kat(D(36)), 75 * kat(D(36 + 20))])
    TP = P2 ^ pryzma(klin1, Z1 + 30, Z1 + 60)
    TP = sum((c for c in TP.decompose() if c.volume() > 50), m3.Manifold())      # bez okruchów sąsiednich elementów
    TP += pryzma(TP.slice(Z1 + 31).hull(), Z1 + 30, Z1 + 31.6)                   # podłoga 1,6 mm łączy obie połowy ściany (jak zaślepka)
    TP += prost_sc(SC_LED, -LED_UK, LED_UK, Z1 + 30, Z1 + 60, PROF_GIN, PROF_GIN + 1.6)   # autor 2026-12-19: połowy złączone od środka na całej wysokości (szerokość kanału trzyma się sztywno)
    zapisz(TP, 'test_profilu_led.stl')
    klin4 = wiel([(0, 0), 75 * kat(D(144 - 20)), 75 * kat(D(144)), 75 * kat(D(144 + 20))])
    zk = klucz_uchwyt().bounding_box()[5] + 4.0
    zapisz(do_stl(odbij((P1b + B1) ^ pryzma(klin4, -1, zk))), 'test_klucza_usb.stl')
    # klucz zasilania: skorupa (srebrno-złota) + białe ścieżki ściany 4 przechodzące przez lico (licem do stołu), wkładka ze złączem
    KZ, KWK = klucz_zasilania(), klucz_wklad()
    assert LOK[(1, SC_USB)][0].volume() == 0 or (LOK[(1, SC_USB)][0] ^ KZ).volume() == 0, 'wypukły pasek na kluczu'
    KZb, KZB = zloz(KZ, (m3.Manifold(),) + LOK[(1, SC_USB)][1:])
    zapisz(KWK, 'klucz_zasilania_wklad.stl', obrot=True)

    # ---------------- kontrole ----------------
    print('kontrole (objętość wspólna, mm³):')
    def kol(a, b): return round((a ^ b).volume(), 3)
    WIEZA = P1 + P2 + P3 + DA
    # klapka kryptexu: zamknięta i otwarta
    KL, KLL = KK.klapka(); KL = KL + KLL
    print('  klapka zamknięta / pierścień 2, 3:', kol(KL, P2), kol(KL, P3))
    for th in (25, 50, 75):
        klo = KL.translate([-KK.H[0], -KK.H[1], 0]).rotate([0, 0, th * (1 if np.degrees(KK.TH[-1]) > 0 else -1)]).translate([KK.H[0], KK.H[1], 0])
        print(f'  klapka otwarta {th}° / pierścień 3:', kol(klo, P3), '/ pierścień 2:', kol(klo, P2))
    # półka kryptexu (z wycięciami) na półeczkach
    sl, hall = KK.slupki_xy()
    zaj = m3.CrossSection()
    for c in sl + [hall]: zaj += kolo(KK.SL_R + 1.0, c)
    sgk = None
    for kk in range(0, 360, 5):
        korpus, ucha, uszy = KK.serwo_2d(kk)
        if ((korpus + ucha).offset(1.0) ^ zaj).area() < 1e-3 and ((korpus + ucha) - dziesieciokat(AIN - 3)).area() < 1e-3: sgk = kk; break
    PL = KK.polka(sgk)
    print('  półka kryptexu / pierścień 2:', kol(PL, P2), '| półka stoi na półeczkach (styk):', kol(PL.translate([0, 0, -0.3]), P2) > 0)
    # segmenty i ślizgi
    for gora in (False, True):
        s_k, m_k, pl_k, k_k = 0.0, 0.0, 0.0, 0.0
        for i in SCIANY_SEG:
            sg, sz = segment_w_wiezy(i, gora)
            s_k += kol(sg + sz, P2); k_k += kol(sg, sz)
            s = KK.STRONA_MIKRO[i]; u0, u1 = (MIKRO[0], MIKRO[1]) if s > 0 else (-MIKRO[1], -MIKRO[0])
            mk = prost_sc(i, u0, u1, MIKRO[2], MIKRO[3], MIKRO[4], MIKRO[5])
            m_k += kol(sz, mk); pl_k += kol(sz + sg, PL)
        print(f'  segmenty {"w górze" if gora else "na dole"}: / pierścień 2 {s_k:.3f}, ślizg / mikroprzełącznik {m_k:.3f}, / półka {pl_k:.3f}, szyjka segmentu / ślizg {k_k:.3f}')
    mk_all = m3.Manifold()
    for i in SCIANY_SEG:
        s = KK.STRONA_MIKRO[i]; u0, u1 = (MIKRO[0], MIKRO[1]) if s > 0 else (-MIKRO[1], -MIKRO[0])
        mk_all += prost_sc(i, u0, u1, MIKRO[2], MIKRO[3], MIKRO[4], MIKRO[5])
    print('  mikroprzełączniki / pierścień 2:', kol(mk_all, P2), '/ półka:', kol(mk_all, PL))
    # garb w górze sięga rolki: garb na wysokości mikroprzełącznika
    gv = (SEG_V_DOL + SKOK + GARB[0], SEG_V_DOL + SKOK + GARB[3])
    print(f'  garb w górnej pozycji: v {gv[0]:.1f}–{gv[1]:.1f}, szczyt do u {GARB[4]} (lico mikroprzełącznika u {MIKRO[0]}), mikro v {MIKRO[2]}–{MIKRO[3]}')
    # kryptex (walec) i kielich
    KXW = m3.Manifold.cylinder(62.0, KX.R_ZEW, KX.R_ZEW, 96).translate([0, 0, KK.KX_Z0])
    print('  kryptex Ø80 / pierścień 3:', kol(KXW, P3), '| / kielich:', kol(KXW, KIEL), '| kielich / dach:', kol(KIEL, DA), '| dach / pierścień 3, kryptex:', kol(DA, P3), kol(DA, KXW))
    # bęben: największy promień, który się mieści (oś przy ścianie 0, szczelina 1,5), do wysokości 70
    def beben(R): return m3.Manifold.cylinder(70.0, R, R, 96).translate([0, AIN - 1.5 - R, 0])
    Rmax = 30.0
    for R in np.arange(30, 52, 0.5):
        if kol(beben(R), P1) == 0: Rmax = R
        else: break
    print(f'  bęben: największy Ø bez kolizji z pierścieniem 1 (koszyki, uszy) = {2 * Rmax:.0f} mm (oś {AIN - 1.5 - Rmax:.1f} mm od środka)')
    # koszyki: koszyk 77 mm w środku ramki
    kos = pryzma(koszyki_2d()[1].offset(-0.1), 0.0, 77.0)
    print(f'  2 koszyki 18650 za ścianą 5: / pierścień 1 {kol(kos, P1)} | / bęben Ø90 {kol(kos, beben(45))}')
    # śrubokręt w poprzek (nakrętka z lejkiem na ścianie 0, rura, kołnierz na ścianie 5) — obwiednia
    def wzdluz(r, g0, g1):
        return m3.Manifold.cylinder(g1 - g0, r, r, 48).rotate([90, 0, 0]).translate([0, AP - g0, SRUBA_V])
    SR = wzdluz(AN.NAKR_KOL_D / 2, GR, GR + 2) + wzdluz(AN.NAKR_D / 2, GR, GR + 10) + wzdluz(AN.RURA_D / 2 + 2.4, GR, AN.LEJEK_H + 6) \
        + wzdluz(AN.RURA_D / 2, GR, 2 * AP - GR) + wzdluz(AN.RURA_D / 2 + 2.0, 2 * AP - GR - 6, 2 * AP - GR)
    print('  śrubokręt (nakrętka, rura, kołnierz) / pierścień 1, 2:', kol(SR, P1), kol(SR, P2), '| nakrętka sięga z', round(SRUBA_V + AN.NAKR_KOL_D / 2, 1))
    # korba (mostek enkodera, cad/korba_enkoder.py): obwiednia u ±18,5 (stopki 5 mm), 41 mm w głąb, z 73–97
    KOR = prost_sc(SC_KORBA, -18.5, 18.5, 73, 97, GR + 0.01, GR + 38)
    print('  korba z mostkiem / pierścień 1:', kol(KOR, P1))
    # pasek LED: profil aluminiowy w kanale (cała wysokość)
    PR = profil_led()
    print('  profil LED 14,4 × 8,2 / pierścienie 1, 2, 3:', kol(PR, P1), kol(PR, P2), kol(PR, P3))
    # łączenia: uszy niższego i wyższego pierścienia się stykają, otwory współosiowe
    print('  pierścień 1 / 2:', kol(P1, P2), '| 2 / 3:', kol(P2, P3))
    # klucz zasilania w ścianie 4
    KZW = na_scianie(SC_USB, KZ + KWK)
    poza = pryzma(dziesieciokat(AP + 30) - dziesieciokat(AP), -1, Z1 + 1)
    zl_pin = na_scianie(SC_USB, stadion_v(BK.ZL_L, BK.ZL_W).extrude(BK.ZL_H).translate([0, 0, KL_L + 0.01]))
    kosz_all = m3.Manifold()
    kosz_all += pryzma(koszyki_2d()[1], 0.0, 77.0)
    print('  uchwyt klucza / ogniwa 18650 w koszykach:', kol(klucz_uchwyt(), kosz_all), '| / bęben Ø90:', kol(klucz_uchwyt(), beben(45)))
    print('  klucz zasilania: klucz + wkładka / pierścień 1:', kol(KZW, P1), '| wkładka / klucz:', kol(KWK, KZ),
          '| uchwyt poza ścianą:', kol(klucz_uchwyt(), poza), '| złącze z pinami w gnieździe / pierścień 1:', kol(zl_pin, P1),
          f'| białe na licu klucza {(LS[(1, SC_USB)]['wkl'] ^ KZ.slice(0.01)).area():.0f} mm² z {KL_W * KL_H:.0f} | lico w ścianie: u {KL_U - KL_W / 2:.1f}…{KL_U + KL_W / 2:.1f}, v {KL_V0:.0f}–{KL_V0 + KL_H:.0f} (pod nim USB-C: u {USB_U:.1f}, v {USB[1]}–{USB[2]}, wnęka 3 mm)')
    # białe: ile warstw (0,2 mm) z białym
    def warstwy(m, obrot=False):
        b = m.bounding_box(); return int(round((b[5] - b[2]) / 0.2))
    LIN = sciezki_skos()
    TYP = typy_paskow()
    for p, n_ in ((1, 'pierścień 1'), (3, 'pierścień 3'), ('K', 'klapka kryptexu')):
        m_ = miara(LIN[p]); print(f'  białe skośne ({SKOS:.0f}° od pionu, {SZER} mm), {n_}: {m_[0]} pasków, {m_[1]} mm, {m_[2]} zgięć; przez 1/2/3 ściany: {[sum(ile_scian(l) == k for l in LIN[p]) for k in (1, 2, 3)]}')
        print(f'     wypukłe {TYP[p].count("wyp")}, wklęsłe {TYP[p].count("wkl")}')
    print(f'  dach: {len(linie_d)} pasków, zgięcia {[len(l) - 2 for l in linie_d]}')

    # ---------------- podgląd ----------------
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle, Circle, Polygon as Pg
    ZL, ZL2, BI, CIE = '#c9a24a', '#a8a8ac', '#f4f2ea', '#3a2e22'
    fig = plt.figure(figsize=(22, 13.5))
    ax = fig.add_axes([0.02, 0.06, 0.6, 0.86])
    # rozwinięte ściany od zewnątrz (s = obwód, ściana i od s = i·BOK − BOK/2)
    for i in range(10):
        s0 = i * BOK - BOK / 2
        for z0, z1, kol in ((0, Z1, ZL), (Z1, Z2, ZL2), (Z2, KORP, ZL)):
            if z0 >= Z2 and i in KK.SCIANY_KL: continue
            ax.add_patch(Rectangle((s0, z0), BOK, z1 - z0, fc=kol, ec='#6b5420', lw=0.6))
        if i in KK.SCIANY_KL:
            ax.add_patch(Rectangle((s0, Z2 + 0.4), BOK, KORP - Z2 - 0.8, fc='#d9c48a', ec='#6b5420', lw=0.6, hatch='//', alpha=0.8))
        for (pier, j), l in LS.items():
            if j == i:
                for ty, cs in l.items():
                    for poly in cs.translate([i * BOK, 0]).to_polygons(): ax.add_patch(Pg(np.asarray(poly), closed=True, fc='#ffffff' if ty == 'wyp' else '#cfd6df', ec='none'))
        c = s0 + BOK / 2
        if i in SCIANY_SEG:
            ax.add_patch(Rectangle((c - TOR_U, TOR_V0), 2 * TOR_U, TOR_V1 - TOR_V0, fc='#8a8a8e', ec='none'))
            ax.add_patch(Rectangle((c - SEG_W / 2, SEG_V_DOL), SEG_W, SEG_H, fc='#2b2b2b', ec=ZL, lw=1))
            ax.add_patch(Rectangle((c - SEG_W / 2, SEG_V_DOL + SKOK), SEG_W, SEG_H, fc='none', ec='#2b2b2b', lw=0.8, ls=':'))
        if i == SC_LED: ax.add_patch(Rectangle((c - LED_U, LED_V0), 2 * LED_U, LED_V1 - LED_V0, fc='#fffbe6', ec='#bbb', lw=0.6))
        if i == SC_KOGUT:
            ax.add_patch(Rectangle((c - OKNO[0], OKNO[1]), 2 * OKNO[0], OKNO[2] - OKNO[1], fc=CIE, ec='none'))
            ax.add_patch(Circle((c, SRUBA_V), SRUBA_R0, fc=CIE))
        if i == SC_SRUBA: ax.add_patch(Circle((c, SRUBA_V), 11, fc='#e2b23a', ec='#8a6a2c'))
        if i == SC_KORBA: ax.add_patch(Circle((c, KORBA_V), 9, fc='#e2b23a', ec='#8a6a2c'))
        if i == SC_USB: ax.add_patch(Rectangle((c + KL_U - KL_W / 2, KL_V0), KL_W, KL_H, fc='none', ec=CIE, lw=1.0, ls='--'))
        ax.text(c, -9, f'ściana {i}', ha='center', fontsize=8.5)
    obw = 10 * BOK
    ramka = m3.CrossSection.square([obw, 300]).translate([-BOK / 2, -10])
    ax.add_patch(Rectangle((-BOK / 2, KORP), obw, DACH, fc=ZL, ec='#6b5420', lw=0.6))
    # widok OD ZEWNĄTRZ: oś s odwrócona (patrząc na ścianę 0, ściana 1 jest po lewej)
    L_, P_ = obw - BOK / 2, -BOK / 2
    for z in (Z1, Z2): ax.plot([P_ - 6, L_ + 6], [z, z], c='r', lw=1.3); ax.text(L_ + 8, z, f'{z:.0f}', color='r', ha='right', va='center')
    for z in (0, KORP): ax.text(L_ + 8, z, f'{z:.0f}', ha='right', va='center')
    ax.text(P_ - 8, Z1 / 2, '1 DOLNY\nbęben, ogniwa,\nkorba, śruba', va='center', ha='left', fontsize=10)
    ax.text(P_ - 8, (Z1 + Z2) / 2, '2 ŚRODKOWY\n9 segmentów\n(kropki = w górze)', va='center', ha='left', fontsize=10)
    ax.text(P_ - 8, (Z2 + KORP) / 2, '3 GÓRNY\nkryptex za klapką\n(ściany 7, 8, 9, 0\n= klapka, kreski)', va='center', ha='left', fontsize=10)
    ax.set_xlim(L_ + 30, P_ - 75); ax.set_ylim(-16, KORP + 10); ax.set_aspect('equal'); ax.axis('off')
    ax.set_title('rozwinięte ściany OD ZEWNĄTRZ — srebrno-złote pierścienie 1 i 3, pierścień 2 = tory segmentów;\n'
                 'białe paski 30° od pionu: jasne = wypukłe 0,3 mm, szaroniebieskie = wklęsłe 0,3 mm (też biały filament); pasek LED w profilu (ściana 1)', fontsize=11)

    def rys_przekroj(axx, z, czesci, tytul, dodatki=()):
        for m, kol in czesci:
            cs = m.slice(z)
            for poly in cs.to_polygons():
                p = np.asarray(poly); pole = 0.5 * np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1])
                axx.add_patch(Pg(p, closed=True, fc=kol if pole > 0 else 'white', ec='#333' if pole > 0 else '#999', lw=0.5))
        for f in dodatki: f(axx)
        axx.set_xlim(-68, 68); axx.set_ylim(-68, 72); axx.set_aspect('equal'); axx.axis('off')
        axx.set_title(tytul, fontsize=10)
        axx.annotate('ściana 0 (plansza)', (0, 64), ha='center', fontsize=8)
    def kolo_lin(c, r, **kw): return lambda a: a.add_patch(Circle(c, r, fill=False, **kw))
    ax1 = fig.add_axes([0.63, 0.52, 0.18, 0.42]); ax2 = fig.add_axes([0.81, 0.52, 0.18, 0.42])
    ax3 = fig.add_axes([0.63, 0.04, 0.18, 0.44]); ax4 = fig.add_axes([0.81, 0.04, 0.18, 0.44])
    kosze = m3.Manifold()
    kosze += pryzma(koszyki_2d()[1].offset(-0.1), 0, 77)
    rys_przekroj(ax1, 40.0, [(P1, ZL), (kosze, '#4a90d9')], 'pierścień 1, z = 40\nbęben Ø88 (kreski), 2 × 18650 (niebieskie)',
                 [kolo_lin((0, AIN - 1.5 - 44), 44, ls='--', ec='#7a4b12', lw=1.2)])
    gor = m3.Manifold(); mk_all2 = m3.Manifold()
    for i in SCIANY_SEG:
        sg, sz = segment_w_wiezy(i, True); gor += sg + sz
        s = KK.STRONA_MIKRO[i]; u0, u1 = (MIKRO[0], MIKRO[1]) if s > 0 else (-MIKRO[1], -MIKRO[0])
        mk_all2 += prost_sc(i, u0, u1, MIKRO[2], MIKRO[3], MIKRO[4], MIKRO[5])
    rys_przekroj(ax2, 172.8, [(P2, ZL2), (PL, '#8fbf8f'), (gor, '#2b2b2b'), (mk_all2, '#d9534f')],
                 'pierścień 2, z = 172,8\npółka kryptexu (zielona), ślizgi z garbami (czarne),\nmikroprzełączniki (czerwone)')
    rys_przekroj(ax3, 220.0, [(P3, ZL), (KL, '#d9c48a')], 'pierścień 3, z = 220\nściany 1–6, zawias 6|7, klapka (jasna), kryptex Ø80',
                 [kolo_lin((0, 0), KX.R_ZEW, ls='--', ec='#7a4b12', lw=1.2)])
    # dach od góry
    for poly in dziesieciokat(AP).to_polygons(): ax4.add_patch(Pg(np.asarray(poly), closed=True, fc=ZL, ec='#6b5420'))
    for poly in sciezki_2d(linie_d).to_polygons():
        p = np.asarray(poly); pole = 0.5 * np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1])
        ax4.add_patch(Pg(p, closed=True, fc=BI if pole > 0 else ZL, ec='none'))
    ax4.add_patch(Circle((0, 0), 11, fc='#e2b23a', ec='#8a6a2c')); ax4.add_patch(Circle((0, 0), KIEL_DW / 2, fc=CIE))
    ax4.add_patch(Circle(tuple(KK.H), KK.PIN / 2, fc=CIE))
    ax4.set_xlim(-68, 68); ax4.set_ylim(-68, 72); ax4.set_aspect('equal'); ax4.axis('off')
    ax4.set_title('dach od góry\nbiałe ścieżki, złoty kielich anteny,\npod dnem kielicha czujnik Halla', fontsize=10)
    ax4.annotate('ściana 0 (plansza)', (0, 64), ha='center', fontsize=8)
    fig.suptitle('REBIRTH — wieża w 3 pierścieniach (cad/wieza.py, 2026-12-13): 0–109 · 109–186 · 186–255 + dach 4 mm; łączenia M3 w narożnikach',
                 fontsize=14, y=0.995)
    plt.savefig(os.path.join(TU, 'podglad', 'wieza.png'), dpi=75)
    print('podgląd: cad/podglad/wieza.png')
