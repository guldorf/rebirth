# REBIRTH — szkatułka rdzenia na przednim sześciokącie (autor 2026-12-19).
# Autor: po rozłożeniu pudełka przedni sześciokąt leży zamkiem do stołu, a na jego wierzchu (wewnętrzna strona pudełka)
# stoi sześciokątna szkatułka: u góry klosz z PETG w tym samym kształcie (fazowane narożniki, w środku diody), niżej
# schowek, który na końcu gry wysuwa fiolkę.
# Wysokość: w zamkniętym pudełku nad tym miejscem leży wieża — szkatułka ma RAZEM 25 mm (autor: „niska, ok. 25 mm”).
#
# Od 2026-12-21 (autor): zamiast bębenka z kołami — MECHANIZM NA DŹWIGNI, większy i prostszy; w KAŻDYM z 6 boków taki sam
# okrągły otwór (nie widać, którym wyjdzie fiolka); fiolka ma z tyłu przyklejony magnes (sama się nie wysunie).
# Budowa (sześciokąt o boku 62, wierzchołek u góry jak zamek; z = 0 na wierzchu przedniego sześciokąta; fiolka wzdłuż +x):
#   - korpus: dno 1,2 + ścianki 2,4 do z 16,4; w każdym boku otwór Ø9 — 5 z nich zaślepionych kubeczkiem (ta sama głębokość
#     co schowana fiolka), szósty prowadzi do rynny z fiolką; 6 słupków w narożnikach na wkręty M2 (przez klosz i przegrodę);
#     pod serwem i dźwignią dno wycięte (serwo stoi na sześciokącie), uchwyt serwa: ścianka za uszami, 2 wkręty M2.
#   - popychacz: klocek w rynnie za fiolką, w czole gniazdo na magnes 6×3 (fiolka przyklejonym magnesem trzyma się popychacza),
#     z boku pionowy rowek na sworzeń dźwigni.
#   - dźwignia: na orczyku SG90 (orczyk jednoramienny przycięty do 8 mm, wklejony w gniazdo + wkręt), sworzeń Ø3 w rowku
#     popychacza. Serwo leży na boku (wałek poziomo, w poprzek rynny); obrót −85…+85° (sworzeń w górze przy 0°) przesuwa
#     popychacz o 15 mm → fiolka wychodzi z otworu na ok. 11,6 mm, gracz ją zdejmuje z magnesu.
#   - płyta LED (przegroda, biała): na całej górze korpusu.
#   - klosz: PETG (mleczny), ścianki i góra 1,2, pionowe narożniki ścięte 3 mm; w 6 narożnikach kominki — wkręty M2 × 12
#     z góry przechodzą przez klosz i przegrodę i wkręcają się w słupki korpusu (autor 2026-12-21; łeb w gnieździe w kloszu).
# Zaślepki (autor 2026-12-23): 6 jednakowych krążków w innym kolorze — 5 wklejonych na dno zaślepionych otworów, szósty przyklejony
#   na czoło fiolki. Wszystkie siedzą 0,4 mm pod licem, więc z zewnątrz nie widać, z której strony wyjdzie fiolka.
# Fiolka autora: 41 × Ø7,5 + magnes ok. 1 mm przyklejony z tyłu — parametry FIOLKA_*; otwory Ø9.
# Uruchom: python cad/rdzen_szkatulka.py  → cad/stl/rdzen/*.stl + cad/podglad/rdzen_szkatulka.png
import os, sys, math
import numpy as np, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bateria import zapisz, raport

SEG = 96
BOK = 62.0                                  # bok sześciokąta szkatułki — największy, który w zamkniętym pudełku omija oba schowki
PRZES = 23.0                                # od 2026-12-24: środek szkatułki 23 mm od środka zamka w stronę SEGMENTU 2 (na osi wieży; wcześniej 29 mm w stronę wierzchołka)
                                            # — w zamkniętym pudełku (segmenty 110 mm) ponad 12 mm luzu dookoła, zmieściłby się bok do ok. 70; pokazuje to zagłębienie w sześciokącie (szesciokaty_wzor.py)
