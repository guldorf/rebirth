# REBIRTH — klapka kryptexu w wieży, półka ze słupkami, serwo pod kryptexem (decyzje autora 2026-12-13).
#   • Klapka = 4 ściany wieży (7, 8, 9, 0; ściana 1 z paskiem LED zostaje cała) nad PANEL_V = 186 mm, zawias przy
#     narożniku 6|7, otwiera się na zewnątrz o 75°.
#   • Zawias jak zawiasy stołu (scianka.scad): knykcie na przemian, oś w połowie grubości ściany, oś = filament 1,75
#     w otworze 2,2; na dole zaślepka 5 mm (filament wkłada się od góry, przed dachem). Zasada autora: WSZYSTKIE zawiasy
#     w tej technologii; przeguby dźwigni i popychacza też na kawałkach filamentu.
#   • Serwo SG90 pod kryptexem, uszami na półce (jak w bębnie), wałek do góry. Na orczyku DŹWIGNIA 24 mm, z niej
#     POPYCHACZ do ucha na wewnętrznej stronie ściany 8 (przy zawiasie). Zamknięta klapka: dźwignia i popychacz w jednej
#     linii (martwy punkt) — klapki nie da się podważyć. Serwo 0° → 165°: klapka 0° → 75°.
#   • Kryptex (cad/kryptex.py, Ø80 × 62) stoi na 3 słupkach z czopami (dołki w tarczy dolnej), 4. słupek ma czujnik Halla
#     pod magnesem w tarczy dolnej (wykrywa wyjęcie). Wyjęcie: unieść o 2 mm i wysunąć w stronę ściany 9/0.
# Układ jak w docs/model.html: widok z góry, kąt 0° = ściana 0 (patrzy na planszę), dalej w prawo; punkt (r, kąt) =
# (r·sin, r·cos). Wysokość z = od dołu korpusu wieży.
# Części (cad/stl/kryptex/, druk bez podpór):
#   klapka_kryptexu.stl (+ _linie.stl białe skośne paski 0,6 mm) — druk GÓRNĄ krawędzią do stołu (plik obrócony),
#   polka_kryptexu.stl — płasko, słupki do góry; dzwignia_kryptexu.stl — wierzchem do stołu (zagłębienie na orczyk u góry);
#   popychacz_kryptexu.stl — płasko; test_zawiasu_sciana6.stl + test_zawiasu_klapka.stl — 30 mm wycinek zawiasu.
# Uruchom: python cad/kryptex_klapka.py → STL + kontrole + podglądy cad/podglad/kryptex_w_wiezy_gora.png, kryptex_klapka.png
import os, sys, math
import numpy as np, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kryptex as K

TU = os.path.dirname(os.path.abspath(__file__))
D = math.radians
C18 = math.cos(D(18))
# --- wieża (docs/model.html) ---
AP, GR = 61.6, 3.0
AIN = AP - GR
PANEL_V, KORP = 186.0, 255.0                 # od 2026-12-13 panel od 186 (tory segmentów kończą się na 183)
KL_Z0, KL_Z1 = PANEL_V + 0.4, KORP - 0.4     # klapka
SCIANY_KL = (7, 8, 9, 0)
# --- zawias (jak scianka.scad) ---
ZW_R, PIN, PIN_CIASNO, GAP, CLR, ZASL = 3.2, 2.2, 1.9, 0.4, 0.4, 5.0
ZW_N = 6                                     # segmentów na wysokości klapki: ściana 6 parzyste, klapka nieparzyste
E = ZW_R + CLR
# --- napęd (dobrane w kin: martwy punkt w pozycji zamkniętej, kąt przenoszenia ≥ 45°) ---
S = np.array([-15.0, 12.0])                  # oś wałka serwa (widok z góry)
RC, A0, KIER, SERWO = 24.0, 75.0, -1, 165.0  # dźwignia, kąt dźwigni przy zamkniętej klapce, kierunek, ruch serwa
P_SC, P_U, P_W = 8, -17.0, 4.0               # ucho: ściana 8, 17 mm od środka ściany w stronę zawiasu, 4 mm od ściany
KAT_OTW_MIN = 75.0
# --- wysokości ---
PL_T = 3.0
SG_L, SG_W, SG_WAL, SG_UCHO, SG_UCHA_L, SG_H = 22.5, 11.8, 5.9, 13.75, 32.2, 22.7
SG_LICO_UCHO, SG_LICO_ORCZYK = 4.3, 4.5
ORCZ_R, ORCZ_W, ORCZ_T = 17.5, 5.8, 1.8
DZ_Z0, DZ_T = 183.1, 3.0                     # dźwignia (orczyk w zagłębieniu od spodu)
LICO = DZ_Z0 - SG_LICO_ORCZYK                # lico serwa 178,6
PL_Z1 = LICO - SG_LICO_UCHO                  # wierzch półki = spód uszu serwa (174,3)
PL_Z0 = PL_Z1 - PL_T
PP_Z0, PP_T = 186.5, 2.5                     # popychacz (nad krawędzią stałych ścian 186)
UCHO_Z0, UCHO_T = PP_Z0 + PP_T + 0.4, 3.0    # ucho klapki nad popychaczem
KX_Z0 = 190.5                                # spód kryptexu = wierzch słupków
SL_R = 4.4                                   # 2026-12-24: 5,0 → 4,4 (inny układ słupków po odbiciu wieży, luz do dźwigni i popychacza ≥ 1,2)
KAT_ODCZYT = 341.0                           # linia odczytu kryptexu w układzie cad/wieza.py (przed odbiciem), między ścianami 9 i 0
SG_KAT = None                                # kierunek korpusu serwa (dobierany niżej, z dala od słupków)
SEG = 64


