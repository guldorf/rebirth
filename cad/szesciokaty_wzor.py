# REBIRTH — sześciokąty pudełka, ten sam wzór co ścianki (cad/scianka_wzor.py): od 2026-12-24 (autor) paski jak na wieży, bez kropek.
# Ścieżki jak na płytce drukowanej (pionowe i skoki pod 45°) jako wkładki 0,6 mm w drugim filamencie:
#   na zewnątrz pudełka: baza Silk Dual srebrno-złoty, ścieżki biały silk; od środka odwrotnie: wierzchnia warstwa
#   biały silk, ścieżki srebrno-złote (to baza prześwitująca przez białą warstwę), wokół srebrno-złota ramka
#   (zmiana autora 2026-12-12; wcześniej ścieżki zewn. zielono-czarne).
# Części:
#  - PRZEDNI sześciokąt = zamek z glifami (cad/zamek.py):
#      korpus (zamek_korpus.stl, druk tyłem do stołu, przód u góry) — ścieżki białe w pasie między kieszenią
#      pierścieni a krawędzią sześciokąta (omijają zawleczkę i czerwony znacznik);
#      pokrywa tylna (zamek_pokrywa_tylna.stl, 2 mm; od 2026-12-24 z zagłębieniem 0,6 mm na szkatułkę rdzenia, więc drukowana
#      stroną zamka do stołu, wnętrzem pudełka do góry) — biała warstwa ze
#      srebrno-złotymi ścieżkami, ścieżki omijają otwory na śruby i zawleczkę.
#      Pozostałe części zamka bez zmian (wejscie/zamek_*.stl). Po zmianie zamek.py uruchomić najpierw zamek.py, potem ten skrypt.
#      Od 2026-12-26 korpus i pokrywa mają zawias do segmentu 2 i drogę na przewody do szkatułki rdzenia (cad/zawias_zamka.py, test OK).
#  - TYLNY sześciokąt (z wieżą i zawiasem): od 2026-12-23 osobny skrypt cad/szesciokat_tyl.py.
# Wynik: cad/stl/pudelko_wzor/szesciokat_*.stl (wczytać części jednej płyty RAZEM jako jeden obiekt z wieloma częściami)
#        + podgląd cad/podglad/szesciokaty_wzor.png
# Uruchom: python cad/szesciokaty_wzor.py
import os, math, random
import numpy as np, manifold3d as m3, trimesh
from scianka_wzor import _odl_odc, sciezki_2d, wczytaj, SZER, KROK, ODST, WGL

TU = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(TU, 'stl', 'pudelko_wzor'); os.makedirs(OUT, exist_ok=True)
ZAMEK = os.path.join(TU, 'wejscie')   # pliki pomocnicze z zamek.py (bez zawiasu i wzoru)
from wymiary import W as _W
HEX = _W + 6.0; POCKET = 80.3; PIN_Y, PIN_R, GAP = _W, 2.5, 0.3   # jak w zamek.py
SCREWS = [(90 * math.sin(math.radians(a)), 90 * math.cos(math.radians(a))) for a in (60, 120, 180, 240, 300)]
MARG = 3.0                       # odstęp ścieżki od krawędzi i otworów
# zagłębienie na szkatułkę rdzenia (autor 2026-12-24): w pokrywie, od wnętrza pudełka, głębokie na białą warstwę (0,6)
import rdzen_szkatulka as RS
import zamek as ZK
import zawias_zamka as ZZ
ZAW, (DR_K, DR_P) = ZZ.na_zamek(ZZ.ciecie_zamka()), [ZZ.na_zamek(q) for q in ZZ.droga_przewodow()]   # wycięcia zawiasu; droga przewodów: korpus, pokrywa
Z_GL, Z_LUZ = 0.6, 0.3           # głębokość, luz na stronę
_v = lambda k: np.array([math.cos(math.radians(k)), math.sin(math.radians(k))])
Z_SR = RS.PRZES * _v(300)        # układ zamka (przód do patrzącego, zawleczka u góry): segment 2 jest w kierunku 300°
Z_X, Z_Y = _v(120), _v(30)       # osie szkatułki: +x (fiolka) od segmentu 2 w stronę graczy, +y; z szkatułki = −z zamka
SR_RDZ = [tuple(Z_SR + 0.65 * RS.AP * (math.cos(math.radians(a)) * Z_X + math.sin(math.radians(a)) * Z_Y)) for a in (90, 150, 210)]   # 3 wkręty M2 × 5
SR_NAK = [(10.0, 0.0), (-10.0, 0.0)]   # 2 śruby środka zamka pod szkatułką → łeb stożkowy M3 schowany w pokrywie
RAMKA = 1.5                      # od środka: srebrno-złota ramka wokół białej warstwy

