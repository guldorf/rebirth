# REBIRTH — jak upakować elektronikę w baterii-kostce: biała LED 5 mm + 22 Ω oraz Rx + 1N4148 (pytanie autora 2026-12-22).
# Układ „pierścień” wokół łuku pod diodę: plus → LED → 22 Ω → minus → Rx → 1N4148 → plus. Kolejność w pierścieniu jest
# taka sama jak kolejność leżenia, więc żaden drut nie krzyżuje się z innym. Wszystko leży pod koroną łuku (z < 12,4),
# poniżej diody — nie zasłania światła.
# Układ współrzędnych: u = wzdłuż łuku, v = wzdłuż złącza pogo (v > 0 = strona plusa), z = wysokość nad spodem kostki.
# ZAŁOŻONE: rezystor 1/4 W Ø2,5 × 6,5, 1N4148 Ø2 × 4, nóżki LED co 2,54 i miejsce pól lutowniczych złącza (LUT_V).
# Uruchom: python cad/bateria_kostka_upakowanie.py → cad/podglad/bateria_kostka_upakowanie.png + kontrole kolizji
import os, sys, math
import numpy as np, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bateria_kostka as B
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.path import Path
from matplotlib.patches import PathPatch, Rectangle, Circle, FancyBboxPatch

TU = os.path.dirname(os.path.abspath(__file__))
R_D, R_L, D_D, D_L, DR = 2.5, 6.5, 2.0, 4.0, 0.6      # rezystor, dioda 1N4148, drut
Z = 6.5                                               # wysokość osi części
V_D, V_22, V_RX = 4.6, -4.4, -7.7                     # części równolegle do łuku
U_K = 4.8                                             # węzły P (plus) i M (minus)
LUT_V = 3.5                                           # pola lutownicze złącza (założone, przybliżone)
P, M = (U_K, V_D, Z), (U_K, (V_22 + V_RX) / 2, Z)


def pret(a, b, d):
    a, b = np.array(a, float), np.array(b, float); w = b - a; L = np.linalg.norm(w)
    c = m3.Manifold.cylinder(L, d / 2, d / 2, 24)
    z = w / L; x = np.cross([0, 1, 0] if abs(z[1]) < 0.9 else [1, 0, 0], z); x /= np.linalg.norm(x); y = np.cross(z, x)
    return c.transform(np.column_stack([x, y, z, a]).tolist())


def drut(pts): return m3.Manifold.batch_boolean([pret(a, b, DR) for a, b in zip(pts[:-1], pts[1:])] + [m3.Manifold.sphere(DR / 2, 16).translate(p) for p in pts], m3.OpType.Add)


CZ = {   # korpusy: (początek, koniec, średnica)
    '1N4148': ((-D_L / 2, V_D, Z), (D_L / 2, V_D, Z), D_D),
    '22': ((-R_L / 2 + 0.4, V_22, Z), (R_L / 2 + 0.4, V_22, Z), R_D),
    'Rx': ((-R_L / 2, V_RX, Z), (R_L / 2, V_RX, Z), R_D)}
DRUTY = {
    'LED + (długa)': [(1.27, 0, B.LED_Z), (1.27, 0, 9.3), (2.6, V_D - 1.6, 8.4), P],
    'LED − (krótka)': [(-1.27, 0, B.LED_Z), (-1.27, 0, 9.3), (-4.2, V_22 + 1.2, 8.2), (-4.2, V_22, Z), (-R_L / 2 + 0.4, V_22, Z)],
    '1N4148 → plus': [(D_L / 2, V_D, Z), P],
    'łącznik pod łukiem': [(-D_L / 2, V_D, Z), (-5.6, V_D, Z), (-5.6, V_RX, Z), (-R_L / 2, V_RX, Z)],
    'Rx → minus': [(R_L / 2, V_RX, Z), (U_K, V_RX, Z), M],
    '22 Ω → minus': [(R_L / 2 + 0.4, V_22, Z), (U_K, V_22, Z), M]}
PRZEWODY = {'plus': [(0.6, LUT_V, 4.0), (2.6, LUT_V, 4.6), P], 'minus': [(0.6, -LUT_V, 4.0), (3.0, -LUT_V - 0.6, 4.6), M]}

