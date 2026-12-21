# REBIRTH — szkatułka rdzenia na przednim sześciokącie (autor 2026-12-19).
# Autor: po rozłożeniu pudełka przedni sześciokąt leży zamkiem do stołu, a na jego wierzchu (wewnętrzna strona pudełka)
# stoi sześciokątna szkatułka: u góry klosz z PETG w tym samym kształcie (fazowane narożniki, w środku diody), niżej
# schowek, który się obraca (jak bęben) i podaje fiolkę.
# Wysokość: w zamkniętym pudełku nad tym miejscem leży wieża (zajmuje 273 z 300 mm) — zostaje ok. 27 mm, więc szkatułka
# ma RAZEM ok. 25 mm (autor: „niska, ok. 25 mm”, z mniejszą fiolką).
#
# Budowa (sześciokąt o boku 90, wierzchołek u góry jak zamek; z = 0 na wierzchu przedniego sześciokąta):
#   - korpus: dno 1,2 + ścianki 2,4 do z 17,3; w ściance 0 (prawa, pionowa) okno na fiolkę; w ściance 180° wycięcie na
#     przewody (serwo + diody → zawias przy blacie); od środka podparcie bębenka i uchwyt serwa; klejony do sześciokąta.
#   - bębenek: walec Ø14 × 46 wzdłuż ścianki z oknem, z rynną na fiolkę Ø10 (+0,4). Pozycja 0°: rynna do góry, przykryta
#     płytą LED (schowane, w oknie widać pełny bok bębenka). Serwo obraca go o 90° → rynna patrzy w okno, fiolka do wyjęcia.
#   - serwo SG90 leży na boku (wałek poziomo, w osi bębenka); orczyk jednoramienny przycięty do 6 mm wklejony w czoło bębenka;
#     drugi koniec: czop Ø3 w łożu z wycięciem od góry, dociśnięty języczkiem płyty LED.
#   - płyta LED (biała) na półce pod klosz: na niej diody WS2812B (pasek lub pierścień), otwór na przewody.
#   - klosz: PETG (mleczny/naturalny), pusty w środku, ścianki i góra 1,2, pionowe narożniki ścięte 3 mm, górna krawędź 1 mm;
#     stoi na górnej krawędzi korpusu (klej; od 2026-12-21 bez kołnierza).
# Fiolka: Ø10 × 40 (np. szklana 1–2 ml albo wydruk) — parametry FIOLKA_*.
# Uruchom: python cad/rdzen_szkatulka.py  → cad/stl/rdzen/*.stl + cad/podglad/rdzen_szkatulka.png
import os, sys, math
import numpy as np, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bateria import zapisz, raport

SEG = 96
BOK = 62.0                                  # bok sześciokąta szkatułki — największy, który w zamkniętym pudełku omija oba schowki
PRZES = 29.0                                # środek szkatułki 29 mm od środka zamka w stronę wierzchołka naprzeciw zawleczki
SC, DNO = 2.4, 1.2                          # ścianka, dno
FIOLKA_D, FIOLKA_L = 10.0, 36.0
LUZ = 0.4
BR, BL = 7.0, FIOLKA_L + 6.0                # bębenek: promień, długość
OS_Z = DNO + 0.6 + BR                       # oś bębenka 8,8 nad spodem
AP = BOK * math.sqrt(3) / 2                 # odległość środka od ścianki (zewn.)
OS_X = AP - SC - 1.0 - BR                   # oś bębenka 1 mm od ścianki z oknem
# SG90 na boku OBOK bębenka (wałek poziomo, równolegle do osi bębenka, w stronę kół): korpus 22,8 (x) × 22,7 (y) × 12,4 (z)
SG_L, SG_H, SG_W, SG_WAL = 22.8, 22.7, 12.4, 5.9
SG_ORCZ = 4.5                               # od lica serwa do końca wałka (orczyk)
MOD, ZEBY, KOL_H = 0.5, 28, 3.0             # 2 jednakowe koła (1 : 1, serwo 180° = bębenek 180°), podziałowe Ø14
ROZST = MOD * ZEBY                          # rozstaw osi 14
CZOP_R, CZOP_L, LOZE_L, LOZE_G = 1.5, 5.0, 5.0, 0.4
B_Y0 = -(BL + 2 * (LOZE_L + LOZE_G) + KOL_H) / 2 + LOZE_L + LOZE_G + KOL_H   # całość (łoże, koło, bębenek, łoże) wyśrodkowana
SG_X = OS_X - ROZST                         # wałek serwa
SG_YF = B_Y0 + SG_ORCZ - 1.6                # lico serwa (orczyk 1,6 wpuszczony w koło od strony serwa)
PL_Z0, PL_T = OS_Z + BR + 0.3, 1.2          # płyta LED nad bębenkiem
KOR_Z = PL_Z0 + PL_T                        # góra korpusu (= góra płyty)
KL_H, KL_SC, KL_FAZA = 25.0 - KOR_Z, 1.2, 3.0


