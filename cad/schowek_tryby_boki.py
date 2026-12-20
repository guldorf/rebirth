# REBIRTH — boczne trójkąty schowka z trybami (prośba autora 2026-12-19: „gdzie znajdę trójkąty na boki schowka?” — nie było ich).
# Trójkąt = ścianka 5 (płasko), ścianka 6 (pod 60°), pleksa 148,3 — przekrój z cad/schowek_tryby_przekroj.py (ten sam w grze
# i w zamkniętym pudełku). Ścianki 300 mm, sześciokąty są na zewnątrz ich końców, więc boki stoją W ŚRODKU: u 0…3,5 i 296,5…300.
#
# Części (cad/stl/schowek_tryby/):
#   bok_u0.stl       — koniec przy silniku (u = 0): przyklejony do ścianek 5 i 6; rowek na pleksę 3,5 × 2 od środka.
#   bok_u300.stl     — koniec od strony graczy (u = 300): ZDEJMOWANY (2 magnesy 6×3) — po zdjęciu pleksa wysuwa się
#                      wzdłuż schowka; ten sam rowek 3,5 × 2, otwór na szufladkę z kołem-kluczem, od środka występ z 2 gniazdami magnesów.
#   kostka_magnesy.stl — klin w narożniku 5|6 (przyklejony do obu ścianek, pod kasetą szufladki), 2 gniazda magnesów 6×3.
# Pleksa: 296,5 × 148 × 3 (w rowkach 2 mm z każdego końca, luz 0,25 na końcach). Płyta z osiami (u 3…297) wchodzi w płytkie
# wycięcie boków (tam bok ma 2,7 mm). Rowek ma od zewnątrz wargę 0,8 mm (w zamkniętym pudełku zostaje ok. 1,2 mm do wieży).
# Sprawdza: koła, piasty, osie, płyta, silnik, szufladka z kasetą i serwem, pleksa / boki i kostka; zdejmowanie boku u300
# (przesunięcie +u) nie zahacza o pleksę, płytę ani szufladkę. Uruchom: python cad/schowek_tryby_boki.py
import os, sys, math, json
import numpy as np, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import schowek_tryby_przekroj as PR

TU = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(TU, 'stl', 'schowek_tryby'); os.makedirs(OUT, exist_ok=True)
_U = PR._U
A, B, UV, NV, L = _U['A'], _U['B'], _U['u'], _U['n'], _U['L']
def td(p): return ((p[0] - B[0]) * UV[0] + (p[1] - B[1]) * UV[1], (p[0] - B[0]) * NV[0] + (p[1] - B[1]) * NV[1])
V = td(PR.V56)                                            # wewnętrzny narożnik 5|6 w (t, d); B = (0, 0), A = (L, 0)
Rm = (PR.BOK * math.sqrt(3) / 2 - PR.T / 2) / math.cos(math.radians(30))
OS56 = td((Rm * math.cos(math.radians(210)), Rm * math.sin(math.radians(210))))   # oś zawiasu 5|6 (środek grubości)

BT = 3.5                                                  # grubość boku
PL_GR, ROW_W, ROW_G, WARGA = 3.0, 3.5, 2.0, 0.8           # pleksa, rowek (szer. w d, głęb. w u), warga nad pleksą
PL_U0, PL_U1 = BT - ROW_G + 0.25, 300 - BT + ROW_G - 0.25 # pleksa wzdłuż (296,5)
PLYTA = dict(u=(3.0, 297.0), d=(11.0, 14.0))              # płyta z osiami (tryby.py PL_OD/PL_DO, U0/U1)
WC_LUZ = 0.3                                              # wycięcie na płytę: luz
KOST_U = 8.0                                              # kostka magnesów (u)
KOST_D0 = 29.5                                            # kostka od tej głębokości w dół do narożnika (pod kasetą d ≤ 26,7)
MAG = (6.4, 3.3)                                          # gniazdo magnesu 6×3
LUZ = 0.25