SC, DNO = 2.4, 1.2                          # ścianka, dno
AP = BOK * math.sqrt(3) / 2                 # odległość środka od ścianki (zewn.) 53,7
WEW_X = AP - SC                             # wewnętrzna strona ścianki
FIOLKA_D, FIOLKA_L, FMAG_L = 7.5, 41.0, 1.0    # fiolka autora 41 × Ø7,5 + magnes ok. 1 mm przyklejony z tyłu (2026-12-21)
OTW_R = 4.5                                 # otwory Ø9 w bokach (fiolka Ø7,5)
ZV = DNO + 0.2 + FIOLKA_D / 2               # oś fiolki 6,4 nad spodem
ZAS_D, ZAS_T = 8.6, 3.0                     # zaślepka: Ø8,6 w otworze Ø9, 3,0 gruba (schowana 0,4 pod licem)
GLEB = 1.0                                  # schowana fiolka (i dno zaślepek) 1 mm za wewnętrzną stroną ścianki
# serwo SG90 na boku: wałek poziomo wzdłuż y (w poprzek rynny), lico w stronę rynny (+y); korpus 22,8 (x) × 22,7 (y) × 12,4 (z)
SG_L, SG_H, SG_W, SG_WAL, SG_ORCZ = 22.8, 22.7, 12.4, 5.9, 4.5
ZP = 0.1 + SG_W / 2                         # wałek 6,3 nad spodem (serwo stoi na sześciokącie, dno pod nim wycięte)
DZ_L, DZ_R, SW_R = 7.5, 2.0, 1.5            # dźwignia: sworzeń 7,5 od wałka, koniec R2, sworzeń Ø3
KAT = 85.0                                  # obrót ±85° (0° = sworzeń w górze)
DZ_Y0, DZ_Y1 = -9.5, -7.0                   # dźwignia (tył z gniazdem orczyka, przód ze sworzniem)
SG_YF = DZ_Y0 - (SG_ORCZ - 1.6)             # lico serwa −12,4
SKOK = 2 * DZ_L * math.sin(math.radians(KAT))   # 14,9
FX0 = WEW_X - GLEB - FIOLKA_L               # tył szklanej fiolki (schowana) 14,3
PO_L = 10.0                                 # popychacz (x): rowek na sworzeń z tyłu, gniazdo magnesu z przodu
PO_X0 = FX0 - FMAG_L - PO_L                 # popychacz schowany 4,3 … 11,3
RW_X = PO_X0 + 3.5                          # rowek na sworzeń (środek)
XP = RW_X + DZ_L * math.sin(math.radians(KAT))   # wałek serwa
PL_Z0, PL_T = 16.4, 1.2                     # płyta LED = przegroda na górze korpusu
KOR_Z = PL_Z0
KL_Z0 = PL_Z0 + PL_T
KL_H, KL_SC, KL_FAZA = 25.0 - KL_Z0, 1.2, 3.0                      # narożniki klosza ścięte jak na początku (3)
WK_R = 55.5                                 # wkręty M2 × 12 w narożnikach: z góry przez klosz (kominki) i przegrodę w słupki korpusu (autor 2026-12-21)
KOM_R, LEB_R, LEB_H = 2.9, 2.2, 1.6         # kominek w kloszu, gniazdo łba M2 (Ø4,4 × 1,6)
RYN_W = FIOLKA_D / 2 + 0.4                  # rynna: ścianki ±5,4


