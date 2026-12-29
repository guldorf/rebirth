# REBIRTH — bęben teleportu w pierścieniu 1 wieży: Ø90 z 4 kieszeniami (wersja 2, 2026-12-13; wersja 1 Ø70 z 2 kieszeniami
# jest w historii gita). Ogniwa 18650 stoją pionowo w tylnych narożnikach, więc bęben urósł do największego, jaki się mieści.
#
# Dostawy teleportu (decyzja autora 2026-12-13; docs/common.js, TELEPORT): 1) 2 baterie (po antenie) → 2) Kogut (po moście)
# → 3) Sowa (po zegarach) → 4) kapsuła z próbką (od 2026-12-23 po planetach, wcześniej zaraz po Sowie). Pozostałe
# 5 baterii jest w osobnej szkatułce. Kieszenie leżą na obwodzie w tej kolejności i bęben obraca się zawsze w jedną stronę:
#     pozycja bębna   0° — PUSTO (w oknie pełna ścianka; start gry)
#                    50° — kieszeń B1: 2 baterie-kostki 30 mm jedna na drugiej
#                   143° — kieszeń K: Kogut (ogon w bok, w stronę B1 — tam jest miejsce)
#                   216° — kieszeń S: Sowa
#                   282° — kieszeń C: kapsuła z próbką Ø25,2 × 48,2 (stojąca)
# Ścianki między kieszeniami min. 1,2 mm (przy kostkach i Kogucie najcieńsze), luz 0,4 na stronę — skrypt to sprawdza.
#
# Napęd: rurka śrubokręta (z 84–100) przechodzi dokładnie nad osią bębna, więc serwo nie może stać na osi. Stoi obok
# (18 mm w bok, w stronę ściany 1) i kręci bęben przez 2 koła zębate (moduł 1): na serwie z20, na bębnie z16 →
# bęben obraca się 1,25 × szybciej. Serwo 270° (np. MG90S 270°, wymiary jak SG90): 282° bębna = 226° serwa.
#
# Części (cad/stl/beben/):
#   drzwi_4szt_baza.stl + drzwi_4szt_sciezki.stl (1 obiekt, od 2026-12-29) — 4 panele drzwi: na bęben i na 3 fałszywe wnęki (numer ściany na plecach)
#   beben_korpus.stl (1 kolor) — bęben Ø90 × 62,2 z kołem z16 na piaście (od góry), gniazdo osi od spodu, otwór na górny trzpień
#   beben_kolo_serwa.stl — koło z20 na orczyk serwa (orczyk jednoramienny wpuszczony od góry, 2 wkręty M2 od spodu)
#   beben_dol.stl    — płyta dolna (leży na podstawie wieży): oś Ø6, podkładka, gniazdo SS49E pod kieszenią w oknie,
#                      2 słupki Ø9 do płyty górnej
#   beben_gora.stl   — płyta górna: serwo wisi na uszach (wałkiem w dół), trzpień Ø5 w koło bębna (druga podpora osi),
#                      otwór na LED 5 mm nad kieszenią w oknie, 2 wkręty M3 w słupki
# Druk: bęben dnem do stołu (kieszenie otwarte od góry, koło na górze — bez podpór); koło serwa i płyty płasko.
#
# Uruchom: python cad/beben.py [folder]   (domyślnie cad/stl/beben) + podgląd cad/podglad/beben.png
import os, sys, math
import numpy as np, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bateria import zapisz, raport, napis
import wieza as W