def cs(pts): return m3.CrossSection([pts], m3.FillRule.EvenOdd)
def polplaszczyzna(p, q, strona):                        # duży wielokąt po stronie punktu `strona` od prostej p–q
    dx, dy = q[0] - p[0], q[1] - p[1]; ln = math.hypot(dx, dy); ux, uy = dx / ln, dy / ln; nx, ny = -uy, ux
    if (strona[0] - p[0]) * nx + (strona[1] - p[1]) * ny < 0: nx, ny = -nx, -ny
    R = 1000
    return cs([(p[0] - ux * R, p[1] - uy * R), (p[0] + ux * R, p[1] + uy * R), (p[0] + ux * R + nx * R, p[1] + uy * R + ny * R), (p[0] - ux * R + nx * R, p[1] - uy * R + ny * R)])
def prost(t0, t1, d0, d1): return cs([(t0, d0), (t1, d0), (t1, d1), (t0, d1)])
SRODEK = ((V[0] + L / 2) / 2, V[1] / 3)                   # punkt w środku trójkąta
WNETRZE = polplaszczyzna(V, (L, 0.0), SRODEK) ^ polplaszczyzna(V, (0.0, 0.0), SRODEK)               # nad ścianką 5 i przed ścianką 6
ZAWIAS = m3.CrossSection.circle(PR.T / 2 + 0.8, 48).translate([OS56[0], OS56[1]])     # knykcie zawiasu 5|6
TROJ = cs([(0.0, 0.0), (L, 0.0), V])
PASMO = prost(0.0, L + 20, -(PL_GR + 0.25 + WARGA), 0.0)                # nad pleksą: rowek + warga (d < 0)
BOK2D = ((TROJ + PASMO) ^ WNETRZE) - ZAWIAS
BOK2D = BOK2D.offset(-LUZ / 2, m3.JoinType.Miter)
ROWEK2D = prost(-5, L + 20, -(PL_GR + 0.25), 0.25)       # rowek 3,5 (pleksa 3 ± tolerancja)
PLYTA2D = prost(28.0 - WC_LUZ - 0.5, 126.0 + WC_LUZ + 0.5, PLYTA['d'][0] - WC_LUZ, PLYTA['d'][1] + WC_LUZ)
KOST2D = (TROJ ^ prost(-50, 300, KOST_D0, 200) ^ WNETRZE) - ZAWIAS
KOST2D = KOST2D.offset(-LUZ / 2, m3.JoinType.Miter)
MAGNESY = [(V[0] - 9.0, KOST_D0 + 4.6), (V[0] + 9.0, KOST_D0 + 4.6)]

def wyciagnij(c, u0, u1):                                  # (t, d) × u → bryła w układzie (u, t, d)
    m = c.extrude(u1 - u0)                                 # x = t, y = d, z = u
    return m.transform([[0, 0, 1, u0], [1, 0, 0, 0], [0, 1, 0, 0]])
def pudlo(u0, u1, t0, t1, d0, d1): return m3.Manifold.cube([u1 - u0, t1 - t0, d1 - d0]).translate([u0, t0, d0])
def walec_u(r, t, d, u0, u1): return m3.Manifold.cylinder(u1 - u0, r, r, 32).rotate([0, 90, 0]).translate([u0, t, d])

def bok(koniec):
    """koniec 0: u 0…3,5 (klejony); 300: u 296,5…300 (zdejmowany, otwór na szufladkę, występ z magnesami)"""
    if koniec == 0: u_in, u_out, s = BT, 0.0, 1
    else: u_in, u_out, s = 300 - BT, 300.0, -1
    lo, hi = sorted((u_in, u_out))
    b = wyciagnij(BOK2D, lo, hi)
    r0, r1 = sorted((u_in, u_in - s * ROW_G))
    b -= wyciagnij(ROWEK2D, r0 - 0.01, r1 + 0.01)                                  # rowek na pleksę od środka
    pc = PLYTA['u'][0] if koniec == 0 else PLYTA['u'][1]                     # wycięcie na koniec płyty z osiami
    p0, p1 = sorted((u_in, pc - s * WC_LUZ))
    b -= wyciagnij(PLYTA2D, p0 - 0.01, p1 + 0.01)
    if koniec == 300:
        import szufladka as SZ
        b -= pudlo(lo - 1, hi + 1, SZ.T0 - SZ.LUZ, SZ.T1 + SZ.LUZ, SZ.D0 - SZ.LUZ, SZ.D1 + SZ.LUZ)        # otwór na szufladkę
        b += wyciagnij(KOST2D, u_in - 2.5, u_in + 0.01)                                                   # występ pod magnesy
        for (t, d) in MAGNESY: b -= walec_u(MAG[0] / 2, t, d, u_in - 2.5 - 0.01, u_in - 2.5 + MAG[1])
    return b

