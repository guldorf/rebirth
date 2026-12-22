# REBIRTH — kryptex do druku (krok 7; decyzja autora 2026-12-13: „biały, a dwie tarcze i liczby złote”).
# Wersja 2 (2026-12-13, decyzje autora: liczby zostają 1–20, kryptex większy, klapka na 4 ścianach 7, 8, 9, 0, serwo pod
# kryptexem): Ø80 × 62 mm, stoi w środku wieży na 3 słupkach półki (cad/kryptex_klapka.py) — czopy słupków wchodzą
# w dołki tarczy dolnej, więc kryptex stoi zawsze tak samo (linia odczytu w stronę otworu) i da się go wyjąć:
# unieść o 2 mm i wysunąć przez otwartą klapkę. 5 pierścieni z liczbami 1–20, kod od góry 11 · 10 · 8 · 3 · 15.
# W środku szuflada Ø51 × ok. 55 mm (zwinięte wyblakłe zdjęcie, krótszy bok ok. 45 mm).
#
# Mechanizm (oś pionowa z, spód z = 0, kąt 0° = szczelina = linia odczytu ze znacznikami na tarczach):
#   OBUDOWA (biała) — rura zew. Ø59,6 z kołnierzem Ø65 u góry; podłużna szczelina od dolnego zęba do góry.
#   TARCZA DOLNA (złota) — Ø80 × 4, gniazdo na dół rury (klej), od spodu 3 dołki na czopy słupków i gniazdo na magnes
#     6×3 nad słupkiem z czujnikiem Halla (wykrywa wyjęcie kryptexu), znacznik.
#   PIERŚCIENIE (białe + złote liczby) — nasuwane na rurę od dołu; w otworze rowek obwodowy na ząb szuflady i jedna
#     osiowa bramka pod liczbą z kodu. Pierścień i jego liczby to jeden obiekt z 2 częściami (AMS).
#   SZUFLADA (biała) — rura w obudowie z 5 zębami w szczelinie; każdy ząb siedzi w rowku swojego pierścienia.
#     Wysuwa się do góry tylko, gdy wszystkie bramki stoją przy szczelinie (kod na linii odczytu).
#   TARCZA GÓRNA (złota) — Ø80 × 3, przyklejona na szufladę (gniazdo), znacznik nad szczeliną; za nią się ciągnie.
#   Od 2026-12-21 szuflada ma OKNO 30 mm naprzeciw zębów (w obudowie zasłonięte) — przez nie wkłada się i wyjmuje zdjęcie.
#   Wersja 3 (2026-12-22): między liczbami złote trójkąty (od góry i od dołu); KLIK co liczbę — w rurze pod każdym pierścieniem
#   sprężysty języczek z garbem (naprzeciw szczeliny), w otworze pierścienia 20 rowków; zęby szuflady zaokrąglone; markery:
#   klin w gnieździe tarczy dolnej / wycięcie w dole rury (180°) i klin tarczy górnej / wycięcie szuflady nad zębami (0°) —
#   tarcze wchodzą tylko w jednym położeniu; numer 1–5 na spodzie każdego pierścienia (kolejność, 1 = góra).
# Montaż: szuflada w obudowę (zęby w szczelinie) → pierścienie od dołu, od 1 (góra) do 5, bramkami do szczeliny
#   (zęby przechodzą przez bramki do rowków) → tarcza dolna na klej. Tarcza górna na klej na szufladę.
# Druk: obudowa kołnierzem do stołu (plik już obrócony), reszta tak jak w pliku; bez podpór.
# Uruchom: python cad/kryptex.py → cad/stl/kryptex/ + podgląd cad/podglad/kryptex.png
import os, sys, math
import numpy as np, manifold3d as m3, trimesh
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bateria
from bateria import napis

TU = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(TU, 'stl', 'kryptex'); os.makedirs(OUT, exist_ok=True)
bateria.FONT = r'C:\Windows\Fonts\arialbd.ttf'

