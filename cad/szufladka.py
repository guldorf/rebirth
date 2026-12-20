# REBIRTH — szufladka z kołem-kluczem do szkatułki w bocznym trójkącie schowka z trybami (decyzje autora 2026-12-14):
# klucz nie przychodzi teleportem; po totemach serwo SG90 WYPYCHA szufladkę z bocznej ścianki schowka (od strony graczy,
# koniec schowka bez silnika, u ≈ 300). Bez zatrzasku i bez sprężyny: orczyk pcha szufladkę o ok. 17 mm, dalej gracze
# wyciągają ją ręką (orczyk nie jest z nią połączony), ogranicznik zatrzymuje ją, gdy cała kieszeń z kluczem jest na zewnątrz.
# Zamkniętą trzymają 2 magnesy 6×3 (pudełko się składa — szufladka nie wyjedzie sama). Reset: mistrz gry wsuwa ją ręką.
#
# Gdzie: za płytą z osiami trybów (płyta 11–14 mm pod pleksą) — w pasie t ≈ 68–105 jest tam ponad 26 mm głębokości.
# Układ współrzędnych (jak w cad/tryby.py): u wzdłuż schowka (0…300, + ku ściance od strony graczy), t w dół pleksy
# (0 przy ściance 6 … 177 przy blacie), d = głębokość pod SPODEM pleksy (pleksa 3 mm nad d = 0).
#
# Części (cad/stl/szufladka/):
#   szufladka.stl — szufladka z kieszenią 30 × 30 na klucz (Ø27,5 × 6,6), wycięcia na palce, z tyłu JĘZYK, w który pcha orczyk,
#                   pod dnem żebro-ogranicznik, w tylnej ścianie gniazdo na magnes 6×3. Druk do góry nogami (brzeg na stole).
#   kaseta.stl    — rura-prowadnica (góra przyklejona do tyłu płyty z osiami, czoło do wewnętrznej strony ścianki bocznej)
#                   + ścianka mocowania serwa (SG90 leży, oś w stronę ścianki 6, 2 wkręty z kompletu serwa).
#                   Druk górą (stroną płyty) do stołu, w rurze most ok. 34 mm.
#   uchwyt_magnesu.stl — (od 2026-12-20 osobno) słupek z gniazdem na drugi magnes 6×3 za tyłem szufladki + stopka na klej
#                   do tyłu płyty z osiami. Druk stopką do stołu.
# W ściance bocznej schowka wyciąć prostokątny otwór na szufladkę (wymiary drukuje skrypt).
# Montaż: szufladkę wsunąć do kasety od tyłu (żebro w szczelinę), potem uchwyt magnesu (magnesy się złapią) — stopką
# na klej do płyty, gdy kaseta jest już przyklejona; serwo w ściankę mocowania, orczyk jednoramienny
# skrócony do 11 mm (od osi do końca), w pozycji 0° skierowany do tyłu (od szufladki) — po komendzie 0° → 180° przez górę
# (w stronę płyty), po ok. 2 s z powrotem 0°.
#
# Sprawdza: wszystko mieści się w przekroju schowka (głębokość) i za płytą, brak kolizji kaseta / szufladka / serwo,
# orczyk w całym obrocie nie zahacza o kasetę ani płytę, pcha język na drodze ok. 17 mm; ogranicznik puszcza kieszeń na zewnątrz.
# Uruchom: python cad/szufladka.py → cad/stl/szufladka/*.stl + cad/podglad/szufladka.png
# Wymaga: pip install manifold3d trimesh matplotlib
import os, math
import numpy as np, manifold3d as m3, trimesh

TU = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(TU, 'stl', 'szufladka'); os.makedirs(OUT, exist_ok=True)

