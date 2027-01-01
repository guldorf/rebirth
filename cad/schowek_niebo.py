# REBIRTH — schowek pod niebem: segmenty 3 i 4 jako trójkąt (decyzja autora 2026-12-18), klapa z obrazem nieba na serwie.
# Segment 4 stoi w grze pod 60° — tak samo jak w zamkniętym pudełku — więc mały trójkąt w narożniku 3|4 jest taki sam
# w obu stanach: klapa sztywna, na stałe, bez składania. Rozmiar tak dobrany, żeby w zamkniętym pudełku nie dotknąć leżącej
# wieży (dziesięciokąt na segmencie 2).
# Części (wszystkie dokładane do gotowych segmentów 3 i 4 — klejone, segmenty bez zmian):
#   klapa        — płyta 4 mm z obrazem nieba na wierzchu (znacznik AR planet: matowy wydruk naklejony albo wkładka),
#                  zawias przy górnej krawędzi segmentu 4 (oś = filament 1,75 w otworze 2,3), od spodu hak zamka
#   listwa       — knykcie zawiasu klapy, przyklejona do wierzchu segmentu 4 przy jego górnej krawędzi
#   zaslepki     — 2 trójkątne ścianki zamykające końce schowka (klapa się na nich opiera), w każdej gniazdo sprężynki
#                  (z długopisu, Ø ok. 5 × 10–12), która po zwolnieniu zamka uchyla klapę
#   uchwyt_serwa — kołyska serwa SG90 przyklejona do segmentu 4; krótkie ramię orczyka (ok. 10 mm) wchodzi pod wargę haka klapy
# Przewód serwa: wnęką segmentu 3 (segment z dwóch części) do zawiasu 2|3 i dalej do wieży (otwór Ø5 w wierzchu segmentu 3
# przy narożniku 3|4, od 2027-01-01 w pliku — przejscia.py).
# Sprawdza w przekroju: luz do wieży w zamkniętym pudełku, otwieranie klapy (0–75°) bez ocierania, zamek (zamknięty trzyma,
# otwarty puszcza). Podgląd: cad/podglad/schowek_niebo.png. Uruchom: python cad/schowek_niebo.py → cad/stl/schowek_niebo/
import os, math
import numpy as np, manifold3d as m3, trimesh
from shapely.geometry import Polygon, Point, LineString
from shapely import affinity
from shapely.ops import unary_union

TU = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(TU, 'stl', 'schowek_niebo'); os.makedirs(OUT, exist_ok=True)
from wymiary import W                    # rozstaw osi zawiasów (110 od 2026-12-24); schowek liczony od narożnika 3|4 — części bez zmian
T, L = 6.0, 300.0                       # ścianka: grubość, długość
KAT = 60.0                              # segment 4 podniesiony (= kąt w zamkniętym pudełku)
A_OD, B_OD = 40.0, 86.0                 # dolna krawędź klapy na segm. 3 / górna na segm. 4 — od wewn. narożnika
KL_T = 4.0                              # klapa
OS_R, OTW_R, KNK_R = 1.75 / 2, 2.3 / 2, 3.2   # oś zawiasu klapy (filament), otwór, knykieć
ZAS_T = 8.0                             # zaślepka końca (grubość wzdłuż pudełka)
Y0, Y1 = 2.0, L - 2.0                   # schowek wzdłuż pudełka (sześciokąty zamykają końce)
ZAPAS_WIEZA = 2.0
WIEZA_RIN = 123.2 / 2                   # dziesięciokąt: promień wpisany
# serwo SG90: korpus 22,5 × 12,2 × 22,7, uszy 32,2 łącznie na wys. 15,9 (gr. 2,5), wałek 5,9 od końca korpusu, nad korpusem ok. 4 + orczyk
SV_L, SV_W, SV_H, SV_UCHO_L, SV_UCHO_Z, SV_UCHO_T, SV_WAL = 22.5, 12.2, 22.7, 32.2, 15.9, 2.5, 5.9
ORCZYK_R, ORCZYK_W = 10.0, 4.5          # krótkie ramię orczyka krzyżowego z kompletu SG90 (koniec ok. 10 mm od wałka) — przyciąć
SV_Y0 = 16.0                            # spód serwa (y); wałek w stronę środka pudełka
LUZ = 0.25