def kolo(r, x=0.0, y=0.0, n=SEG): return m3.CrossSection.circle(r, n).translate([x, y])
def prost(x0, x1, y0, y1): return m3.CrossSection.square([x1 - x0, y1 - y0]).translate([x0, y0])
def ext(cs, z0, z1): return cs.extrude(z1 - z0).translate([0, 0, z0])
def kostka(x0, x1, y0, y1, z0, z1): return ext(prost(x0, x1, y0, y1), z0, z1)
def hexa(bok):
    pts = [(bok * math.cos(math.radians(90 + 60 * k)), bok * math.sin(math.radians(90 + 60 * k))) for k in range(6)]
    return m3.CrossSection([pts], m3.FillRule.NonZero)
def obrys(bok): return hexa(bok)
WEW = BOK - SC * 2 / math.sqrt(3)            # bok wnętrza
BOKI = [0, 60, 120, 180, 240, 300]           # kierunki ścianek (fiolka: 0°)
NAROZ = [30, 90, 150, 210, 270, 330]         # kierunki narożników
def wal_x(x0, x1, r, y=0.0, z=ZV, n=SEG):   # walec wzdłuż x
    return m3.Manifold.cylinder(x1 - x0, r, r, n).rotate([0, 90, 0]).translate([x0, y, z])
def obrot_y(m, kat, x, z):
    """obrót wokół osi równoległej do y w (x, z); +kat: +z → +x"""
    return m.translate([-x, 0, -z]).rotate([0, kat, 0]).translate([x, 0, z])


def przesuw(kat):                            # przesunięcie popychacza i fiolki przy kącie dźwigni (od −85°)
    return DZ_L * (math.sin(math.radians(kat)) + math.sin(math.radians(KAT)))


# ---------------- dźwignia, popychacz, fiolka, serwo ----------------
def dzwignia(kat=-KAT):
    """płaska dźwignia w płaszczyźnie x–z (y −9,5 … −7), przy 0° sworzeń w górze; +kat: sworzeń w stronę +x"""
    ram = (kolo(5.5, 0, 0, 48) + kolo(DZ_R + 0.5, 0, DZ_L, 32)).hull()
    d = ram.extrude(DZ_Y1 - DZ_Y0).rotate([90, 0, 0]).translate([0, DZ_Y1, 0])      # (x, z) → płaszczyzna x–z
    orcz = (kolo(3.75 + 0.2, n=48) + prost(-2.9 - 0.2, 2.9 + 0.2, 0, 8.3)).extrude(1.6 + 0.01).rotate([90, 0, 0]).translate([0, DZ_Y0 + 1.6, 0])
    d -= orcz                                                                          # gniazdo orczyka (ramię przycięte do 8 mm)
    d -= m3.Manifold.cylinder(10, 2.25, 2.25, 32).rotate([90, 0, 0]).translate([0, DZ_Y1 + 1, 0])   # dojście do wkrętu orczyka
    d += m3.Manifold.cylinder(-1.2 - DZ_Y1 + 0.01, SW_R, SW_R, 32).rotate([-90, 0, 0]).translate([0, DZ_Y1 - 0.01, DZ_L])   # sworzeń
    return obrot_y(d.translate([XP, 0, ZP]), kat, XP, ZP)


def popychacz(kat=-KAT):
    p = kostka(PO_X0, PO_X0 + PO_L, -RYN_W + 0.25, RYN_W - 0.25, DNO + 0.2, 15.8)
    p -= kostka(RW_X - SW_R - 0.3, RW_X + SW_R + 0.3, -RYN_W - 1, -0.9, ZP + DZ_L * math.cos(math.radians(KAT)) - SW_R - 0.6, 20)   # rowek na sworzeń
    p -= wal_x(PO_X0 + PO_L - 3.3, PO_X0 + PO_L + 0.1, 3.15)                                       # gniazdo magnesu 6×3
    return p.translate([przesuw(kat), 0, 0])


def fiolka(kat=-KAT):
    f = wal_x(FX0, FX0 + FIOLKA_L, FIOLKA_D / 2) + wal_x(FX0 - FMAG_L, FX0 + 0.01, 3.0)                # fiolka + magnes ok. Ø6 × 1 z tyłu
    return f.translate([przesuw(kat), 0, 0])