from schowek_tryby_przekroj import glebokosc, PLEKSA_T   # jak w tryby.py (mniejszy trójkąt od 2026-12-18)
PL_DO = 14.0                       # tył płyty z osiami
U_SC, SCIANA = 296.5, 3.5          # wewnętrzna strona bocznego trójkąta schowka i jego grubość (cad/schowek_tryby_boki.py, 2026-12-19; było 298 / 4 — czoło wychodziło 2 mm poza ścianki)
LUZ, SC = 0.4, 1.2                 # luz szufladki w kasecie, ścianki kasety
# --- szufladka ---
DT = -4.0                          # 2026-12-18: mniejszy schowek — najgłębiej w t ≈ 83 (było ≈ 93), całość 4 mm wyżej
T0, T1 = 70.0 + DT, 103.2 + DT     # szerokość (t)
D0, D1 = 16.1, 25.1                # góra (otwarta) i spód
DNO, SB = 1.6, 1.6                 # dno, ścianki szufladki
LD = 50.0                          # długość
KIESZ = 30.0                       # kieszeń na klucz (u) — klucz Ø27,5 × 6,6
PALEC_R = 7.0                      # wycięcia na palce (półkola) w bocznych ściankach kieszeni
JEZ_T0, JEZ_T1, JEZ_D1 = 71.5 + DT, 75.8 + DT, 21.5   # język (pcha w niego orczyk) — nad piastą orczyka
ZEB_W, ZEB_H, ZEB_L = 2.0, 1.0, 4.0         # żebro-ogranicznik pod dnem, przy tylnym końcu
WYSUW = 36.0                       # najdalsze wysunięcie (cała kieszeń + 2 mm na zewnątrz)
MAG = (6.3, 3.3)                   # gniazdo magnesu 6×3
MAG_T = 96.0 + DT                       # magnesy: z boku szufladki, z dala od ucha serwa
# --- serwo SG90 (leży, oś wzdłuż −t) ---
SG_L, SG_W, SG_H = 22.8, 12.2, 22.7          # korpus
SG_TAB_L, SG_TAB_T, SG_TAB_Z = 32.3, 2.5, 15.7   # uszy: długość całkowita, grubość, spód uszu od dna korpusu
SG_OS = 6.1                        # oś od przedniego końca korpusu
SG_BOSS_R, SG_BOSS_H = 5.9, 4.0    # wypukłość nad osią
D_S = 25.6                         # głębokość osi
T_TOP = 80.0 + DT                       # wierzch korpusu (strona osi); dno korpusu w t = T_TOP + SG_H
R_ORC, ORC_W = 11.0, 4.0           # orczyk: promień do końca (pod pleksą 0,6 mm zapasu do płyty), szerokość ramienia
HUB_R = 3.5                        # piasta orczyka
ORC_T0, ORC_T1 = T_TOP - SG_BOSS_H - 2.2, T_TOP - SG_BOSS_H - 0.4   # płaszczyzna ramienia orczyka (t)

U_FRONT = U_SC + SCIANA            # zamknięta szufladka: czoło równo z zewnętrzną stroną ścianki
U_DB = U_FRONT - LD                # tył szufladki (zamknięta)
U_S = U_DB - (SG_OS + (SG_TAB_L - SG_L) / 2) - 0.5     # przednie ucho serwa 0,5 mm za tyłem szufladki
SEG = 64

def pudlo(u0, u1, t0, t1, d0, d1): return m3.Manifold.cube([u1 - u0, t1 - t0, d1 - d0]).translate([u0, t0, d0])
def walec_t(r, u, d, t0, t1, n=SEG):   # walec z osią wzdłuż t
    return m3.Manifold.cylinder(t1 - t0, r, r, n).rotate([-90, 0, 0]).translate([u, t0, d])
def walec_u(r, t, d, u0, u1, n=SEG):   # oś wzdłuż u
    return m3.Manifold.cylinder(u1 - u0, r, r, n).rotate([0, 90, 0]).translate([u0, t, d])
def walec_d(r, u, t, d0, d1, n=SEG):   # oś wzdłuż d
    return m3.Manifold.cylinder(d1 - d0, r, r, n).translate([u, t, d0])

