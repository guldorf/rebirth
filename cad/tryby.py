# REBIRTH — tryby pod pleksą schowka. OD 2026-12-18 (autor): mniejszy schowek (ścianka 6 pod 60°, pleksa 148 × 300), 8 kół z planetami
# + Pluton (z11), układ z cad/tryby_przestaw.py (nie z generuj_tryby.js). Historia: (2026-12-09, decyzje autora: 12 dużych kół, każde inne, przeważnie miedziane,
# rozsiane po pleksie, zegar AR na pleksie zasłania jak najmniej kół). Układ (środki, liczby zębów, wzór ażuru) czyta
# z cad/tryby_uklad.json — robi go rekwizyty/generuj_tryby.js (rysunek docs/szkic-tryby.svg).
# Części:
#  - 12 kół: moduł 3 (od 2026-12-12; było 1,5, potem 2,5), zęby ewolwentowe 20°, grubość 4 mm (2–6 mm pod pleksą), z tyłu piasta Ø9 do 10,6 mm (odstęp od płyty);
#    ażur — OD 2026-12-11 (autor): BEZ WNĘK (trudno się drukują), wszystkie wzory na przelot, krawędzie otworów zaokrąglone
#    (r 1 mm): okna, łukowe/proste szprychy, korona z kwiatem, gwiazda (promienie-otwory), wieniec (szczeliny wokół piasty);
#    dawne obręcze i nity (rowki/dołki) usunięte. Przód (strona pleksy) = spód wydruku.
#    Podgląd 2D wszystkich kół: python cad/tryby.py --2d → docs/tryby-2d.svg (bez zapisu STL).
#  - płyta 294 × 102 × 3 mm (11–14 mm pod pleksą) z wydrukowanymi osiami Ø4 (koła się na nich kręcą, otwór koła Ø4,4),
#    za płytą silnik 28BYJ-48 (otwór na wałek, 2 otwory M3 na uszy), w 2 częściach (łączenie na zakładkę, 2 × M3)
#    — każda mieści się na stole 256 mm. Przez ażur kół widać płytę: drukować na czarno albo ciemny brąz.
#  - koło silnika (nr 0) zamiast otworu na oś ma gniazdo na wałek 28BYJ-48 (Ø5 ze ściętymi bokami na 3 mm).
# Sprawdza: każde koło w jednym kawałku, zazębienia bez kolizji (koła obrócone tak, by ząb wchodził we wrąb),
# koła niezazębione z odstępem. Podgląd: cad/podglad/tryby.png.
# Uruchom: python cad/tryby.py → cad/stl/tryby/*.stl (każda część w pozycji do druku, spód w z = 0)
# Wymaga: pip install trimesh manifold3d matplotlib
import json, math, os
import numpy as np, manifold3d as m3, trimesh

TU = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(TU, 'stl', 'tryby'); os.makedirs(OUT, exist_ok=True)
UKL = json.load(open(os.path.join(TU, 'tryby_uklad.json'), encoding='utf-8'))
M = UKL['modul']; KOLA = UKL['kola']
ALFA = math.radians(20)
GR, PIASTA_D, PIASTA_DO = 4.0, 9.0, 10.6      # koło 2…6 mm pod pleksą, piasta do 10,6 (płyta od 11)
OS_D, OTW_D = 4.0, 4.4                          # oś wydrukowana w płycie, otwór w kole
OS_DO = 2.5                                     # koniec osi 2,5 mm pod pleksą (koło nie spadnie, pleksa 2 mm nad kołem); pleksa gr. 3 mm (autor 2026-12-14), wymiary liczone od jej spodu
PL_OD, PL_DO = 11.0, 14.0                       # płyta
ZAOKR = 1.0                                     # promień zaokrąglenia krawędzi otworów (2D)
MIN_MOST = 2.4                                  # najcieńsza ścianka między otworami
LUZ_ZEBA = 0.05                                 # pocienienie zęba na stronę (luz międzyzębny razem z 0,15 na osi)
FAZA_ZEBY, FAZA_OTW = 0.8, 0.8                  # fazy 45° na przodzie koła: obrys z zębami i otwory 0,8 mm (autor 2026-12-12; wcześniej 1 i 2 mm)
SEG = 96

from schowek_tryby_przekroj import glebokosc   # autor 2026-12-18: mniejszy trójkąt (ścianka 6 pod 60°, pleksa ok. 148); było: min((t − 12)/2,01, (78,7 − 0,461 t)/0,887) przy pleksie 177
def inv(a): return math.tan(a) - a