def rot(p, c, deg):
    a = math.radians(deg); x, z = p[0] - c[0], p[1] - c[1]
    return (c[0] + x * math.cos(a) - z * math.sin(a), c[1] + x * math.sin(a) + z * math.cos(a))

# ---------- przekrój (x w poprzek blatu, z w górę; segment 3 płasko: x 0…100, wierzch z = 6; osie zawiasów z = 3) ----------
OS34, OS23 = (W, T / 2), (0.0, T / 2)
U4 = (math.cos(math.radians(KAT)), math.sin(math.radians(KAT)))            # kierunek segmentu 4 (w górę)
N4 = (-U4[1], U4[0])                                                       # normalna wierzchu segmentu 4 (w głąb trójkąta)
def seg_flat(x0, x1): return Polygon([(x0, 0), (x1, 0), (x1, T), (x0, T)])
SEG3 = seg_flat(T / 2 + 0.4, W - T / 2 - 0.4)
SEG4 = affinity.rotate(seg_flat(W + T / 2 + 0.4, 2 * W - T / 2 - 0.4), KAT, origin=OS34)
SEG2 = affinity.rotate(seg_flat(-W + T / 2 + 0.4, -T / 2 - 0.4), -KAT, origin=OS23)      # zamknięte pudełko
# wewnętrzny narożnik: wierzch segm. 3 (z = 6) ∩ wierzch segm. 4
P4 = rot((W, T), OS34, KAT); s = (T - P4[1]) / U4[1]; NAR = (P4[0] + s * U4[0], T)
def SH(s_, h_): return (NAR[0] + s_ * U4[0] + h_ * N4[0], NAR[1] + s_ * U4[1] + h_ * N4[1])   # (wzdłuż segm. 4, od jego wierzchu)
A = (NAR[0] - A_OD, T); B = SH(B_OD, 0.0)
KL_U = ((B[0] - A[0]) / math.dist(A, B), (B[1] - A[1]) / math.dist(A, B)); KL_N = (KL_U[1], -KL_U[0])   # KL_N: na zewnątrz (od narożnika)
if (KL_N[0] * (NAR[0] - A[0]) + KL_N[1] * (NAR[1] - A[1])) > 0: KL_N = (-KL_N[0], -KL_N[1])
KL_LEN = math.dist(A, B)
def KP(p, q): return (A[0] + p * KL_U[0] - q * KL_N[0], A[1] + p * KL_U[1] - q * KL_N[1])   # klapa: p od A wzdłuż, q w głąb (spód = 0)
KL_OS = KL_LEN - 7.5                                                        # oś zawiasu klapy 7,5 mm przed segmentem 4 (knykieć nie wchodzi w ściankę)
OS_KL = KP(KL_OS, -KL_T / 2)                                                # na środku grubości; klapa kończy się na osi
TROJKAT = Polygon([A, NAR, B])

# wieża (zamknięte pudełko): dziesięciokąt leży ścianą na wierzchu segmentu 2, na środku jego szerokości
P2a, P2b = rot((-W, T), OS23, -KAT), rot((0, T), OS23, -KAT)
N2 = rot((0, 1), (0, 0), -KAT)
M2 = ((P2a[0] + P2b[0]) / 2, (P2a[1] + P2b[1]) / 2)
WOS = (M2[0] + WIEZA_RIN * N2[0], M2[1] + WIEZA_RIN * N2[1])
f0 = math.degrees(math.atan2(-N2[1], -N2[0]))
WIEZA = Polygon([(WOS[0] + WIEZA_RIN / math.cos(math.radians(18)) * math.cos(math.radians(f0 + 18 + 36 * k)),
                  WOS[1] + WIEZA_RIN / math.cos(math.radians(18)) * math.sin(math.radians(f0 + 18 + 36 * k))) for k in range(10)])