# ---------------- szufladka (pozycja zamknięta) ----------------
def szufladka():
    s = pudlo(U_DB, U_FRONT, T0, T1, D0, D1)
    k0 = U_FRONT - SCIANA - KIESZ                          # kieszeń za korkiem (korek = grubość ścianki bocznej)
    s -= pudlo(k0, U_FRONT - SCIANA, T0 + SB, T1 - SB, D0 - 1, D1 - DNO)
    uc = k0 + KIESZ / 2                                    # wycięcia na palce na środku kieszeni, w obu bocznych ściankach
    s -= walec_t(PALEC_R, uc, D0, T0 - 1, T1 + 1)        # do 0,4 mm nad dnem kieszeni
    # ogon: pusty w środku (mniej plastiku), ścianki 1,6
    s -= pudlo(U_DB + SB, k0 - SB, T0 + SB, T1 - SB, D0 - 1, D1 - DNO)
    s += pudlo(U_JEZ, U_DB + 0.5, JEZ_T0, JEZ_T1, D0, JEZ_D1)                     # język
    s += pudlo(U_DB, U_DB + ZEB_L, (T0 + T1) / 2 - ZEB_W / 2, (T0 + T1) / 2 + ZEB_W / 2, D1 - 0.01, D1 + ZEB_H)   # żebro
    s -= walec_u(MAG[0] / 2, MAG_T, (D0 + D1) / 2, U_DB - 0.01, U_DB + MAG[1])   # magnes w tylnej ścianie
    return s

# ---------------- kaseta ----------------
KT0, KT1 = T0 - LUZ - SC, T1 + LUZ + SC
KD0, KD1 = D0 - LUZ - SC, D1 + LUZ + SC
KOL = 2.0                                                  # kołnierz przy ściance bocznej (na boki; pod kasetą brak miejsca)
MW_T0, MW_T1 = T_TOP + SG_H - SG_TAB_Z, T_TOP + SG_H - SG_TAB_Z + 2.5   # ścianka mocowania serwa (pod uszami, od strony dna)
def sg_korpus(u_s=None):
    u_s = U_S if u_s is None else u_s
    przod = u_s + SG_OS; tyl = przod - SG_L
    k = pudlo(tyl, przod, T_TOP, T_TOP + SG_H, D_S - SG_W / 2, D_S + SG_W / 2)
    ex = (SG_TAB_L - SG_L) / 2
    k += pudlo(tyl - ex, przod + ex, T_TOP + SG_H - SG_TAB_Z - SG_TAB_T, T_TOP + SG_H - SG_TAB_Z, D_S - SG_W / 2, D_S + SG_W / 2)
    k += walec_t(SG_BOSS_R, u_s, D_S, T_TOP - SG_BOSS_H, T_TOP + 0.01)
    return k
def kaseta():
    k = pudlo(U_DB, U_SC, KT0, KT1, KD0, KD1) - pudlo(U_DB - 1, U_SC + 1, KT0 + SC, KT1 - SC, KD0 + SC, KD1 - SC)
    # szczelina na żebro w dnie: otwarta od tyłu, kończy się tak, że szufladka wysuwa się najwyżej o WYSUW
    tc = (T0 + T1) / 2
    k -= pudlo(U_DB - 1, U_DB + ZEB_L + WYSUW, tc - ZEB_W / 2 - 0.3, tc + ZEB_W / 2 + 0.3, KD1 - SC - 0.5, KD1 + 1)
    # kołnierz przy boku schowka (opiera się o zdejmowany bok_u300, nie jest do niego klejony)
    k += pudlo(U_SC - 2.0, U_SC, KT0 - KOL, KT1 + KOL, KD0, KD1) - pudlo(U_SC - 3, U_SC + 1, KT0 + SC, KT1 - SC, KD0 + SC, KD1 - SC)
    # podkładka na górze: kaseta przyklejona do tyłu płyty z osiami (d 14) — bok u300 jest zdejmowany (2026-12-19)
    k += pudlo(U_SC - 30, U_SC, KT0, KT1, 14.0, KD0 + 0.01)
    # ścianka mocowania serwa: płyta u–d pod uszami, z otworem na korpus i 2 otworami na wkręty
    ex = (SG_TAB_L - SG_L) / 2; przod = U_S + SG_OS; tyl = przod - SG_L
    mw = pudlo(tyl - ex - 2, U_DB, MW_T0, MW_T1, KD0, D_S + SG_W / 2 + 1.5)
    mw -= pudlo(tyl - 0.3, przod + 0.3, MW_T0 - 1, MW_T1 + 1, D_S - SG_W / 2 - 0.3, D_S + SG_W / 2 + 0.3)
    for uu in (tyl - ex / 2, przod + ex / 2): mw -= walec_t(0.9, uu, D_S, MW_T0 - 1, MW_T1 + 1, 24)
    k += mw
    # łącznik ścianki mocowania z rurą (żebro wzdłuż góry) i gniazdo magnesu naprzeciw magnesu szufladki
    k += pudlo(tyl - ex - 2, U_DB + 0.01, MW_T0, MW_T1, KD0, KD0 + SC)
    return k

