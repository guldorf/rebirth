# REBIRTH — podstawka na 7 rezystorów 10 kΩ slotów baterii (prośba autora 2026-12-23: „płytka, do której dodam wszystkie
# rezystory 10k, aby nie zrobiły mi się krzaczki z drutów”). Miejsce: schowek z trybami, za płytą z osiami, obok ESP32-S3.
#
# Każda kolumna = jeden slot: rezystor leży w gnieździe; jego DOLNA nóżka spotyka w komorze 2 przewody (od minusa slotu = B
# i do GPIO — to jeden punkt, więc obojętne, który przewód w którym rowku); GÓRNA nóżka zagięta w bok leży we wspólnym rowku
# 3,3 V (nóżki zachodzą na siebie i robią szynę), z którego jeden przewód wychodzi bokiem do 3V3 w ESP.
#
# Mała i cienka, bez pokrywki i wkrętów (autor 2026-12-23); przyklejana taśmą dwustronną. Cyfry na górze = numer GPIO.
# Plik: cad/stl/schowek_tryby/rezystory_podstawka.stl
# Uruchom: python cad/rezystory_slotow.py   → STL, kontrole, podgląd cad/podglad/rezystory_slotow.png
import os, sys, math, json, io, contextlib
import numpy as np, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bateria import napis, zapisz, raport

TU = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(TU, 'stl', 'schowek_tryby')
GPIO = [1, 2, 4, 5, 6, 7, 8]                       # nóżki B slotów 1–7 (docs/tester.js: slotB)
P, MARG = 6.0, 2.0                                 # rozstaw kolumn, margines z boków
SZER, DL = 7 * P + 2 * MARG, 31.5
GR, KOM = 3.8, 2.8                                 # grubość, głębokość gniazd (dno 1,0)
ROW_G, ROW_W, PRZEW, ROW_X = 2.0, 1.7, 1.25, 1.5   # rowek na przewód: głęb., szer., zwężenie trzymające izolację, odsunięcie od osi
REZ = (3.0, 7.4)                                   # gniazdo rezystora 1/4 W (korpus ok. Ø2,5 × 6,5)
Y_KOM, Y_REZ, Y_SZY = (6.0, 13.0), (14.2, 14.2 + REZ[1]), (22.8, 26.0)
SX = lambda i: MARG + P * (i + 0.5)

def pud(x0, x1, y0, y1, z0, z1): return m3.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])
def zaokr(w, h, r, g): return m3.CrossSection.square([w - 2 * r, h - 2 * r]).offset(r, m3.JoinType.Round, 2.0, 48).translate([r, r]).extrude(g)
def rowek(x, y0, y1, pion=True):
    """rowek na przewód od góry; 2 pary garbków zwężają go do PRZEW"""
    r = pud(x - ROW_W / 2, x + ROW_W / 2, y0, y1, GR - ROW_G, GR + 1); g = (ROW_W - PRZEW) / 2
    d = y1 - y0
    for k, yy in enumerate((y0 + d * 0.35, y0 + d * 0.7)):
        for s in (-1, 1):
            r -= m3.Manifold.cylinder(ROW_G + 2, 0.9, 0.9, 32).translate([x + s * (ROW_W / 2 + 0.9 - g), yy, GR - ROW_G - 0.5])
    return r

def podstawka():
    b = zaokr(SZER, DL, 1.5, GR); z0 = GR - KOM; xk = SX(6) + 1.6
    for i in range(7):
        x = SX(i)
        b -= rowek(x - ROW_X, -0.01, Y_KOM[0] + 0.01) + rowek(x + ROW_X, -0.01, Y_KOM[0] + 0.01)
        b -= pud(x - 2.4, x + 2.4, *Y_KOM, z0, GR + 1)                                  # komora na lut: rezystor + 2 przewody
        b -= pud(x - 0.7, x + 0.7, Y_KOM[1] - 0.01, Y_SZY[0] + 0.01, z0, GR + 1)        # nóżki
        b -= pud(x - REZ[0] / 2, x + REZ[0] / 2, *Y_REZ, z0, GR + 1)
        b -= napis(str(GPIO[i]), 3.6, 4.5).extrude(1).translate([x, 28.7, GR - 0.5])
    b -= pud(SX(0) - 1.6, xk, *Y_SZY, z0, GR + 1)                                        # wspólny rowek 3,3 V
    b -= rowek(0, 0, SZER - xk + 0.02).rotate([0, 0, -90]).translate([xk - 0.01, sum(Y_SZY) / 2, 0])   # wyjście przewodu 3V3
    return b