SEG = 128
AIN, D = W.AIN, math.radians
# --- bęben ---
R = 45.0                                  # Ø90 — największy, jaki mieści pierścień 1 (koszyki, uszy)
OS_Y = AIN - 1.5 - R                      # oś bębna 12,1 mm od osi wieży w stronę ściany 0 (szczelina do ściany 1,5)
Z_DOL, PL_T, PODK_H = 0.0, 2.5, 0.8       # płyta dolna z 0–2,5, podkładka pod bębnem 0,8
Z_B = Z_DOL + PL_T + PODK_H               # spód bębna 3,3
DNO, H = 1.6, 62.2                        # dno kieszeni 1,6; wysokość bębna → góra 65,5 (okno w ścianie 0 do 65,5)
LUZ, SCIANKA = 0.8, 1.2                   # luz na przedmiot (0,4 na stronę), najcieńsza ścianka między kieszeniami
KOSTKA, FIG_R, OGON = 30.0, 15.0, 18.1    # bateria-kostka; figurka: podstawa Ø30, ogon Koguta do 18,1 od środka (z ok. 15–42)
POZ = {'pusto': 0.0, 'B1': 50.0, 'K': 143.0, 'S': 216.0, 'C': 282.0}
KAPS_R = 12.6                             # kapsuła z próbką Ø25,2 × 48,2 (cad/kapsula.py, wersja 3)
# --- koła zębate ---
MOD, Z_BEB, Z_SER, LUZ_OSI = 1.0, 16, 20, 0.2
ROZSTAW = MOD * (Z_BEB + Z_SER) / 2 + LUZ_OSI   # 18,2
KOLO_Z0, KOLO_H = Z_B + H + 0.5, 5.0           # koła z 66–71
SER_XY = (ROZSTAW, OS_Y)                       # wałek serwa: w bok od osi bębna, w stronę ściany 1 (+x); korba jest po −x
SER_START = 17.0                               # kąt serwa dla pozycji 0° (pusto); reszta = start + pozycja / 1,25
# --- serwo (SG90 / MG90S 270°, wałkiem w dół) ---
SG_L, SG_W, SG_WAL, SG_UCHO = 22.8, 12.4, 5.9, 27.5 / 2
SG_H = 22.7                                    # od lica (strona wałka) do góry korpusu
SG_LICO_UCHO, SG_LICO_ORCZ, ORCZ_ZAGL = 4.3, 4.5, 1.5
LUZ_ORCZ = 0.20                                          # luz gniazda orczyka na stronę (autor 2026-12-19: było 0,15, za ciasno)
LICO_Z = KOLO_Z0 + KOLO_H - ORCZ_ZAGL + SG_LICO_ORCZ     # lico serwa 74
PG_Z1 = LICO_Z + SG_LICO_UCHO                            # góra płyty górnej = spód uszu 78,3
PG_Z0 = PG_Z1 - 3.0
# --- słupki, LED, Hall ---
SLUPKI = [(38.0, -24.0), (-38.0, -24.0)]
SLUP_D = 9.0
WNEKI = (2, 6, 8)                              # ściany z fałszywą wnęką (cad/wneki_imitacje.py)
R_OKNO = 28.0                                  # środek przedmiotu w kieszeni w oknie od osi bębna (LED nad, SS49E pod)
LED_D = 5.1


def walec(r, h, x=0.0, y=0.0, z=0.0, seg=SEG):
    return m3.Manifold.cylinder(h, r, r, seg).translate([x, y, z])


def kolo2d(r, x=0.0, y=0.0, n=SEG): return m3.CrossSection.circle(r, n).translate([x, y])


def prost2d(x0, x1, y0, y1): return m3.CrossSection.square([x1 - x0, y1 - y0]).translate([x0, y0])


# ---------------- kieszenie (2D, kieszeń wzdłuż +x, otwarta na obwodzie) ----------------
def kieszen_B():
    w = KOSTKA + LUZ
    x1 = math.sqrt(R * R - (w / 2) ** 2) - 0.6           # zewnętrzne narożniki kostek 0,6 mm w środku obrysu bębna
    return prost2d(x1 - w, R + 5, -w / 2, w / 2), x1 - w


def kieszen_F(ogon):
    r = FIG_R + LUZ / 2
    rc = R - 0.8 - r
    s = kolo2d(r, rc) + prost2d(rc, R + 5, -r, r)
    if ogon:   # ogon Koguta w bok (+y) na szerokości ±7 — przeciągnięty do obwodu, żeby figurka wyszła prosto
        s += prost2d(rc - 7 - LUZ / 2, R + 5, 0, OGON + LUZ / 2)
    return s, rc


def kieszenie_2d():
    """wszystkie kieszenie w układzie bębna w pozycji 0° (pusto w oknie, okno = +y). Kieszeń p wjeżdża do okna,
    gdy bęben obróci się o POZ[p] przeciwnie do zegara (patrząc z góry)."""
    b, _ = kieszen_B(); k, _ = kieszen_F(True); s, _ = kieszen_F(False)
    rk = KAPS_R + LUZ / 2; rc = R - 0.8 - rk
    c = kolo2d(rk, rc) + prost2d(rc, R + 5, -rk, rk)
    out = {}
    for p, ks in (('B1', b), ('K', k), ('S', s), ('C', c)):
        out[p] = ks.rotate(90 - POZ[p])                    # oś kieszeni (+x) → kierunek 90° − poz (od +x, CCW)
    return out