# ---------------- uchwyt magnesu (osobno, klejony do tyłu płyty z osiami) ----------------
# 2026-12-20 (autor: „bardzo delikatny element”): wcześniej klocek z magnesem wisiał na kasecie na szyjce 1,2 mm, a do tego
# zasłaniał tył rury, więc szufladki nie dało się wsunąć. Teraz osobna część: słupek od płyty (d 14) do klocka + stopka na klej.
UM_U0 = U_S + SG_OS + 0.6                                  # słupek tuż przed korpusem serwa (serwo kończy się w u ≈ 244,8)
UM_U1 = U_DB - 0.5                                         # 0,5 mm za tyłem zamkniętej szufladki
UM_T0, UM_T1 = MAG_T - 5, MAG_T + 5                        # t 87–97 (ucho serwa i ścianka mocowania kończą się na t ≈ 85,5)
UM_STOPA_U0 = UM_U1 - 18.0                                 # stopka nad serwem (serwo od d 19,5), na klej do płyty
def uchwyt_magnesu():
    dm = (D0 + D1) / 2
    k = pudlo(UM_U0, UM_U1, UM_T0, UM_T1, PL_DO, dm + 5)                 # słupek od płyty do dołu klocka
    k += pudlo(UM_STOPA_U0, UM_U1, UM_T0, UM_T1, PL_DO, PL_DO + 2.0)      # stopka 18 × 10 × 2 na klej
    return k - walec_u(MAG[0] / 2, MAG_T, dm, UM_U1 - MAG[1], UM_U1 + 0.01)

def orczyk(phi):   # phi: 0 = do tyłu (−u), 90° = w stronę płyty (−d), 180° = do przodu (+u)
    tip_u, tip_d = U_S - R_ORC * math.cos(phi), D_S - R_ORC * math.sin(phi)
    a = walec_t(HUB_R, U_S, D_S, ORC_T0 - 1.5, ORC_T1)
    dl = R_ORC - ORC_W / 2
    ram = m3.Manifold.cube([dl, ORC_T1 - ORC_T0, ORC_W]).translate([0, 0, -ORC_W / 2])
    ram += walec_t(ORC_W / 2, dl, 0, 0, ORC_T1 - ORC_T0, 24).translate([0, 0, 0])
    # obrót w płaszczyźnie u–d: kierunek (−cos φ, −sin φ)
    ang = math.degrees(math.atan2(-math.sin(phi), -math.cos(phi)))
    ram = ram.rotate([0, -ang, 0]).translate([U_S, ORC_T0, D_S])
    return a + ram, (tip_u, tip_d)

# zasięg orczyka na wysokości języka (d ≤ JEZ_D1, t języka): tył języka = pierwszy styk, skok = najdalszy zasięg − pierwszy styk
STREFA = pudlo(150, 320, JEZ_T0, JEZ_T1, 0, JEZ_D1)
def zasieg(st):
    c = orczyk(math.radians(st))[0] ^ STREFA
    return None if c.is_empty() else c.bounding_box()[3]
ZAS = {st: zasieg(st) for st in range(0, 181, 1)}
_z = [(st, z) for st, z in ZAS.items() if z is not None]
U_JEZ = _z[0][1] + 0.3                                 # tył języka (zamknięta): 0,3 mm przed pierwszym stykiem
SKOK = max(z for _, z in _z) - U_JEZ                   # o tyle serwo wypycha szufladkę