def zaslepka():
    """krążek z małą fazą na czole; płasko na stole, czołem do góry"""
    r = ZAS_D / 2
    return m3.Manifold.cylinder(ZAS_T - 0.3, r, r, SEG) + m3.Manifold.cylinder(0.3, r, r - 0.3, SEG).translate([0, 0, ZAS_T - 0.3])


def zaslepka_w(kier, kat=-KAT):
    """zaślepka na miejscu: leży na dole otworu; kier 0° = na fiolce (rusza się z nią)"""
    z = zaslepka().rotate([0, 90, 0]).translate([WEW_X - GLEB, 0, ZV - (OTW_R - ZAS_D / 2) + 0.02])
    return z.translate([przesuw(kat) if kier == 0 else 0, 0, 0]).rotate([0, 0, kier])


def serwo():
    x0, x1 = XP - (SG_L - SG_WAL), XP + SG_WAL
    k = kostka(x0, x1, SG_YF - SG_H, SG_YF, ZP - SG_W / 2, ZP + SG_W / 2)
    for e0, e1 in ((x0 - 4.85, x0), (x1, x1 + 4.85)):
        k += kostka(e0, e1, SG_YF - 6.8, SG_YF - 4.3, ZP - SG_W / 2, ZP + SG_W / 2)                  # uszy
    walek = m3.Manifold.cylinder(SG_ORCZ - 1.6, 2.4, 2.4, 32).rotate([-90, 0, 0]).translate([XP, SG_YF, ZP])
    return k + walek


# ---------------- korpus ----------------
def wokol(m, kat): return m.rotate([0, 0, kat])
def korpus():
    k = ext(obrys(BOK), 0, KOR_Z) - ext(obrys(WEW), DNO, KOR_Z + 1)
    # słupki na wkręty w narożnikach
    for a in NAROZ:
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        k += (ext(kolo(3.9, WK_R * c, WK_R * s, 32), DNO - 0.01, KOR_Z) ^ ext(obrys(BOK), -1, KOR_Z + 1))
    # zaślepki (kubeczki) za 5 otworami — ta sama głębokość co schowana fiolka
    for a in BOKI[1:]:
        k += wokol(wal_x(WEW_X - GLEB - 1.2, WEW_X + 0.01, OTW_R + 1.2), a)
    # rynna fiolki i popychacza
    k += kostka(PO_X0 - 2, WEW_X + 0.01, RYN_W, RYN_W + 1.2, DNO - 0.01, 10.5)                       # ścianka +y
    k += kostka(PO_X0 - 2, WEW_X + 0.01, -RYN_W - 1.2, -RYN_W, DNO - 0.01, 4.5)                       # niska ścianka −y (nad nią sworzeń)
    # uchwyt serwa: ścianka za uszami (2 wkręty M2 w uszy), stoi na sześciokącie
    x0, x1 = XP - (SG_L - SG_WAL), XP + SG_WAL
    yu0, yu1 = SG_YF - 6.8 - 4.0, SG_YF - 6.8
    u = kostka(x0 - 8.5, x1 + 8.5, yu0, yu1, 0, ZP + SG_W / 2 + 1.2)
    u -= kostka(x0 - 0.3, x1 + 0.3, yu0 - 1, yu1 + 1, -1, ZP + SG_W / 2 + 0.3)
    for xs in (x0 - 2.4, x1 + 2.4):
        u -= m3.Manifold.cylinder(6, 0.8, 0.8, 24).rotate([90, 0, 0]).translate([xs, yu1 + 0.5, ZP])
    k += u
    # otwory w 6 bokach (jeden prowadzi do rynny)
    for a in BOKI:
        k -= wokol(wal_x(WEW_X - GLEB - 0.01 if a else PO_X0, AP + 1, OTW_R), a)
    # dno wycięte pod serwem, uszami i dźwignią
    k -= kostka(x0 - 5.2, x1 + 5.2, SG_YF - SG_H - 0.4, SG_YF + 0.01, -1, DNO + 0.01)
    k -= kostka(XP - 9.8, XP + 9.8, SG_YF, DZ_Y1 + 0.4, -1, DNO + 0.01)
    k -= kostka(x0 - 0.3, x1 + 0.3, SG_YF - SG_H - 0.4, SG_YF + 0.3, -1, ZP + SG_W / 2 + 0.3)        # luz wokół serwa
    k -= kostka(-AP - 1, -WEW_X + 1, 12, 22, -0.01, 3.5)                                               # przewody do zawiasu
    k = k ^ ext(obrys(BOK), 0, KOR_Z)                                                                  # zaślepki nie wystają pod spód
    for a in (90, 150, 210):                                                                           # 3 otwory (wkręty do sześciokąta, poza klejem)
        k -= ext(kolo(1.3, 0.65 * AP * math.cos(math.radians(a)), 0.65 * AP * math.sin(math.radians(a)), 24), -1, DNO + 1)
    for a in NAROZ:
        k -= ext(kolo(0.8, WK_R * math.cos(math.radians(a)), WK_R * math.sin(math.radians(a)), 24), KOR_Z - 9, KOR_Z + 1)   # pod M2
    return k