def zeby(z):
    """Obrys koła z zębami ewolwentowymi (2D, mm, środek 0,0)."""
    r = M * z / 2; rb = r * math.cos(ALFA); ra = r + M; rf = r - 1.25 * M
    psi = (math.pi * M / 2 - 2 * LUZ_ZEBA) / (2 * r)          # pół grubości zęba na kole podziałowym (kąt)
    pts = []
    rr = np.linspace(max(rb, rf), ra, 10)
    for i in range(z):
        c = 2 * math.pi * i / z
        pol = [psi + inv(ALFA) - inv(math.acos(min(1, rb / q))) for q in rr]  # pół kąta zęba na promieniu q
        lewa = [(q, c - h) for q, h in zip(rr, pol)]
        prawa = [(q, c + h) for q, h in zip(rr[::-1], pol[::-1])]
        if rf < rb: lewa = [(rf, c - pol[0])] + lewa; prawa = prawa + [(rf, c + pol[0])]
        for q, a in lewa + prawa: pts.append((q * math.sin(a), -q * math.cos(a)))
        # dno wrębu: łuk na rf do następnego zęba
        a0, a1 = c + pol[0], c + 2 * math.pi / z - pol[0]
        for k in range(1, 4): a = a0 + (a1 - a0) * k / 4; pts.append((rf * math.sin(a), -rf * math.cos(a)))
    return m3.CrossSection([pts])

def P(r, a): return (r * math.sin(a), -r * math.cos(a))          # jak w rysunku SVG (y w dół)
def kolo2d(r, n=48): return m3.CrossSection.circle(r, n)
def pierscien(r, w): return kolo2d(r + w / 2) - kolo2d(r - w / 2)
def wielokat(pts): return m3.CrossSection([pts])
def luk(r, a0, a1, n=16): return [P(r, a0 + (a1 - a0) * k / n) for k in range(n + 1)]
def bez(p0, c, p1, n=12): return [((1 - s) ** 2 * p0[0] + 2 * (1 - s) * s * c[0] + s * s * p1[0], (1 - s) ** 2 * p0[1] + 2 * (1 - s) * s * c[1] + s * s * p1[1]) for s in np.linspace(0, 1, n + 1)]
def elipsa(cx, cy, rx, ry, obrot, n=32):
    co, si = math.cos(obrot), math.sin(obrot)
    return [(cx + rx * math.cos(2 * math.pi * k / n) * co - ry * math.sin(2 * math.pi * k / n) * si,
             cy + rx * math.cos(2 * math.pi * k / n) * si + ry * math.sin(2 * math.pi * k / n) * co) for k in range(n)]

def zaokr(cs, r=ZAOKR):
    """Zaokrągla wszystkie narożniki (wypukłe i wklęsłe) obrysu otworów."""
    j = m3.JoinType.Round
    return cs.offset(-r, j, circular_segments=24).offset(r, j, circular_segments=24).offset(r, j, circular_segments=24).offset(-r, j, circular_segments=24)

def wzor(typ, war, r):
    """Zwraca otwory na przelot (2D, zaokrąglone). Od 2026-12-11 bez wgłębień, rowków i nitów."""
    R1 = min((r - 1.25 * M) * 0.84, r - 1.25 * M - 3.0); Rh = max(5.0, r * 0.22)   # wieniec pod zębami ≥ 3 mm (moduł 2,5)
    wylot = m3.CrossSection()
    if typ == 0:                                     # okrągłe okna
        n = 5 + war; rc = (R1 + Rh) / 2
        ro = min((R1 - Rh) * 0.4, rc * math.sin(math.pi / n) - 1.2)      # okna nie mogą się stykać (min. 2,4 mm szprychy)
        for s in range(n): x, y = P(rc, (s + 0.5) * 2 * math.pi / n); wylot += kolo2d(ro).translate([x, y])
    elif typ == 1:                                   # łukowe szprychy (w małym kole mniej, żeby szprychy miały ≥ MIN_MOST)
        for n in range(5 + war, 3, -1):
            wylot = m3.CrossSection()
            for s in range(n):
                a0 = s * 2 * math.pi / n; a1 = a0 + 2 * math.pi / n * 0.62
                pts = luk(R1, a0, a1) + bez(P(R1, a1), P((R1 + Rh) / 2, a1 + 0.1), P(Rh * 1.15, a1 + 0.5))[1:]
                pts += luk(Rh * 1.15, a1 + 0.5, a0 + 0.5, 8)[1:] + bez(P(Rh * 1.15, a0 + 0.5), P((R1 + Rh) / 2, a0 + 0.1), P(R1, a0))[1:-1]
                wylot += wielokat(pts)
            if len((kolo2d(R1 + 3, 96) - zaokr(wylot)).offset(-MIN_MOST / 2 + 0.05, m3.JoinType.Round).decompose()) == 1: break
    elif typ == 2:                                   # gwiazda: promienie-otwory (romby) wokół pełnej piasty
        r_in, r_out = Rh * 1.35, R1 * 0.97; rm = r_in + (r_out - r_in) * 0.3
        for n in range(5 + war, 2, -1):              # w małym kole mniej promieni, żeby otwory nie znikły po zaokrągleniu
            da = 0.55 * math.asin(max(0.05, (rm * math.sin(math.pi / n) - MIN_MOST / 2 - 0.6) / rm))   # smukłe promienie
            wylot = m3.CrossSection()
            for s in range(n):
                a = s * 2 * math.pi / n
                wylot += wielokat([P(r_in, a), P(rm, a - da), P(r_out, a), P(rm, a + da)])
            if len(zaokr(wylot).to_polygons()) == n: break
    elif typ == 3:                                   # korona otworów + kwiat
        n = 10 + 2 * war
        for s in range(n): x, y = P(R1 * 0.86, s * 2 * math.pi / n); wylot += kolo2d(R1 * 0.09, 24).translate([x, y])
        for s in range(6):
            a = s * math.pi / 3; x, y = P(R1 * 0.48, a)
            wylot += wielokat(elipsa(x, y, R1 * 0.11, R1 * 0.22, a))
    elif typ == 4:                                   # wieniec: szczeliny jak wewnętrzne zęby, na przelot
        ro_ = R1 * 0.92; ri_ = max(Rh * 1.5, ro_ - 6.5)
        n = min(8 + 2 * war, int(2 * math.pi * 0.57 * ri_ / 3.0)); w = 2 * math.pi / n   # ścianka przy piaście ≥ 3 mm
        for i in range(n):
            a0 = i * w; a1 = a0 + w * 0.55
            wylot += wielokat(luk(ro_, a0, a1, 8) + luk(ri_, a1 - w * 0.06, a0 + w * 0.06, 6))
    else:                                            # proste szprychy
        n = 3 + war; w = 2 * math.pi / n
        for s in range(n):
            a0, a1 = s * w + 0.16, (s + 1) * w - 0.16
            wylot += wielokat(luk(R1, a0, a1) + luk(Rh * 1.3, a1 - 0.1, a0 + 0.1, 8))
    return zaokr(wylot)