KOD = [11, 10, 8, 3, 15]              # od górnego pierścienia (1) do dolnego (5)
R_ZEW = 40.0                          # pierścienie i tarcze Ø80 (2026-12-13: powiększony, klapka na 4 ścianach)
R_RURA, GR_RURA = 29.8, 2.4           # obudowa: zew. r, ścianka
R_OTW = 30.0                          # otwór pierścienia (luz 0,2 na rurze)
R_ROWEK = 32.0                        # rowek i bramka w pierścieniu
ROWEK_H = 4.0                         # wysokość prostej części rowka (nad nią faza 45° — druk bez podpór)
BRAMKA_W = 5.0                        # szerokość bramki (ząb 4 + luz)
R_SZUF, GR_SZUF = 27.1, 1.6           # szuflada: zew. r (luz 0,3 do obudowy), ścianka
DNO_SZUF = 1.2
OKNO_W = 30.0                         # okno w szufladzie (szerokość cięciwy), naprzeciw zębów
ZAB_W, ZAB_H, R_ZAB = 4.0, 3.0, 31.6  # ząb: szerokość, wysokość, zasięg
SZCZ_W = 4.6                          # szczelina obudowy
H_PIER, ODST = 10.2, 0.3               # pierścień, odstęp
TD_H, TD_GN = 4.0, 1.2                # tarcza dolna: grubość, gniazdo na rurę
TG_H, TG_GN = 3.0, 1.0                # tarcza górna: grubość, gniazdo na szufladę
KOL_R, KOL_H = 32.5, 2.0              # kołnierz obudowy
LICZ_H, LICZ_MAXL, LICZ_GL = 6.5, 9.5, 0.6
MAG_D, MAG_H = 6.3, 3.2               # magnes 6×3 w tarczy dolnej (od spodu) nad słupkiem z czujnikiem Halla
# --- wersja 3 (autor 2026-12-22, po wydruku i sklejeniu): trójkąty między liczbami, klik co pozycję, zaokrąglone zęby,
#     markery do klejenia (wpusty tarcz, numery pierścieni) ---
TROJ_W, TROJ_H, TROJ_M = 2.2, 3.0, 0.4   # trójkąty między liczbami: podstawa, wysokość, odstęp od krawędzi pierścienia
KLIK_KAT = 180.0                       # języczek zatrzasku w obudowie naprzeciw szczeliny (szczelina = 0°)
KLIK_Z0, KLIK_Z1 = 0.4, 2.9            # pas języczka i rowków od spodu pierścienia (pod rowkiem na ząb)
KLIK_GR, KLIK_SL = 1.2, 0.6            # grubość języczka, (dawna) szczelina wokół
KLIK_SL_G, KLIK_SL_D, KLIK_SL_K = 1.4, 1.0, 1.4   # autor 2026-12-22: szersze szczeliny (łatwiej wyjąć podpory) — nad, pod, na wolnym końcu (mm)
KLIK_A0, KLIK_A1 = -15.7, 4.3          # łuk języczka wokół KLIK_KAT (nasada przy −16°, wolny koniec +4°), garb na 0°
GARB_R, GARB_C = 0.6, R_RURA - 0.15    # garb: walec r 0,6, środek tak, że wystaje 0,25 ponad rurę (do 30,25)
ROW_KL = (0.7, 0.45)                   # rowki zatrzasku w otworze pierścienia: pół szerokości, głębokość (20 co 18°)
WPUST_W, WPUST_H = 1.6, 1.0            # wpusty do klejenia: szerokość, wysokość (wycięcie w rurze/szufladzie, klin w tarczy)
# Słupki półki w układzie wieży (cad/kryptex_klapka.py): (promień, kąt jak w docs/model.html — 0° = ściana 0, w prawo).
# Dobrane tak, żeby nie wchodziły w drogę dźwigni i popychaczowi; kryptex stoi linią odczytu na kąt KAT_ODCZYT.
KAT_ODCZYT = 315.0                    # linia odczytu (szczelina, znaczniki) patrzy w otwór klapki (między ścianami 8 i 9)
SLUPKI = [(27.0, 150.0), (30.0, 265.0), (33.0, 30.0)]
SLUPEK_HALL = (30.0, 90.0)
CZOP_R0, CZOP_R1, CZOP_H = 3.0, 1.5, 1.5   # czop słupka (stożek ścięty); dołek w tarczy z luzem 0,3
def w_kryptex(r, a):                  # punkt wieży (r, kąt) → (x, y) w układzie kryptexu (oś x = linia odczytu)
    k = math.radians(KAT_ODCZYT - a); return (r * math.cos(k), r * math.sin(k))
