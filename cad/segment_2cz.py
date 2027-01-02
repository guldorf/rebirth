# REBIRTH — segmenty blatu z dwóch części (decyzja autora 2026-12-16): dostęp do elektroniki w blacie.
# Grubość jak dotąd 6 mm (autor), zawiasy i wygląd bez zmian — ścianka ze scianka_wzor.py (baza + ścieżki zewn. + biała warstwa
# od środka) dzielona na:
#   ZEWNĘTRZNA (tacka): dno 1,6 mm (od spodu białe ścieżki), wzdłuż długich boków pasy z knykciami zawiasów (do 6,4 mm od osi),
#                       na krótkich końcach ścianki 3 mm z otworami na wkręty (fazowane pod łeb stożkowy),
#   WEWNĘTRZNA (wierzch = blat): płyta 1,6 mm (od góry biała warstwa ze ścieżkami) wchodząca w tackę jak wieko pudełka,
#                       od spodu 4 klocki przy końcach (w nie wkręty) i 6 słupków opartych na dnie tacki.
# Między nimi wnęka 2,8 mm na przewody, czujniki SS49E na płasko itp. Wkręty M2 × 8 (łeb stożkowy) — 2 na każdym krótkim
# końcu, poziomo przez ściankę końca tacki w klocek wierzchu (Ø1,6 pod wkręt).
# Segment 2 (z wieżą): 3 pierścienie WS2812B pod wierzchem (Słońce, Księżyc, próbka — bez oznaczeń na blacie), otwór śruby wieży.
# Segment 2 od 2026-12-23: na tylnym końcu knykcie zawiasu wieży Ø14 (cad/szesciokat_tyl.py) i pełny klocek 18 mm z kanałem na przewody;
#   wierzch wchodzi tam języczkiem w szparę, wkręty tylko z przodu. Gniazda tabliczek fal i soczewki od 2026-12-24 są w segmencie 3 (przed niebem).
# Segment 2 od 2026-12-26: na przednim końcu knykcie zawiasu zamka z przejściem na przewody w osi (cad/zawias_zamka.py, test OK).
# Dotyczy ścianek 2, 3, 4 (blat). Ścianka 1 = segment ze slotami (klapka_slotow.py), 5 i 6 = schowek — bez zmian (autor).
# Pliki: cad/stl/pudelko_wzor/segment_<n>_zewn_baza / _zewn_sciezki / _zewn_bialy (1 obiekt, spodem do stołu)
#        i wierzch (1 obiekt, blatem do stołu — plik już obrócony): segment_<n>_wewn_biale / _wewn_zlote (segment 2 tak samo od 2027-01-02).
# Segmenty 3 i 4 od 2027-01-01 (autor: „całe białe ze złotymi liniami, a od środka też białe”): cały wierzch z białego filamentu, złote są tylko
#   linie wpuszczone 0,6 mm od strony blatu. Wcześniej wierzch był złoty z białą warstwą 0,6. Rysunek linii i kształt bez zmian.
# Uruchom: python cad/segment_2cz.py (po scianka_wzor.py) + podgląd cad/podglad/segment_2cz.png
import os, sys, math
import numpy as np, manifold3d as m3, trimesh
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import przejscia as PZ                    # przewody przez zawiasy 1|2 i 2|3 (2027-01-01)
from scianka_wzor import wczytaj, L, W, T, E, OUT, WGL, plik_sc