# ---------- części w przekroju ----------
KLAPA = Polygon([KP(0, 0), KP(KL_OS, 0), KP(KL_OS, -KL_T), KP(0, -KL_T)]).union(Point(OS_KL).buffer(KNK_R, 48))
# listwa: knykcie wokół osi klapy + stopka na wierzchu segm. 4 (od B w górę)
# 2026-12-24: stopka kończy się na B_OD + 1,2 (było + 8,6 — w zamkniętym pudełku wchodziła na górny brzeg pleksy trybów);
# powierzchnię klejenia oddaje przedłużenie do środka schowka, pod knykciami (STOPKA_W, poza kołyską serwa i zaślepkami)
ST_K = B_OD + 1.2
STOPKA = Polygon([SH(76.0, 0), SH(ST_K, 0), SH(ST_K, 2.0), SH(B_OD - 2.4, 2.0), SH(B_OD - 2.4, 0.8), SH(76.0, 0.8)])
STOPKA_W = Polygon([SH(66.0, 0), SH(76.5, 0), SH(76.5, 0.8), SH(74.5, 0.8), SH(73.5, 1.6), SH(66.0, 1.6)])
LISTWA = unary_union([Point(OS_KL).buffer(KNK_R, 48), Polygon([OS_KL, SH(ST_K - 1.6, 1.0), SH(B_OD - 2.0, 1.0)]).buffer(1.6, 8), STOPKA]).difference(SEG4)
# zaślepka końca: trójkąt pod klapą, z dala od knykci zawiasu 3|4 i od listwy
ZASL = TROJKAT.difference(Point(OS34).buffer(T / 2 + 0.8, 48)).difference(Point(OS_KL).buffer(KNK_R + 0.6, 48)).buffer(-LUZ / 2)
# serwo leży na wierzchu segm. 4 (kołyska 1,6), wałek równoległy do pudełka — orczyk obraca się w płaszczyźnie przekroju.
# Zamek: koniec orczyka wchodzi między spód klapy a wargę haka. Klapa przy otwieraniu odchodzi od narożnika, więc warga
# uderza w koniec orczyka; obrót orczyka wstecz = puszcza. Położenie serwa, strona wałka, kąt i strona orczyka — szukane.
KOL = 1.6
def _q(pt): return -((pt[0] - A[0]) * KL_N[0] + (pt[1] - A[1]) * KL_N[1])           # głębokość pod spodem klapy (+ = w trójkącie)
def _p(pt): return (pt[0] - A[0]) * KL_U[0] + (pt[1] - A[1]) * KL_U[1]
def KAT_PROST_f(): return math.degrees(math.atan2(KL_N[1], KL_N[0]))
KAT_PROST = KAT_PROST_f()
R_T = ORCZYK_W / 2
def _uklad(s0, wal_przy_nar, fi, strona):
    serwo = Polygon([SH(s0, KOL), SH(s0 + SV_L, KOL), SH(s0 + SV_L, KOL + SV_W), SH(s0, KOL + SV_W)])
    wal = SH(s0 + (SV_WAL if wal_przy_nar else SV_L - SV_WAL), KOL + SV_W / 2)
    kat = KAT_PROST + strona * fi
    a_ = math.radians(kat); tip = (wal[0] + ORCZYK_R * math.cos(a_), wal[1] + ORCZYK_R * math.sin(a_))
    pt, qt = _p(tip), _q(tip)
    d = 1 if _p(wal) > pt else -1                                                       # warga po stronie końca, z dala od wałka
    q0, q1 = qt + R_T + 0.7, qt + R_T + 3.7
    p_a, p_b = (pt - 7.0, pt + 0.3) if d > 0 else (pt - 0.3, pt + 7.0)
    st_a, st_b = (pt - 10.0, pt - 7.0) if d > 0 else (pt + 7.0, pt + 10.0)
    hak = unary_union([Polygon([KP(p_a, q0), KP(p_b, q0), KP(p_b, q1), KP(p_a, q1)]),
                       Polygon([KP(st_a, 0), KP(st_b, 0), KP(st_b, q1), KP(st_a, q1)])])
    return serwo, wal, kat, tip, qt, hak