SEG = 180

Z_PIER0 = TD_H + ODST                                    # spód dolnego pierścienia (5)
def z_pier(k): return Z_PIER0 + (5 - k) * (H_PIER + ODST)  # spód pierścienia k (1 = góra)
Z_KOL = z_pier(1) + H_PIER + ODST                        # spód kołnierza
Z_RURA_GORA = Z_KOL + KOL_H
Z_RURA_DOL = TD_H - TD_GN
Z_TG = Z_RURA_GORA + 0.2                                 # spód tarczy górnej
Z_SZUF_DOL = Z_RURA_DOL + 0.2
Z_SZUF_GORA = Z_TG + TG_GN
H_CALOSC = Z_TG + TG_H


def walec(r, h, z0=0.0, r2=None, n=SEG):
    return m3.Manifold.cylinder(h, r, r if r2 is None else r2, n).translate([0, 0, z0])

def pudlo(x0, x1, y0, y1, z0, z1):
    return m3.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])

def znacznik(z0, h):
    # trójkątne wcięcie w krawędzi tarczy na kącie 0° (linia odczytu), czubkiem do środka
    t = m3.CrossSection([[(R_ZEW - 3.2, 0), (R_ZEW + 1, -2.4), (R_ZEW + 1, 2.4)]])
    return t.extrude(h + 0.2).translate([0, 0, z0 - 0.1])


def obudowa():
    o = walec(R_RURA, Z_RURA_GORA - Z_RURA_DOL, Z_RURA_DOL) + walec(KOL_R, KOL_H, Z_KOL)
    o -= walec(R_RURA - GR_RURA, Z_RURA_GORA - Z_RURA_DOL + 2, Z_RURA_DOL - 1)
    z_sz = z_pier(5) + H_PIER / 2 - ZAB_H / 2 - 0.5
    o -= pudlo(R_RURA - GR_RURA - 1, KOL_R + 1, -SZCZ_W / 2, SZCZ_W / 2, z_sz, Z_RURA_GORA + 1)
    # klik: pod każdym pierścieniem języczek (łuk w ściance rury, wycięty szczeliną w kształcie U) z garbem na KLIK_KAT
    for k in range(1, 6):
        z0, z1 = z_pier(k) + KLIK_Z0, z_pier(k) + KLIK_Z1
        a0, a1 = KLIK_KAT + KLIK_A0, KLIK_KAT + KLIK_A1
        ak = KLIK_SL_K / R_RURA * 180 / math.pi                                                            # szczelina końca (stopnie)
        o -= sektor(R_RURA - GR_RURA - 0.5, R_RURA + 0.5, a0, a1 + ak, z1, z1 + KLIK_SL_G)                # szczelina nad
        o -= sektor(R_RURA - GR_RURA - 0.5, R_RURA + 0.5, a0, a1 + ak, z0 - KLIK_SL_D, z0)                # szczelina pod
        o -= sektor(R_RURA - GR_RURA - 0.5, R_RURA + 0.5, a1, a1 + ak, z0 - KLIK_SL_D, z1 + KLIK_SL_G)    # wolny koniec
        o -= sektor(R_RURA - GR_RURA - 0.5, R_RURA - KLIK_GR, a0 + 2.0, a1 + 0.1, z0 - 0.01, z1 + 0.01)   # cieńszy od środka (ugięcie)
        g = m3.Manifold.cylinder(z1 - z0 - 0.4, GARB_R, GARB_R, 24).translate([GARB_C, 0, z0 + 0.2]).rotate([0, 0, KLIK_KAT])
        o += g
    o -= sektor(R_RURA - GR_RURA - 0.5, R_RURA + 0.5, KLIK_KAT - WPUST_W / R_RURA * 90 / math.pi, KLIK_KAT + WPUST_W / R_RURA * 90 / math.pi, Z_RURA_DOL - 1, Z_RURA_DOL + WPUST_H)   # wpust: wycięcie w dole rury
    return o