SEGMENTY = (2, 3, 4)
BIALE = (2, 3, 4)                        # wierzch cały biały, złote tylko linie (3 i 4: autor 2027-01-01, segment 2: 2027-01-02)
DNO, WIE = 1.6, 1.6                      # dno tacki, płyta wierzchu
PAS = 6.4                                # wierzch od 6,4 do 93,6 (od osi zawiasu) — pasy z knykciami zostają w tacce
KON = 3.0                                # ścianka końca tacki (y)
LUZ = 0.15
KL_Y, KL_X = 8.0, 16.0                   # klocki wierzchu pod wkręty: długość (y), szerokość (x)
WKR_X = (30.0, W - 30.0)                     # wkręty na każdym końcu (x)
WKR_Z = (DNO + T) / 2                    # oś wkrętów (z) = środek klocka
WKR_D, WKR_PIL, WKR_LEB = 2.3, 1.6, 4.0  # przelot w tacce, otwór pod wkręt w klocku, łeb stożkowy
SLUPKI = [(x, y) for x in (30.0, W - 30.0) for y in (75.0, 150.0, 225.0)]
SL_D = 6.0
# --- segment 2 (z wieżą; autor 2026-12-16): totemy i próbka bez oznaczeń na blacie — miejsce wskazuje światło pierścieni ---
# 3 pierścienie WS2812B 12 diod (zmierzone przez autora 2027-01-02: Ø50 / Ø35 × 2,6, z pinami 4,0; wcześniej przyjęte Ø37 / Ø23) leżą na dnie tacki, diody wchodzą w kieszeń
# w spodzie wierzchu (do białej warstwy 0,6 — światło przez nią prześwituje, z wierzchu blat bez zmian); SS49E płasko w środku
# pierścienia, przewody rowkiem w dnie pod pierścieniem. Otwór Ø11,6 na śrubę wieży (leżąca wieża, autor 2026-12-11) z tulejką.
# y = 150 − z z docs/model.html (tył pudełka, wieża, y = 300); x = 50 = środek segmentu.
S2_PIER = {'Słońce': 236.0, 'Księżyc': 135.0, 'próbka': 60.0}
PR_OD, PR_ID, PR_H = 50.0, 35.0, 4.0          # autor 2027-01-02: zmierzone; 4,0 razem z pinami (bez nich 2,6) — pinów nie trzeba odlutowywać
PIN_W, PIN_X = 10.0, (14.0, 31.0)               # zagłębienie na piny pierścienia (autor 2027-01-02: szerokie na 7 mm): szerokość, zasięg od środka w stronę segmentu 3
PR_NOGI = [(12.5, k) for k in (60, 180, 300)]  # środek kieszeni w wierzchu podparty 3 nóżkami Ø5 do dna tacki (nad pierścieniem zostaje tylko 0,6 mm)
PR_DNO = 0.6                                   # kieszeń pierścienia w dnie tacki (pod styki), dno zostaje 1,0
S2_SRUBA = (W / 2, 194.0, 11.6 / 2)
SRUBA_DNO = 0.8                                # od 2027-01-02 otwór śruby ślepy: z zewnątrz pudełka spód pełny (śruba wchodzi 5 mm, pod nią zostaje 0,2)
ROWEK_W, ROWEK_G = 2.5, 0.8
S2_KON = 273.0                                 # tu kończy się wierzch segmentu 2; dalej pełny klocek tacki pod zawiasem wieży
JEZ_L, JEZ_Z = 2.5, (2.2, 3.6)                 # języczek wierzchu w szparze klocka: długość, wysokość od–do
# --- segment 3: 4 tabliczki fal i soczewka w pasie przed klapą z niebem (autor 2026-12-24: „tak, przenieś” — wcześniej w segmencie 2 pod wieżą) ---
# Klapa zaczyna się od x = 68,3 (schowek_niebo.py). Gniazda na wylot przez wierzch, dnem jest tacka; ich ścianki stoją na dnie tacki.
# W zamkniętym pudełku nic ich nie przykrywa (do leżącej wieży ≥ 8 mm), więc każde gniazdo ma z boku SPRĘŻYNKĘ: od strony klapy
# ścianka gniazda 0,9 mm ma za sobą szczelinę 0,8 × 20 mm na wylot (druk bez mostków) i garb, który dociska tabliczkę do przeciwnej
# ścianki (ugięcie ok. 0,25 mm). Tabliczki i soczewka bez zmian.
S3_X = 36.0                                    # 2026-12-24: segment 110 mm, klapa zaczyna się od x = 68,3
S3_TAB = [(S3_X, 50.0), (S3_X, 95.0), (S3_X, 205.0), (S3_X, 250.0)]      # środki gniazd tabliczek 30 × 30 × 4
S3_SOCZ = (S3_X, 150.0)                        # środek gniazda soczewki 38 × 22 (gruba 4,5), dłuższym bokiem wzdłuż segmentu
GN_LUZ, GN_SC = 0.3, 1.2                       # luz gniazda na stronę, ścianka gniazda (stoi na dnie tacki)
SP_L, SP_T, SP_GARB, SP_SZ = 10.0, 0.9, 0.85, 0.8      # sprężynka: pół długości, grubość, garb (0,6 luzu + 0,25 docisku), szerokość szczeliny