def czesci():
    """atrapy do kontroli i podglądu: rezystory z nóżkami, przewody"""
    z = GR - KOM + 1.28; yb = sum(Y_SZY) / 2; rez, met, prz = [], [], []
    wal = lambda r, p, q: (lambda d: m3.Manifold.cylinder(float(np.linalg.norm(d)), r, r, 20).rotate([0, math.degrees(math.acos(d[2] / np.linalg.norm(d))), math.degrees(math.atan2(d[1], d[0]))]).translate(p))(np.subtract(q, p).astype(float))
    for i in range(7):
        x = SX(i); yr = sum(Y_REZ) / 2
        rez.append(wal(1.25, (x, yr - 3.25, z), (x, yr + 3.25, z)))
        met.append(wal(0.3, (x, 9.5, z), (x, yb, z)))
        met.append(wal(0.3, (x, yb, z), (min(x + 8, SX(6) + 1.2), yb, z)))
        for s in (-1, 1): prz.append((i, s, wal(0.6, (x + s * ROW_X, -9, GR - 1.2), (x + s * ROW_X, 8.0, GR - 1.2))))
    prz.append((7, 0, wal(0.6, (SX(6) + 1.0, yb, GR - 1.2), (SZER + 9, yb, GR - 1.2))))
    return rez, met, prz

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); os.makedirs(OUT, exist_ok=True)
    B = podstawka(); raport('podstawka', B); assert len(B.decompose()) == 1; zapisz(B, os.path.join(OUT, 'rezystory_podstawka.stl'))
    kol = lambda a, b: round((a ^ b).volume(), 3)
    rez, met, prz = czesci()
    print('kolizje: rezystory+nóżki / podstawka', kol(m3.Manifold.batch_boolean(rez + met, m3.OpType.Add), B),
          '| przewody Ø1,2 / podstawka', kol(m3.Manifold.batch_boolean([p[2] for p in prz], m3.OpType.Add), B))
    # czy sąsiednie punkty B są od siebie oddzielone: komory kolumn łączy tylko rowek 3,3 V
    pow_ = m3.Manifold.cube([SZER - 0.2, 18.0, KOM]).translate([0.1, 4.0, GR - KOM]) - B
    print('oddzielne komory poniżej szyny (ma być 7):', len([c for c in pow_.decompose() if c.volume() > 50]))
    # miejsce w schowku: podstawka tyłem do płyty z osiami (d 14…), długim bokiem wzdłuż schowka
    with contextlib.redirect_stdout(io.StringIO()):
        import schowek_tryby_boki as S, szufladka as SZ
        szuf = SZ.szufladka() + SZ.kaseta() + SZ.sg_korpus()
    si = json.load(open(os.path.join(TU, 'tryby_uklad.json'), encoding='utf-8'))['silnik']
    wn = S.wyciagnij(S.WNETRZE, 3.5, 296.5); D = S.PLYTA['d'][1]
    inne = szuf + S.kostka() + m3.Manifold.batch_boolean([d[2] for d in S.dystanse()], m3.OpType.Add) + m3.Manifold.cylinder(20, 22, 22, 48).translate([si['u'], si['t'], D])
    H = GR + 1.0                                   # z przewodami i taśmą
    dobre = lambda a, b, h: [(u, t) for u in range(4, 297 - a, 4) for t in range(30, 125 - b, 2)
                             if (lambda q: q.volume() - (q ^ wn).volume() < 0.5 and (q ^ inne).volume() < 0.01)(S.pudlo(u, u + a, t, t + b, D, D + h))]
    m = dobre(int(SZER), int(DL), H); e = dobre(58, 28, 10.0); ul = dobre(35, 32, 12.0)
    ob = lambda a, sa, b, sb: a[0] + sa + 1 <= b[0] or b[0] + sb + 1 <= a[0]
    uk = [(a, b, c) for a in m for b in e if ob(a, SZER, b, 58) for c in ul if ob(a, SZER, c, 35) and ob(b, 58, c, 35)]
    print(f'schowek: podstawka {SZER:.0f} × {DL:.0f} × {H:.1f}, ESP32-S3 58 × 28 × 10 i ULN2003 35 × 32 × 12 obok siebie:', len(uk), 'ustawień, np. (u, t)', uk[len(uk) // 2] if uk else 'BRAK')

    # ---------------- podgląd ----------------
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon as Pg, Circle, Rectangle
    from matplotlib.path import Path; from matplotlib.patches import PathPatch
    def rys(ax, cs, fc, ec='none', lw=0.6, z=1):
        v, c = [], []
        for p in cs.to_polygons():
            p = np.asarray(p); v += list(p) + [p[0]]; c += [Path.MOVETO] + [Path.LINETO] * (len(p) - 1) + [Path.CLOSEPOLY]
        ax.add_patch(PathPatch(Path(v, c), fc=fc, ec=ec, lw=lw, zorder=z))
    TECZA = ['#e53935', '#ff9800', '#fbc02d', '#43a047', '#1e88e5', '#8e44ad', '#795548']
    fig = plt.figure(figsize=(17, 9.6), facecolor='#f6f1e8')
    fig.text(0.03, 0.945, 'REBIRTH — podstawka na 7 rezystorów 10 kΩ (sloty baterii)', fontsize=21, weight='bold')
    ax = fig.add_axes([0.02, 0.05, 0.6, 0.86]); ax.set_xlim(-6, SZER + 14); ax.set_ylim(-21, DL + 5); ax.set_aspect('equal'); ax.axis('off')
    rys(ax, B.slice(1.5), '#8f8577', '#5a5146'); rys(ax, B.slice(GR - ROW_G - 0.3), '#b5ab9b', '#6d6354', z=2); rys(ax, B.slice(GR - 0.1), '#d9cfbd', '#6d6354', z=3)
    z = 6; yb = sum(Y_SZY) / 2
    for i in range(7):
        x = SX(i)
        ax.plot([x, x, min(x + 8, SX(6) + 1.2)], [9.5, yb, yb], color='#9aa0a6', lw=3.5, zorder=z, solid_joinstyle='round')
        ax.add_patch(Rectangle((x - 1.25, sum(Y_REZ) / 2 - 3.25), 2.5, 6.5, fc='#7db4d8', ec='#33607c', zorder=z + 1))
        for k, c in enumerate(('#6d3b1f', '#111', '#111', '#c62828', '#6d3b1f')): ax.add_patch(Rectangle((x - 1.25, sum(Y_REZ) / 2 - 2.4 + k * 1.1), 2.5, 0.5, fc=c, zorder=z + 2))
        for s, y1 in ((-1, -10), (1, -5)):
            ax.plot([x + s * ROW_X, x + s * ROW_X, x], [y1, 7.5, 9.8], color=TECZA[i], lw=8, zorder=z, solid_capstyle='round')
        ax.add_patch(Circle((x, 9.8), 1.1, fc='#cfd3d6', ec='#777', zorder=z + 3))
        ax.text(x + ROW_X, -6.3, f'G{GPIO[i]}', ha='center', va='center', fontsize=10, weight='bold'); ax.text(x - ROW_X, -11.3, f'S{i + 1}', ha='center', va='center', fontsize=10, weight='bold')
    ax.plot([SX(6) + 1, SZER + 5], [yb, yb], color='#ef6c00', lw=8, zorder=z); ax.text(SZER + 5.8, yb, '3V3 (ESP)', va='center', fontsize=13, weight='bold', color='#c75300')
    ax.text(SZER / 2, DL + 2, 'widok z góry · cyfry = numer GPIO', ha='center', fontsize=13, color='#5a5146')
    ax.text(SZER / 2, -15.3, 'G = do nóżki GPIO w ESP32-S3      S = od minusa slotu (przewód B z taśmy)', ha='center', fontsize=13)
    ax.text(SZER / 2, -18.4, 'oba przewody w kolumnie łączą się w jednym punkcie, więc ich rowki można zamienić', ha='center', fontsize=11.5, color='#5a5146')
    a2 = fig.add_axes([0.66, 0.60, 0.32, 0.30]); a2.set_xlim(-3, SZER + 3); a2.set_ylim(-6, 14); a2.set_aspect('equal'); a2.axis('off')
    a2.add_patch(Rectangle((0, 0), SZER, GR, fc='#b5ab9b', ec='#6d6354'))
    a2.text(SZER / 2, 9.5, f'{SZER:.0f} × {DL:.1f} × {GR:.1f} mm', ha='center', fontsize=17, weight='bold'); a2.text(SZER / 2, 6, 'widok z boku (ta sama skala w obu kierunkach)', ha='center', fontsize=11, color='#5a5146')
    kroki = ['1. Skręć dolną nóżkę rezystora z 2 przewodami (S i G)', '    i zlutuj w powietrzu, zanim włożysz do płytki.', '2. Włóż rezystory do gniazd, przewody wciśnij w rowki.', '3. Górne nóżki zagnij w prawo: zachodzą na siebie.',
             '4. Zlutuj je krótko między sobą i z przewodem 3V3.', '5. Zaklej z wierzchu taśmą izolacyjną,', '    spód przyklej taśmą dwustronną w schowku.']
    for k, s in enumerate(kroki): fig.text(0.65, 0.52 - 0.055 * k, s, fontsize=14)
    fig.savefig(os.path.join(TU, 'podglad', 'rezystory_slotow.png'), dpi=95, facecolor=fig.get_facecolor()); print('cad/podglad/rezystory_slotow.png')