def otwory_wkretow(z0, z1, r=1.15):
    m = m3.Manifold()
    for a in NAROZ: m += ext(kolo(r, WK_R * math.cos(math.radians(a)), WK_R * math.sin(math.radians(a)), 24), z0, z1)
    return m


def plyta():
    """przegroda (biała) na całej górze korpusu; na niej diody; przykręcona razem z kloszem"""
    p = ext(obrys(BOK), PL_Z0, PL_Z0 + PL_T)
    p -= ext(kolo(3.0, -AP + 12, 0, 32), PL_Z0 - 1, PL_Z0 + PL_T + 1)                                  # przewody diod w dół
    return p - otwory_wkretow(PL_Z0 - 1, PL_Z0 + PL_T + 1)


def r_sc():
    # sześciokąt obrócony o 30° (wierzchołki na kierunkach ścianek) — jego boki ścinają narożniki szkatułki
    d = BOK - KL_FAZA * math.sqrt(3) / 2
    return d / math.cos(math.radians(30))


def klosz():
    """klosz stoi ścianką na przegrodzie; w narożnikach kominki — wkręty M2 z góry przez klosz i przegrodę w korpus"""
    zew = obrys(BOK) ^ m3.CrossSection([[(r_sc() * math.cos(math.radians(60 * k)), r_sc() * math.sin(math.radians(60 * k))) for k in range(6)]], m3.FillRule.NonZero)
    ob = m3.Manifold.batch_hull([ext(zew, KL_Z0, KL_Z0 + KL_H - 1.0), ext(zew.offset(-1.0, m3.JoinType.Miter), KL_Z0 + KL_H - 0.01, KL_Z0 + KL_H)])
    k = ob - ext(zew.offset(-KL_SC, m3.JoinType.Miter), KL_Z0 - 1, KL_Z0 + KL_H - KL_SC)
    for a in NAROZ:
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        k += ext(kolo(KOM_R, WK_R * c, WK_R * s, 32), KL_Z0, KL_Z0 + KL_H - 0.5) ^ ob                   # kominek
        k -= ext(kolo(LEB_R, WK_R * c, WK_R * s, 32), KL_Z0 + KL_H - LEB_H, KL_Z0 + KL_H + 1)            # gniazdo łba
    return k - otwory_wkretow(KL_Z0 - 1, KL_Z0 + KL_H + 1)