def kat(a): return np.array([math.sin(a), math.cos(a)])
def pkt_r(r, a_deg): return r * kat(D(a_deg))
def kolo(r, c=(0, 0), n=SEG): return m3.CrossSection.circle(r, n).translate((float(c[0]), float(c[1])))
def wielokat(pts): return m3.CrossSection([[tuple(map(float, p)) for p in pts]], m3.FillRule.NonZero)
def hull(*cs): return m3.CrossSection.batch_hull(list(cs))

def pas(sciany, a_in=AIN, a_out=AP):
    """pierścień dziesięciokąta (ściany o podanych numerach) między apotemami a_in…a_out"""
    cs = m3.CrossSection()
    for i in sciany:
        a0, a1 = D(36 * i - 18), D(36 * i + 18)
        pts = [a_in / C18 * kat(a0), a_out / C18 * kat(a0), a_out / C18 * kat(a1), a_in / C18 * kat(a1)]
        cs += wielokat(pts[::-1]).offset(0.01)
    return cs

def dziesieciokat(ap): return wielokat([ap / C18 * kat(D(36 * i + 18)) for i in range(10)][::-1])

def pkt_sciana(i, u, w):
    n = kat(D(36 * i)); t = np.array([n[1], -n[0]])
    if np.dot(kat(D(36 * i + 18)) - n, t) < 0: t = -t
    return (AIN - w) * n + u * t, n, t

H = (AP - GR / 2) / C18 * kat(D(234))        # oś zawiasu: narożnik 6|7 w połowie grubości ściany
P0, N8, T8 = pkt_sciana(P_SC, P_U, P_W)

def obrot2(p, th, c=H):
    c_, s_ = math.cos(th), math.sin(th); q = np.asarray(p) - c
    return c + np.array([c_ * q[0] - s_ * q[1], s_ * q[0] + c_ * q[1]])


# ---------------- kinematyka ----------------
def ruch(n=166):
    al = D(A0) + KIER * np.radians(np.linspace(0, SERWO, n))
    Q = S + RC * np.stack([np.sin(al), np.cos(al)], -1)
    L = np.linalg.norm(P0 - Q[0]); rho = np.linalg.norm(P0 - H); ph0 = math.atan2(P0[1] - H[1], P0[0] - H[0])
    d = Q - H; dn = np.linalg.norm(d, axis=1)
    cosb = (rho ** 2 + dn ** 2 - L ** 2) / (2 * rho * dn); assert np.all(np.abs(cosb) <= 1), 'czworobok się rozpada'
    g = np.arctan2(d[:, 1], d[:, 0]); b = np.arccos(cosb)
    roz = lambda x: abs((x + np.pi) % (2 * np.pi) - np.pi)
    zn = 1 if roz(g[0] + b[0] - ph0) < roz(g[0] - b[0] - ph0) else -1
    ph = g + zn * b; th = np.unwrap(ph - ph0); th -= th[0]
    P = H + rho * np.stack([np.cos(ph), np.sin(ph)], -1)
    arm, rod = P - H, P - Q
    mu = np.degrees(np.arccos(np.abs(np.sum(arm * rod, 1)) / np.linalg.norm(arm, axis=1) / np.linalg.norm(rod, axis=1)))
    kr = Q[0] - S
    martwy = np.degrees(np.arccos(np.clip(np.dot(kr, rod[0]) / np.linalg.norm(kr) / np.linalg.norm(rod[0]), -1, 1)))
    return np.degrees(al), th, Q, P, L, mu, martwy