def kolo(r, x=0.0, y=0.0, n=SEG): return m3.CrossSection.circle(r, n).translate([x, y])
def prost(x0, x1, y0, y1): return m3.CrossSection.square([x1 - x0, y1 - y0]).translate([x0, y0])
def ext(cs, z0, z1): return cs.extrude(z1 - z0).translate([0, 0, z0])
def kostka(x0, x1, y0, y1, z0, z1): return ext(prost(x0, x1, y0, y1), z0, z1)
def hexa(bok):
    pts = [(bok * math.cos(math.radians(90 + 60 * k)), bok * math.sin(math.radians(90 + 60 * k))) for k in range(6)]
    return m3.CrossSection([pts], m3.FillRule.NonZero)


def kolo_zebate(z, m=MOD, luz=0.1, n_ew=10):          # ewolwenta (jak w beben.py)
    rp = m * z / 2; rb = rp * math.cos(math.radians(20)); ra = rp + m; rf = rp - 1.25 * m
    inv = lambda a: math.tan(a) - a
    t_p = math.pi / (2 * z) - luz / (2 * rp); a_p = math.acos(rb / rp); th0 = t_p + inv(a_p)
    pkt = []
    for k in range(z):
        c = 2 * math.pi * k / z
        bok = [(r, th0 - inv(math.acos(min(1.0, rb / r)))) for r in [max(rb, rf) + (ra - max(rb, rf)) * j / n_ew for j in range(n_ew + 1)]]
        pkt += [(rf * math.cos(c - th0 - 0.02), rf * math.sin(c - th0 - 0.02))] + [(r * math.cos(c - th), r * math.sin(c - th)) for r, th in bok] + \
               [(r * math.cos(c + th), r * math.sin(c + th)) for r, th in reversed(bok)] + [(rf * math.cos(c + th0 + 0.02), rf * math.sin(c + th0 + 0.02))]
    return m3.CrossSection([pkt], m3.FillRule.Positive) + kolo(rf + 0.01, n=96)


def obrot_y(m, kat, x, z):
    """obrót wokół osi równoległej do y w (x, z); +kat: +z → +x"""
    return m.translate([-x, 0, -z]).rotate([0, kat, 0]).translate([x, 0, z])


# ---------------- bębenek z kołem ----------------
RYN_R = FIOLKA_D / 2 + LUZ / 2              # 5,2
RYN_D = 1.8                                 # środek rynny 1,8 od osi w stronę otwarcia
SCHOW, PODAJ = -90.0, 90.0                  # schowane: rynna do środka (do serwa i ścianki); podaje: rynna w oknie (obrót 180°)
def bebenek(kat=SCHOW):
    """kat 0°: rynna do góry (+z); +90°: w stronę okna (+x). Bębenek od y = B_Y0, koło przed nim (y < B_Y0)."""
    b = m3.Manifold.cylinder(BL, BR, BR, SEG).rotate([-90, 0, 0])
    yr0, yr1 = (BL - FIOLKA_L - 1.0) / 2, (BL + FIOLKA_L + 1.0) / 2
    b -= m3.Manifold.cylinder(yr1 - yr0, RYN_R, RYN_R, SEG).rotate([-90, 0, 0]).translate([0, yr0, RYN_D]) + kostka(-RYN_R, RYN_R, yr0, yr1, RYN_D, BR + 1)
    b += kolo_zebate(ZEBY).extrude(KOL_H + 0.01).rotate([90, 0, 0]).translate([0, 0.01, 0])            # koło y −3 … 0
    b += m3.Manifold.cylinder(CZOP_L + 0.01, CZOP_R, CZOP_R, 32).rotate([90, 0, 0]).translate([0, -KOL_H + 0.01, 0])
    b += m3.Manifold.cylinder(CZOP_L + 0.01, CZOP_R, CZOP_R, 32).rotate([-90, 0, 0]).translate([0, BL - 0.01, 0])
    return obrot_y(b.translate([OS_X, B_Y0, OS_Z]), kat, OS_X, OS_Z)