def _tab():
    a, c = 15.0, 3.0
    return m3.CrossSection([[(-a + c, -a), (a - c, -a), (a, -a + c), (a, a - c), (a - c, a), (-a + c, a), (-a, a - c), (-a, -a + c)]])


def soczewka_na_miejscu():
    import fale as F
    return F.do_cs(F.soczewka_2d()).rotate(90).translate(list(S3_SOCZ))


def gniazda():
    """(gniazda na wylot przez wierzch, ich ścianki) — obrysy 2D; doliny na palec między tabliczkami i przy końcu soczewki"""
    g = m3.CrossSection()
    for x, y in S3_TAB: g += _tab().offset(GN_LUZ, m3.JoinType.Miter).translate([x, y])
    for a, b in ((0, 1), (2, 3)): g += m3.CrossSection.square([16.0, 16.0], True).translate([S3_X, (S3_TAB[a][1] + S3_TAB[b][1]) / 2])
    g += soczewka_na_miejscu().offset(GN_LUZ, m3.JoinType.Round) + m3.CrossSection.circle(6.0, 48).translate([S3_SOCZ[0], S3_SOCZ[1] - 18.0])
    return g, g.offset(GN_SC, m3.JoinType.Miter)


def sprezynki():
    """(szczeliny za ścianką gniazda, garby) od strony klapy (+x): ścianka gniazda na |y| < SP_L staje się sprężynką"""
    gn, _ = gniazda(); szcz, garby = m3.Manifold(), m3.Manifold()
    obr = gn.offset(SP_T + SP_SZ, m3.JoinType.Round) - gn.offset(SP_T, m3.JoinType.Round)
    for (x, y), hw in [(p, 15.0) for p in S3_TAB] + [(S3_SOCZ, 11.0)]:
        szcz += (obr ^ m3.CrossSection.square([12.0, 2 * SP_L]).translate([x + 5.0, y - SP_L])).extrude(T + 2).translate([0, 0, -1])
        zg = T - 1.0                                                # garb zaczyna się 1 mm pod blatem, skos 45° prowadzi tabliczkę
        g = m3.CrossSection([[(0.3, zg), (0.3, DNO + 0.1), (-SP_GARB, DNO + 0.1), (-SP_GARB, zg - SP_GARB), (0.0, zg)]], m3.FillRule.NonZero)
        garby += g.extrude(5.0).rotate([90, 0, 0]).translate([x + hw + GN_LUZ, y + 2.5, 0])
    return szcz, garby


def pudlo(x0, x1, y0, y1, z0, z1):
    return m3.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def walec_y(x, z, r, y0, y1, n=32):
    return m3.Manifold.cylinder(y1 - y0, r, r, n).rotate([-90, 0, 0]).translate([x, y0, z])


def wierzch_obrys(luz=0.0):
    return pudlo(PAS + luz, W - PAS - luz, KON + luz, L - KON - luz, -1, T + 1)