AL, TH, QQ, PP, L_PP, MU, MARTWY = ruch()


# ---------------- klapka ----------------
def klapka_2d():
    k = pas(SCIANY_KL) - kolo(E, H) - pas([1], AIN - 1, AP + 1).offset(0.4)
    return k

def zakresy(n, z0, z1, parz):
    h = (z1 - z0) / n
    for i in range(n):
        if i % 2 == parz:
            yield z0 + i * h + (0 if i == 0 else GAP / 2), z0 + (i + 1) * h - (0 if i == n - 1 else GAP / 2)

def knykiec_2d(sciana):
    most = pas([sciana]) ^ kolo(E + 2.5, H)
    return hull(kolo(ZW_R, H), most)

def ucho_2d():
    sc = [P0 + (P_W + 0.3) * N8 + s * T8 for s in (-4.5, 4.5)]
    t = hull(kolo(3.6, P0), wielokat([sc[0], sc[1], sc[1] + 0.5 * N8, sc[0] + 0.5 * N8]))
    return t ^ dziesieciokat(AIN + 0.5)

def klapka():
    k = klapka_2d().extrude(KL_Z1 - KL_Z0).translate([0, 0, KL_Z0])
    for z0, z1 in zakresy(ZW_N, KL_Z0, KL_Z1, 1):
        k += knykiec_2d(7).extrude(z1 - z0).translate([0, 0, z0])
    k -= m3.Manifold.cylinder(KL_Z1 - KL_Z0 + 2, PIN / 2, PIN / 2, 24).translate([H[0], H[1], KL_Z0 - 1])
    # ucho na popychacz + skośne żebro nad nim (klapka drukowana do góry nogami → żebro podpiera ucho)
    u = ucho_2d()
    k += u.extrude(UCHO_T).translate([0, 0, UCHO_Z0])
    sc = [P0 + (P_W + 0.3) * N8 + s * T8 for s in (-2.0, 2.0)]
    zeb_g = (wielokat([sc[0], sc[1], sc[1] + 0.6 * N8, sc[0] + 0.6 * N8]) ^ dziesieciokat(AIN + 0.5)).extrude(0.01)
    zeb_d = (hull(kolo(1.5, P0 + 2.5 * N8), wielokat([sc[0], sc[1], sc[1] + 0.6 * N8, sc[0] + 0.6 * N8])) ^ dziesieciokat(AIN + 0.5)).extrude(0.01)
    k += m3.Manifold.batch_hull([zeb_d.translate([0, 0, UCHO_Z0 + UCHO_T - 0.01]), zeb_g.translate([0, 0, UCHO_Z0 + UCHO_T + 6.5])])
    k -= m3.Manifold.cylinder(UCHO_T + 9, PIN_CIASNO / 2, PIN_CIASNO / 2, 24).translate([P0[0], P0[1], UCHO_Z0 - 1])
    import wieza                                  # dopiero tutaj: wieza importuje ten plik na początku
    return wieza.zloz(k, wieza.sciezki_scian()[0]['K'])          # (baza, białe skośne paski — wypukłe i wklęsłe, wzór wspólny z wieżą)

def sciana6_test(z0, z1):
    s = (pas([6]) ^ kolo(22, H)) - kolo(E, H)
    m = s.extrude(z1 - z0).translate([0, 0, z0])
    for a, b in zakresy(3, z0, z1, 0):
        m += knykiec_2d(6).extrude(b - a).translate([0, 0, a])
    m -= m3.Manifold.cylinder(z1 - z0 - ZASL + 1, PIN / 2, PIN / 2, 24).translate([H[0], H[1], z0 + ZASL])
    return m

def klapka_test(z0, z1):
    s = (pas([7]) ^ kolo(22, H)) - kolo(E, H)
    m = s.extrude(z1 - z0).translate([0, 0, z0])
    for a, b in zakresy(3, z0, z1, 1):
        m += knykiec_2d(7).extrude(b - a).translate([0, 0, a])
    return m - m3.Manifold.cylinder(z1 - z0 + 2, PIN / 2, PIN / 2, 24).translate([H[0], H[1], z0 - 1])