# ---------------- kontrole ----------------
def kontrole():
    K, P, S, KL = korpus(), plyta(), serwo(), klosz()
    kol = lambda a, b: round((a ^ b).volume(), 3)
    katy = np.linspace(-KAT, KAT, 35)
    print('== kontrola (mm³) ==')
    print(f'  dźwignia −85…+85° / korpus, płyta, serwo(bez wałka), popychacz: {max(kol(dzwignia(a), K) for a in katy)} {max(kol(dzwignia(a), P) for a in katy)} '
          f'{max(kol(dzwignia(a), S) for a in katy)} {max(kol(dzwignia(a), popychacz(a)) for a in katy)}')
    print(f'  popychacz / korpus, płyta: {max(kol(popychacz(a), K) for a in katy)} {max(kol(popychacz(a), P) for a in katy)} | fiolka / korpus, popychacz: '
          f'{max(kol(fiolka(a), K) for a in katy)} {max(kol(fiolka(a), popychacz(a)) for a in katy)}')
    sw_x = lambda a: XP + DZ_L * math.sin(math.radians(a))
    print(f'  sworzeń w rowku (x sworznia − x rowka): {max(abs(sw_x(a) - (RW_X + przesuw(a))) for a in katy):.3f} mm')
    print(f'  serwo / korpus: {kol(S, K)} | płyta / korpus: {kol(P, K)} | klosz / płyta, korpus: {kol(KL, P)} {kol(KL, K)}')
    zas = [zaslepka_w(a) for a in BOKI]
    print(f'  zaślepki / korpus: {max(kol(z, K) for z in zas)} | na fiolce w ruchu / korpus, popychacz: {max(kol(zaslepka_w(0, a), K) for a in katy)} {max(kol(zaslepka_w(0, a), popychacz(a)) for a in katy)}'
          f' | odległość czoła od środka (6 boków): {sorted({round(z.rotate([0, 0, -a]).bounding_box()[3], 2) for z, a in zip(zas, BOKI)})}, lico {AP:.2f}; wysunięta wystaje {zaslepka_w(0, KAT).bounding_box()[3] - AP:.1f} mm')
    wysun = FX0 + FIOLKA_L + SKOK - AP
    print(f'  skok {SKOK:.1f} mm, fiolka wychodzi {wysun:.1f} mm poza ściankę; schowana {GLEB + SC:.1f} mm w głębi otworu (jak zaślepki)')
    print(f'  wkręty M2 z góry: klosz {KL_H - LEB_H:.1f} + przegroda {PL_T} + słupek 9 → M2 × 12 (wchodzi {12 - (KL_H - LEB_H) - PL_T:.1f} mm w słupek)')
    bb = (K + P + KL).bounding_box()
    print(f'  wysokość całości {bb[5]:.1f} mm (korpus {KOR_Z:.1f} + płyta {PL_T} + klosz {KL_H:.1f}), {bb[3]-bb[0]:.1f} × {bb[4]-bb[1]:.1f}')
    return K, P, S