PODZIAL = 152.0                                            # szew płyty (tryby.py: płyta lewa 149 mm od u 3)
def lacznik():
    g = [x / 4 for x in range(0, int(L * 4)) if PR.glebokosc(x / 4) >= 17.0]
    return pudlo(PODZIAL - 15, PODZIAL + 15, g[0], g[-1], 14.0, 16.5)

def moc_plyty():
    """otwory M3 płyty z osiami (jak w tryby.py: MOC) — (u, t)"""
    UKL = json.load(open(os.path.join(TU, 'tryby_uklad.json'), encoding='utf-8'))
    T0p, T1p = UKL.get('plyta_t', [28.0, 126.0]); su, st = UKL['silnik']['u'], UKL['silnik']['t']
    moc = [(u, t) for u in (9, 75, 150, 225, 291) for t in (T0p + 6.5, T1p - 6.5)]
    return [(u, t) for u, t in moc if all(math.hypot(u - k['u'], t - k['t']) > 9 for k in UKL['kola']) and math.hypot(u - su, t - st) > 12]

def dystanse():
    """słupki Ø8 pod otwory M3 płyty: od tyłu płyty (d 14) do ścianki 5 lub 6, otwór Ø2,5 pod wkręt M3 (wkręca się w słupek),
    stopa przycięta skośnie do ścianki — klej. Zwraca listę (u, t, bryła)."""
    wn = wyciagnij(WNETRZE, -10, 310)
    out = []
    for (u, t) in moc_plyty():
        if abs(u - PODZIAL) < 15 + 4.5: continue              # przy szwie płyty jest łącznik (2,5 mm z tyłu) — tam bez dystansu
        s = m3.Manifold.cylinder(60, 4.0, 4.0, 40).translate([u, t, PLYTA['d'][1]]) ^ wn
        s -= m3.Manifold.cylinder(60, 1.25, 1.25, 24).translate([u, t, PLYTA['d'][1] - 1])
        out.append((u, t, s))
    return out

def numeruj(dy):
    """numery dystansów: 1–4 przy ściance 6 (mniejsze t), 5–8 przy ściance 5, w każdym rzędzie od końca przy silniku (u = 0)"""
    return sorted(dy, key=lambda x: (x[1] > L / 2, x[0]))

def napis(txt, h, lustro=False):
    """CrossSection z tekstu (wycentrowany w 0, 0), wysokość cyfr h"""
    from matplotlib.textpath import TextPath
    from matplotlib.font_manager import FontProperties
    tp = TextPath((0, 0), txt, size=h * 1.37, prop=FontProperties(family='DejaVu Sans', weight='bold'))
    pol = [np.asarray(p) for p in tp.to_polygons() if len(p) > 2]
    c = m3.CrossSection([p.tolist() for p in pol], m3.FillRule.EvenOdd)
    b = c.bounds(); c = c.translate([-(b[0] + b[2]) / 2, -(b[1] + b[3]) / 2])
    return c.mirror([1, 0]) if lustro else c