# ---------------- koło zębate (ewolwenta) ----------------
def kolo_zebate(z, m=MOD, luz=0.1, n_ew=12):
    rp = m * z / 2; rb = rp * math.cos(D(20)); ra = rp + m; rf = rp - 1.25 * m
    inv = lambda a: math.tan(a) - a
    t_p = math.pi / (2 * z) - luz / (2 * rp)                # połowa grubości zęba na kole podziałowym (kąt), z luzem
    a_p = math.acos(rb / rp); th0 = t_p + inv(a_p)          # kąt środka zęba do początku ewolwenty
    pkt = []
    for k in range(z):
        c = 2 * math.pi * k / z
        bok = []
        for j in range(n_ew + 1):
            r = max(rb, rf) + (ra - max(rb, rf)) * j / n_ew
            a = math.acos(min(1.0, rb / r)); th = th0 - inv(a)
            bok.append((r, th))
        lewa = [(r * math.cos(c - th), r * math.sin(c - th)) for r, th in bok]
        prawa = [(r * math.cos(c + th), r * math.sin(c + th)) for r, th in reversed(bok)]
        pkt += [(rf * math.cos(c - th0 - 0.02), rf * math.sin(c - th0 - 0.02))] + lewa + prawa + \
               [(rf * math.cos(c + th0 + 0.02), rf * math.sin(c + th0 + 0.02))]
    cs = m3.CrossSection([pkt], m3.FillRule.Positive)
    return cs + kolo2d(rf + 0.01, n=96)


# ---------------- dokładane drzwi na pełnej ściance (pozycja 0°) ----------------
# Autor 2026-12-29: wzorek ma być na osobnym, dokładanym dwukolorowym panelu, „coś jak imitacja drzwi”, i bogatszy. Bęben jest jednokolorowy
# z wgłębieniem na panel; ten sam panel idzie na 3 fałszywe wnęki, więc 4 okna wyglądają jednakowo. Panel: wycinek walca Ø90 grubości 2 mm,
# lico równo z bębnem (nic nie wystaje), pole skrzydeł 0,4 mm niżej, paski wklęsłe 0,4. Klei się od przodu; na plecach numer ściany.
DR_U, DR_Z0, DR_Z1, DR_T = 18.15, 5.55, 65.3, 2.0        # pół szerokości (cięciwa), dół, góra (współrzędne wieży), grubość
DR_KLEJ, DR_LUZ = 0.1, 0.2                               # miejsce na klej przed i za panelem, luz boków we wgłębieniu
WZ_SZER, WZ_SZER2, WZ_WKL, WZ_GR = 2.03, 1.5, 0.4, 0.8   # paski: zewnętrzny (jak na wieży), wewnętrzne, głębokość, grubość koloru

def wzor_2d():
    """(paski, wgłębione pole skrzydeł) na rozwinięciu walca: u po łuku, v = z wieży; symetryczne, więc odbicie wieży nic nie zmienia"""
    def linia(p, w):
        c = m3.CrossSection.batch_boolean([m3.CrossSection.batch_hull([kolo2d(w / 2, *q, 24) for q in ab]) for ab in zip(p[:-1], p[1:])], m3.OpType.Add)
        return c + c.mirror([1, 0])
    szesc = lambda r: m3.CrossSection([[(r * math.sin(D(60 * i)), 38 + r * math.cos(D(60 * i))) for i in range(6)]], m3.FillRule.NonZero)
    B2 = WZ_SZER2
    cs = [linia([(15.2, 0), (15.2, 55.8), (10, 61), (-.1, 61)], WZ_SZER),                                        # futryna
          linia([(10.7, 0), (10.7, 24.5), (8.2, 27), (8.2, 33.5), (10.7, 36), (10.7, 51.8), (6, 56.5), (-.1, 56.5)], B2),   # skrzydła
          linia([(7.4, 0), (7.4, 20.2), (3.2, 24.4), (3.2, 28.4)], B2), linia([(3.9, 0), (3.9, 16.6), (2.0, 18.5), (-.1, 18.5)], B2),
          linia([(7.4, 42), (7.4, 49.2), (3.6, 53), (3.6, 47.6)], B2), linia([(0, 18.5), (0, 32)], B2), linia([(0, 44), (0, 56.5)], B2),   # spoina
          szesc(6.6) - szesc(6.6 - B2 / W.C18 * W.C18 / math.cos(D(30))), kolo2d(2.0, 0, 38, 32)]                    # zamek
    pole = m3.CrossSection.batch_hull([m3.CrossSection([[(-13.1, 0), (13.1, 0), (13.1, 54.9), (9.1, 58.9), (-9.1, 58.9), (-13.1, 54.9)]], m3.FillRule.NonZero)]) - szesc(7.6)
    return m3.CrossSection.batch_boolean(cs, m3.OpType.Add), pole