def sektor(r0, r1, a0, a1, z0, z1, n=None):
    """wycinek pierścienia r0…r1 między kątami a0…a1 (stopnie), z0…z1"""
    n = n or max(4, int(abs(a1 - a0) / 1.0))
    zew = [(r1 * math.cos(math.radians(a0 + (a1 - a0) * i / n)), r1 * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    wew = [(r0 * math.cos(math.radians(a1 - (a1 - a0) * i / n)), r0 * math.sin(math.radians(a1 - (a1 - a0) * i / n))) for i in range(n + 1)]
    return m3.CrossSection([zew + wew], m3.FillRule.NonZero).extrude(z1 - z0).translate([0, 0, z0])

def tarcza_dol():
    t = walec(R_ZEW, TD_H)
    t -= walec(R_RURA + 0.15, TD_GN + 0.1, TD_H - TD_GN)                       # gniazdo na rurę (klej)
    dw = (WPUST_W - 0.4) / R_RURA * 90 / math.pi
    t += sektor(R_RURA - GR_RURA + 0.3, R_RURA + 0.2, KLIK_KAT - dw, KLIK_KAT + dw, TD_H - TD_GN - 0.01, TD_H - TD_GN + WPUST_H - 0.25)   # klin: tarcza tylko w jednym położeniu
    t -= walec(MAG_D / 2, MAG_H, -0.01, n=40).translate([*w_kryptex(*SLUPEK_HALL), 0])   # magnes od spodu
    for r, a in SLUPKI:                                                           # dołki na czopy słupków
        t -= walec(CZOP_R0 + 0.3, CZOP_H + 0.3, -0.01, r2=CZOP_R1 + 0.3, n=40).translate([*w_kryptex(r, a), 0])
    t -= znacznik(0, TD_H)
    return t

def tarcza_gora():
    t = walec(R_ZEW, TG_H, Z_TG)
    t -= walec(R_SZUF + 0.15, TG_GN + 0.01, Z_TG - 0.01)                         # gniazdo na szufladę (klej)
    dw = (WPUST_W - 0.4) / R_SZUF * 90 / math.pi
    t += sektor(R_SZUF - GR_SZUF + 0.3, R_SZUF + 0.2, -dw, dw, Z_TG + TG_GN - (WPUST_H - 0.25), Z_TG + TG_GN + 0.01)   # klin z sufitu gniazda, nad zębami (0°)
    t -= znacznik(Z_TG, TG_H)
    return t

def szuflada():
    s = walec(R_SZUF, Z_SZUF_GORA - Z_SZUF_DOL, Z_SZUF_DOL)
    s -= walec(R_SZUF - GR_SZUF, Z_SZUF_GORA - Z_SZUF_DOL, Z_SZUF_DOL + DNO_SZUF)
    for k in range(1, 6):
        zc = z_pier(k) + H_PIER / 2
        rz = ZAB_H / 2                                                    # zęby zaokrąglone ze wszystkich stron (autor 2026-12-22: haczyły)
        kule = [m3.Manifold.sphere(rz, 24).translate([x, y, zc]) for x in (R_SZUF - GR_SZUF / 2, R_ZAB - rz) for y in (-ZAB_W / 2 + rz, ZAB_W / 2 - rz)]
        s += m3.Manifold.batch_hull(kule)
    # okno w ściance naprzeciw zębów (autor 2026-12-21: po przyklejeniu tarczy górnej nic nie dało się włożyć do środka).
    # W obudowie zasłonięte; po wysunięciu szuflady przez okno wkłada się i wyjmuje zwinięte zdjęcie. Góra okna w szpic 45°
    # (druk bez podpór).
    z0, z1, w = Z_SZUF_DOL + DNO_SZUF + 2.0, Z_SZUF_GORA - TG_GN - 3.0 - OKNO_W / 2, OKNO_W
    okno = m3.CrossSection([[(-w / 2, z0), (w / 2, z0), (w / 2, z1), (0, z1 + w / 2), (-w / 2, z1)]])
    s -= okno.extrude(R_SZUF - 12).rotate([90, 0, 90]).translate([-R_SZUF - 1, 0, 0])
    dw = WPUST_W / R_SZUF * 90 / math.pi
    s -= sektor(R_SZUF - GR_SZUF - 0.5, R_SZUF + 0.5, -dw, dw, Z_SZUF_GORA - WPUST_H, Z_SZUF_GORA + 1)           # wpust nad zębami (pod klin tarczy górnej)
    return s

def liczby(kod, z0):
    """Złote liczby 1–20 jako wkładki 0,6 mm w zewnętrzną ściankę pierścienia (układ pierścienia: bramka na 0°,
    liczba `kod` na 0°, liczba n na (n − kod)·18°). Napis zawinięty na walec przez warp."""
    zc = z0 + H_PIER / 2
    w = m3.Manifold()
    for n in range(1, 21):
        cs = napis(str(n), LICZ_H, LICZ_MAXL)
        a0 = math.radians((n - kod) * 18)
        b = cs.extrude(LICZ_GL + 0.4).refine_to_length(0.35)    # wystaje 0,4 poza pierścień — bez wspólnych ścian
        def zawin(v, a0=a0):
            x, y, e = v[:, 0], v[:, 1], v[:, 2]
            r = R_ZEW - LICZ_GL - 0.01 + e
            a = a0 + x / R_ZEW
            return np.column_stack([r * np.cos(a), r * np.sin(a), zc + y])
        w += b.warp_batch(zawin)
    # trójkąty między liczbami (autor 2026-12-22): od góry i od dołu, czubkami do środka — złote jak liczby
    yk = H_PIER / 2 - TROJ_M
    tr = m3.CrossSection([[(-TROJ_W / 2, yk), (TROJ_W / 2, yk), (0, yk - TROJ_H)]], m3.FillRule.NonZero) + m3.CrossSection([[(-TROJ_W / 2, -yk), (0, -yk + TROJ_H), (TROJ_W / 2, -yk)]], m3.FillRule.NonZero)
    for n in range(1, 21):
        a0 = math.radians((n - kod) * 18 + 9)
        b = tr.extrude(LICZ_GL + 0.4).refine_to_length(0.35)
        def zawin(v, a0=a0):
            x, y, e = v[:, 0], v[:, 1], v[:, 2]
            r = R_ZEW - LICZ_GL - 0.01 + e
            a = a0 + x / R_ZEW
            return np.column_stack([r * np.cos(a), r * np.sin(a), zc + y])
        w += b.warp_batch(zawin)
    return w

def pierscien(k):
    z0 = z_pier(k); zc = z0 + H_PIER / 2
    p = walec(R_ZEW, H_PIER, z0) - walec(R_OTW, H_PIER + 2, z0 - 1)
    p -= walec(R_ROWEK, ROWEK_H, zc - ROWEK_H / 2)                                          # rowek na ząb
    p -= walec(R_ROWEK, R_ROWEK - R_OTW + 0.01, zc + ROWEK_H / 2 - 0.01, r2=R_OTW - 0.01)   # faza 45° nad rowkiem
    p -= pudlo(R_OTW - 1, R_ROWEK, -BRAMKA_W / 2, BRAMKA_W / 2, z0 - 1, z0 + H_PIER + 1)    # bramka
    # klik: 20 rowków V w otworze (pas pod rowkiem na ząb), co 18° — garb języczka obudowy wskakuje przy każdej liczbie
    v = m3.CrossSection([[(R_OTW - 0.1, -ROW_KL[0]), (R_OTW + ROW_KL[1], 0.0), (R_OTW - 0.1, ROW_KL[0])]], m3.FillRule.NonZero).extrude(KLIK_Z1 + 1.0).translate([0, 0, z0 - 1.0])
    for m in range(20): p -= v.rotate([0, 0, m * 18])
    # numer pierścienia (kolejność składania, 1 = góra) wklęsły 0,4 na spodzie, przy bramce (bramka = 0°)
    nr = napis(str(k), 3.2, 3.0).rotate(-90).translate([(R_OTW + R_ZEW) / 2 + 0.5, 0]).rotate(25)
    p -= nr.extrude(0.41).translate([0, 0, z0 - 0.01])
    l = liczby(KOD[k - 1], z0)
    return p - l, l ^ p


def zapisz(man, nazwa, obrot=False, dz0=True):
    me = man.to_mesh(); v = np.asarray(me.vert_properties)[:, :3].copy(); f = np.asarray(me.tri_verts)
    if obrot: v[:, 1] *= -1; v[:, 2] *= -1                  # 180° wokół osi x (druk do góry nogami)
    if dz0: v[:, 2] -= v[:, 2].min()                        # pierścień: baza i liczby zostają we wspólnym układzie
    plik = os.path.join(OUT, nazwa)
    trimesh.Trimesh(v, f, process=False).export(plik)
    if trimesh.load(plik).is_watertight: return True
    # po zapisie (float32) bliskie wierzchołki się skleiły — czysta siatka: bez trójkątów zerowej powierzchni
    for cyfry in (6, 5, 4):
        t = trimesh.Trimesh(v, f, process=False)
        t.merge_vertices(digits_vertex=cyfry); t.update_faces(t.nondegenerate_faces(height=1e-7)); t.update_faces(t.unique_faces())
        t.remove_unreferenced_vertices()
        if t.is_watertight and abs(t.volume - man.volume()) < 1e-3 * man.volume() + 0.01:
            t.export(plik)
            if trimesh.load(plik).is_watertight: return True
    return False

def obrot(man, deg): return man.rotate([0, 0, deg])


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    print(f'wysokość całości {H_CALOSC:.1f} mm, Ø{2 * R_ZEW:.0f}; szuflada w środku Ø{2 * (R_SZUF - GR_SZUF):.1f} × '
          f'{Z_SZUF_GORA - Z_SZUF_DOL - DNO_SZUF:.1f} mm (do spodu tarczy górnej {Z_TG - Z_SZUF_DOL - DNO_SZUF:.1f})')
    assert H_CALOSC <= 62.1
    O, TD, TG, S = obudowa(), tarcza_dol(), tarcza_gora(), szuflada()
    P = {k: pierscien(k) for k in range(1, 6)}
    wyn = {}
    wyn['kryptex_obudowa.stl'] = zapisz(O, 'kryptex_obudowa.stl', obrot=True)
    wyn['kryptex_tarcza_dol.stl'] = zapisz(TD, 'kryptex_tarcza_dol.stl')
    wyn['kryptex_tarcza_gora.stl'] = zapisz(TG, 'kryptex_tarcza_gora.stl', obrot=True)
    wyn['kryptex_szuflada.stl'] = zapisz(S, 'kryptex_szuflada.stl')
    for k, (b, l) in P.items():
        # baza i liczby w jednym układzie (wspólne z = 0 → w Bambu wczytać razem jako jeden obiekt z 2 częściami)
        dz = -z_pier(k)
        wyn[f'kryptex_pierscien_{k}_baza.stl'] = zapisz(b.translate([0, 0, dz]), f'kryptex_pierscien_{k}_baza.stl', dz0=False)
        wyn[f'kryptex_pierscien_{k}_liczby.stl'] = zapisz(l.translate([0, 0, dz]), f'kryptex_pierscien_{k}_liczby.stl', dz0=False)
    for n, ok in wyn.items(): print(f'  {n:34s} szczelne {ok}')
    assert all(wyn.values())

    # ---------- kontrole ----------
    def kol(a, b): return (a ^ b).volume()
    ruch = TG + S
    stale = [('obudowa', O), ('tarcza dolna', TD)]
    def pierscienie(ustaw):            # ustaw[k] = liczba na linii odczytu
        return [(f'pierścień {k}', obrot(P[k][0] + P[k][1], -(ustaw[k - 1] - KOD[k - 1]) * 18)) for k in range(1, 6)]
    czesci = stale + pierscienie(KOD) + [('szuflada + tarcza górna', ruch)]
    naj = 0.0
    for i in range(len(czesci)):
        for j in range(i + 1, len(czesci)):
            v = kol(czesci[i][1], czesci[j][1]); naj = max(naj, v)
            if v > 1e-3: print(f'  KOLIZJA {czesci[i][0]} / {czesci[j][0]}: {v:.3f} mm³')
    print(f'zamknięty, kod ustawiony: największa kolizja {naj:.4f} mm³')
    zle = list(KOD); zle[2] = KOD[2] + 1
    for nazwa, ustaw in (('kod', KOD), ('kod z błędem na 3. pierścieniu', zle), ('losowo', [4, 17, 1, 9, 20])):
        pr = pierscienie(ustaw)
        if nazwa != 'kod':        # zamknięty, pierścienie obrócone: też bez kolizji
            assert max(kol(ruch, p) for _, p in pr) < 1e-3
        maks = 0.0; blok = None
        for d in np.arange(0, Z_RURA_GORA - z_pier(5) + 2, 0.5):
            m = ruch.translate([0, 0, d])
            v = max(kol(m, p) for _, p in pr + stale)
            if v > 1e-3 and blok is None: blok = d
            maks = max(maks, v)
        print(f'  {nazwa:32s}: szuflada ' + ('wysuwa się do końca (kolizje 0)' if blok is None else f'blokuje się po {blok:.1f} mm'))
        assert (blok is None) == (nazwa == 'kod')

    # ---------- podgląd ----------
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    BIALY, ZLOTO = '#efece4', '#d4af5a'
    fig = plt.figure(figsize=(16, 8.5), facecolor='#1c1a17')
    zbior = {'tri': [], 'kol': []}             # wszystkie trójkąty jednego widoku w jednej kolekcji (poprawne sortowanie głębi)
    def rysuj(ax, m, kol, dx=0, dz=0, alfa=1.0):
        me = m.to_mesh(); v = np.asarray(me.vert_properties)[:, :3] + [dx, 0, dz]; f = np.asarray(me.tri_verts)
        tri = v[f]; nn = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); nn /= np.linalg.norm(nn, axis=1)[:, None] + 1e-9
        sw = np.clip(0.35 + 0.65 * (nn @ np.array([0.55, -0.6, 0.6])), 0.18, 1)
        c = np.array(matplotlib.colors.to_rgb(kol))
        zbior['tri'].append(tri); zbior['kol'].append(np.c_[c * sw[:, None], np.full(len(sw), alfa)])
    def ustaw_ax(ax, xr, zr, tytul):
        ax.add_collection3d(Poly3DCollection(np.concatenate(zbior['tri']), facecolors=np.concatenate(zbior['kol']), linewidths=0))
        zbior['tri'].clear(); zbior['kol'].clear()
        ax.set_xlim(*xr); ax.set_ylim(-45, 45); ax.set_zlim(*zr); ax.set_box_aspect((xr[1] - xr[0], 90, zr[1] - zr[0]))
        ax.view_init(elev=14, azim=-25); ax.axis('off'); ax.set_facecolor('#1c1a17')
        ax.set_title(tytul, color='#e8dcc0', fontsize=12)
    ax = fig.add_subplot(1, 2, 1, projection='3d')
    rysuj(ax, TD, ZLOTO); rysuj(ax, O, BIALY); rysuj(ax, TG, ZLOTO)
    for k in range(1, 6): rysuj(ax, P[k][0], BIALY); rysuj(ax, P[k][1], ZLOTO)
    ustaw_ax(ax, (-45, 45), (0, 65), f'zamknięty, kod {" · ".join(map(str, KOD))} na linii odczytu (Ø{2 * R_ZEW:.0f} × {H_CALOSC:.0f} mm)')
    ax = fig.add_subplot(1, 2, 2, projection='3d')
    rysuj(ax, TD, ZLOTO, dz=-14); rysuj(ax, O, BIALY, dz=-4)
    for k in range(1, 6): rysuj(ax, P[k][0], BIALY, dx=100); rysuj(ax, P[k][1], ZLOTO, dx=100)
    rysuj(ax, S, BIALY, dz=45); rysuj(ax, TG, ZLOTO, dz=62)
    ustaw_ax(ax, (-45, 145), (-16, 130), 'rozłożony: tarcza dolna · obudowa ze szczeliną · szuflada z 5 zębami · tarcza górna · pierścienie')
    plt.tight_layout(); plt.savefig(os.path.join(TU, 'podglad', 'kryptex.png'), dpi=80, facecolor='#1c1a17')
    print('zapisano', OUT, 'i podglad/kryptex.png')