if __name__ == '__main__':
    S, K, SG = szufladka(), kaseta(), sg_korpus()
    print(f'oś serwa u {U_S:.1f}, d {D_S}; tył szufladki u {U_DB:.1f}; język od u {U_JEZ:.1f}; serwo wypycha o {SKOK:.1f} mm')
    # 1) w przekroju schowka i za płytą
    for n, m in (('szufladka', S), ('kaseta', K), ('serwo', SG)):
        v = np.asarray(m.to_mesh().vert_properties)[:, :3]
        zapas = min(glebokosc(t) - d for _, t, d in v)
        print(f'{n:10s} u {v[:, 0].min():6.1f}…{v[:, 0].max():6.1f}  t {v[:, 1].min():5.1f}…{v[:, 1].max():5.1f}  '
              f'd {v[:, 2].min():5.1f}…{v[:, 2].max():5.1f}  zapas do dna schowka {zapas:4.1f} mm')
        assert zapas >= 0.3, n + ' wystaje poza schowek'
        assert v[:, 2].min() >= PL_DO - 1e-6, n + ' wchodzi w płytę'
        if n != 'szufladka': assert v[:, 0].max() <= U_SC + 1e-6, n + ' wchodzi w ściankę'
    # 2) kolizje (zamknięta, wypchnięta przez serwo, wysunięta do oporu)
    for n, du in (('zamknięta', 0.0), ('po serwie', SKOK), ('do oporu', WYSUW)):
        s = S.translate([du, 0, 0])
        print(f'szufladka {n:10s}: kolizja z kasetą {(s ^ K).volume():.3f} mm³, z serwem {(s ^ SG).volume():.3f} mm³')
        assert (s ^ K).volume() < 0.01 and (s ^ SG).volume() < 0.01
    s = S.translate([WYSUW + 0.6, 0, 0]); print(f'za oporem (+0,6): kolizja żebra {(s ^ K).volume():.2f} mm³ (> 0 = ogranicznik działa)')
    assert (s ^ K).volume() > 0.1
    print(f'kaseta/serwo: {(K ^ SG).volume():.3f} mm³'); assert (K ^ SG).volume() < 0.01
    UM = uchwyt_magnesu()
    um_kol = max((UM ^ S.translate([du, 0, 0])).volume() for du in np.arange(0, WYSUW + 0.01, 1.0))
    print(f'uchwyt magnesu: / kaseta {(UM ^ K).volume():.3f}, / serwo {(UM ^ SG).volume():.3f}, / szufladka (0…{WYSUW:.0f}) {um_kol:.3f} mm³; '
          f'ścianka za magnesem {MAG[1] and (UM_U1 - MAG[1] - UM_U0):.1f} mm, słupek {UM_U1 - UM_U0:.1f} × {UM_T1 - UM_T0:.0f} mm')
    assert (UM ^ K).volume() < 0.01 and (UM ^ SG).volume() < 0.01 and um_kol < 0.01
    kiesz_out = U_FRONT + WYSUW - (U_FRONT - SCIANA)       # ile kieszeni (od korka) jest na zewnątrz przy oporze
    print(f'do oporu na zewnątrz: {WYSUW:.0f} mm (kieszeń {KIESZ:.0f} mm za korkiem {SCIANA:.0f} mm → wolna cała, zapas {WYSUW - SCIANA - KIESZ:.1f})')
    assert WYSUW >= SCIANA + KIESZ
    # 3) orczyk: cały obrót bez kolizji z kasetą, płytą i serwem; pchanie języka
    pchniecie = 0.0
    for st in range(0, 181, 2):
        phi = math.radians(st); o, (tu, td) = orczyk(phi)
        assert (o ^ K).volume() < 0.01, f'orczyk zahacza o kasetę przy {st}°'
        assert (o ^ UM).volume() < 0.01, f'orczyk zahacza o uchwyt magnesu przy {st}°'
        assert o.bounding_box()[2] >= PL_DO, f'orczyk zahacza o płytę przy {st}°'
        if ZAS[st] is not None: pchniecie = max(pchniecie, ZAS[st] - U_JEZ)
        s = S.translate([max(0.0, pchniecie), 0, 0])
        kol = (o ^ s).volume()
        assert kol < 0.05, f'orczyk wchodzi w szufladkę przy {st}° ({kol:.2f} mm³)'
    print(f'orczyk: obrót 0…180° bez kolizji; pchnięcie {pchniecie:.1f} mm')
    # 4) otwór w ściance bocznej
    print(f'OTWÓR w ściance bocznej (od środka schowka): t {T0 - LUZ:.1f}…{T1 + LUZ:.1f}, d {D0 - LUZ:.1f}…{D1 + LUZ:.1f} '
          f'→ {T1 - T0 + 2 * LUZ:.1f} × {D1 - D0 + 2 * LUZ:.1f} mm (pod spodem pleksy {D0 - LUZ:.1f} mm)')
    # 5) STL — pozycje do druku
    def stl(m, plik):
        me = m.to_mesh(); v = np.asarray(me.vert_properties)[:, :3]; f = np.asarray(me.tri_verts)
        v = v - [v[:, 0].min(), v[:, 1].min(), v[:, 2].min()]
        trimesh.Trimesh(v, f, process=False).export(os.path.join(OUT, plik))
        b = m.bounding_box(); print(f'  {plik}: {b[3] - b[0]:.1f} × {b[4] - b[1]:.1f} × {b[5] - b[2]:.1f} mm, {m.volume() / 1000:.1f} cm³, genus {m.genus()}')
    stl(S, 'szufladka.stl')    # d rośnie w głąb = z w górę → brzeg (d0) na stole, dno u góry: do góry nogami, jak trzeba
    stl(K, 'kaseta.stl')       # góra kasety (d0, strona płyty) na stole
    stl(UM, 'uchwyt_magnesu.stl')   # stopką (strona płyty) do stołu
    # 6) podgląd
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon as Pg
    fig, ax = plt.subplots(1, 2, figsize=(15, 6.2), gridspec_kw={'width_ratios': [1.25, 1]}); fig.patch.set_facecolor('#14110d')
    def rzut(a, m, os1, os2, kol, al=1.0, du=0.0):
        me = m.translate([du, 0, 0]).to_mesh(); v = np.asarray(me.vert_properties)[:, :3]
        for tri in np.asarray(me.tri_verts)[::1]:
            a.add_patch(Pg(v[tri][:, [os1, os2]], closed=True, fc=kol, ec='none', alpha=al))
    for a in ax: a.set_facecolor('#14110d'); a.set_aspect('equal'); a.tick_params(colors='#888')
    # widok z boku (u–d), d w dół
    a = ax[0]
    tt = np.linspace(0, PLEKSA_T, 200)
    a.axhspan(11, 14, color='#3a3028'); a.axhline(0, color='#9cc', lw=2)
    a.axvspan(U_SC, U_SC + SCIANA, color='#6e5a3a')
    rzut(a, K, 0, 2, '#8a6a35', 0.5); rzut(a, SG, 0, 2, '#3b6fb6', 0.8); rzut(a, S, 0, 2, '#c9a24a', 0.9)
    rzut(a, UM, 0, 2, '#d0704a', 0.9); rzut(a, S, 0, 2, '#c9a24a', 0.25, du=WYSUW)
    for st in (0, 90, 180):
        o, (tu, td) = orczyk(math.radians(st)); rzut(a, o, 0, 2, '#ffffff', 0.6)
    a.set_xlim(205, U_FRONT + WYSUW + 4); a.set_ylim(36, -3)
    a.set_title(f'z boku (u — wzdłuż schowka, d — głębokość pod pleksą): orczyk 0° / 90° / 180° pcha język o {SKOK:.0f} mm,\n'
                f'jasna = szufladka wyciągnięta do oporu ({WYSUW:.0f} mm); u góry pleksa i płyta z osiami (11–14)', color='#c9a24a', fontsize=10)
    # przekrój poprzeczny (t–d) z obrysem schowka
    a = ax[1]
    a.fill_between(tt, [glebokosc(x) for x in tt], 60, color='#2a221a'); a.plot(tt, [glebokosc(x) for x in tt], color='#6e5a3a')
    a.axhline(0, color='#9cc', lw=2); a.fill_between([40.5, 143.5], 11, 14, color='#3a3028')
    rzut(a, K, 1, 2, '#8a6a35', 0.5); rzut(a, SG, 1, 2, '#3b6fb6', 0.8); rzut(a, S, 1, 2, '#c9a24a', 0.9)
    a.add_patch(plt.Rectangle((86.6 + DT - 13.75, D1 - DNO - 6.6), 27.5, 6.6, fc='#e0b84a', ec='k', lw=0.5))
    a.set_xlim(40, 140); a.set_ylim(45, -3)
    a.set_title('przekrój w poprzek schowka (t — w dół pleksy): kaseta, szufladka z kluczem, serwo SG90', color='#c9a24a', fontsize=10)
    plt.tight_layout(); fig.savefig(os.path.join(TU, 'podglad', 'szufladka.png'), dpi=110, facecolor=fig.get_facecolor())
    print('podgląd: cad/podglad/szufladka.png')