def nawin(cs, g0, g1):
    """płaski rysunek → warstwa od g0 do g1 pod licem panelu, nawinięta na walec, w stronę okna (ściana 0), współrzędne wieży"""
    r0 = R - DR_KLEJ
    def w(v):
        v = np.array(v); r = r0 - g1 + v[:, 2]; a = -v[:, 0] / r0          # minus: bez niego bryła wychodzi wywrócona
        return np.stack([r * np.sin(a), OS_Y + r * np.cos(a), v[:, 1]], 1)
    return cs.extrude(g1 - g0).refine_to_length(1.2).warp_batch(w)

def drzwi(nr=''):
    """(baza, paski) panelu drzwi w położeniu na bębnie (okno = +y); nr = numer ściany wgłębiony na plecach"""
    r0 = R - DR_KLEJ
    p = (walec(r0, DR_Z1 - DR_Z0, 0, OS_Y, DR_Z0, 256) - walec(r0 - DR_T, 90, 0, OS_Y, 0, 256)) ^ m3.Manifold.cube([2 * DR_U, 60, 90]).translate([-DR_U, OS_Y, 0])
    cs, pole = wzor_2d(); p -= nawin(pole, -0.5, WZ_WKL)
    paski = nawin(cs, WZ_WKL, WZ_WKL + WZ_GR) ^ p; baza = p - nawin(cs, -0.5, WZ_WKL + WZ_GR)
    if nr: baza -= nawin(napis(nr, 12, 14).translate([0, 9 + 6]), DR_T - 0.4, DR_T + 1)   # patrząc od tyłu lustrzany w nawinięciu, więc czytelny
    return baza, paski

def wglebienie(dol=DR_Z0 - 0.15, gora=80.0):
    """to, co panel zabiera z bębna albo z wkładki wnęki (z luzem)"""
    u = DR_U + DR_LUZ
    return (walec(R + 3, gora - dol, 0, OS_Y, dol, 256) - walec(R - 2 * DR_KLEJ - DR_T, 90, 0, OS_Y, 0, 256)) ^ m3.Manifold.cube([2 * u, 60, 90]).translate([-u, OS_Y, 0])


# ---------------- części ----------------
def beben():
    b = walec(R, H, z=Z_B)
    for p, ks in kieszenie_2d().items():
        b -= ks.extrude(H).translate([0, 0, Z_B + DNO])
    b += walec(6.0, KOLO_Z0 - (Z_B + H) + 0.01, z=Z_B + H - 0.01)                       # dystans pod kołem
    b += kolo_zebate(Z_BEB).extrude(KOLO_H).translate([0, 0, KOLO_Z0])
    b -= walec(3.2, 8.0, z=Z_B - 0.01)                                                    # gniazdo osi Ø6 od spodu
    b -= walec(2.7, 5.0, z=KOLO_Z0 + KOLO_H - 4.5)                                        # górny trzpień Ø5 od góry
    return b.translate([0, OS_Y, 0]) - wglebienie()


def kolo_serwa():
    k = kolo_zebate(Z_SER).extrude(KOLO_H)
    orcz = kolo2d(3.75 + LUZ_ORCZ, n=48) + prost2d(-2.9 - LUZ_ORCZ, 2.9 + LUZ_ORCZ, 0, 17.5 + LUZ_ORCZ)   # orczyk jednoramienny + luz
    k -= orcz.extrude(ORCZ_ZAGL + 0.01).translate([0, 0, KOLO_H - ORCZ_ZAGL])
    k -= walec(2.3, KOLO_H + 1, z=-0.5)                                                   # przelot na wkręt wałka
    for y in (8.0, 13.0): k -= walec(0.8, KOLO_H + 1, y=y, z=-0.5)                       # 2 wkręty M2 w ramię orczyka
    return k   # w układzie wałka serwa, z = 0 … KOLO_H