def fiolka(kat=SCHOW):
    f = m3.Manifold.cylinder(FIOLKA_L, FIOLKA_D / 2, FIOLKA_D / 2, SEG).rotate([-90, 0, 0]).translate([OS_X, B_Y0 + (BL - FIOLKA_L) / 2, OS_Z + RYN_D])
    return obrot_y(f, kat, OS_X, OS_Z)


def kolo_serwa(kat_beb=SCHOW):
    """koło na orczyku serwa (orczyk jednoramienny wklejony od strony serwa); kręci się przeciwnie do bębenka"""
    k = kolo_zebate(ZEBY).rotate(180 / ZEBY).extrude(KOL_H).rotate([90, 0, 0])                        # y −3 … 0 (w lokalnym)
    orcz = (kolo(3.75 + 0.20, n=48) + prost(-2.9 - 0.20, 2.9 + 0.20, 0, 14.0)).extrude(1.6 + 0.01).rotate([90, 0, 0]).translate([0, 0.01, 0])
    k -= orcz
    k -= m3.Manifold.cylinder(KOL_H + 2, 1.2, 1.2, 24).rotate([90, 0, 0]).translate([0, 1, 0])        # wkręt orczyka
    k = k.translate([SG_X, B_Y0, OS_Z])
    return obrot_y(k, -(kat_beb - SCHOW), SG_X, OS_Z)


def serwo():
    k = kostka(SG_X - (SG_L - SG_WAL), SG_X + SG_WAL, SG_YF, SG_YF + SG_H, OS_Z - SG_W / 2, OS_Z + SG_W / 2)
    ucho = kostka(SG_X - (SG_L - SG_WAL) - 4.85, SG_X - (SG_L - SG_WAL), SG_YF + 4.3, SG_YF + 6.8, OS_Z - SG_W / 2, OS_Z + SG_W / 2)   # ucho od strony bębenka odcięte
    walek = m3.Manifold.cylinder(SG_ORCZ - 1.6, 2.4, 2.4, 32).rotate([90, 0, 0]).translate([SG_X, SG_YF, OS_Z])
    return k + ucho + walek


# ---------------- korpus ----------------
OKNO = (B_Y0 + BL / 2 - (FIOLKA_L + 4) / 2, B_Y0 + BL / 2 + (FIOLKA_L + 4) / 2, OS_Z - 5.6, OS_Z + 5.6)
def obrys(bok): return hexa(bok)
WEW = BOK - SC * 2 / math.sqrt(3)            # bok wnętrza
def loze(y0):
    lo = kostka(OS_X - 5, OS_X + 5, y0, y0 + LOZE_L, DNO - 0.01, OS_Z + 2.5)
    return lo - kostka(OS_X - CZOP_R - 0.25, OS_X + CZOP_R + 0.25, y0 - 1, y0 + LOZE_L + 1, OS_Z - CZOP_R - 0.25, OS_Z + 10) \
              - m3.Manifold.cylinder(LOZE_L + 2, CZOP_R + 0.25, CZOP_R + 0.25, 32).rotate([-90, 0, 0]).translate([OS_X, y0 - 1, OS_Z])