def _orczyk(wal, kat):
    a_ = math.radians(kat); k = (wal[0] + ORCZYK_R * math.cos(a_), wal[1] + ORCZYK_R * math.sin(a_))
    return LineString([wal, k]).buffer(R_T, 16)
_wn = TROJKAT.buffer(-1.2)
_best = None
for s10 in range(0, 700, 5):
    for wpn in (True, False):
        for fi in range(15, 80, 5):
            for st in (1, -1):
                sv, wal, kat, tip, qt, hak = _uklad(s10 / 10, wpn, fi, st)
                if not (3.5 <= qt - R_T <= 6.0): continue
                if not sv.within(_wn) or not hak.within(TROJKAT.buffer(0.01)): continue
                if hak.distance(sv) < 1.0 or _orczyk(wal, kat).intersection(hak).area > 0.01: continue
                marg = min(sv.exterior.distance(TROJKAT.exterior), hak.distance(sv))
                if _best is None or marg > _best[0]: _best = (marg, s10 / 10, wpn, fi, st)
assert _best, 'serwo z zamkiem nie mieści się w trójkącie'
_, SV_S0, WAL_PRZY_NAR, FI, STRONA = _best
SERWO, WAL, KAT_ZAMK, _TIP, Q_TIP, HAK = _uklad(SV_S0, WAL_PRZY_NAR, FI, STRONA)
def orczyk(kat): return _orczyk(WAL, kat)
d_wal = _q(WAL)
def przekroj_klapy(kat_otw):
    return [affinity.rotate(g, -kat_otw, origin=OS_KL) for g in (KLAPA, HAK)]