def obrys_dolu():
    cs = kolo2d(R + 3.0, 0, OS_Y)
    for (x, y) in SLUPKI: cs += kolo2d(SLUP_D / 2 + 3, x, y)
    cs = cs ^ W.dziesieciokat(AIN - 0.5)
    for c in W.KOSZ_NAR:                                                                   # ramki koszyków 18650
        k2, wew, _ = W.koszyk_2d(c); cs -= (k2 + wew).offset(0.6, m3.JoinType.Round)
    for c in W.USZY[0]:                                                                    # uszy łączenia na dole
        cs -= kolo2d(W.USZY_R + 0.8, *(AIN / W.C18 * W.kat(D(c))))
    cs -= (W.klucz_uchwyt() ^ W.pryzma(kolo2d(80), Z_DOL - 0.3, Z_DOL + PL_T + 0.3)).project().offset(0.6, m3.JoinType.Round)   # uchwyt klucza zasilania
    return cs


def dol():
    p = obrys_dolu().extrude(PL_T).translate([0, 0, Z_DOL])
    p += walec(7.0, PODK_H + 0.01, 0, OS_Y, Z_DOL + PL_T - 0.01)                          # podkładka Ø14 (bęben się na niej kręci)
    p += walec(3.0, 7.5, 0, OS_Y, Z_DOL + PL_T + PODK_H - 0.01)                            # oś Ø6
    for (x, y) in SLUPKI:
        p += walec(SLUP_D / 2, PG_Z0 - (Z_DOL + PL_T) + 0.01, x, y, Z_DOL + PL_T - 0.01)
        p -= walec(1.25, 12, x, y, PG_Z0 - 12 + 0.01)                                     # M3 samogwintujący od góry
    p -= (W.klucz_uchwyt() ^ W.pryzma(kolo2d(80), Z_DOL + 5, PG_Z0)).project().offset(0.4, m3.JoinType.Round).extrude(PG_Z0).translate([0, 0, Z_DOL])   # słupek mija uchwyt klucza
    # SS49E (TO-92S 4 × 3 × 1,5) czołem do góry pod środkiem przedmiotu w oknie; kanał na nóżki do tyłu (w stronę osi)
    hx, hy = 0.0, OS_Y + R_OKNO
    p -= m3.Manifold.cube([4.4, 2.0, 1.7]).translate([hx - 2.2, hy - 1.0, Z_DOL + PL_T - 1.7 + 0.01])
    p -= m3.Manifold.cube([4.4, 14.0, 1.2]).translate([hx - 2.2, hy - 15.0, Z_DOL + PL_T - 1.2 + 0.01])
    return p


def serwo_obrys(luz=0.0):
    """korpus serwa (do kontroli i okna w płycie): wałek w SER_XY, korpus w stronę −y"""
    sx, sy = SER_XY
    k = m3.Manifold.cube([SG_W + 2 * luz, SG_L + 2 * luz, SG_H]).translate([sx - SG_W / 2 - luz, sy + SG_WAL - SG_L - luz, LICO_Z])
    ucho = m3.Manifold.cube([5.0, 32.5, 2.5]).translate([sx - 2.5, sy + SG_WAL - SG_L / 2 - 16.25, PG_Z1])
    return k + ucho


def gora():
    sx, sy = SER_XY
    srodek_ser = sy + SG_WAL - SG_L / 2
    pts = [kolo2d(SLUP_D / 2 + 3, x, y, 48) for (x, y) in SLUPKI] + [
        kolo2d(6.0, 0, OS_Y, 48), kolo2d(LED_D / 2 + 3, 0, OS_Y + R_OKNO, 48),
        prost2d(sx - SG_W / 2 - 3, sx + SG_W / 2 + 3, srodek_ser - 18.5, srodek_ser + 18.5)]
    obr = m3.CrossSection.batch_hull(pts) ^ W.dziesieciokat(AIN - 0.5)
    obr -= W.prost_sc(W.SC_KORBA, -18.5, 18.5, 73, 97, W.GR, W.GR + 38).project().offset(1.0, m3.JoinType.Round)   # mostek korby
    for c in W.KOSZ_NAR:                                                                                            # koszyki 18650 (do z 79)
        k2, wew, _ = W.koszyk_2d(c); obr -= (k2 + wew).offset(0.8, m3.JoinType.Round)
    p = obr.extrude(PG_Z1 - PG_Z0).translate([0, 0, PG_Z0])
    p -= m3.Manifold.cube([SG_W, SG_L, 10]).translate([sx - SG_W / 2, sy + SG_WAL - SG_L, PG_Z0 - 1])   # okno na korpus
    for s in (-1, 1): p -= walec(1.0, 6, sx, srodek_ser + s * SG_UCHO, PG_Z0 - 1)                       # wkręty uszu
    p -= walec(LED_D / 2, 6, 0, OS_Y + R_OKNO, PG_Z0 - 1)                                                # LED w dół
    p -= walec(LED_D / 2 + 0.5, 1.01, 0, OS_Y + R_OKNO, PG_Z1 - 1.0)                                     # kołnierz LED od góry
    for (x, y) in SLUPKI: p -= walec(1.7, 6, x, y, PG_Z0 - 1)                                            # M3
    p += walec(2.5, PG_Z0 - (KOLO_Z0 + KOLO_H - 4.0) + 0.01, 0, OS_Y, KOLO_Z0 + KOLO_H - 4.0)           # trzpień Ø5 w koło bębna
    return p