# ---------------- dźwignia, popychacz (układ lokalny: oś obrotu w 0, drugi przegub na +x) ----------------
def dzwignia_lok():
    d = hull(kolo(4.8), kolo(3.8, (RC, 0))).extrude(DZ_T)
    o = kolo(4.0, n=40) + m3.CrossSection.square([ORCZ_R - 2.6, ORCZ_W + 0.4]).translate([0, -(ORCZ_W + 0.4) / 2]) \
        + kolo(ORCZ_W / 2 + 0.2, (ORCZ_R - ORCZ_W / 2, 0), 32)
    d -= o.extrude(ORCZ_T + 0.01).translate([0, 0, -0.01])                     # zagłębienie na orczyk od spodu
    d -= m3.Manifold.cylinder(DZ_T + 2, 2.6, 2.6, 32).translate([0, 0, -1])     # łeb wkręta orczyka
    for x in (9.0, 14.0): d -= m3.Manifold.cylinder(DZ_T + 2, 0.8, 0.8, 16).translate([x, 0, -1])   # wkręty M2 przez orczyk
    d -= m3.Manifold.cylinder(DZ_T + 2, PIN_CIASNO / 2, PIN_CIASNO / 2, 24).translate([RC, 0, -1])
    return d

def popychacz_lok():
    p = hull(kolo(3.5), kolo(3.5, (L_PP, 0))).extrude(PP_T)
    for x in (0, L_PP): p -= m3.Manifold.cylinder(PP_T + 2, PIN / 2, PIN / 2, 24).translate([x, 0, -1])
    return p

def w_wiezy(m, a, b, z0):
    """część lokalna (oś w 0, drugi przegub na +x) → wieża: od punktu a do b na wysokości z0"""
    k = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
    return m.rotate([0, 0, k]).translate([a[0], a[1], z0])


# ---------------- półka ----------------
# Wycięcia półki przy ścianach (2026-12-13, cad/wieza.py): za każdym segmentem jeździ ślizg z garbem, obok niego wisi
# mikroprzełącznik (strona STRONA_MIKRO), a półka leży na półeczce po drugiej stronie ściany (u od WYC_U do brzegu).
STRONA_MIKRO = {0: 1, 2: 1, 3: -1, 4: 1, 5: -1, 6: 1, 7: 1, 8: 1, 9: 1}   # ściana 1 = pasek LED (bez segmentu)
WYC_U, WYC_W = 7.0, 9.5                      # wycięcie: od u = ∓7 do narożnika po stronie mikroprzełącznika, 9,5 mm od ściany
NAROZ = 4.0                                  # żebro w narożniku wieży (trójkąt, ramiona 4 mm)

def naroze_2d(i, a=NAROZ):
    v = AIN / C18 * kat(D(36 * i + 18))
    w0, w1 = kat(D(36 * i - 90)), kat(D(36 * i + 126))   # wzdłuż ściany i (do jej środka) i ściany i+1
    p = [v + 0.3 * kat(D(36 * i + 18)), v + a * w0, v + a * w1]
    cs = wielokat(p)
    return cs if cs.area() > 0 else wielokat(p[::-1])

def wyciecia_polki_2d():
    cs = m3.CrossSection()
    for i in range(10):
        s = STRONA_MIKRO.get(i, 1)
        u0, u1 = (-WYC_U, 25.0) if s > 0 else (-25.0, WYC_U)
        p = [pkt_sciana(i, u, w)[0] for u, w in ((u0, -2), (u1, -2), (u1, WYC_W), (u0, WYC_W))]
        q = wielokat(p); cs += q if q.area() > 0 else wielokat(p[::-1])
        cs += naroze_2d(i).offset(0.3)
    q = wielokat([pkt_sciana(1, u, w)[0] for u, w in ((-9.5, -2), (-WYC_U + 0.1, -2), (-WYC_U + 0.1, 3.4), (-9.5, 3.4))])   # warga profilu LED po drugiej stronie ściany 1 (2026-12-24)
    cs += q if q.area() > 0 else wielokat([pkt_sciana(1, u, w)[0] for u, w in ((-9.5, 3.4), (-WYC_U + 0.1, 3.4), (-WYC_U + 0.1, -2), (-9.5, -2))])
    return cs