KOSZ_PX, KOSZ_PY, KOSZ_LUZ = 17.0, 24.0, 0.7                # rozstaw gniazd, luz dystans–koszyczek
def koszyk(dy):
    """koszyczek do druku: płytka 1 mm z otworami (dystanse stoją w nich na stole, osobno — luz 0,7), numery 1–8 wypukłe obok,
    niska ranta. Na każdym dystansie numer wklęsły w płaskiej stronie (od płyty), lustrzanie — czyta się patrząc na tę stronę."""
    out = m3.Manifold(); W, H = 4 * KOSZ_PX + 4, 2 * KOSZ_PY + 4
    plyt = m3.Manifold.cube([W, H, 1.0])
    plyt -= m3.Manifold.cube([W - 2.4, H - 2.4, 5]).translate([1.2, 1.2, 1.0])
    rama = m3.Manifold.cube([W, H, 3.0]) - m3.Manifold.cube([W - 2.4, H - 2.4, 5]).translate([1.2, 1.2, -1])
    kosz = plyt + rama
    for i, (u, t, s) in enumerate(numeruj(dy)):
        cx, cy = 2 + KOSZ_PX * (i % 4) + KOSZ_PX / 2, 2 + KOSZ_PY * (1 - i // 4) + KOSZ_PY / 2 + 3.0
        kosz -= m3.Manifold.cylinder(5, 4.0 + KOSZ_LUZ, 4.0 + KOSZ_LUZ, 48).translate([cx, cy, -1])
        kosz += napis(str(i + 1), 6.0).extrude(0.8).translate([cx, cy - 9.3, 1.0])
        # dystans: (u, t, d) → x, y wokół gniazda, z = d − 14 (strona płyty na stole); numer wklęsły 0,4 od spodu
        d = s.translate([-u, -t, -PLYTA['d'][1]])
        d -= napis(str(i + 1), 2.4, lustro=True).extrude(0.41).translate([0, 2.65, -0.01])
        out += d.translate([cx, cy, 0])
    return kosz + out

def kostka():
    u1 = 300 - BT - 2.5; k = wyciagnij(KOST2D, u1 - KOST_U, u1)
    for (t, d) in MAGNESY: k -= walec_u(MAG[0] / 2, t, d, u1 - MAG[1], u1 + 0.01)
    return k

if __name__ == '__main__':
    import trimesh
    sys.stdout.reconfigure(encoding='utf-8')
    with open(os.devnull, 'w') as dn:
        so = sys.stdout; sys.stdout = dn
        import szufladka as SZ
        sys.stdout = so
    UKL = json.load(open(os.path.join(TU, 'tryby_uklad.json'), encoding='utf-8')); Mo = UKL['modul']
    B0, B3, KO = bok(0), bok(300), kostka()
    kol = lambda a, b: round((a ^ b).volume(), 3)
    # inne części w schowku (układ u, t, d)
    kola = m3.Manifold(); osie = m3.Manifold()
    for k in UKL['kola']:
        ra = Mo * (k['z1'] / 2 + 1)
        kola += m3.Manifold.cylinder(4.0, ra, ra, 96).translate([k['u'], k['t'], 2.0])
        kola += m3.Manifold.cylinder(4.6, 4.5, 4.5, 32).translate([k['u'], k['t'], 6.0])
        osie += m3.Manifold.cylinder(11.5, 2.0, 2.0, 24).translate([k['u'], k['t'], 2.5])
    T0p, T1p = UKL.get('plyta_t', [28.0, 126.0])
    plyta = pudlo(*PLYTA['u'], T0p, T1p, *PLYTA['d'])
    pleksa = pudlo(PL_U0, PL_U1, 0.0, L, -PL_GR, 0.0)
    szuf = SZ.szufladka() + SZ.kaseta() + SZ.sg_korpus()
    inne = kola + osie + plyta + szuf
    print(f'trójkąt: pleksa {L:.1f} (t), narożnik 5|6 w t {V[0]:.1f}, głęb. {V[1]:.1f} pod pleksą; boki {BT} mm, pleksa {PL_U1 - PL_U0:.1f} × {L - 0.3:.0f} × {PL_GR:.0f}')
    print('kolizje: bok u0 / koła+osie+płyta', kol(B0, kola + osie + plyta), '| bok u300 / koła+osie+płyta', kol(B3, kola + osie + plyta),
          '| bok u300 / szufladka+kaseta+serwo', kol(B3, szuf), '| kostka / wszystko', kol(KO, inne + B3))
    print('kaseta (podkładka) / płyta:', kol(SZ.kaseta(), plyta), '(0 = styk, klej)')
    print('pleksa / boki (w rowkach):', kol(pleksa, B0 + B3), '| pleksa / koła, osie, płyta:', kol(pleksa, kola + osie + plyta))
    print('pleksa w rowku: z każdego końca', round(ROW_G - 0.25, 2), 'mm')
    mz = max(kol(B3.translate([dx, 0, 0]), pleksa + plyta + szuf + KO) for dx in np.arange(0.5, 8.01, 0.5))
    print('zdejmowanie boku u300 (+u do 8 mm) / pleksa, płyta, szufladka, kostka:', mz)
    ms = max(kol(SZ.szufladka().translate([dx, 0, 0]), B3) for dx in np.arange(0, SZ.WYSUW + 0.01, 1.0))
    print('szufladka wysuwana przez otwór / bok u300:', ms)
    # luz do leżącej wieży: warga wystaje nad pleksę o WARGA
    print(f'zamknięte pudełko: warga {WARGA} nad pleksą, luz pleksy do wieży {PR.LUZ_WIEZA:.2f} → zostaje {PR.LUZ_WIEZA - WARGA:.2f} mm')
    # do druku: zewnętrzną stroną do stołu (rowek i magnesy do góry)
    def zapisz(m, nazwa, flip, obrot=True):
        me = m.to_mesh(); t = trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False)
        if obrot: t.apply_transform(trimesh.transformations.rotation_matrix(math.radians(-90 if flip else 90), [0, 1, 0]))   # u → z
        t.apply_translation(-t.bounds[0]); t.export(os.path.join(OUT, nazwa))
        e = t.extents; print(f'  {nazwa:20s} {e[0]:6.1f} × {e[1]:6.1f} × {e[2]:5.1f} mm  {t.volume / 1000:.1f} cm³  szczelny {t.is_watertight}')
    zapisz(B0, 'bok_u0.stl', True); zapisz(B3, 'bok_u300.stl', False); zapisz(KO, 'kostka_magnesy.stl', False)
    # dystanse pod płytę z osiami: kolizje z silnikiem, łącznikiem płyty, kasetą, kostką
    su, st = UKL['silnik']['u'], UKL['silnik']['t']
    silnik = m3.Manifold.cylinder(19, 14, 14, 48).translate([su - 8, st, 14.0])      # korpus Ø28 × 19 (środek ok. 8 mm od wałka, w −u)
    DY = dystanse(); dm = m3.Manifold()
    for u, t, s in DY:
        h = s.bounding_box(); print(f'  dystans u {u:5.0f} t {t:5.1f}: do {h[5] - PLYTA["d"][1]:.1f} mm, / silnik, kaseta+serwo, kostka:',
              kol(s, silnik), kol(s, szuf), kol(s, KO), '| łącznik', kol(s, lacznik()))
    zapisz(koszyk(DY), 'dystanse.stl', False, obrot=False)            # koszyczek z numerami + 8 dystansów płaską górą (strona płyty) do stołu
    # podgląd: przekrój i widok od środka boku u300
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, 2, figsize=(15, 6.5))
    def rys(ax, c, **kw):
        for p in c.to_polygons():
            p = np.array(p); ax.fill(p[:, 0], p[:, 1], **kw)
    for ax, (nm, m, u) in zip(axs, (('bok u0 (od środka schowka)', B0, BT - 0.5), ('bok u300 (od środka schowka)', B3, 300 - BT + 0.5))):
        przek = lambda mm, uu: mm.transform([[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, -uu]]).slice(0)
        rys(ax, przek(m, u), fc='#c9a880', ec='#555', lw=0.6)
        if u > 150:
            rys(ax, przek(KO, 300 - BT - 3), fc='#8a6a3a', ec='#333', lw=0.5, alpha=0.6)
            rys(ax, przek(SZ.szufladka(), 299), fc='#d9b25a', ec='#333', lw=0.4, alpha=0.7)
        rys(ax, prost(0, L, -PL_GR, 0), fc='#9fd0ff', alpha=0.5)
        rys(ax, PLYTA2D, fc='none', ec='#2a2', lw=0.8)
        for (t, d) in (MAGNESY if u > 150 else []): ax.add_patch(plt.Circle((t, d), 3.2, fc='#888', ec='k'))
        ax.plot([0, V[0], L], [0, V[1], 0], color='#444', lw=0.5, ls='--')
        ax.set_aspect('equal'); ax.invert_yaxis(); ax.set_title(nm + ' — t wzdłuż pleksy, d w głąb', fontsize=10)
    fig.suptitle('Boczne trójkąty schowka z trybami: niebieskie — pleksa w rowku, zielone — wycięcie na płytę z osiami, złote — szufladka, szare — magnesy', fontsize=10)
    fig.savefig(os.path.join(TU, 'podglad', 'schowek_tryby_boki.png'), dpi=90); print('podgląd: cad/podglad/schowek_tryby_boki.png')