def wkrety(dla_tacki):
    """otwory wkrętów na obu końcach: w tacce przelot + stożek pod łeb od zewnątrz, w wierzchu otwór pod wkręt 7 mm"""
    m = m3.Manifold()
    for x in WKR_X:
        for koniec in (0, 1):
            if dla_tacki:
                y0, y1 = (-1, KON + 0.5) if koniec == 0 else (L - KON - 0.5, L + 1)
                m += walec_y(x, WKR_Z, WKR_D / 2, y0, y1)
                st = m3.Manifold.cylinder(WKR_LEB / 2 - WKR_D / 2 + 0.01, WKR_LEB / 2, WKR_D / 2, 32)   # stożek 90°
                st = st.rotate([-90, 0, 0]).translate([x, -0.01, WKR_Z]) if koniec == 0 else st.rotate([90, 0, 0]).translate([x, L + 0.01, WKR_Z])
                m += st
            else:
                y0, y1 = (KON - 1, KON + 7) if koniec == 0 else (L - KON - 7, L - KON + 1)
                m += walec_y(x, WKR_Z, WKR_PIL / 2, y0, y1)
    return m


def segment(n):
    baza = wczytaj(plik_sc(n, 'baza'))
    sz = wczytaj(plik_sc(n, 'sciezki_zewn'))
    sw = wczytaj(plik_sc(n, 'bialy_wewn'))
    calosc = baza + sz + sw
    LK = S2_KON if n == 2 else L - KON
    kiesz = pudlo(PAS, W - PAS, KON, LK, DNO, T + 1)                # w tacce: miejsce na wierzch i wnękę
    wk_t, wk_w = wkrety(True), wkrety(False)
    if n == 2:                                                      # tył segmentu 2: zawias wieży, wkręty tylko z przodu
        import szesciokat_tyl as ST
        przod = pudlo(-10, W + 10, -10, L / 2, -5, 20); wk_t ^= przod; wk_w ^= przod
        kn, wyc = ST.knykcie_segmentu(); kan = ST.kanal_segmentu()
        baza, sz, sw = (baza - wyc) + kn - kan, sz - wyc - kn - kan, sw - wyc - kn - kan
        import zawias_zamka as ZZ                                   # przód segmentu 2: zawias zamka z tunelem na przewody (test OK, autor 2026-12-26)
        kn, kan = (ZZ.na_segment(q) for q in ZZ.koniec_segmentu(KON + 0.5))
        baza, sz, sw = baza + kn - kan, sz - kn - kan, sw - kn - kan
        ok = PZ.kanal_seg2() + PZ.okno_krawedzi(ST.X0 + 3)            # przewody: prawa krawędź 2|3, lewa 1|2 (prosto w kanał zawiasu wieży)
        baza = baza + PZ.zaslepka() - ok; sz, sw = sz - ok, sw - ok
        calosc = baza + sz + sw
        kiesz += pudlo(PAS + 4, W - PAS - 4, LK - 0.01, LK + JEZ_L + 0.4, JEZ_Z[0] - 0.2, JEZ_Z[1] + 0.2)
    if n == 3:
        ok = PZ.okno_krawedzi(PAS + 0.1); baza, sz, sw = baza - ok, sz - ok, sw - ok; calosc = baza + sz + sw
    tacka = calosc - kiesz - wk_t
    dod = m3.Manifold()                                             # segment 2: rowki pod pierścieniami, otwór śruby
    if n == 2:
        for y in S2_PIER.values():
            dod += (m3.CrossSection.circle(PR_OD / 2 + 1.0, 64) - m3.CrossSection.circle(PR_ID / 2 - 1.0, 64)).translate([W / 2, y]).extrude(PR_DNO + 0.01).translate([0, 0, DNO - PR_DNO])
            dod += pudlo(W / 2 + PIN_X[0], W / 2 + PIN_X[1], y - PIN_W / 2, y + PIN_W / 2, DNO - PR_DNO, DNO + 0.01)
            dod += pudlo(W / 2 - ROWEK_W / 2, W / 2 + PR_OD / 2 + 4.0, y - ROWEK_W / 2, y + ROWEK_W / 2, DNO - ROWEK_G, DNO + 0.01)
        xs, ys, rs = S2_SRUBA
        dod += m3.Manifold.cylinder(T + 2, rs, rs, 48).translate([xs, ys, SRUBA_DNO])
        tacka -= dod
    # wierzch: płyta + klocki przy końcach + słupki do dna tacki
    o = (PAS + LUZ, W - PAS - LUZ, KON + LUZ, LK - LUZ)
    wz = pudlo(o[0], o[1], o[2], o[3], T - WIE, T)
    for x in WKR_X:
        wz += pudlo(x - KL_X / 2, x + KL_X / 2, o[2], o[2] + KL_Y, DNO + 0.1, T)
        if n != 2: wz += pudlo(x - KL_X / 2, x + KL_X / 2, o[3] - KL_Y, o[3], DNO + 0.1, T)
    if n == 2:                                                      # języczek z belką pod wierzchem
        wz += pudlo(24, W - PAS - 5, o[3] - 4, LK + JEZ_L, *JEZ_Z) + pudlo(24, W - PAS - 5, o[3] - 4, o[3], JEZ_Z[0], T)
    for x, y in SLUPKI:
        if n == 3 and x == 30.0: continue                           # tam gniazda (ich ścianki stoją na dnie)
        if n == 2 and y == 225.0: y = 206.0                         # pod polem Słońca leży pierścień LED Ø50
        wz += m3.Manifold.cylinder(T - DNO - 0.1, SL_D / 2, SL_D / 2, 32).translate([x, y, DNO + 0.1])
    wz -= wk_w
    if n == 3:
        gn, gsc = gniazda(); wyc, bel = sprezynki()
        wz += gsc.extrude(T - DNO - 0.1).translate([0, 0, DNO + 0.1])
        wz = wz - gn.extrude(T + 2).translate([0, 0, -1]) - wyc + bel
        xo, yo, ro = PZ.OTW_SERWA; wz -= m3.Manifold.cylinder(T + 2, ro, ro, 40).translate([xo, yo, -1])      # przewód serwa klapy nieba
    if n == 2:
        for y in S2_PIER.values():
            for r, k in PR_NOGI:
                wz += m3.Manifold.cylinder(T - DNO - 0.1, 2.5, 2.5, 32).translate([W / 2 + r * math.cos(math.radians(k)), y + r * math.sin(math.radians(k)), DNO + 0.1])
        xs, ys, rs = S2_SRUBA
        wz += m3.Manifold.cylinder(T - DNO - 0.1, rs + 1.6, rs + 1.6, 48).translate([xs, ys, DNO + 0.1])     # tulejka śruby do dna
        for y in S2_PIER.values():
            kiesz_pr = (m3.CrossSection.circle(PR_OD / 2 + 1.0, 64) - m3.CrossSection.circle(PR_ID / 2 - 1.0, 64)).translate([W / 2, y])
            wz -= kiesz_pr.extrude(WIE - WGL + 0.01).translate([0, 0, T - WIE - 0.01])
    # kolory: tacka = baza + ścieżki zewn. + biel na pasach przy zawiasach; wierzch = baza + biała warstwa
    if n == 2: wz -= m3.Manifold.cylinder(T + 2, S2_SRUBA[2], S2_SRUBA[2], 48).translate([S2_SRUBA[0], S2_SRUBA[1], -1])
    if n == 3:                                                      # soczewka 4,5 mm: 0,4 mm zagłębienia w dnie
        zag = soczewka_na_miejscu().offset(GN_LUZ, m3.JoinType.Round).extrude(1).translate([0, 0, DNO - 0.4])
        dod += zag; tacka -= zag
    tz_b, tz_s, tz_w = baza - kiesz - wk_t - dod, sz - kiesz - dod, sw - kiesz - dod
    wz_w = sw ^ wz
    wz_b = wz - wz_w
    wz_b -= wz_w.translate([0, 0, 0.02])                            # bez błonek o zerowej grubości na licu
    wz_b, wz_w = (m3.Manifold.compose([c for c in m.decompose() if c.volume() > 0.2]) for m in (wz_b, wz_w))      # bez okruszków
    if n in BIALE:                                                  # (biały korpus, złote linie)
        cs = wz.slice(T - WGL / 2) - sw.slice(T - WGL / 2)
        cs = cs.offset(-0.25, m3.JoinType.Miter).offset(0.25, m3.JoinType.Miter).simplify(0.01)     # bez pasków węższych niż 0,5 mm
        cs = sum((c for c in cs.decompose() if c.area() > 2.0), m3.CrossSection())
        wz_b, wz_w = wz - cs.extrude(WGL + 1).translate([0, 0, T - WGL]), cs.extrude(WGL).translate([0, 0, T - WGL])
    return tacka, wz, (tz_b, tz_s, tz_w), (wz_b, wz_w), calosc