NAZWY_WZOROW = ['okna', 'łukowe szprychy', 'gwiazda', 'korona i kwiat', 'wieniec', 'proste szprychy']

# ---------- symbole planet i fazy Księżyca w środku koła (autor 2026-12-12: zamiast symetrycznych ażurów) ----------
# Planety: symbol z pełnych kresek (≥ MIN_MOST) w otwartym oknie — kreski łączą piastę z wieńcem pod zębami, więc koło
# zostaje jedną bryłą. Fazy Księżyca: tarcza = środek koła, oświetlona część wycięta (otwór, widać czarną płytę).
# Współrzędne symboli w jednostkach R1 (wewnętrzny promień wieńca), y w górę; piasta (0, 0) zawsze leży na kresce.
SYMBOLE_KOL = True
GRUBE = ('Jowisz', 'Saturn', 'Uran', 'Neptun')
SYMBOL_DLA_Z = {22: 'Jowisz', 21: 'Saturn', 20: 'Uran', 19: 'Neptun', 18: 'Ziemia', 17: 'Wenus', 16: 'Mars', 15: 'Merkury',
                14: 'sierp przybywający', 13: 'pierwsza kwadra', 12: 'garb przybywający', 11: 'Pluton'}
# autor 2026-12-18: mniejszy schowek — 4 koła z fazami Księżyca (z11–z14) odpadają, nowe koło z11 = Pluton ♇ (kiedyś planeta)
ZNAK = {'Jowisz': '♃', 'Saturn': '♄', 'Uran': '♅', 'Neptun': '♆', 'Ziemia': '⊕', 'Wenus': '♀', 'Mars': '♂', 'Merkury': '☿',
        'sierp przybywający': '☽', 'pierwsza kwadra': '◐', 'garb przybywający': '◑', 'sierp ubywający': '☾', 'Pluton': '♇'}

def _kreska(a, b, w):
    return m3.CrossSection.batch_hull([kolo2d(w / 2, 20).translate(a), kolo2d(w / 2, 20).translate(b)])
def _linia(pts, w):
    cs = m3.CrossSection()
    for a, b in zip(pts[:-1], pts[1:]): cs += _kreska(a, b, w)
    return cs