LOZA = (B_Y0 - KOL_H - LOZE_G - LOZE_L, B_Y0 + BL + LOZE_G)
def korpus():
    k = ext(obrys(BOK), 0, KOR_Z) - ext(obrys(WEW), DNO, KOR_Z + 1)
    k += ext(obrys(WEW) - obrys(BOK - (SC + 3.0) * 2 / math.sqrt(3)), PL_Z0 - 1.2, PL_Z0)              # półka pod płytę
    k -= kostka(AP - SC - 1, AP + 1, OKNO[0], OKNO[1], OKNO[2], OKNO[3])                                # okno na fiolkę
    k -= kostka(-AP - 1, -AP + SC + 1, -6, 6, -0.01, 4.0)                                              # przewody do zawiasu
    for y0 in LOZA: k += loze(y0)
    # ścianka za bębenkiem (tam, gdzie nie zasłania serwo): schowana fiolka zamknięta między nią / serwem, ścianką z oknem, dnem i płytą
    xw0, xw1 = OS_X - BR - 1.8, OS_X - BR - 0.6
    k += kostka(xw0, xw1, B_Y0 + 0.4, SG_YF - 0.4, DNO - 0.01, PL_Z0 - 0.01)
    k += kostka(xw0, xw1, SG_YF + SG_H + 0.4, B_Y0 + BL + 0.4, DNO - 0.01, PL_Z0 - 0.01)
    # uchwyt serwa: poprzeczna ścianka za uszami, otwarta od strony bębenka; 1 wkręt M2 w ucho
    # autor 2026-12-21: ścianka była za cienka (2,5 mm, nad serwem pasek 0,7) — teraz 4 mm, szerszy słupek z wkrętem (9 mm)
    # i żebro do dna po stronie korpusu serwa; góra jak dotąd tuż pod płytą LED
    yu = SG_YF + 6.8
    US_T, US_X = 4.0, SG_X - (SG_L - SG_WAL) - 9.0                                                       # grubość, lewy brzeg słupka
    u = kostka(US_X, SG_X + SG_WAL + 0.3, yu, yu + US_T, DNO - 0.01, min(OS_Z + SG_W / 2 + 1.0, PL_Z0 - 0.2))
    u -= kostka(SG_X - (SG_L - SG_WAL) - 0.3, SG_X + SG_WAL + 1, yu - 1, yu + US_T + 1, OS_Z - SG_W / 2 - 0.3, OS_Z + SG_W / 2 + 0.3)
    u -= m3.Manifold.cylinder(US_T + 2, 0.8, 0.8, 24).rotate([-90, 0, 0]).translate([SG_X - (SG_L - SG_WAL) - 2.4, yu - 0.5, OS_Z])
    zg = min(OS_Z + SG_W / 2 + 1.0, PL_Z0 - 0.2)
    u += m3.Manifold.batch_hull([kostka(US_X, US_X + 5.5, yu + US_T - 0.01, yu + US_T + 9.0, DNO - 0.01, DNO + 0.6),       # żebro: trójkąt od dna do góry słupka
                                 kostka(US_X, US_X + 5.5, yu + US_T - 0.01, yu + US_T + 0.5, DNO - 0.01, zg)])
    k += u
    k += kostka(SG_X - (SG_L - SG_WAL) + 1, SG_X + SG_WAL - 1, yu + 3.5, SG_YF + SG_H - 1, DNO - 0.01, OS_Z - SG_W / 2 - 0.2)   # podkładka
    k = k ^ ext(obrys(BOK), -1, KOR_Z + 1)
    for a in (90, 210, 270):                                                                           # 3 otwory (wkręty do sześciokąta, poza klejem)
        k -= ext(kolo(1.3, 0.65 * AP * math.cos(math.radians(a)), 0.65 * AP * math.sin(math.radians(a)), 24), -1, DNO + 1)
    return k


def plyta():
    p = ext(obrys(BOK - (SC + 1.4) * 2 / math.sqrt(3)), PL_Z0, PL_Z0 + PL_T)                          # wewnątrz kołnierza klosza
    p -= ext(kolo(3.0, -AP + 12, 0, 32), PL_Z0 - 1, PL_Z0 + PL_T + 1)                                  # przewody diod w dół
    p -= kostka(SG_X - 8.2, OS_X + 8.2, B_Y0 - KOL_H - 0.4, B_Y0 + 0.2, PL_Z0 - 0.01, PL_Z0 + 0.6)     # rowek nad kołami (wierzchołki zębów 7,5 od osi)
    for y0 in LOZA:                                                                                    # języczki dociskają czopy w łożach
        p += kostka(OS_X - CZOP_R, OS_X + CZOP_R, y0 + 0.5, y0 + LOZE_L - 0.5, OS_Z + CZOP_R + 0.3, PL_Z0 + 0.01)
    return p