def zapisz(m, nazwa, obrot=False):
    if obrot: m = m.mirror([0, 0, 1]).translate([0, 0, T]).mirror([1, 0, 0]).translate([W, 0, 0])   # blatem do stołu
    from wieza import do_stl; me = do_stl(m).to_mesh()                # szczelne także po zapisie do STL
    t = trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False)
    t.export(os.path.join(OUT, nazwa)); return t


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    kol = lambda a, b: round((a ^ b).volume(), 3)
    for n in SEGMENTY:
        tacka, wz, (tb, ts, tw), (wb, ww), calosc = segment(n)
        ok = [zapisz(tb, f'segment_{n}_zewn_baza.stl').is_watertight, zapisz(ts, f'segment_{n}_zewn_sciezki.stl').is_watertight,
              zapisz(tw, f'segment_{n}_zewn_bialy.stl').is_watertight,
              *(zapisz(m, f'segment_{n}_wewn_{q}.stl', True).is_watertight for m, q in zip((wb, ww), ('biale', 'zlote') if n in BIALE else ('baza', 'bialy')))]
        wn = pudlo(PAS + LUZ, W - PAS - LUZ, KON + LUZ, L - KON - LUZ, DNO, T - WIE) - wz
        print(f'segment {n}: tacka / wierzch {kol(tacka, wz)} | wierzch poza obrysem ścianki {round((wz - calosc).volume(), 3)} '
              f'| wierzch na dnie tacki (styk słupków) {kol(wz.translate([0, 0, -0.2]), tacka) > 0} '
              f'| wnęka {wn.volume() / 1000:.0f} cm³ (wys. {T - WIE - DNO:.1f} mm) | tacka {tacka.volume() / 1000:.0f} cm³, wierzch {wz.volume() / 1000:.0f} cm³ '
              f'| szczelne {all(ok)}')
    # segment 2: pierścienie i SS49E we wnęce, śruba wieży
    tacka2, wz2, *_ = segment(2)
    for nazwa, y in S2_PIER.items():
        pr = (m3.CrossSection.circle(PR_OD / 2, 64) - m3.CrossSection.circle(PR_ID / 2, 64)).translate([W / 2, y]).extrude(PR_H).translate([0, 0, DNO - PR_DNO + 0.01])
        ss = pudlo(W / 2 - 2, W / 2 + 2, y - 1.5, y + 1.5, DNO + 0.01, DNO + 1.5)
        print(f'segment 2 — pierścień {nazwa} (y {y:.0f}) / tacka, wierzch: {kol(pr, tacka2)} {kol(pr, wz2)} | SS49E / tacka, wierzch: {kol(ss, tacka2)} {kol(ss, wz2)}'
              f' | nad pierścieniem do białej warstwy {T - WGL - (DNO - PR_DNO) - PR_H:.1f} mm, dno pod nim {DNO - PR_DNO:.1f} mm | SS49E do wierzchu blatu {T - DNO - 1.5:.1f} mm')
    sr = m3.Manifold.cylinder(5.0, S2_SRUBA[2] - 0.2, S2_SRUBA[2] - 0.2, 48).translate([S2_SRUBA[0], S2_SRUBA[1], T - 5.0])
    tacka3, wz3, *_ = segment(3); bel = sprezynki()[1]
    fale = [_tab().extrude(4.0).translate([x, y, DNO + 0.11]) for x, y in S3_TAB] + [soczewka_na_miejscu().extrude(4.5).translate([0, 0, DNO - 0.39])]
    for nazwa, m in zip([f'tabliczka fal {k + 1}' for k in range(4)] + ['soczewka'], fale):
        dos = m.translate([-GN_LUZ + 0.01, 0, 0]); bb = m.bounding_box()
        print(f'segment 3 — {nazwa}: pod blatem o {T - bb[5]:.2f} mm | dociśnięta do ścianki / tacka {kol(dos, tacka3)}, wierzch bez sprężynki {kol(dos, wz3 - bel)}, garb sprężynki {kol(dos, bel)} (> 0 = trzyma)'
              f' | szczelina za ścianką {SP_SZ} mm (ugięcie {SP_GARB - 2 * GN_LUZ:.2f}) | do klapy {W - 41.73 - bb[3]:.1f} mm')
    print('segment 2 — śruba wieży Ø11,2 na 5 mm / tacka, wierzch:', kol(sr, tacka2), kol(sr, wz2))
    # wkręt w otworach: przelot w tacce współosiowy z otworem w klocku
    tacka, wz, *_ = segment(3)
    sruba = m3.Manifold()
    for x in WKR_X:
        sruba += walec_y(x, WKR_Z, 0.75, 0.5, KON + 5.0) + walec_y(x, WKR_Z, 0.75, L - KON - 5.0, L - 0.5)
    print('trzpień Ø1,5 przez oba otwory wkrętu / tacka, wierzch:', kol(sruba, tacka), kol(sruba, wz))

    # podgląd: przekrój w poprzek i rzut wierzchu od spodu
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon as Pg
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(15, 6.5), gridspec_kw={'width_ratios': [1.6, 1]})
    def rys(ax, cs, kolor):
        for poly in cs.to_polygons():
            p = np.asarray(poly); pole = 0.5 * np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1])
            ax.add_patch(Pg(p, closed=True, fc=kolor if pole > 0 else 'white', ec='#333', lw=0.4))
    for m, kolor in ((tacka, '#c9a24a'), (wz, '#e8dcb0')):
        rys(a1, m.rotate([90, 0, 0]).slice(150.0).scale([1, -1]), kolor)
        rys(a1, m.rotate([90, 0, 0]).slice(KON + 3.0).scale([1, -1]).translate([0, 9]), kolor)
    a1.set_xlim(-5, W + 5); a1.set_ylim(-2, 17); a1.set_aspect('equal'); a1.axis('off')
    a1.set_title('przekrój w poprzek: na dole w połowie długości (słupek), na górze przy końcu (klocek z wkrętem)\n'
                 'złota = część zewnętrzna (tacka z zawiasami), jasna = wierzch (blat); między nimi wnęka 2,8 mm', fontsize=10)
    rys(a2, wz.slice(3.0), '#e8dcb0')
    for poly in tacka.slice(3.0).to_polygons():
        a2.add_patch(Pg(np.asarray(poly), closed=True, fc='none', ec='#8a6a2c', lw=0.5))
    a2.set_xlim(-5, W + 5); a2.set_ylim(-5, 305); a2.set_aspect('equal'); a2.axis('off')
    a2.set_title('rzut na wysokości wnęki: klocki z wkrętami na końcach,\n6 słupków; obrys tacki brązowy', fontsize=10)
    fig.suptitle('REBIRTH — segment blatu z dwóch części (6 mm, ścianki 2–4), 2026-12-16', fontsize=13)
    plt.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'podglad', 'segment_2cz.png'), dpi=85, bbox_inches='tight')
    print('podgląd: cad/podglad/segment_2cz.png')