def serwo_2d(kat_k):
    dk = np.array([math.cos(D(kat_k)), math.sin(D(kat_k))]); dn = np.array([-dk[1], dk[0]])
    c = S + (SG_L / 2 - SG_WAL) * dk
    rog = lambda l, w: [c + s1 * l / 2 * dk + s2 * w / 2 * dn for s1, s2 in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    return wielokat(rog(SG_L, SG_W)), wielokat(rog(SG_UCHA_L, SG_W)), [c + s * SG_UCHO * dk for s in (-1, 1)]

def slupki_xy():
    # Wieża jest odbijana przy zapisie, a kryptex (cyfry!) nie: słupki muszą więc być lustrem dołków w jego tarczy dolnej.
    # Dołki zostają jak w wydrukowanej tarczy (cad/kryptex.py: kąt względem linii odczytu = K.KAT_ODCZYT − a), obrócona jest cała półka.
    f = lambda r, a: pkt_r(r, KAT_ODCZYT + K.KAT_ODCZYT - a)
    return [f(r, a) for r, a in K.SLUPKI], f(*K.SLUPEK_HALL)

def polka(kat_k):
    p = (dziesieciokat(AIN - 0.3) - wyciecia_polki_2d()).extrude(PL_T).translate([0, 0, PL_Z0])
    korpus, _, uszy = serwo_2d(kat_k)
    p -= korpus.offset(0.3).extrude(PL_T + 2).translate([0, 0, PL_Z0 - 1])         # okno na korpus serwa
    for u in uszy: p -= m3.Manifold.cylinder(PL_T + 2, 0.8, 0.8, 16).translate([u[0], u[1], PL_Z0 - 1])   # wkręty uszu M2
    sl, hall = slupki_xy()
    for c in sl:
        p += m3.Manifold.cylinder(KX_Z0 - PL_Z1 + 0.01, SL_R, SL_R, 40).translate([c[0], c[1], PL_Z1 - 0.01])
        p += m3.Manifold.cylinder(K.CZOP_H + 0.01, K.CZOP_R0, K.CZOP_R1, 40).translate([c[0], c[1], KX_Z0 - 0.01])
    p += m3.Manifold.cylinder(KX_Z0 - 0.5 - PL_Z1 + 0.01, SL_R, SL_R, 40).translate([hall[0], hall[1], PL_Z1 - 0.01])
    p -= m3.Manifold.cube([4.4, 1.9, 3.5]).translate([hall[0] - 2.2, hall[1] - 0.95, KX_Z0 - 0.5 - 3.5])   # A3144 płasko
    p -= m3.Manifold.cylinder(KX_Z0 - PL_Z0, 1.7, 1.7, 24).translate([hall[0], hall[1], PL_Z0 - 1])        # przewody w dół
    import esp_podstawka as EP                                                                             # podstawka ESP32 pod półką, 2 × M2 × 5 od spodu (autor 2026-12-25)
    for x, y in EP.otwory_polki(): p -= m3.Manifold.cylinder(PL_T + 2, 0.85, 0.85, 20).translate([-x, y, PL_Z0 - 1])
    import uchwyty_elektroniki as UE                                                                        # taca elektroniki na 3 słupkach, M3 × 10 od góry (autor 2026-12-26)
    for x, y in UE.SLUPKI: p -= m3.Manifold.cylinder(PL_T + 2, 1.7, 1.7, 24).translate([-x, y, PL_Z0 - 1])
    return p


def zapisz_lok(m, nazwa, odwroc=False):
    b = m.bounding_box(); m = m.translate([-(b[0] + b[3]) / 2, -(b[1] + b[4]) / 2, 0])
    return K.zapisz(m, nazwa, obrot=odwroc)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    thd = np.degrees(TH)
    print(f'serwo {SERWO:.0f}°: klapka 0 → {thd[-1]:.1f}°, kąt przenoszenia min {MU.min():.1f}°, '
          f'martwy punkt przy zamkniętej {MARTWY:.1f}° (180 = dźwignia i popychacz w linii), popychacz {L_PP:.1f} mm')
    assert thd[-1] >= KAT_OTW_MIN and np.all(np.diff(thd) > -0.05) and MU.min() > 40 and abs(MARTWY - 180) < 3

    # --- kierunek korpusu serwa: z dala od słupków ---
    sl, hall = slupki_xy()
    zaj = m3.CrossSection()
    for c in sl + [hall]: zaj += kolo(SL_R + 1.0, c)
    for kk in range(0, 360, 5):
        korpus, ucha, uszy = serwo_2d(kk)
        if ((korpus + ucha).offset(1.0) ^ zaj).area() < 1e-3 and ((korpus + ucha) - dziesieciokat(AIN - 3)).area() < 1e-3:
            SG_KAT = kk; break
    assert SG_KAT is not None; print(f'korpus serwa pod półką w kierunku {SG_KAT}° od osi wałka')

    # --- kontrole 2D ---
    stale_wyzej = pas(range(1, 7)) - kolo(E, H)          # nad 186 stoją tylko ściany 1–6
    stale_nizej = pas(range(10)) - kolo(E, H)             # pod 186 cały dziesięciokąt
    kl2 = klapka_2d(); u2 = ucho_2d()
    def kl_obr(th): return (kl2 + u2).translate((-H[0], -H[1])).rotate(math.degrees(th)).translate((H[0], H[1]))
    naj = 0.0
    for j in range(0, len(TH), 3):
        naj = max(naj, (kl_obr(TH[j]) ^ stale_wyzej).area())
        dz = hull(kolo(4.8, S), kolo(3.8, QQ[j]))
        u = (PP[j] - QQ[j]) / np.linalg.norm(PP[j] - QQ[j])
        pp = hull(kolo(3.5, QQ[j]), kolo(3.5, PP[j]))
        pp_bez = hull(kolo(3.5, QQ[j]), kolo(3.5, PP[j] - 6 * u))
        naj = max(naj, (dz - dziesieciokat(AIN - 0.3)).area(), (dz ^ zaj).area(), (pp ^ zaj).area(),
                  (pp ^ stale_wyzej).area(),
                  (pp_bez ^ kl2.translate((-H[0], -H[1])).rotate(math.degrees(TH[j])).translate((H[0], H[1]))).area())
    print(f'ruch klapki, dźwigni i popychacza: największa kolizja {naj:.4f} mm²')
    assert naj < 1e-3
    kx = kolo(K.R_ZEW + 0.5, n=120)
    assert (kx ^ (kl2 + u2 + stale_nizej)).area() < 1e-3, 'kryptex w środku wieży koliduje'
    def wolne(th):            # najlepszy kierunek wyjęcia (największy luz) przy klapce otwartej o th
        best = None
        for a in range(250, 361, 2):
            d = kat(D(a)); sw = hull(kolo(K.R_ZEW + 1.0, n=120), kolo(K.R_ZEW + 1.0, 250 * d, 120))
            ob = kl_obr(th) + stale_wyzej
            if (sw ^ ob).area() < 1e-3:
                luz = 0.0
                while luz < 15 and (hull(kolo(K.R_ZEW + 1.0 + luz + 0.5, n=120), kolo(K.R_ZEW + 1.0 + luz + 0.5, 250 * d, 120)) ^ ob).area() < 1e-3: luz += 0.5
                if best is None or luz > best[1]: best = (a, luz)
        return best
    wyj, luz_wyj = wolne(TH[-1])
    print(f'klapka otwarta {thd[-1]:.0f}°: kryptex wyjmuje się w kierunku {wyj}° z luzem {1 + luz_wyj:.1f} mm z każdej strony')
    assert luz_wyj >= 2.0
    for tk in range(40, 80):
        if wolne(D(tk)): print(f'  (przechodzi już przy {tk}°)'); break

    # --- części ---
    KL, LIN = klapka()
    PL = polka(SG_KAT)
    odb = lambda m: m.mirror([1, 0, 0])                    # zapis odbity jak cała wieża (cad/wieza.py: odbij)
    DZ, PPc = dzwignia_lok(), popychacz_lok()
    T6, T7 = sciana6_test(0, 30), klapka_test(0, 30)
    wyn = {}
    # klapka górną krawędzią do stołu: obrót 180° wokół x (wspólny układ z liniami)
    bb = KL.bounding_box(); cx, cy = (bb[0] + bb[3]) / 2, (bb[1] + bb[4]) / 2
    zt = KL_Z1
    KLo = KL.translate([-cx, -cy, 0]).rotate([180, 0, 0]).translate([0, 0, zt]); LINo = LIN.translate([-cx, -cy, 0]).rotate([180, 0, 0]).translate([0, 0, zt])
    import wieza
    LINo = wieza.do_stl(LINo)
    # klapkę drukuje się z wieza_v2 (wieza_pionowa.py); stare klapka_kryptexu*.stl stąd usunięte 2026-12-25
    wyn['polka_kryptexu.stl'] = zapisz_lok(odb(PL.translate([0, 0, -PL_Z0])), 'polka_kryptexu.stl')
    wyn['dzwignia_kryptexu.stl'] = zapisz_lok(DZ.rotate([180, 0, 0]).translate([0, 0, DZ_T]), 'dzwignia_kryptexu.stl')
    wyn['popychacz_kryptexu.stl'] = zapisz_lok(PPc, 'popychacz_kryptexu.stl')
    wyn['test_zawiasu_sciana6.stl'] = zapisz_lok(T6, 'test_zawiasu_sciana6.stl')
    wyn['test_zawiasu_klapka.stl'] = zapisz_lok(T7, 'test_zawiasu_klapka.stl')
    for n, ok in wyn.items(): print(f'  {n:30s} szczelne {ok}')
    assert all(wyn.values())
    # kolizje 3D w pozycji zamkniętej i otwartej (klapka, dźwignia, popychacz, półka, kryptex jako walec)
    def poz(j):
        kl = KL.translate([-H[0], -H[1], 0]).rotate([0, 0, math.degrees(TH[j])]).translate([H[0], H[1], 0])
        dz = w_wiezy(DZ, S, QQ[j], DZ_Z0); pp = w_wiezy(PPc, QQ[j], PP[j], PP_Z0)
        return kl, dz, pp
    KXW = m3.Manifold.cylinder(K.H_CALOSC - K.CZOP_H - 0.05, K.R_ZEW, K.R_ZEW, 120).translate([0, 0, KX_Z0 + K.CZOP_H + 0.05])   # nad czopami
    for j in (0, len(TH) // 2, len(TH) - 1):
        kl, dz, pp = poz(j)
        cz = [('klapka', kl), ('dźwignia', dz), ('popychacz', pp), ('półka', PL), ('kryptex', KXW)]
        for a in range(len(cz)):
            for b in range(a + 1, len(cz)):
                v = (cz[a][1] ^ cz[b][1]).volume()
                if v > 0.05: print(f'  KOLIZJA przy {np.degrees(TH[j]):.0f}°: {cz[a][0]} / {cz[b][0]} {v:.2f} mm³')
                assert v < 0.05 or {cz[a][0], cz[b][0]} in ({'klapka', 'popychacz'}, {'dźwignia', 'popychacz'})
    print('kolizje 3D (poza przegubami): 0')

    # ---------------- podglądy ----------------
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon as Pg, Circle, FancyArrowPatch
    TLO, SC, KLK, ZL = '#f7f5f0', '#8a6d4b', '#b08a5a', '#d4af5a'
    def rys_cs(ax, cs, **kw):
        for p in cs.to_polygons(): ax.add_patch(Pg(np.asarray(p), closed=True, **kw))
    fig, axs = plt.subplots(1, 3, figsize=(18, 6.8), facecolor='white')
    for ax, j, tyt in ((axs[0], 0, 'zamknięta — serwo 0°, dźwignia i popychacz w linii (blokada)'),
                       (axs[1], len(TH) // 2, f'w połowie — serwo {SERWO / 2:.0f}°'),
                       (axs[2], len(TH) - 1, f'otwarta {thd[-1]:.0f}° — serwo {SERWO:.0f}°, kryptex wyjmuje się')):
        rys_cs(ax, dziesieciokat(AIN - 0.3), fc='#eceae4', ec='#999', lw=0.8)
        rys_cs(ax, pas(range(1, 7)), fc=SC, ec='#4a3a28', lw=0.8)
        rys_cs(ax, (kl2 + u2).translate((-H[0], -H[1])).rotate(math.degrees(TH[j])).translate((H[0], H[1])), fc=KLK, ec='#4a3a28', lw=0.8)
        if j: rys_cs(ax, pas(SCIANY_KL), fc='none', ec='#4a3a28', lw=0.6, ls='--')
        ax.add_patch(Circle(H, ZW_R, fc=ZL, ec='#6a5020'))
        korpus, ucha, _ = serwo_2d(SG_KAT); rys_cs(ax, korpus + ucha, fc='none', ec='#2b56a8', lw=1, ls=':')
        for c in sl: ax.add_patch(Circle(c, SL_R, fc='#cfcfcf', ec='#555', zorder=3))
        ax.add_patch(Circle(hall, SL_R, fc='#9ad', ec='#555', zorder=3)); ax.text(*hall, 'H', ha='center', va='center', fontsize=8, zorder=4)
        ax.add_patch(Circle((0, 0), K.R_ZEW, fc=(1, 1, 1, 0.35), ec='#b8962e', lw=1.5, zorder=2))
        ax.plot(*zip(S, QQ[j]), color='#333', lw=5, solid_capstyle='round', zorder=5)
        ax.plot(*zip(QQ[j], PP[j]), color='#2b56a8', lw=3.5, solid_capstyle='round', zorder=6)
        ax.add_patch(Circle(S, 2.2, fc='#2b56a8', zorder=7))
        for c in (QQ[j], PP[j]): ax.add_patch(Circle(c, 1.2, fc='white', ec='k', zorder=8))
        if j == len(TH) - 1:
            d = kat(D(wyj))
            ax.add_patch(Circle(95 * d, K.R_ZEW, fc='none', ec='#b8962e', ls='--', lw=1.2))
            ax.add_patch(FancyArrowPatch((0, 0), tuple(80 * d), arrowstyle='-|>', mutation_scale=18, color='#b8962e', lw=2))
        for i in range(10):
            ax.text(*(AP + 9) * kat(D(36 * i)), str(i), ha='center', va='center', fontsize=10, color='#555')
        ax.set_xlim(-140, 75); ax.set_ylim(-80, 140); ax.set_aspect('equal'); ax.axis('off'); ax.set_title(tyt, fontsize=10)
    fig.suptitle(f'REBIRTH — kryptex Ø{2 * K.R_ZEW:.0f} w wieży od góry: klapka na ścianach 7, 8, 9, 0 (zawias 6|7, oś = filament), '
                 f'serwo SG90 pod kryptexem (niebieska kropka), dźwignia {RC:.0f} mm + popychacz {L_PP:.0f} mm\n'
                 'szare = słupki z czopami, H = słupek z czujnikiem Halla, kropkami = korpus serwa pod półką, '
                 'kreska przerywana = zamknięta klapka', fontsize=11, y=0.99)
    plt.tight_layout(rect=[0, 0, 1, 0.9]); plt.savefig(os.path.join(TU, 'podglad', 'kryptex_w_wiezy_gora.png'), dpi=80)

    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    fig = plt.figure(figsize=(14, 9), facecolor='#1c1a17'); ax = fig.add_subplot(projection='3d')
    tri_all, kol_all = [], []
    def rysuj(m, kol, alfa=1.0):
        me = m.to_mesh(); v = np.asarray(me.vert_properties)[:, :3]; f = np.asarray(me.tri_verts)
        tri = v[f]; nn = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); nn /= np.linalg.norm(nn, axis=1)[:, None] + 1e-9
        sw = np.clip(0.35 + 0.65 * (nn @ np.array([0.5, -0.55, 0.65])), 0.18, 1)
        c = np.array(matplotlib.colors.to_rgb(kol)); tri_all.append(tri); kol_all.append(np.c_[c * sw[:, None], np.full(len(sw), alfa)])
    j = len(TH) - 1; kl, dz, pp = poz(j)
    lin = LIN.translate([-H[0], -H[1], 0]).rotate([0, 0, math.degrees(TH[j])]).translate([H[0], H[1], 0])
    sciany = (pas(range(1, 7)).extrude(KORP - PL_Z0 - 6)).translate([0, 0, PL_Z0 + 6]) + pas(range(10)).extrude(PANEL_V - PL_Z0 - 6).translate([0, 0, PL_Z0 + 6])
    rysuj(sciany, SC, 0.35); rysuj(PL, '#d9d6cf'); rysuj(kl, KLK); rysuj(lin, ZL); rysuj(dz, '#333333'); rysuj(pp, '#2b56a8')
    serwo = (serwo_2d(SG_KAT)[0]).extrude(SG_H).translate([0, 0, LICO - SG_H]); rysuj(serwo, '#2b56a8', 0.8)
    UN = 45.0                                                     # kryptex uniesiony nad półkę, żeby było widać napęd
    kxm = m3.Manifold.cylinder(K.H_CALOSC - 7, K.R_ZEW, K.R_ZEW, 90).translate([0, 0, KX_Z0 + 4 + UN])
    rysuj(m3.Manifold.cylinder(4, K.R_ZEW, K.R_ZEW, 90).translate([0, 0, KX_Z0 + UN]), ZL); rysuj(kxm, '#efece4')
    rysuj(m3.Manifold.cylinder(3, K.R_ZEW, K.R_ZEW, 90).translate([0, 0, KX_Z0 + K.H_CALOSC - 3 + UN]), ZL)
    ax.add_collection3d(Poly3DCollection(np.concatenate(tri_all), facecolors=np.concatenate(kol_all), linewidths=0))
    ax.set_xlim(-110, 70); ax.set_ylim(-90, 90); ax.set_zlim(PL_Z0 - 30, KORP + 50); ax.set_box_aspect((180, 180, KORP + 80 - PL_Z0))
    ax.view_init(elev=28, azim=150); ax.axis('off'); ax.set_facecolor('#1c1a17')
    ax.set_title(f'klapka otwarta {thd[-1]:.0f}° (widok od strony otworu, kryptex uniesiony): półka ze słupkami, serwo pod spodem, dźwignia (czarna), popychacz (niebieski), '
                 f'kryptex Ø{2 * K.R_ZEW:.0f} × {K.H_CALOSC:.0f}', color='#e8dcc0', fontsize=11)
    plt.tight_layout(); plt.savefig(os.path.join(TU, 'podglad', 'kryptex_klapka.png'), dpi=80, facecolor='#1c1a17')
    print('zapisano STL w', K.OUT, 'i podglądy')