def klosz():
    zew = obrys(BOK)
    zew = zew ^ m3.CrossSection([[(r_sc() * math.cos(math.radians(60 * k)), r_sc() * math.sin(math.radians(60 * k))) for k in range(6)]], m3.FillRule.NonZero)
    k = ext(zew, KOR_Z, KOR_Z + KL_H)
    k -= ext(zew.offset(-KL_SC, m3.JoinType.Miter), KOR_Z - 1, KOR_Z + KL_H - KL_SC)
    # autor 2026-12-21: bez kołnierza w korpus — wisiał jako osobny cienki pasek (nie stykał się ze ścianką klosza 1,2 mm);
    # klosz stoi ścianką na górnej krawędzi korpusu (ścianka 2,4) i jest do niej przyklejony
    # ścięcie górnej krawędzi 1 mm
    ob = m3.Manifold.batch_hull([ext(zew, KOR_Z - 2, KOR_Z + KL_H - 1.0), ext(zew.offset(-1.0, m3.JoinType.Miter), KOR_Z + KL_H - 0.01, KOR_Z + KL_H)])
    return k ^ ob


def r_sc():
    # sześciokąt obrócony o 30°: wierzchołki na kierunkach 0°, 60°… (tam, gdzie ścianki szkatułki) — jego ścianki ścinają
    # narożniki szkatułki o KL_FAZA (szerokość ścięcia)
    r_kat = BOK                                   # narożnik szkatułki
    d = r_kat - KL_FAZA * math.sqrt(3) / 2        # odległość linii cięcia od środka (wzdłuż kierunku narożnika)
    return d / math.cos(math.radians(30))


# ---------------- kontrole ----------------
def kontrole():
    K, P, S = korpus(), plyta(), serwo()
    kol = lambda a, b: round((a ^ b).volume(), 3)
    katy = np.linspace(SCHOW, PODAJ, 19)
    print('== kontrola (mm³) ==')
    print(f'  bębenek −90…+90° / korpus, płyta, serwo: {max(kol(bebenek(a), K) + kol(bebenek(a), P) + kol(bebenek(a), S) for a in katy)}')
    print(f'  koło serwa / korpus, płyta, serwo(bez wałka): {max(kol(kolo_serwa(a), K) + kol(kolo_serwa(a), P) for a in katy)} {kol(kolo_serwa(SCHOW), S)}')
    print(f'  koła zazębione, cały obrót (styk zębów): {max(kol(kolo_serwa(a), bebenek(a)) for a in katy)}')
    print(f'  fiolka razem z bębenkiem / bębenek, korpus, płyta, serwo: {max(kol(fiolka(a), bebenek(a)) + kol(fiolka(a), K) + kol(fiolka(a), P) + kol(fiolka(a), S) for a in katy)}')
    print(f'  serwo / korpus: {kol(S, K)} | serwo / płyta: {kol(S, P)} | płyta / korpus: {kol(P, K)} | klosz / korpus, płyta: {kol(klosz(), K)} {kol(klosz(), P)}')
    print(f'  fiolka przy +90° wysuwana przez okno / korpus: {max(kol(fiolka(PODAJ).translate([d, 0, 0]), K) for d in np.linspace(0, 16, 9))} (0 = wyjdzie)')
    print(f'  schowana: bębenek zasłania fiolkę od okna (>0 = zasłania): {min(kol(fiolka(SCHOW).translate([d, 0, 0]), bebenek(SCHOW)) for d in (3, 5, 7))}')
    bb = (K + klosz()).bounding_box()
    print(f'  wysokość całości {bb[5]:.1f} mm (korpus {KOR_Z:.1f} + klosz {KL_H:.1f}), {bb[3]-bb[0]:.1f} × {bb[4]-bb[1]:.1f}')
    return K, P, S