if __name__ == '__main__':
    obr = lambda m: m.rotate([0, 0, 45])              # łuk (−45°) → oś u; złącze (+45°) → oś v
    dk, wk, led = obr(B.dekielek()), obr(B.wklad()), obr(B.dioda())
    kor = {n: pret(*c) for n, c in CZ.items()}; dr = {n: drut(p) for n, p in DRUTY.items()}
    print('== kontrola (mm³) ==')
    for n, m in {**kor, **dr}.items():
        print(f'  {n:20s} dekielek {(m ^ dk).volume():.3f} | wkład {(m ^ wk).volume():.3f} | LED {(m ^ led).volume():.3f} | z {m.bounding_box()[2]:.1f}…{m.bounding_box()[5]:.1f}')
    nk = list(kor)
    print('  korpusy między sobą:', [(a, b, round((kor[a] ^ kor[b]).volume(), 3)) for i, a in enumerate(nk) for b in nk[i + 1:]])
    # druty, które nie mają wspólnego węzła, nie mogą się stykać (min. 0,8 mm odstępu osi)
    def odl(p, q):
        g = lambda pts: np.concatenate([np.linspace(a, b, 40) for a, b in zip(pts[:-1], pts[1:])]); a, b = g(p), g(q)
        return np.sqrt(((a[:, None] - b[None]) ** 2).sum(-1)).min()
    n = list(DRUTY); wspolne = [{'LED + (długa)', '1N4148 → plus'}, {'Rx → minus', '22 Ω → minus'}]
    print('  najmniejsze odstępy osi drutów bez wspólnego węzła:', min((round(odl(DRUTY[a], DRUTY[b]), 2), a, b) for i, a in enumerate(n) for b in n[i + 1:] if {a, b} not in wspolne))

    TLO, TX, ZL, SZ = '#ffffff', '#222222', '#b07a18', '#777777'
    K = {'plus': '#d62828', 'minus': '#1d3557', 'srodek': '#6a4c93'}
    KD = {'LED + (długa)': 'plus', '1N4148 → plus': 'plus', 'LED − (krótka)': 'srodek', 'łącznik pod łukiem': 'srodek', 'Rx → minus': 'minus', '22 Ω → minus': 'minus'}
    fig, ((a1, a2), (a3, a4)) = plt.subplots(2, 2, figsize=(17, 15), facecolor=TLO, gridspec_kw=dict(height_ratios=[1.12, 1], width_ratios=[1.08, 1]))
    def cs_rys(ax, cs, kol, **k):
        pol = [np.asarray(p) for p in cs.to_polygons()]
        if not pol: return
        v = np.concatenate([np.vstack([p, p[:1]]) for p in pol]); c = np.concatenate([[Path.MOVETO] + [Path.LINETO] * (len(p) - 1) + [Path.CLOSEPOLY] for p in pol])
        ax.add_patch(PathPatch(Path(v, c), facecolor=kol, **k))
    def czesc(ax, n, i, j):                             # korpus w rzucie na osie i, j
        a, b, d = CZ[n]; x0, x1 = a[i], b[i]; y = a[j]
        kol = '#f0a35e' if n == '1N4148' else '#8ecae6'
        ax.add_patch(FancyBboxPatch((x0, y - d / 2), x1 - x0, d, boxstyle='round,pad=0,rounding_size=0.5', fc=kol, ec=TX, lw=1, zorder=6))
        if n == '1N4148': ax.add_patch(Rectangle((x1 - 1.0, y - d / 2), 0.5, d, fc='black', zorder=7))
    # 1. z góry
    a1.set_title('1. Widok z góry — bez obudowy i wkładu (łuk poziomo, złącze pionowo)', fontsize=13, loc='left')
    cs_rys(a1, wk.slice(8.0), '#ffe0a8', ec='#d9a441', lw=0.8, zorder=1)
    cs_rys(a1, dk.project(), '#efe9df', ec='#b9ae9c', lw=0.8, zorder=0.5)
    cs_rys(a1, B.stadion(B.ZL_UCHO_L, B.ZL_UCHO_W).rotate(90), '#c4c9cf', ec='#888', lw=0.8, zorder=2)
    cs_rys(a1, B.stadion(B.ZL_L, B.ZL_W).rotate(90), '#9aa1a8', ec='#666', lw=0.8, zorder=2.1)
    a1.add_patch(Rectangle((-B.MOST_U, -B.MOST_W / 2), 2 * B.MOST_U, B.MOST_W, fc='#d8cbb4', ec='#9b8b6d', lw=1, alpha=0.75, zorder=4))
    a1.add_patch(Circle((0, 0), B.LED_KOL_D / 2, fc='#fffbe0', ec=TX, lw=1.2, alpha=0.85, zorder=8)); a1.text(0, 0, 'LED', ha='center', va='center', fontsize=10, zorder=9)
    for n_, p in DRUTY.items():
        p = np.array(p); a1.plot(p[:, 0], p[:, 1], color=K[KD[n_]], lw=3, solid_capstyle='round', solid_joinstyle='round', zorder=3 if n_ == 'łącznik pod łukiem' else 5)
    for n_, p in PRZEWODY.items():
        p = np.array(p); a1.plot(p[:, 0], p[:, 1], color=K[n_], lw=3, ls=(0, (1.5, 1)), zorder=3.5)
        a1.add_patch(Circle(p[0][:2], 0.7, fc='#e8c04a', ec=TX, lw=0.8, zorder=3.6))
    for n_ in CZ: czesc(a1, n_, 0, 1)
    for q, t in ((P, 'plus'), (M, 'minus')): a1.add_patch(Circle(q[:2], 0.65, fc=K[t], ec='white', lw=1, zorder=10))
    def op(ax, t, xy, xt, kol=TX, ha='left'): ax.annotate(t, xy, xt, fontsize=11, color=kol, ha=ha, va='center', zorder=12, arrowprops=dict(arrowstyle='-', color=kol, lw=0.9))
    op(a1, 'węzeł PLUS\n(2 druty + przewód)', P[:2], (13.5, 9.5), K['plus'])
    op(a1, 'węzeł MINUS\n(2 druty + przewód)', M[:2], (13.5, -9.5), K['minus'])
    op(a1, '1N4148\npasek do plusa', (0.5, V_D + 0.9), (6.2, 14.5))
    op(a1, '22 Ω', (-2.2, V_22), (-13.5, -9.0), ha='right'); op(a1, 'Rx (inny w każdej\nbaterii)', (-2.0, V_RX - 1), (-10.5, -14.0), ha='right')
    op(a1, 'łącznik Rx – 1N4148\nprzechodzi POD łukiem', (-5.6, 2.9), (-12.0, 11.5), K['srodek'], ha='right')
    op(a1, 'łuk', (-8.8, 0), (-19.5, 2.8), '#7d6c4c', ha='right'); op(a1, 'złącze pogo', (-1.0, 8.6), (-5.5, 16.0), SZ, ha='right')
    a1.set_xlim(-27, 25); a1.set_ylim(-20.5, 20.5)
    # 2. z boku
    a2.set_title('2. Przekrój wzdłuż łuku — wszystko pod diodą', fontsize=13, loc='left')
    pion = lambda m: m.rotate([-90, 0, 0]).slice(0.0)          # przekrój v = 0: poziomo u, pionowo z
    cs_rys(a2, pion(obr(B.obudowa('Ru'))), '#cfcac0', ec='#8b867c', lw=0.8); cs_rys(a2, pion(wk), '#ffe0a8', ec='#d9a441', lw=0.8); cs_rys(a2, pion(dk), '#d8cbb4', ec='#9b8b6d', lw=0.8)
    cs_rys(a2, pion(led), '#fffbe0', ec=TX, lw=1.2, zorder=4); a2.text(0, 16.5, 'LED', ha='center', va='center', fontsize=10, zorder=9)
    for s_, t in ((1.27, 'plus'), (-1.27, 'srodek')): a2.plot([s_, s_], [B.LED_Z, 9.3], color=K[t], lw=3, zorder=5)
    a2.plot([1.27, 2.6, U_K], [9.3, 8.4, Z], color=K['plus'], lw=3, zorder=5); a2.plot([-1.27, -4.2, -4.2], [9.3, 8.2, Z], color=K['srodek'], lw=3, zorder=5)
    a2.plot([-R_L / 2, U_K], [Z, Z], color=K['minus'], lw=3, zorder=4); a2.add_patch(Circle((-5.6, Z), 0.45, fc=K['srodek'], ec='white', zorder=8))
    czesc(a2, '22', 0, 2)
    a2.axhline(B.LED_Z, color='#2a9d8f', ls='--', lw=1); a2.text(23.5, B.LED_Z + 0.9, 'wyżej tylko\ndioda i światło', color='#2a9d8f', fontsize=11)
    op(a2, 'rezystory i 1N4148\nleżą na 6,5 mm', (2.5, Z), (23.5, 7.5)); op(a2, 'łącznik\npod łukiem', (-5.6, Z), (-23.5, 6.5), K['srodek'], ha='right')
    a2.set_xlim(-32, 36); a2.set_ylim(-1.5, 32)
    # 3. rozwinięty pierścień
    a3.set_title('3. Co z czym łączyć', fontsize=13, loc='left')
    xs = dict(L=1.0, S=6.2, R=11.4)
    a3.plot([1, 1], [2, 8], color=K['plus'], lw=5); a3.plot([11.4, 11.4], [2, 8], color=K['minus'], lw=5)
    a3.text(1, 8.7, 'PLUS\n(pole złącza A)', ha='center', color=K['plus'], fontsize=12); a3.text(11.4, 8.7, 'MINUS\n(pole złącza B)', ha='center', color=K['minus'], fontsize=12)
    for y in (6.8, 3.2): a3.plot([1, 11.4], [y, y], color=SZ, lw=2.5, zorder=1)
    a3.add_patch(Circle((4.0, 6.8), 0.75, fc='#fffbe0', ec=TX, zorder=3)); a3.text(4.0, 6.8, 'LED', ha='center', va='center', fontsize=10, zorder=4)
    a3.text(2.35, 7.15, 'długa', ha='center', fontsize=10); a3.text(5.6, 7.15, 'krótka', ha='center', fontsize=10)
    a3.add_patch(Rectangle((7.4, 6.45), 2.2, 0.7, fc='#8ecae6', ec=TX, zorder=3)); a3.text(8.5, 6.8, '22 Ω', ha='center', va='center', fontsize=11, zorder=4)
    a3.add_patch(Rectangle((3.2, 2.9), 1.6, 0.6, fc='#f0a35e', ec=TX, zorder=3)); a3.add_patch(Rectangle((3.4, 2.9), 0.2, 0.6, fc='black', zorder=4))
    a3.text(4.0, 2.35, '1N4148, pasek do plusa', ha='center', fontsize=10)
    a3.add_patch(Rectangle((7.4, 2.85), 2.2, 0.7, fc='#8ecae6', ec=TX, zorder=3)); a3.text(8.5, 3.2, 'Rx', ha='center', va='center', fontsize=11, zorder=4)
    a3.text(6.2, 5.0, 'Rx:  RU 1 k · PR 3,3 k · DY 4,7 k · HF 10 k\nBI 20 k · SM 6,8 k · GD 2,2 k', ha='center', va='center', fontsize=11)
    a3.set_xlim(-0.6, 13); a3.set_ylim(1.4, 10.2)
    # 4. kolejność
    a4.set_title('4. Kolejność', fontsize=13, loc='left')
    kroki = ['Do pól złącza przylutuj 2 cienkie przewody po ok. 25 mm\n(czerwony = plus, czarny = minus). Rób to poza dekielkiem.',
             'Wsuń złącze pod łukiem w gniazdo dekielka.\nPrzewody wyprowadź na boki, po obu stronach łuku.',
             'Zlutuj na stole Rx z 1N4148 (koniec bez paska).\nNa złącze lutowane załóż koszulkę termokurczliwą.',
             'Włóż LED z góry w szczelinę łuku, długą nóżką w stronę plusa.\nRozchyl nóżki pod łukiem na dwie strony.',
             'Do krótkiej nóżki dolutuj 22 Ω. Przełóż pod łukiem łącznik\nRx – 1N4148, części ułóż jak na rysunku 1.',
             'Zlutuj węzeł PLUS i węzeł MINUS razem z przewodami.\nLutuj krótko, z grotem z dala od plastiku.',
             'Sprawdź w testerze, dopiero potem daj kroplę kleju\nna gorąco i zamknij kostkę.']
    for i, k in enumerate(kroki):
        y = 9.55 - i * 1.4; a4.add_patch(Circle((0.45, y), 0.33, fc=ZL, ec='none')); a4.text(0.45, y, str(i + 1), color='white', ha='center', va='center', fontsize=12); a4.text(1.05, y, k, va='center', fontsize=11.5, color=TX)
    a4.set_xlim(0, 11); a4.set_ylim(0.3, 10.2)
    for a in (a1, a2, a3): a.set_aspect('equal')
    for a in (a1, a2, a3, a4): a.axis('off')
    fig.suptitle('REBIRTH — bateria-kostka: LED, 22 Ω, Rx i 1N4148 w środku', fontsize=17, y=0.985)
    fig.tight_layout(rect=(0, 0, 1, 0.97)); fig.savefig(os.path.join(TU, 'podglad', 'bateria_kostka_upakowanie.png'), dpi=100, facecolor=TLO)
    print('ok')