def kostki(poz):
    """2 kostki w kieszeni B1 przy pozycji bębna poz (do kontroli)"""
    _, x0 = kieszen_B()
    k = m3.Manifold.cube([KOSTKA, KOSTKA, 2 * KOSTKA]).translate([x0 + LUZ / 2, -KOSTKA / 2, Z_B + DNO + 0.05])
    return k.rotate([0, 0, 90 - POZ['B1'] + poz]).translate([0, OS_Y, 0])


if __name__ == '__main__':
    tu = os.path.dirname(os.path.abspath(__file__))
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(tu, 'stl', 'beben')
    os.makedirs(out, exist_ok=True)
    b, ks, d, g = beben(), kolo_serwa(), dol(), gora()
    DZ = {0: 'bęben', **{i: 'wnęka' for i in WNEKI}}; PD = {i: drzwi(str(i)) for i in DZ}; bz, bs = PD[0]
    # komplet 4 paneli: każdy odwrócony w tę stronę, w którą patrzy w (odbitej) wieży — kolor filamentu duo zależy od kierunku
    komplet = [m3.Manifold.compose([W.odbij(PD[i][k].translate([0, 37 - OS_Y - R, -DR_Z0]).rotate([0, 0, -36 * i])) for i in DZ]) for k in (0, 1)]
    print('drzwi: baza / paski', round((bz ^ bs).volume(), 3), '| panel / bęben', round(((bz + bs) ^ b).volume(), 3), '| paski', round(bs.volume() / 1000, 2), 'cm³ w', len(bs.decompose()), 'częściach, baza w', len(bz.decompose()))
    r_ = np.hypot(*(np.asarray((bz + bs).to_mesh().vert_properties)[:, :2] - [0, OS_Y]).T); print('  promień panelu', r_.min().round(2), '…', r_.max().round(2), '(bęben', R, ')')
    for n, m in [('beben_korpus', W.do_stl(b.translate([0, -OS_Y, -Z_B]))), ('drzwi_4szt_baza', W.do_stl(komplet[0])), ('drzwi_4szt_sciezki', W.do_stl(komplet[1])), ('beben_kolo_serwa', ks), ('beben_dol', W.odbij(d)),
                 ('beben_gora', W.odbij(g).rotate([180, 0, 0]).translate([0, 0, PG_Z1]))]:   # płyty odbite jak wieża (2026-12-24); bęben i koło serwa bez odbicia
        raport(n, m); zapisz(m, os.path.join(out, n + '.stl'))
    for f in ('beben_kolo.stl', 'beben.stl', 'beben_baza.stl', 'beben_sciezki.stl'):                      # stare nazwy
        if os.path.exists(os.path.join(out, f)): os.remove(os.path.join(out, f))

    def kol(a, c): return round((a ^ c).volume(), 3)
    b_w = (b + bz + bs).mirror([1, 0, 0])   # kontrole w układzie nieodbitej wieży: prawdziwy bęben w odbitej wieży = odbity bęben tutaj, obroty w drugą stronę
    obrot = lambda m, a: m.translate([0, -OS_Y, 0]).rotate([0, 0, a]).translate([0, OS_Y, 0])
    ks_w = ks.translate([SER_XY[0], SER_XY[1], KOLO_Z0])
    P1 = W.pierscien1()
    print('\n== kontrola (mm³) ==')
    # 1) kieszenie: ścianki między nimi ≥ SCIANKA, każda kieszeń w obrysie bębna
    K2 = kieszenie_2d(); naz = list(K2)
    for i, p in enumerate(naz):
        for q in naz[i + 1:]:
            pole = (K2[p].offset(SCIANKA / 2 - 0.01, m3.JoinType.Round) ^ K2[q].offset(SCIANKA / 2 - 0.01, m3.JoinType.Round)
                    ^ kolo2d(R + 0.5)).area()
            if pole > 1e-3: print(f'  !! kieszenie {p}/{q}: ścianka < {SCIANKA} mm ({pole:.2f} mm²)')
    print('  ścianki między kieszeniami ≥', SCIANKA, 'mm: sprawdzone')
    zap = [round((ks.offset(SCIANKA - 0.02, m3.JoinType.Round) ^ wglebienie().translate([0, -OS_Y, 0]).slice(30.0)).area(), 3) for ks in K2.values()]
    print('  wgłębienie drzwi bliżej niż', SCIANKA, 'mm od kieszeni (mm²):', zap)
    # 2) w oknie: pozycja 0° bez kieszeni; inne pozycje — kieszeń na środku okna
    ok_pol = math.degrees(math.atan(W.OKNO[0] / (AIN - OS_Y)))
    for p, a in POZ.items():
        kat_okna = 90.0
        widac = []
        for q, ksz in K2.items():
            kk = ksz.rotate(a)   # obrót bębna o a (CCW)
            klin = m3.CrossSection([[(0, 0), (R + 6) * np.array([math.cos(D(kat_okna - ok_pol)), math.sin(D(kat_okna - ok_pol))]),
                                     (R + 6) * np.array([math.cos(D(kat_okna + ok_pol)), math.sin(D(kat_okna + ok_pol))])]],
                                   m3.FillRule.Positive) ^ (kolo2d(R + 6) - kolo2d(R - 3))
            if (kk ^ klin).area() > 0.01: widac.append(q)
        print(f'  pozycja {a:5.1f}° ({p}): w oknie widać {widac or "pełną ściankę"} | serwo {SER_START + a * Z_BEB / Z_SER:5.1f}°')
    # 3) bęben i koła w każdej pozycji co 2° — z pierścieniem 1, płytami, kołem serwa
    m_p1 = m_pl = m_ks = 0.0
    for a in np.arange(0, POZ['C'] + 2, 2.0):
        bb = obrot(b_w, -a)
        m_p1 = max(m_p1, kol(bb, P1)); m_pl = max(m_pl, kol(bb, d + g))
        ka = ks_w.translate([-SER_XY[0], -SER_XY[1], 0]).rotate([0, 0, 180 / Z_SER + a * Z_BEB / Z_SER]).translate([SER_XY[0], SER_XY[1], 0])
        m_ks = max(m_ks, kol(bb, ka))
    print(f'  obrót 0…{POZ["C"]:.0f}° co 2°: bęben / pierścień 1 {m_p1} | / płyty {m_pl} | / koło serwa {m_ks}')
    # 4) stałe części między sobą i z wieżą
    S = serwo_obrys()
    print('  płyty / pierścień 1:', kol(d + g, P1), '| koło serwa / pierścień 1, płyty:', kol(ks_w, P1), kol(ks_w, d + g),
          '| serwo / pierścień 1, płyta dolna, bęben:', kol(S, P1), kol(S, d), kol(S, b_w))
    def wzdluz(r, g0, g1):
        return m3.Manifold.cylinder(g1 - g0, r, r, 48).rotate([90, 0, 0]).translate([0, W.AP - g0, W.SRUBA_V])
    AN = W.AN
    SR = wzdluz(AN.NAKR_KOL_D / 2, W.GR, W.GR + 2) + wzdluz(AN.NAKR_D / 2, W.GR, W.GR + 10) + wzdluz(AN.RURA_D / 2 + 2.4, W.GR, AN.LEJEK_H + 6) \
        + wzdluz(AN.RURA_D / 2, W.GR, 2 * W.AP - W.GR) + wzdluz(AN.RURA_D / 2 + 2.0, 2 * W.AP - W.GR - 6, 2 * W.AP - W.GR)
    KOR = W.prost_sc(W.SC_KORBA, -18.5, 18.5, 73, 97, W.GR + 0.01, W.GR + 38)
    KOSZ = m3.Manifold()
    KOSZ += W.pryzma(W.koszyki_2d()[1].offset(-0.1), 0.0, 79.0)
    wsz = b_w + d + g + ks_w + S
    print('  śrubokręt / bęben, płyty, serwo:', kol(SR, wsz), '| korba z mostkiem / całość:', kol(KOR, wsz),
          '| ogniwa w koszykach / całość:', kol(KOSZ, wsz))
    # 5) zawartość kieszeni: kostki i figurki w swoich kieszeniach
    print('  2 kostki w B1 / bęben:', kol(kostki(0), b), '| góra kostek z', round(Z_B + DNO + 0.05 + 2 * KOSTKA, 1), '(góra okna', W.OKNO[2], ')')
    print(f'  koła: z{Z_BEB} / z{Z_SER}, moduł {MOD}, rozstaw {ROZSTAW} | lico serwa z {LICO_Z:.1f}, góra serwa z {LICO_Z + SG_H:.1f} '
          f'(rurka śrubokręta od z {W.SRUBA_V - AN.RURA_D / 2:.0f}, wałek serwa {SER_XY[0]:.1f} mm w bok od niej)')
    bb = b.bounding_box(); print(f'  bęben: z {bb[2]:.1f}–{bb[5]:.1f}, oś {OS_Y:.1f} mm od osi wieży; płyta górna z {PG_Z0:.1f}–{PG_Z1:.1f}')

    # ---------------- podgląd ----------------
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon as Pg, Circle
    ZL, CIE, TLO = '#c9a24a', '#3a2e22', '#120f0b'
    fig, axs = plt.subplots(1, 3, figsize=(17, 6.4), facecolor=TLO)
    def rys(ax, cs, **kw):
        for poly in cs.to_polygons(): ax.add_patch(Pg(np.asarray(poly), closed=True, **kw))
    for j, (ax, a, tyt) in enumerate(zip(axs[:2], (0.0, POZ['K']), ('start: pozycja 0° — w oknie pełna ścianka', 'pozycja 143° — Kogut w oknie'))):
        ax.set_facecolor(TLO); ax.set_aspect('equal'); ax.axis('off'); ax.set_title(tyt, color=ZL, fontsize=10)
        rys(ax, W.dziesieciokat(W.AP) - W.dziesieciokat(AIN), fc='#5a4a38', ec='none')
        rys(ax, obrys_dolu(), fc='#2a231b', ec='#4a3d2e')
        przekr = b.slice(Z_B + 20).translate([0, -OS_Y]).rotate(a).translate([0, OS_Y])
        rys(ax, przekr, fc='#8a6b45', ec='#c9a24a', lw=0.5)
        for p, ksz in K2.items():
            c = np.asarray(ksz.rotate(a).translate([0, OS_Y]).bounds())
            sr = ksz.rotate(a).translate([0, OS_Y])
            pol = sr ^ kolo2d(R - 2, 0, OS_Y)
            if pol.area() > 0:
                bx = pol.bounds(); ax.text((bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2, p, color='#f4f2ea', ha='center', va='center', fontsize=11)
        rys(ax, W.koszyki_2d()[1], fc='#1f6fd1', ec='none', alpha=0.8)
        ax.add_patch(Circle(SER_XY, 6.0, fc='none', ec='#e8e4dc', ls='--'))
        ax.plot([-W.OKNO[0], W.OKNO[0]], [AIN + 1.5, AIN + 1.5], color='#f4f2ea', lw=4)
        ax.text(0, AIN + 6, 'okno (ściana 0)', color='#f4f2ea', ha='center', fontsize=9)
        ax.set_xlim(-68, 68); ax.set_ylim(-68, 72)
    ax = axs[2]; ax.set_facecolor(TLO); ax.set_aspect('equal'); ax.axis('off')
    ax.set_title('z boku (przekrój przez oś bębna i wałek serwa)', color=ZL, fontsize=10)
    cut = lambda m: m.rotate([-90, 0, 0]).slice(-OS_Y)   # płaszczyzna y = OS_Y, (x, z)
    for m, kol_ in ((d, '#5a4a38'), (g, '#6b5a44'), (b, '#8a6b45'), (ks_w, '#c9a24a'), (S, '#2f5f9e'), (SR, '#e2b23a')):
        try: rys(ax, cut(m), fc=kol_, ec='#120f0b', lw=0.4)
        except Exception: pass
    rys(ax, cut(P1), fc='#3a3128', ec='none')
    ax.set_xlim(-65, 65); ax.set_ylim(-5, 112)
    fig.suptitle('bęben teleportu Ø90, 4 kieszenie: pusto 0° → 2 baterie 50° → Kogut 143° → Sowa 216° → kapsuła 282°; serwo 270° obok, koła z20 → z16',
                 color=ZL, fontsize=11)
    plt.tight_layout(); fig.savefig(os.path.join(tu, 'podglad', 'beben.png'), dpi=85, facecolor=TLO); plt.close(fig)
    print('ok')