def podglad(K, P, S, plik):
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon
    fig, axs = plt.subplots(1, 3, figsize=(17, 6.3), gridspec_kw={'width_ratios': [1.1, 1.0, 1.0]})
    def poly(ax, cs, **kw):
        for p in cs.to_polygons(): ax.add_patch(Polygon(np.asarray(p), closed=True, **kw))
    ax = axs[0]
    poly(ax, K.slice(OS_Z), fc='#c9b48a', ec='#5a4a2a', lw=0.6)
    poly(ax, S.slice(OS_Z), fc='#3b5a8a', ec='#223', lw=0.6, alpha=0.85)
    poly(ax, kolo_serwa(SCHOW).slice(OS_Z + 0.01), fc='#e0c06a', ec='#7a5d1a', lw=0.6)
    poly(ax, bebenek(SCHOW).slice(OS_Z + 0.01), fc='#e0c06a', ec='#7a5d1a', lw=0.6)
    poly(ax, fiolka(SCHOW).slice(OS_Z + 0.01), fc='#7fd3c8', ec='#2a6', lw=0.6)
    ax.set_xlim(-AP - 5, AP + 25); ax.set_ylim(-BOK - 5, BOK + 5); ax.set_aspect('equal'); ax.axis('off')
    ax.set_title('Z góry (przekrój na osi bębenka)', loc='left'); ax.text(AP + 2, B_Y0 + BL / 2, 'okno\nna fiolkę', fontsize=9, va='center')
    ax.text(SG_X - 6, SG_YF + SG_H / 2, 'SG90\nna boku', fontsize=9, ha='center', va='center', color='white')
    ax.text(OS_X - 7, B_Y0 - 9, '2 koła 1:1', fontsize=8, ha='center'); ax.text(-AP + 3, 0, 'przewody →\nzawias', fontsize=8, va='center')
    for ax, kat, tyt in ((axs[1], SCHOW, 'Schowane: rynna do środka, za ścianką'), (axs[2], PODAJ, 'Podaje (obrót 180°): rynna w oknie')):
        yc = B_Y0 + BL / 2
        sl = lambda m: m.translate([0, -yc, 0]).rotate([-90, 0, 0]).slice(0)
        poly(ax, sl(K), fc='#c9b48a', ec='#5a4a2a', lw=0.6)
        poly(ax, sl(P), fc='#f2efe6', ec='#888', lw=0.6)
        poly(ax, sl(klosz()), fc='#fff3c4', ec='#b8a', lw=0.6, alpha=0.8)
        poly(ax, sl(S), fc='#3b5a8a', ec='#223', lw=0.6, alpha=0.85)
        poly(ax, sl(bebenek(kat)), fc='#e0c06a', ec='#7a5d1a', lw=0.6)
        poly(ax, sl(fiolka(kat)), fc='#7fd3c8', ec='#2a6', lw=0.6)
        ax.set_xlim(SG_X - 20, AP + 6); ax.set_ylim(-2, 28); ax.set_aspect('equal'); ax.axis('off'); ax.set_title(tyt, loc='left')
        ax.text(SG_X - 19, KOR_Z + KL_H / 2, 'klosz PETG\n(diody)', fontsize=8, va='center')
    fig.suptitle(f'REBIRTH — szkatułka rdzenia na przednim sześciokącie: bok {BOK:.0f}, wysokość {KOR_Z + KL_H:.0f} mm, fiolka Ø{FIOLKA_D:.0f} × {FIOLKA_L:.0f}', x=0.02, ha='left')
    plt.tight_layout(rect=(0, 0, 1, 0.94)); fig.savefig(plik, dpi=90)


if __name__ == '__main__':
    tu = os.path.dirname(os.path.abspath(__file__))
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(tu, 'stl', 'rdzen')
    os.makedirs(out, exist_ok=True)
    K, P, S = kontrole()
    czesci = [('rdzen_korpus', K), ('rdzen_bebenek', bebenek(0).rotate([90, 0, 0])), ('rdzen_kolo_serwa', kolo_serwa(SCHOW).rotate([-90, 0, 0])),
              ('rdzen_plyta_led', P), ('rdzen_klosz', klosz().rotate([180, 0, 0]))]
    for n, m in czesci:
        raport(n, m); zapisz(m, os.path.join(out, n + '.stl'))
    podglad(K, P, S, os.path.join(tu, 'podglad', 'rdzen_szkatulka.png'))
    print('ok')