def bryly():
    """bryły w układzie przekroju: x, y = przekrój (y w górę w grze), z = wzdłuż pudełka; klapa zamknięta"""
    def ext(poly, y0, y1):
        m = m3.Manifold()
        for pp in ([poly] if poly.geom_type == 'Polygon' else poly.geoms):
            if pp.area < 0.5: continue
            cs = m3.CrossSection([list(pp.exterior.coords)[:-1]] + [list(r.coords)[:-1] for r in pp.interiors], m3.FillRule.EvenOdd)
            m += cs.extrude(y1 - y0).translate([0, 0, y0])          # x, z(przekroju) → x, y; wysokość = y pudełka
        return m
    def os_y(r, y0, y1): return m3.Manifold.cylinder(y1 - y0, r, r, 32).translate([OS_KL[0], OS_KL[1], y0])
    N_K, GAP = 7, 0.4                                               # knykcie: nieparzyste = klapa, parzyste = listwa
    dl = (Y1 - Y0) / N_K
    PLYTA = Polygon([KP(0, 0), KP(KL_OS, 0), KP(KL_OS, -KL_T), KP(0, -KL_T)])
    klapa = ext(PLYTA.difference(Point(OS_KL).buffer(KNK_R + 0.4, 48)), Y0, Y1)
    listwa = m3.Manifold()
    for i in range(N_K):
        a0, a1 = Y0 + i * dl + (GAP / 2 if i else 0), Y0 + (i + 1) * dl - (GAP / 2 if i < N_K - 1 else 0)
        if i % 2 == 0: klapa += ext(unary_union([Point(OS_KL).buffer(KNK_R, 48), PLYTA.intersection(Point(OS_KL).buffer(KNK_R + 2, 48))]), a0, a1)
        else: listwa += ext(LISTWA.difference(PLYTA.buffer(0.4)), a0, a1)
    listwa += ext(STOPKA, Y0 + ZAS_T + 0.5, Y1 - ZAS_T - 0.5) + ext(STOPKA_W, SV_Y0 + SV_UCHO_Z + 6.0, Y1 - ZAS_T - 0.5)
    klapa -= os_y(OTW_R, Y0 - 1, Y1 + 1); listwa -= os_y(OTW_R, Y0 - 1, Y1 - 5)        # zaślepka osi z jednej strony
    hak = ext(HAK, SV_Y0 + SV_H + 4.0 - 1.0, SV_Y0 + SV_H + 4.0 + 6.0)                  # na wysokości orczyka
    klapa += hak
    # zaślepki z gniazdem sprężynki (prostopadle do klapy, w połowie jej długości w przekroju)
    zas = m3.Manifold()
    for y0 in (Y0, Y1 - ZAS_T):
        z = ext(ZASL, y0, y0 + ZAS_T)
        zas += z
    # gniazdo sprężynki: kieszeń 6,4 × 6,4 × 11 prostopadle do klapy, w połowie zaślepki
    for y0 in (Y0, Y1 - ZAS_T):
        kies = ext(Polygon([KP(KL_LEN * 0.45 - 3.2, -0.1), KP(KL_LEN * 0.45 + 3.2, -0.1), KP(KL_LEN * 0.45 + 3.2, 11), KP(KL_LEN * 0.45 - 3.2, 11)]),
                   y0 + ZAS_T / 2 - 3.2, y0 + ZAS_T / 2 + 3.2)
        zas -= kies
    # kołyska serwa: podstawa na segm. 4, ścianki boczne, ścianka z uszami (2 wkręty M2)
    kol2d = unary_union([Polygon([SH(SV_S0 - 2.5, 0), SH(SV_S0 + SV_L + 2.5, 0), SH(SV_S0 + SV_L + 2.5, KOL), SH(SV_S0 - 2.5, KOL)]),
                         Polygon([SH(SV_S0 - 2.5, 0), SH(SV_S0 - LUZ, 0), SH(SV_S0 - LUZ, KOL + 9), SH(SV_S0 - 2.5, KOL + 9)]),
                         Polygon([SH(SV_S0 + SV_L + LUZ, 0), SH(SV_S0 + SV_L + 2.5, 0), SH(SV_S0 + SV_L + 2.5, KOL + 9), SH(SV_S0 + SV_L + LUZ, KOL + 9)])])
    uchwyt = ext(kol2d.intersection(TROJKAT.buffer(-1.0)), SV_Y0 - 2, SV_Y0 + SV_UCHO_Z)
    ucho2d = Polygon([SH(SV_S0 + SV_L / 2 - SV_UCHO_L / 2 - 2, 0), SH(SV_S0 + SV_L / 2 + SV_UCHO_L / 2 + 2, 0),
                      SH(SV_S0 + SV_L / 2 + SV_UCHO_L / 2 + 2, KOL + SV_W + 1), SH(SV_S0 + SV_L / 2 - SV_UCHO_L / 2 - 2, KOL + SV_W + 1)]
                     ).difference(SERWO.buffer(LUZ, join_style=2)).difference(SEG3.buffer(0.3)).intersection(TROJKAT.buffer(-1.0))
    uchwyt += ext(ucho2d, SV_Y0 + SV_UCHO_Z - 3.0, SV_Y0 + SV_UCHO_Z)
    for ds in (-1, 1):                                              # otwory wkrętów uszu (Ø1,6, w osi y)
        c = SH(SV_S0 + SV_L / 2 + ds * (SV_UCHO_L / 2 - 2.4), KOL + SV_W / 2)
        uchwyt -= m3.Manifold.cylinder(6, 0.8, 0.8, 16).translate([c[0], c[1], SV_Y0 + SV_UCHO_Z - 4])

    return dict(klapa=klapa, listwa=listwa, zaslepki=zas, uchwyt=uchwyt)