def hexagon(s=HEX):
    return m3.CrossSection([[(s * math.cos(math.radians(90 + 60 * k)), s * math.sin(math.radians(90 + 60 * k))) for k in range(6)]])
def kolo(r, x=0.0, y=0.0, n=96): return m3.CrossSection.circle(r, n).translate([x, y])

def sciezki_w_obszarze(obszar, ziarno, prob=10, ile=600, od_prawej=False):
    """Jak scianka_wzor.sciezki, ale na dowolnym obszarze: ścieżka (z polami na końcach) musi cała leżeć w `obszar`."""
    b = obszar.bounds(); x0, y0, x1, y1 = b
    n_tor = int((x1 - x0) // KROK) + 1
    tory = [(x0 + x1) / 2 + (i - (n_tor - 1) / 2) * KROK for i in range(n_tor)]
    if od_prawej: tory = [x1 - SZER - i * KROK for i in range(n_tor)][::-1]   # pierwszy tor tuż przy prawej krawędzi (boku)
    najl, najd = [], -1
    for p in range(prob):
        rnd = random.Random(ziarno * 1000 + p); linie = []
        for _ in range(ile):
            i = rnd.randrange(n_tor)
            v0 = rnd.uniform(y0, y1 - 12); v1 = rnd.uniform(v0 + 10, min(y1, v0 + 120))
            pts = [(tory[i], v0)]; v = v0
            for _ in range(rnd.choice([0, 1, 1, 2, 3])):
                if v1 - v - KROK - 6 <= 0: break
                vj = rnd.uniform(v + 3, v1 - KROK - 3); kier = rnd.choice([-1, 1])
                if not 0 <= i + kier < n_tor: break
                pts += [(tory[i], vj), (tory[i + kier], vj + KROK)]; i += kier; v = vj + KROK
            pts.append((tory[i], v1))
            if (sciezki_2d([pts]) - obszar).area() > 1e-6: continue          # wystaje poza obszar
            seg = list(zip(pts[:-1], pts[1:]))
            if all(_odl_odc(a, c, d, e) >= ODST for (a, c) in seg for l in linie for (d, e) in zip(l[:-1], l[1:])):
                linie.append(pts)
        dl = sum(math.dist(a, c) for l in linie for a, c in zip(l[:-1], l[1:]))
        if dl > najd: najd, najl = dl, linie
    return najl

def scal(man):                   # STL z cad/zamek.py to sklejone plastry — scalić w jedną bryłę
    return m3.Manifold.batch_boolean(man.decompose(), m3.OpType.Add)

def zapisz(man, nazwa):
    mm = man.to_mesh(); t = trimesh.Trimesh(mm.vert_properties[:, :3], mm.tri_verts)
    t.export(os.path.join(OUT, nazwa)); return t

def wkladka(baza, cs, z0, z1):
    w = cs.extrude(z1 - z0 + 0.02).translate([0, 0, z0 - 0.01]) ^ baza
    return baza - w, w

def warstwa_odwrotnie(baza, cs, z0, z1):
    """Od środka: biała warstwa (sześciokąt w ramce) z wyciętymi ścieżkami — ścieżki zostają w bazie (srebrno-złote)."""
    return wkladka(baza, hexagon().offset(-RAMKA, m3.JoinType.Miter) - cs, z0, z1)

def usun(*nazwy):
    for n in nazwy:
        if os.path.exists(os.path.join(OUT, n)): os.remove(os.path.join(OUT, n))

if __name__ == '__main__':
    wyniki = {}
    # ---------- przedni sześciokąt: korpus zamka (przód u góry, z 12) ----------
    # STL z zamek.py to sklejone plastry (nie łączą się w jedną bryłę) — korpus odtworzony tu tak samo jak body_part() w zamek.py,
    # plastry na zakładkę 0,01 mm; objętość sprawdzana z oryginałem.
    RD, ZT, GLYPH_DEPTH = ZK.RD, 12.0, 0.8; ZJ = 5.0 - ZK.JEZ_T
    def prost(x0, y0, x1, y1): return m3.CrossSection.square([x1 - x0, y1 - y0]).translate([x0, y0])
    def plaster(cs, z0, z1, zak=0.01): return cs.extrude(z1 - z0 + zak).translate([0, 0, z0])
    def otw_zaw(m=0.0):     # otwór zawleczki z rowkiem na żebro (jak otwor_zawleczki() w zamek.py), m = odstęp ścieżek
        r = ZK.PIN_CORE + ZK.ZAP + GAP + m; x = ZK.ZEB_X + GAP + m
        return kolo(PIN_R + GAP + m, 0, PIN_Y, 48) + prost(-x, PIN_Y - r, x, PIN_Y + m)
    def korpus_zamka():
        hx = hexagon()
        channel = prost(-5.0 - GAP, ZK.KAN_Y00, 5.0 + GAP, ZK.KAN_Y1) + prost(-ZK.SPR_X, ZK.SPR_Y0, ZK.SPR_X, ZK.KAN_Y00 + 0.5); pin = otw_zaw(); wysoki = prost(-5.0 - GAP, ZK.KAN_Y0, 5.0 + GAP, ZK.KAN_Y1)
        capholes = kolo(1.7, 10, 0, 24) + kolo(1.7, -10, 0, 24)
        inserts = m3.CrossSection()
        for x, y in SCREWS: inserts += kolo(2.0, x, y, 32)
        fb, fs = m3.CrossSection(), m3.CrossSection()
        for k, a in ZK.JEZ:                          # po 3 języczki zatrzasku na pierścień (autor 2026-12-25: mocniejszy klik)
            y = -RD[k]; fb += prost(-18.02, y - 3.52, 4.02, y + 3.52).rotate(180 - a); fs += (prost(-18, y - 3.5, 4, y + 3.5) - prost(-19, y - 2.5, 3, y + 2.5)).rotate(180 - a)
        base = hx - channel - pin - capholes - inserts
        wk = m3.CrossSection()                       # otwory pod 3 wkręty M2 szkatułki rdzenia: Ø1,6 od tyłu do z 4,4
        for x, y in SR_RDZ: wk += kolo(0.8, x, y, 24)
        assert (wk.offset(1.0) ^ (channel + pin + capholes + inserts + fb + fs)).area() < 1e-6
        cz = [plaster(base - fb - wk, 2.0, ZJ), plaster(base - fs - wk, ZJ, 4.4), plaster(base - fs, 4.4, 5.0)]
        for i in range(round(ZK.WYP_H / ZK.KROK_D)):
            for k, a in ZK.JEZ: cz.append(plaster(kolo(ZK.wyp_r((i + 1) * ZK.KROK_D), *ZK.polar(RD[k], a), 24), 5.0 + i * ZK.KROK_D - 0.01, 5.0 + (i + 1) * ZK.KROK_D, 0))
        top = hx - kolo(POCKET, n=360) - pin
        cz += [plaster(top - inserts - wysoki, 5.0, 8.0), plaster(top - wysoki, 8.0, ZK.KAN_Z1, 0), plaster(top, ZK.KAN_Z1, ZT - GLYPH_DEPTH), plaster(top - marker, ZT - GLYPH_DEPTH, ZT, 0)]
        return m3.Manifold.batch_boolean(cz, m3.OpType.Add)
    marker = m3.CrossSection([[(0, 80.9), (-2.3, 84.9), (2.3, 84.9)]])
    korpus = korpus_zamka()
    v_oryg = trimesh.load(os.path.join(ZAMEK, 'zamek_korpus.stl'), process=False).volume   # suma plastrów
    assert abs(korpus.volume() - v_oryg) / v_oryg < 0.003, (korpus.volume(), v_oryg)
    znacznik = wczytaj(os.path.join(ZAMEK, 'zamek_korpus_znacznik.stl'))
    zt = ZT
    # pas między kieszenią pierścieni a krawędzią jest wąski — ścieżki biegną wzdłuż każdego boku (6 wycinków po 60°)
    pas = hexagon().offset(-MARG, m3.JoinType.Miter) - kolo(POCKET + MARG, n=360) - otw_zaw(MARG) - marker.offset(MARG)
    lk_cs = m3.CrossSection(); lk = []
    for kb_ in range(6):
        kat = 60 * kb_                                   # normalna boku: 0° = bok prawy (pionowy)
        klin = m3.CrossSection([[(0, 0), (200 * math.cos(math.radians(kat - 30)), 200 * math.sin(math.radians(kat - 30))),
                                  (200 * math.cos(math.radians(kat + 30)), 200 * math.sin(math.radians(kat + 30)))]]).offset(-MARG / 2, m3.JoinType.Miter)
        wyc = (pas ^ klin).rotate(-kat)                  # bok pionowo, po prawej
        linie = sciezki_w_obszarze(wyc, 510 + kb_, prob=6, ile=400, od_prawej=True)
        lk += [[(x * math.cos(math.radians(kat)) - y * math.sin(math.radians(kat)), x * math.sin(math.radians(kat)) + y * math.cos(math.radians(kat))) for x, y in l] for l in linie]
    czysc = lambda m: m3.Manifold.compose([q for q in m.as_original().simplify(0.003).decompose() if q.volume() > 0.5])
    print('droga przewodów a wnętrze zamka (zębatki, zasuwka, wkręty): naruszone puste miejsca', round((DR_K ^ (hexagon().extrude(3.0).translate([0, 0, 2.0]) - korpus)).volume(), 2), 'mm³ (0 = nic)')
    korpus = korpus - ZAW - DR_K
    kb, kw = (czysc(q) for q in wkladka(korpus, sciezki_2d(lk), zt - WGL, zt))
    zapisz(kb, 'szesciokat_przod_korpus_baza.stl'); zapisz(kw, 'szesciokat_przod_korpus_sciezki_zewn.stl')
    zapisz(znacznik, 'szesciokat_przod_korpus_znacznik.stl')
    wyniki['przód — korpus zamka (zewnątrz)'] = (lk, 'zewn', [kolo(POCKET)])
    print(f'przód, korpus: ścieżek {len(lk)}, wkładka {kw.volume() / 1000:.2f} cm³')

    # ---------- przedni sześciokąt: pokrywa tylna (z 0 = wnętrze pudełka, na stole) ----------
    pokrywa = scal(wczytaj(os.path.join(ZAMEK, 'zamek_pokrywa_tylna.stl')))
    zagl = hexagon(RS.BOK).offset(Z_LUZ, m3.JoinType.Miter).translate(tuple(Z_SR))
    for x, y in SCREWS: assert (kolo(3.5, x, y) ^ zagl).area() < 1e-6, 'łeb śruby pod szkatułką'
    otwory = otw_zaw(MARG) + kolo(1.7 + MARG, 10, 0) + kolo(1.7 + MARG, -10, 0)
    for x, y in SCREWS: otwory += kolo(1.7 + MARG, x, y)
    obszar = hexagon().offset(-MARG, m3.JoinType.Miter) - otwory
    lp = sciezki_w_obszarze(obszar, 502)
    pb, pw = warstwa_odwrotnie(pokrywa, sciezki_2d(lp).mirror([1, 0]), 0.0, WGL)   # oglądana od środka pudełka → lustro
    wyc = zagl.extrude(Z_GL + 1).translate([0, 0, -1])
    for x, y in SR_RDZ: wyc += m3.Manifold.cylinder(4, 0.8, 0.8, 24).translate([x, y, -1])
    for x, y in SR_NAK: wyc += m3.Manifold.cylinder(1.5, 3.2, 1.7, 48).translate([x, y, Z_GL]) + m3.Manifold.cylinder(1.6, 3.2, 3.2, 48).translate([x, y, -1 + 0.01])
    pb, pw = (czysc(q - wyc - ZAW - DR_P) for q in (pb, pw))
    # do druku: stroną zamka (z = 2) do stołu, zagłębienie i biała warstwa u góry — bez podpór
    na_stol = lambda m: m.rotate([180, 0, 0]).translate([0, 0, 2.0])
    zapisz(na_stol(pb), 'szesciokat_przod_pokrywa_baza.stl'); zapisz(na_stol(pw), 'szesciokat_przod_pokrywa_bialy_wewn.stl')
    # kontrola: szkatułka z pliku siada w zagłębieniu, 3 otwory się pokrywają
    k = RS.korpus(); M = np.zeros((3, 4)); M[:2, 0], M[:2, 1], M[2, 2], M[:2, 3], M[2, 3] = Z_X, Z_Y, -1, Z_SR, Z_GL
    k = k.transform(M); assert k.volume() > 0
    print(f'zagłębienie: szkatułka / pokrywa {(k ^ (pb + pw)).volume():.3f} mm³, bez zagłębienia byłoby {(k ^ (pokrywa)).volume():.0f}; dno {min(2 - Z_GL, 9):.1f} mm')
    print('  wkręty w korpusie:', [round((m3.Manifold.cylinder(7.3, 0.75, 0.75, 24).translate([x, y, -2.95]) ^ (k + pb + pw + korpus)).volume(), 3) for x, y in SR_RDZ], '(0 = drożne)')
    usun('szesciokat_przod_pokrywa_sciezki_wewn.stl')
    wyniki['przód — pokrywa (od środka): zagłębienie na szkatułkę rdzenia'] = (lp, 'wewn', [])
    print(f'przód, pokrywa: ścieżek {len(lp)}, biała warstwa {pw.volume() / 1000:.2f} cm³')

    for f in sorted(os.listdir(OUT)):
        if f.startswith('szesciokat'):
            t = trimesh.load(os.path.join(OUT, f)); print(f'  {f:45s} szczelne {t.is_watertight}')

    # ---------- podgląd ----------
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon
    ZLOTO, BIALY = '#c9a24a', '#f2f2ec'
    fig, axs = plt.subplots(1, 2, figsize=(10, 5.4))
    def rysuj(ax, cs, fc):
        for poly in cs.to_polygons():
            poly = np.asarray(poly); pole = 0.5 * np.sum(poly[:, 0] * np.roll(poly[:, 1], -1) - np.roll(poly[:, 0], -1) * poly[:, 1])
            ax.add_patch(Polygon(poly, closed=True, fc=fc if pole > 0 else '#ffffff', ec='none'))
    for ax, (tytul, (linie, strona, extra)) in zip(axs, wyniki.items()):
        rysuj(ax, hexagon(), ZLOTO)
        if strona == 'wewn': rysuj(ax, hexagon().offset(-RAMKA, m3.JoinType.Miter), BIALY)   # od środka: biała warstwa
        for e in extra: rysuj(ax, e, '#7a6a52')                      # kieszeń na pierścienie glifów
        rysuj(ax, sciezki_2d(linie), BIALY if strona == 'zewn' else ZLOTO)
        if strona == 'wewn':                                          # widok od środka = lustro układu zamka
            rysuj(ax, zagl.mirror([1, 0]), '#a8863a')
            for x, y in SR_RDZ: rysuj(ax, kolo(1.4, -x, y), '#222')
            for x, y in SR_NAK + SCREWS: rysuj(ax, kolo(3.0, -x, y), '#666')
            a, b = Z_SR * [-1, 1], (Z_SR + 40 * Z_X) * [-1, 1]
            ax.annotate('', b, a, arrowprops=dict(arrowstyle='-|>', lw=2, color='#b3261e')); ax.text(*(a + [0, -9]), 'fiolka wychodzi\nw tę stronę', ha='center', va='top', fontsize=8, color='#b3261e')
        ax.set_xlim(-120, 120); ax.set_ylim(-120, 120); ax.set_aspect('equal'); ax.axis('off'); ax.set_title(tytul, fontsize=10)
    plt.suptitle('REBIRTH — przedni sześciokąt z paskami jak na wieży (szare koło = pierścienie zamka)', fontsize=12)
    plt.tight_layout(); plt.savefig(os.path.join(TU, 'podglad', 'szesciokaty_wzor.png'), dpi=90)
    print('zapisano podglad/szesciokaty_wzor.png')