def _luk(cx, cy, rr, a0, a1, n=24):                 # kąty w stopniach, przeciwnie do zegara (y w górę)
    return [(cx + rr * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cy + rr * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]

def kreski_planety(nazwa):
    """Lista łamanych (współrzędne w R1, y w górę). Końce poza 1,0 wchodzą w wieniec."""
    if nazwa == 'Mars':          # ♂: kółko przechodzące przez piastę, strzałka od piasty do wieńca
        c = (-0.3, -0.3); rr = math.hypot(*c)
        return [_luk(*c, rr, 0, 360, 40), [(0, 0), (0.8, 0.8)], [(0.62, 0.62), (0.2, 0.62)], [(0.62, 0.62), (0.62, 0.2)],
                [(c[0] - rr * 0.7071, c[1] - rr * 0.7071), (-0.8, -0.8)]]
    if nazwa == 'Wenus':         # ♀: kółko od piasty do wieńca, krzyż w dół
        return [_luk(0, 0.5, 0.5, 0, 360, 40), [(0, 0), (0, -1.1)], [(-0.36, -0.5), (0.36, -0.5)]]
    if nazwa == 'Merkury':       # ☿: kółko, rogi, krzyż
        return [_luk(0, 0.38, 0.34, 0, 360, 40), _luk(0, 1.0, 0.36, 200, 340), [(-0.338, 0.877), (-0.62, 0.9)], [(0.338, 0.877), (0.62, 0.9)],
                [(0, 0), (0, -1.1)], [(-0.34, -0.52), (0.34, -0.52)]]
    if nazwa == 'Ziemia':        # ⊕: kółko i krzyż przez piastę
        return [_luk(0, 0, 0.58, 0, 360, 48), [(-1.1, 0), (1.1, 0)], [(0, -1.1), (0, 1.1)]]
    if nazwa == 'Jowisz':        # ♃: łuk, poprzeczka przez piastę do wieńca, pion w dół; żebra: łuk i lewy koniec do wieńca
        return [_luk(-0.3, 0.32, 0.4, 233, 60, 30), [(-0.54, 0.0), (1.1, 0.0)], [(0.42, 0.45), (0.42, -1.1)],
                [(-0.3, 0.72), (-0.3, 1.1)], [(-0.54, 0.0), (-1.1, 0.0)]]
    if nazwa == 'Saturn':        # ♄: pion z krzyżykiem, łuk „h” i haczyk do wieńca
        return [[(0, 1.1), (0, -0.62)], [(-0.32, 0.56), (0.32, 0.56)], _luk(0.3, 0, 0.3, 180, 0), [(0.6, 0), (0.6, -0.42)],
                _luk(0.88, -0.42, 0.28, 180, 290, 12),
                [(0, -0.62), (-0.5, -1.1)], [(-0.32, 0.56), (-1.1, 0.56)]]   # żebra: dół pionu i lewe ramię krzyżyka do wieńca
    if nazwa == 'Uran':          # ♅: dwa piony do wieńca, poprzeczka, środkowy pion przez piastę, kółko na dole
        return [[(-0.42, 1.1), (-0.42, -0.05)], [(0.42, 1.1), (0.42, -0.05)], [(-0.42, 0.3), (0.42, 0.3)], [(0, 0.3), (0, -0.42)],
                _luk(0, -0.64, 0.22, 0, 360, 32),
                [(0, -0.86), (0, -1.1)], [(-0.42, -0.05), (-1.1, -0.05)], [(0.42, -0.05), (1.1, -0.05)]]   # żebra do wieńca
    if nazwa == 'Pluton':        # ♇ monogram PL: pion przez piastę do wieńca, brzuszek P u góry, stopka L do wieńca
        return [[(0, 1.1), (0, -0.66)], _luk(0, 0.6, 0.3, 90, -90, 20), [(0, -0.66), (0.9, -0.66)]]
    if nazwa == 'Neptun':        # ♆: trójząb — pion przez piastę, łuk z zębami do wieńca, poprzeczka
        return [[(0, 1.1), (0, -1.1)], _luk(0, 0.35, 0.5, 180, 360, 24), [(-0.5, 0.35), (-0.5, 1.1)], [(0.5, 0.35), (0.5, 1.1)],
                [(-1.1, -0.5), (1.1, -0.5)]]          # poprzeczka do wieńca (żebro)
    raise KeyError(nazwa)

def faza_ksiezyca(nazwa, R1):
    """Oświetlona część tarczy (otwór). k: terminator jako pół-elipsa x = k·√(R1² − y²); oświetlona strona po prawej."""
    k, lustro = {'sierp przybywający': (0.45, False), 'pierwsza kwadra': (0.0, False),
                 'garb przybywający': (-0.5, False), 'sierp ubywający': (0.25, True)}[nazwa]
    n = 48; pts = [(R1 * math.cos(math.pi * (-0.5 + i / n)), R1 * math.sin(math.pi * (-0.5 + i / n))) for i in range(n + 1)]   # brzeg od dołu do góry
    pts += [(k * R1 * math.cos(math.pi * (0.5 - i / n)), R1 * math.sin(math.pi * (0.5 - i / n))) for i in range(1, n)]          # terminator z góry w dół
    cs = m3.CrossSection([pts])
    return cs.mirror([1, 0]) if lustro else cs

def wzor_symbol(z, r):
    """Otwory (2D, y w dół jak cały plik) z symbolem dla koła o z zębach."""
    nazwa = SYMBOL_DLA_Z[z]
    R1 = r - 1.25 * M - 3.0; Rh = max(5.0, r * 0.22)
    okno = kolo2d(R1, 120)
    if nazwa in ('sierp przybywający', 'pierwsza kwadra', 'garb przybywający', 'sierp ubywający'):
        # małe koła: wieniec i piasta od przodu tylko MIN_MOST, żeby tarcza Księżyca była jak największa
        R1 = r - 1.25 * M - MIN_MOST; Rh = OTW_D / 2 + MIN_MOST; okno = kolo2d(R1, 120)
        otw = faza_ksiezyca(nazwa, R1) ^ okno
        otw -= kolo2d(Rh, 48)
        if nazwa == 'garb przybywający':       # piasta wypada w jasnej części — mostek do ciemnej strony (w lewo)
            otw -= _kreska((0, 0), (-R1 * 1.1, 0), MIN_MOST + 0.4)
    else:
        if _maly_symbol(nazwa): R1 = r - 1.25 * M - MIN_MOST; Rh = OTW_D / 2 + MIN_MOST; okno = kolo2d(R1, 120)   # małe koło jak Księżyce
        w = max(MIN_MOST + 0.2, 0.12 * R1)
        if nazwa in GRUBE: w = max(3.2, 0.15 * R1)   # duże symbole bez kółka — grubsze kreski (autor 2026-12-12: mogą się wyłamać)
        kr = m3.CrossSection()
        for l in kreski_planety(nazwa): kr += _linia([(x * R1, y * R1) for x, y in l], w)
        otw = okno - kr - kolo2d(Rh, 48)
    return zaokr(otw.mirror([0, 1]))

def _maly_symbol(nazwa): return nazwa == 'Pluton'            # y w górę → y w dół (jak P() i podgląd SVG)

def wzor_kola(k):
    z = k['z1']; r = M * z / 2
    if SYMBOLE_KOL: return wzor_symbol(z, r), f"{ZNAK[SYMBOL_DLA_Z[z]]} {SYMBOL_DLA_Z[z]}"
    return wzor(k['wzor'], k['wariant'], r), NAZWY_WZOROW[k['wzor']]

def podglad_2d(plik):
    """Wszystkie koła płasko (widok od strony pleksy), w siatce 4 × 3, z podpisami."""
    S, KOL, ODST = 3.2, 4, 270
    kolory = ['#b8693a', '#a55a2e', '#c9a24a', '#b8693a', '#8c6a3a', '#a55a2e', '#b8693a', '#c9a24a', '#a55a2e', '#b8693a', '#8c6a3a', '#b8693a']
    W2, H2 = KOL * ODST + 40, 3 * (ODST + 30) + 110
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W2} {H2}" width="{W2}" height="{H2}" font-family="Segoe UI, Arial, sans-serif">',
         f'<rect width="{W2}" height="{H2}" fill="#fff"/>',
         f'<text x="{W2 / 2}" y="38" font-size="26" font-weight="bold" text-anchor="middle" fill="#222">REBIRTH — tryby płasko (2D), widok od strony pleksy</text>',
         f'<text x="{W2 / 2}" y="64" font-size="14" text-anchor="middle" fill="#666">2026-12-12 · moduł {str(M).replace('.', ',')} (większe zęby) · grubość 4 mm · środki: symbole planet (większe koła) i fazy Księżyca (małe), na przelot, krawędzie zaokrąglone r 1 mm · skala {S:.1f} px/mm · białe = otwory</text>']
    for i, k in enumerate(KOLA):
        z = k['z1']; r = M * z / 2
        plaski = zeby(z) - wzor_kola(k)[0]
        otw = dziura_walka() if k['ojciec'] == -1 else kolo2d(OTW_D / 2, 48)
        ksztalt = plaski - otw
        cx = 20 + ODST / 2 + (i % KOL) * ODST; cy = 90 + ODST / 2 - 10 + (i // KOL) * (ODST + 30)
        d = ''
        for poly in ksztalt.to_polygons():
            d += 'M' + ' L'.join(f'{cx + x * S:.1f},{cy + y * S:.1f}' for x, y in poly) + ' Z '
        o.append(f'<path d="{d}" fill="{kolory[k["nr"] % 12]}" fill-rule="evenodd" stroke="#3a1a0a" stroke-width="0.8"/>')
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{PIASTA_D / 2 * S:.1f}" fill="none" stroke="#3a1a0a" stroke-width="0.8" stroke-dasharray="3 2"/>')
        opis = f'koło {k["nr"]} · z{z} · Ø{2 * (r + M):.0f} mm · {wzor_kola(k)[1]}' + (' · silnik' if k['ojciec'] == -1 else '')
        o.append(f'<text x="{cx:.1f}" y="{cy + ODST / 2 + 6:.1f}" font-size="14" text-anchor="middle" fill="#222">{opis}</text>')
    o.append(f'<text x="{W2 / 2}" y="{H2 - 18}" font-size="13" text-anchor="middle" fill="#666">przerywane kółko w środku = piasta Ø9 z tyłu koła (odstęp od płyty) · koło 0 ma gniazdo na wałek silnika 28BYJ-48</text>')
    o.append('</svg>')
    open(plik, 'w', encoding='utf-8').write('\n'.join(o))

def dziura_walka():                                   # 28BYJ-48: Ø5, ścięte boki na 3 mm (+ luz)
    return kolo2d(2.6, 48) ^ m3.CrossSection.square([3.2, 6], True)

def stl(man, nazwa):
    mesh = man.to_mesh()
    trimesh.Trimesh(vertices=mesh.vert_properties[:, :3], faces=mesh.tri_verts).export(os.path.join(OUT, nazwa))

def siatka_czysta(man):
    """Siatka do STL: scalone wierzchołki, bez trójkątów zerowej powierzchni i powtórzonych."""
    mesh = man.to_mesh()
    t = trimesh.Trimesh(vertices=mesh.vert_properties[:, :3], faces=mesh.tri_verts, process=False)
    t.merge_vertices(digits_vertex=6); t.update_faces(t.nondegenerate_faces(height=1e-9)); t.update_faces(t.unique_faces())
    t.remove_unreferenced_vertices()
    return t

def fazuj(cialo, wylot, obrys, r):
    """Fazy 45° na przodzie (z = 0): obrys z zębami FAZA_ZEBY, otwory FAZA_OTW (suma Minkowskiego ze stożkiem).
    Na styku fazy ze ścianą boolean zostawia czasem trójkąty-drzazgi, przez które STL nie jest szczelny — dlatego
    wycięcie kończy się 0,1 mm w głębi (otwór pomniejszony, stożek wyższy), obrysy otworów są uproszczone o 0,01 mm
    (punkty prawie w tym samym miejscu dawały drzazgi) i próbujemy kilku liczb segmentów stożka, aż siatka po
    oczyszczeniu będzie szczelna i ma tę samą objętość."""
    poza = m3.CrossSection.square([4 * r + 20, 4 * r + 20], True) - obrys
    for eps, seg, obr in [(e, sg, o) for e in (0.1, 0.13, 0.07) for sg in (17, 19, 13, 23, 29, 11, 31, 37, 15, 21) for o in (0.0, 7.0, 3.0, 11.0)]:
        if True:
            stozek = lambda a: m3.Manifold.cylinder(a + eps, a + eps, 0.0, seg).rotate([0, 0, obr])
            ciecie_otw = wylot.offset(-eps, m3.JoinType.Round).simplify(0.01).extrude(0.6).translate([0, 0, -0.6]).minkowski_sum(stozek(FAZA_OTW))
            ciecie_zeb = poza.offset(-eps, m3.JoinType.Round).extrude(0.6).translate([0, 0, -0.6]).minkowski_sum(stozek(FAZA_ZEBY))
            wynik = cialo - ciecie_otw - ciecie_zeb
            if len(wynik.decompose()) != 1: continue
            t = siatka_czysta(wynik)
            if t.is_watertight and t.is_winding_consistent and abs(t.volume - wynik.volume()) < 1e-3 * wynik.volume():
                return wynik, t, seg
    raise RuntimeError('nie udało się zrobić szczelnej fazy')

import sys
if '--2d' in sys.argv:
    for k in KOLA:
        z = k['z1']; plaski = zeby(z) - wzor_kola(k)[0]
        assert len(plaski.decompose()) == 1, f'koło {k["nr"]} rozpada się na części'
        assert len(wzor_kola(k)[0].to_polygons()) > 0, f'koło {k["nr"]} bez otworów'
        cienkie = plaski.offset(-MIN_MOST / 2 + 0.05, m3.JoinType.Round)
        print(f"koło {k['nr']:2d} z{z}: {wzor_kola(k)[1]:22s} jeden kawałek, ścianki ≥ {MIN_MOST} mm: {'tak' if len(cienkie.decompose()) == 1 else 'NIE'}")
    podglad_2d(os.path.join(TU, '..', 'docs', 'tryby-2d.svg')); print('zapisano docs/tryby-2d.svg'); sys.exit()

# ---------- koła ----------
profile = {}
for k in KOLA:
    z = k['z1']; r = M * z / 2
    obrys = zeby(z)
    wylot = wzor_kola(k)[0].simplify(0.01)      # uproszczone o 0,01 mm — czysta siatka po fazowaniu
    plaski = obrys - wylot
    assert len(plaski.decompose()) == 1, f'koło {k["nr"]} rozpada się na części'
    otw = dziura_walka() if k['ojciec'] == -1 else kolo2d(OTW_D / 2, 48)
    # przód (pleksa) w z = 0 — spód wydruku; piasta do góry; fazy 45° na przodzie (fazuj)
    cialo = (plaski - otw).extrude(GR) + (kolo2d(PIASTA_D / 2, 64) - otw).extrude(PIASTA_DO - 6.0).translate([0, 0, GR])
    cialo, siatka, seg = fazuj(cialo, wylot, obrys, r)
    profile[k['nr']] = plaski
    nazwa = f"kolo_{k['nr']:02d}_z{z}" + ('_silnik' if k['ojciec'] == -1 else '') + '.stl'
    siatka.export(os.path.join(OUT, nazwa))
    print(f"{nazwa:24s} Ø{2 * (r + M):5.1f} mm  {wzor_kola(k)[1]:22s}  objętość {cialo.volume() / 1000:5.1f} cm³  szczelne (stożek {seg})")

# ---------- sprawdzenie zazębień: obrót koła-dziecka tak, by jego ząb wszedł we wrąb ojca ----------
faza = {KOLA[0]['nr']: 0.0}
def ustaw(nr):
    k = KOLA[nr]; a = math.degrees(faza[nr])
    return profile[nr].rotate(a).translate([k['u'], k['t']])
def _kolejnosc():                                   # od silnika w głąb drzewa (ojciec zawsze przed dzieckiem)
    kol, i = [KOLA[0]['nr']], 0
    while i < len(kol): kol += [k['nr'] for k in KOLA if k['ojciec'] == kol[i]]; i += 1
    assert len(kol) == len(KOLA), 'koła poza drzewem'
    return [KOLA[n] for n in kol[1:]]
for k in _kolejnosc():
    o = KOLA[k['ojciec']]; rodzic = ustaw(o['nr'])
    best = None
    for s in range(40):
        f = s / 40 * 2 * math.pi / k['z1']; faza[k['nr']] = f
        pole = (rodzic ^ ustaw(k['nr'])).area()
        if best is None or pole < best[0]: best = (pole, f)
    faza[k['nr']] = best[1]
    d = math.hypot(k['u'] - o['u'], k['t'] - o['t']); dn = M * (k['z1'] + o['z1']) / 2
    print(f"zazębienie {o['nr']:2d}–{k['nr']:2d}: osie {d:6.2f} mm (nominalnie {dn:6.2f}), kolizja {best[0]:.3f} mm²")
    assert best[0] < 0.01, 'zęby się zderzają'
odst = min(math.hypot(a['u'] - b['u'], a['t'] - b['t']) - M * (a['z1'] + b['z1']) / 2 - 2 * M
           for i, a in enumerate(KOLA) for b in KOLA[i + 1:] if a['ojciec'] != b['nr'] and b['ojciec'] != a['nr'])
print(f'najmniejszy odstęp kół niezazębionych: {odst:.2f} mm')

# ---------- płyta ----------
U0, U1 = 3.0, 297.0
T0, T1 = UKL.get('plyta_t', [40.5, 143.5])                   # płyta 11–14 mm pod pleksą (z tryby_przestaw.py)
assert glebokosc(T0) >= PL_DO and glebokosc(T1) >= PL_DO
sil = UKL['silnik']; su, st = sil['u'], sil['t']
# korpus silnika Ø28 × 19 za płytą (14–33 mm): środek 8 mm od wałka, tak żeby cały korpus miał ≥ 33 mm głębokości
kier = None
for s in range(360):
    a = math.radians(s); cu, ct = su + 8 * math.cos(a), st + 8 * math.sin(a)
    if glebokosc(ct - 14) >= 33.2 and glebokosc(ct + 14) >= 33.2 and math.cos(a) < 0:
        if kier is None or abs(math.sin(a)) < abs(math.sin(kier)): kier = a
assert kier is not None, 'korpus silnika się nie mieści'
cu, ct = su + 8 * math.cos(kier), st + 8 * math.sin(kier)
uszy = [(cu + 17.5 * -math.sin(kier) * z, ct + 17.5 * math.cos(kier) * z) for z in (-1, 1)]
print(f'silnik: wałek ({su:.0f}, {st:.0f}), korpus ({cu:.1f}, {ct:.1f}), uszy {[(round(a, 1), round(b, 1)) for a, b in uszy]}, '
      f'głębokość pod korpusem {min(glebokosc(ct - 14), glebokosc(ct + 14)):.1f} mm (potrzeba 33)')
def XY(u, t): return [u, -t]                                # płyta drukowana przodem do góry: x = u, y = −t
TH = PL_DO - PL_OD
plyta = m3.Manifold.cube([U1 - U0, T1 - T0, TH]).translate([U0, -T1, 0])
otwory = m3.CrossSection.circle(4.8, 48).translate(XY(su, st))           # wypust Ø9 wokół wałka
for u, t in uszy: otwory += kolo2d(1.7, 32).translate(XY(u, t))
MOC = [(u, t) for u in (9, 75, 150, 225, 291) for t in (T0 + 6.5, T1 - 6.5)]   # mocowanie płyty do pudła (M3) — tylko z dala od osi
MOC = [(u, t) for u, t in MOC if all(math.hypot(u - k['u'], t - k['t']) > 9 for k in KOLA) and math.hypot(u - su, t - st) > 12]
for u, t in MOC: otwory += kolo2d(1.7, 32).translate(XY(u, t))
# płyta w 2 częściach na styk: miejsce podziału najbliżej środka, szew ≥ 6 mm od osi, śruby łącznika ≥ 8 mm od osi, łącznik (±15 mm) z tyłu nie
# trafia w korpus silnika (2026-12-12, moduł 2,5: w u = 150 wypadała oś koła)
L_GR = 2.5                                                   # łącznik płyty: tam, gdzie pod płytą ≥ 17 mm (14 + 2,5 + 0,5)
_g17 = [x / 4 for x in range(int(T0 * 4), int(T1 * 4)) if glebokosc(x / 4) >= PL_DO + L_GR + 0.5]
L_T0, L_T1 = _g17[0], _g17[-1]
def _podzial():
    for d in range(0, 120):
        for u in (150 + d, 150 - d):
            osie = [(k['u'], k['t']) for k in KOLA if k['ojciec'] != -1]
            sruby = [(u + dx, t) for dx in (-8, 8) for t in (L_T0 + 8, L_T1 - 8)]
            if (all(abs(ou - u) > 6 for ou, _ in osie)                                   # szew nie tnie podstawy osi
                    and all(math.hypot(ou - x, ot - y) > 8 for ou, ot in osie for x, y in sruby)   # śruby łącznika z dala od osi
                    and abs(u - cu) > 15 + 14 + 2 and all(abs(u - x) > 15 + 4 for x, _ in uszy) and U0 + 60 < u < U1 - 60):
                return float(u)
    raise SystemExit('brak miejsca na podział płyty')
PODZIAL = _podzial()
print(f'podział płyty w u = {PODZIAL:.0f} (części {PODZIAL - U0:.0f} i {U1 - PODZIAL:.0f} mm)')
SRUBY_LACZ = [(PODZIAL + dx, t) for dx in (-8, 8) for t in (L_T0 + 8, L_T1 - 8)]   # łącznik z tyłu, 4 × M3
for u, t in SRUBY_LACZ: otwory += kolo2d(1.7, 32).translate(XY(u, t))
plyta -= otwory.extrude(TH + 2).translate([0, 0, -1])
for k in KOLA:
    if k['ojciec'] == -1: continue
    assert U0 + 3.5 < k['u'] < U1 - 3.5 and T0 + 3.5 < k['t'] < T1 - 3.5 and abs(k['u'] - PODZIAL) > 6
    h = PL_OD - OS_DO
    plyta += m3.Manifold.cylinder(h, OS_D / 2, OS_D / 2, 48).translate(XY(k['u'], k['t']) + [TH])
    plyta += m3.Manifold.cylinder(0.8, OS_D / 2 + 0.8, OS_D / 2, 48).translate(XY(k['u'], k['t']) + [TH])   # wzmocnienie u nasady
# podział na 2 części na styk w u = PODZIAL; z tyłu (od strony silnika) łącznik 30 × 76 × 2,5 na 4 śruby M3 —
# tam, gdzie pod płytą jest ≥ 17 mm głębokości (t 57…127), więc łącznik mieści się w pudle
duzo = 400
lewa = plyta ^ m3.Manifold.cube([PODZIAL - U0 + 1, duzo, 50]).translate([U0 - 1, -duzo + 10, -10])
prawa = plyta ^ m3.Manifold.cube([U1 - PODZIAL + 1, duzo, 50]).translate([PODZIAL, -duzo + 10, -10])
assert abs(lewa.volume() + prawa.volume() - plyta.volume()) < 1, 'podział płyty niepełny'
prawa = prawa.translate([-PODZIAL, 0, 0])
assert glebokosc(L_T0) >= PL_DO + L_GR + 0.5 and glebokosc(L_T1) >= PL_DO + L_GR + 0.5
lacznik = m3.Manifold.cube([30, L_T1 - L_T0, L_GR])
for u, t in SRUBY_LACZ: lacznik -= m3.Manifold.cylinder(L_GR + 2, 1.7, 1.7, 32).translate([u - PODZIAL + 15, L_T1 - t, -1])
stl(lacznik, 'plyta_lacznik.stl')
stl(lewa, 'plyta_lewa.stl'); stl(prawa, 'plyta_prawa.stl')
for nazwa, cz in (('lewa', lewa), ('prawa', prawa)):
    b = cz.bounding_box(); print(f'płyta {nazwa}: {b[3] - b[0]:.0f} × {b[4] - b[1]:.0f} × {b[5] - b[2]:.1f} mm, {cz.volume() / 1000:.0f} cm³')

# ---------- podgląd ----------
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle
fig, ax = plt.subplots(figsize=(12, 1.2 + 10.8 * (UKL['pleksa'][1] + 10) / 310))
ax.add_patch(Rectangle((0, 0), 300, UKL['pleksa'][1], fc='#1b1611', ec='#2f8fd8', lw=3))
ax.add_patch(Rectangle((U0, T0), U1 - U0, T1 - T0, fc='#2a2520', ec='#555', lw=0.8, ls='--'))
KOL = ['#b8693a', '#a55a2e', '#c9a24a', '#b8693a', '#8c6a3a', '#a55a2e', '#b8693a', '#c9a24a', '#a55a2e', '#b8693a', '#8c6a3a', '#b8693a']
for k in KOLA:
    r = M * k['z1'] / 2
    gotowe = (ustaw(k['nr']))
    for poly in gotowe.to_polygons():                    # kontury zgodne z ruchem wskazówek = otwory (ciemne)
        pole = 0.5 * np.sum(poly[:, 0] * np.roll(poly[:, 1], -1) - np.roll(poly[:, 0], -1) * poly[:, 1])
        ax.add_patch(Polygon(poly, closed=True, fc=KOL[k['nr'] % 12] if pole > 0 else '#1b1611', ec='#3a1a0a', lw=0.5, zorder=2 if pole > 0 else 3))
    ax.add_patch(Circle((k['u'], k['t']), OTW_D / 2, fc='#111', zorder=4))
    ax.text(k['u'], k['t'] + 2.5 + OTW_D, str(k['nr']), color='w', fontsize=7, ha='center', va='top', zorder=5)
ax.add_patch(Circle((cu, ct), 14, fill=False, ec='#ddd', ls='--', zorder=4)); [ax.add_patch(Circle(p, 1.7, fill=False, ec='#ddd', zorder=4)) for p in uszy]
zg = UKL['zegar']; ax.add_patch(Circle((zg['u'], zg['t']), zg['r'], fc='#efe3c4', ec='#4a3818', lw=2, alpha=0.55, zorder=6))
ax.set_xlim(-5, 305); ax.set_ylim(UKL['pleksa'][1] + 5, -5); ax.set_aspect('equal'); ax.axis('off')
ax.set_title(f"Tryby pod pleksą {UKL['pleksa'][1]:.0f} × 300 — 8 planet + Pluton (widok przez pleksę), przerywane: płyta i silnik, półprzezroczysty: zegar AR", fontsize=10)
plt.tight_layout(); plt.savefig(os.path.join(TU, 'podglad', 'tryby.png'), dpi=110)
print('zapisano', OUT, 'i podglad/tryby.png')