def podglad(K, P, S, plik):
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon
    fig, axs = plt.subplots(1, 3, figsize=(18, 6.6), gridspec_kw={'width_ratios': [1.15, 1.0, 1.0]})
    def poly(ax, cs, **kw):
        for p in cs.to_polygons(): ax.add_patch(Polygon(np.asarray(p), closed=True, **kw))
    ax = axs[0]
    poly(ax, K.slice(ZV), fc='#c9b48a', ec='#5a4a2a', lw=0.6)
    poly(ax, S.slice(ZV), fc='#3b5a8a', ec='#223', lw=0.6, alpha=0.85)
    poly(ax, popychacz().slice(ZV), fc='#d08a4a', ec='#6a3a1a', lw=0.6)
    poly(ax, dzwignia(0).slice(ZP + 4), fc='#e0c06a', ec='#7a5d1a', lw=0.6)
    poly(ax, fiolka().slice(ZV), fc='#7fd3c8', ec='#2a6', lw=0.6)
    for a in BOKI: poly(ax, zaslepka_w(a).slice(ZV), fc='#c0392b', ec='#5a1510', lw=0.6)
    ax.set_xlim(-AP - 5, AP + 18); ax.set_ylim(-BOK - 5, BOK + 5); ax.set_aspect('equal'); ax.axis('off')
    ax.set_title('Z góry (przekrój na osi fiolki): 6 jednakowych otworów z zaślepkami', loc='left')
    ax.text(XP - 6, SG_YF - SG_H / 2, 'SG90\nna boku', fontsize=9, ha='center', va='center', color='white')
    ax.text(AP + 2, 6, 'otwór\nz fiolką', fontsize=8); ax.text(-AP + 4, 17, 'przewody →', fontsize=8, va='center')
    for ax, kat, tyt in ((axs[1], -KAT, 'Schowana (dźwignia −85°): zaślepka 0,4 mm pod licem'), (axs[2], KAT, f'Wysunięta (+85°): zaślepka i fiolka {FX0 + FIOLKA_L + SKOK - AP + ZAS_T:.1f} mm na zewnątrz')):
        sl = lambda m, y: m.translate([0, -y, 0]).rotate([-90, 0, 0]).slice(0)
        poly(ax, sl(K, 0), fc='#c9b48a', ec='#5a4a2a', lw=0.6)
        poly(ax, sl(P, 0), fc='#f2efe6', ec='#888', lw=0.6)
        poly(ax, sl(klosz(), 0), fc='#fff3c4', ec='#b8a', lw=0.6, alpha=0.8)
        poly(ax, sl(dzwignia(kat), -8.2), fc='#e0c06a', ec='#7a5d1a', lw=0.6, alpha=0.55)
        poly(ax, sl(popychacz(kat), 0), fc='#d08a4a', ec='#6a3a1a', lw=0.6)
        poly(ax, sl(popychacz(kat), -3.5), fc='none', ec='#6a3a1a', lw=0.6, ls='--')
        poly(ax, sl(fiolka(kat), 0), fc='#7fd3c8', ec='#2a6', lw=0.6)
        poly(ax, sl(zaslepka_w(0, kat), 0), fc='#c0392b', ec='#5a1510', lw=0.6)
        ax.set_xlim(-8, AP + 18); ax.set_ylim(-2, 27); ax.set_aspect('equal'); ax.axis('off'); ax.set_title(tyt, loc='left')
        ax.text(-7, KL_Z0 + KL_H / 2, 'klosz PETG (diody)', fontsize=8, va='center')
        ax.text(XP, -1.5, 'dźwignia na orczyku (żółta, za rynną)', fontsize=7, ha='center')
    fig.suptitle(f'REBIRTH — szkatułka rdzenia: bok {BOK:.0f}, wysokość 25 mm, fiolka Ø{FIOLKA_D:.1f} × {FIOLKA_L:.0f} + magnes; dźwignia na SG90, 6 otworów', x=0.02, ha='left')
    plt.tight_layout(rect=(0, 0, 1, 0.94)); fig.savefig(plik, dpi=90)


if __name__ == '__main__':
    tu = os.path.dirname(os.path.abspath(__file__))
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(tu, 'stl', 'rdzen')
    os.makedirs(out, exist_ok=True)
    K, P, S = kontrole()
    czesci = [('rdzen_korpus', K), ('rdzen_dzwignia', dzwignia(0).rotate([90, 0, 0])), ('rdzen_popychacz', popychacz().rotate([90, 0, 0])),
              ('rdzen_plyta_led', P), ('rdzen_klosz', klosz().rotate([180, 0, 0])), ('rdzen_zaslepka', zaslepka())]
    for n, m in czesci:
        raport(n, m); zapisz(m, os.path.join(out, n + '.stl'))
    podglad(K, P, S, os.path.join(tu, 'podglad', 'rdzen_szkatulka.png'))
    print('ok')