if __name__ == '__main__':
    print(f'klapa {KL_LEN:.1f} × {Y1 - Y0:.0f} × {KL_T:.0f} mm, pod {math.degrees(math.atan2(KL_U[1], KL_U[0])):.0f}° do blatu; '
          f'dolna krawędź x = {A[0]:.1f}, górna {B[1]:.1f} mm nad blatem; najgłębiej pod klapą {TROJKAT.area * 2 / KL_LEN:.1f} mm')
    # 1) zamknięte pudełko: luz do wieży
    luz = min(g.distance(WIEZA) for g in (KLAPA, LISTWA, HAK))
    print(f'zamknięte pudełko — luz klapy/listwy do leżącej wieży: {luz:.1f} mm (potrzeba ≥ {ZAPAS_WIEZA})')
    assert luz >= ZAPAS_WIEZA
    # 2) otwieranie klapy
    bez_knk = Point(OS_KL).buffer(KNK_R + 0.4, 48)
    def ruchome(k): return unary_union(przekroj_klapy(k)).difference(bez_knk)
    a1 = affinity.rotate(Point(A), -5, origin=OS_KL)
    assert a1.distance(Point(NAR)) > Point(A).distance(Point(NAR)), 'zły kierunek otwierania'
    def _puszcza(sg):
        for k in range(5, 181, 5):
            o = orczyk(KAT_ZAMK + sg * k)
            if o.intersection(unary_union([SEG3, SEG4])).area > 0.01: continue          # orczyk jest nad korpusem serwa (inna płaszczyzna)
            if max(ruchome(j).intersection(orczyk(KAT_ZAMK + sg * kk)).area for j in range(0, 76, 3) for kk in (k, k + 20)) < 0.05: return k
        return 999
    ODSUN, SGN = min((_puszcza(1), 1), (_puszcza(-1), -1))
    assert ODSUN < 180, 'zamek nie puszcza'
    stale = unary_union([SEG3, SEG4, LISTWA.difference(bez_knk), SERWO])
    kol = max(max(ruchome(k).intersection(stale).area, ruchome(k).intersection(orczyk(KAT_ZAMK + SGN * (ODSUN + 20))).area) for k in range(1, 76))
    print(f'otwieranie klapy 1–75° (orczyk odsunięty o {ODSUN + 20}°): kolizja {kol:.2f} mm²')
    assert kol < 0.05
    # 3) zamek: zamknięty trzyma (hak zahacza o orczyk przy uchyleniu 1–3°), w położeniu zamkniętym nic się nie dotyka
    z0 = przekroj_klapy(0)[1].intersection(orczyk(KAT_ZAMK)).area
    z3 = max(przekroj_klapy(k / 2)[1].intersection(orczyk(KAT_ZAMK)).area for k in range(1, 7))
    print(f'zamek: zamknięta klapa / orczyk {z0:.2f} mm², przy uchyleniu do 3° {z3:.1f} mm² (> 0 = trzyma)')
    assert z0 < 0.05 and z3 > 1.0
    obrot = ODSUN
    print(f'zamek puszcza po obrocie orczyka o {obrot}° (serwo: 0° zamknięte, {obrot + 20}° otwarte)')
    print(f'serwo: korpus od {SV_S0:.1f} mm od narożnika, wałek {"przy narożniku" if WAL_PRZY_NAR else "od strony zawiasu klapy"}, orczyk {FI}° od prostopadłej; '
          f'wałek {d_wal:.1f} mm pod klapą, koniec orczyka {Q_TIP:.1f} mm pod klapą; luz serwa do klapy '
          f'{SERWO.distance(KLAPA):.1f} mm, do segm. 3 {SERWO.distance(SEG3):.1f}')
    assert SERWO.intersection(unary_union([SEG3, SEG4, KLAPA, HAK])).area < 0.01

    # ---------- bryły (y wzdłuż pudełka) ----------
    _b = bryly(); klapa, listwa, zas, uchwyt = _b['klapa'], _b['listwa'], _b['zaslepki'], _b['uchwyt']
    def zapisz(m, nazwa, obr=None):
        me = m.to_mesh(); t = trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False)
        if obr is not None: t.apply_transform(obr)
        t.apply_translation(-t.bounds[0]); t.export(os.path.join(OUT, nazwa)); return t.is_watertight
    # do druku: klapa wierzchem (obraz) do stołu — obrót tak, by zewn. strona klapy leżała w z = 0
    ang = math.degrees(math.atan2(KL_U[1], KL_U[0]))
    def obr_klapa():
        R1 = trimesh.transformations.rotation_matrix(math.radians(-ang), [0, 0, 1])          # klapa wzdłuż x
        R2 = trimesh.transformations.rotation_matrix(math.radians(180), [1, 0, 0])            # wierzch w dół
        return R2 @ R1
    print('STL:', {n: zapisz(m, n + '.stl', o) for n, m, o in [('klapa', klapa, obr_klapa()), ('listwa', listwa, None),
                                                                   ('zaslepki', zas, None), ('uchwyt_serwa', uchwyt, None)]})
    print('kolizje brył: klapa/listwa', round((klapa ^ listwa).volume(), 3), '| klapa/zaślepki', round((klapa ^ zas).volume(), 3),
          '| klapa/uchwyt', round((klapa ^ uchwyt).volume(), 3), '| listwa/zaślepki', round((listwa ^ zas).volume(), 3), '| listwa/uchwyt', round((listwa ^ uchwyt).volume(), 3), '| części listwy', len(listwa.decompose()))
    ob = lambda k: klapa.translate([-OS_KL[0], -OS_KL[1], 0]).rotate([0, 0, s_ * k]).translate([OS_KL[0], OS_KL[1], 0])
    s_ = -1 if affinity.rotate(Point(A), -5, origin=OS_KL).distance(Point(NAR)) > Point(A).distance(Point(NAR)) else 1
    print('otwieranie 0–75° w bryłach: klapa/listwa', [round((ob(k) ^ listwa).volume(), 2) for k in range(0, 76, 15)])

    # ---------- podgląd ----------
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, 2, figsize=(15, 7))
    def rys(ax, g, **kw):
        for p in ([g] if g.geom_type == 'Polygon' else getattr(g, 'geoms', [])):
            if p.geom_type == 'Polygon': ax.fill(*p.exterior.xy, **kw)
    for ax, zam in zip(axs, (False, True)):
        rys(ax, SEG3, fc='#b9a77a', ec='k', lw=.5); rys(ax, SEG4, fc='#b9a77a', ec='k', lw=.5)
        rys(ax, ZASL, fc='#e8dcc0', ec='#999', lw=.5); rys(ax, LISTWA, fc='#8a6a2a'); rys(ax, SERWO, fc='#3060c0')
        if zam:
            rys(ax, SEG2, fc='#b9a77a', ec='k', lw=.5); rys(ax, WIEZA, fc='none', ec='#c03030', lw=1.5)
            for g in przekroj_klapy(0): rys(ax, g, fc='#1d2a4a')
            rys(ax, orczyk(KAT_ZAMK), fc='#ffffff', ec='k', lw=.5)
            ax.set_title(f'zamknięte pudełko: luz do wieży {luz:.1f} mm, zamek zamknięty')
        else:
            for k, a in ((0, .25), (40, .45), (75, 1)):
                for g in przekroj_klapy(k): rys(ax, g, fc='#1d2a4a', alpha=a)
            rys(ax, orczyk(KAT_ZAMK + SGN * (obrot + 20)), fc='#ffffff', ec='k', lw=.5)
            ax.set_title('w grze: klapa otwiera się do 75° (orczyk odsunięty)')
        ax.set_aspect('equal'); ax.grid(alpha=.3)
    axs[0].set_xlim(40, 170); axs[0].set_ylim(-5, 170); axs[1].set_xlim(-60, 170); axs[1].set_ylim(-5, 175)
    plt.tight_layout(); plt.savefig(os.path.join(TU, 'podglad', 'schowek_niebo.png'), dpi=90)
    print('podgląd: cad/podglad/schowek_niebo.png')
