# REBIRTH — wzór na wierzchu segmentu 1 (pod klapką slotów), autor 2026-12-24: „analogiczne kreski jak wieża, tylko same wklęsłe,
# wzdłuż, tak żeby stworzyły niekompletny zarys podstaw pierwiastków”.
# Tego samego dnia autor: „kreski na zero, zlicowane” → ZLICOWANE = True: białe równo z licem, grubość 0,6 mm (False = rowek 0,4 mm
# z białym dnem 0,6 mm). Szerokość jak na wieży, 2,03 mm. Biegną wzdłuż segmentu; przy każdym z 7 slotów
# skręcają wokół kwadratu 30 × 30 (podstawa baterii) — w każdym zarysie brakuje innych kawałków. Reszta pola: ścieżki jak na wieży.
# ZARYSY — ręcznie, TLO — losowane (stałe ziarno). Używa: klapka_slotow.segment1_wewn_para().
# Uruchom: python cad/segment1_wzor.py   → cad/podglad/segment1_wzor.png
import os, sys, math, random, functools
import numpy as np, manifold3d as m3
from wymiary import SR
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

POLE = (8.0, 92.0, 10.0, 290.0)                 # dno w ramce klapki
P, B, A = 6.8, 16.4, 15.0                       # rozstaw torów jak na wieży; oś zarysu od środka slotu; pół podstawy baterii
L, R = 50.0 - B, 50.0 + B
C = [36.0 + 38.0 * k for k in range(7)]         # środki slotów (= klapka_slotow.SLOTY_Y)
TORY = [L - P * k for k in (3, 2, 1)] + [R + P * k for k in (1, 2, 3)]
LP, RP = L - P, R + P
ODST = 0.68 * P                                 # jak na wieży
ZLICOWANE, GR = True, 0.6                       # kreski równo z licem; grubość bieli


@functools.lru_cache(None)
def zarysy():
    c = [None] + C
    return [
        [(46, c[1] - B), (L, c[1] - B), (L, c[2] + B), (43, c[2] + B)],                                  # 1 i 2, lewa
        [(57, c[1] - B), (R, c[1] - B), (R, c[1] + 2), (RP, c[1] + 2 + P), (RP, c[2] + 6)],              # 1, prawa → tor obok
        [(53, c[1] + B), (R, c[1] + B), (R, c[1] + 10.5)],                                              # 1, prawy górny róg
        [(54, c[2] - B), (R, c[2] - B), (R, c[2] + B), (56, c[2] + B)],                                  # 2, prawa
        [(LP, c[2] - 8), (LP, c[3] - B - 1), (L, c[3] - B - 1 + P), (L, c[3] + B), (42, c[3] + B)],      # 3, lewa
        [(51, c[3] - B), (R, c[3] - B), (R, c[3] + 4)],                                                 # 3, prawa
        [(48, c[4] - B), (L, c[4] - B), (L, c[4] + 3), (LP, c[4] + 3 + P), (LP, c[5] + 10)],             # 4, lewa
        [(RP, c[3] - 2), (RP, c[4] - B - 2), (R, c[4] - B - 2 + P), (R, c[4] + B), (51, c[4] + B)],      # 4, prawa
        [(L, c[5] - 9), (L, c[6] + B), (44, c[6] + B)],                                                 # 5 i 6, lewa
        [(55, c[5] - B), (R, c[5] - B), (R, c[5] + B), (58, c[5] + B)],                                  # 5, prawa
        [(50, c[6] - B), (R, c[6] - B), (R, c[6] + 1), (RP, c[6] + 1 + P), (RP, c[7] - 4)],              # 6, prawa
        [(LP, c[6] - 6), (LP, c[7] - B - 3), (L, c[7] - B - 3 + P), (L, c[7] + B), (52, c[7] + B)],      # 7, lewa
        [(56, c[7] - B), (R, c[7] - B), (R, c[7] + 7)],                                                 # 7, prawa
    ]


def _q(pts, krok=1.0): return np.concatenate([np.linspace(a, b, max(2, int(math.dist(a, b) / krok) + 1)) for a, b in zip(pts[:-1], pts[1:])])
def dl(pts): return sum(math.dist(a, b) for a, b in zip(pts[:-1], pts[1:]))


def _losuj(ziarno):
    rnd = random.Random(ziarno); wyn = []; X, Y = np.meshgrid(np.arange(0, 201) / 2, np.arange(0, 601) / 2, indexing='ij')    # mapa odległości co 0,5 mm
    odl = np.full(X.shape, 999.0)
    def dodaj(pts):
        for a, b in zip(pts[:-1], pts[1:]):
            dx, dy = b[0] - a[0], b[1] - a[1]; t = np.clip(((X - a[0]) * dx + (Y - a[1]) * dy) / (dx * dx + dy * dy), 0, 1)
            np.minimum(odl, np.hypot(a[0] + t * dx - X, a[1] + t * dy - Y), out=odl)
    for l in zarysy(): dodaj(l)
    y0, y1 = POLE[2] + 3.5, POLE[3] - 3.5
    for pr in range(2600):
        strona = rnd.choice([(0, 2), (3, 5)]); k = rnd.randint(*strona); dlm = 90 if pr < 500 else 30 if pr < 1300 else 12
        v0 = y0 if rnd.random() < 0.3 else rnd.uniform(y0, y1 - dlm); v1 = y1 if rnd.random() < 0.25 else rnd.uniform(v0 + dlm, y1)
        pts = [(TORY[k], v0)]; v = v0
        for _ in range(rnd.choice([2, 3, 4, 5] if pr < 500 else [1, 2, 2, 3] if pr < 1000 else [0, 1, 2])):
            if v1 - v - P - 8 <= 0: break
            vj = rnd.uniform(v + 4, v1 - P - 4); ki = k + rnd.choice([-1, 1])
            if not strona[0] <= ki <= strona[1]: break
            pts += [(TORY[k], vj), (TORY[ki], vj + P)]; k = ki; v = vj + P
        pts.append((TORY[k], v1)); q = _q(pts)
        if odl[np.rint(q[:, 0] * 2).astype(int), np.rint(q[:, 1] * 2).astype(int)].min() < ODST + 0.36: continue
        wyn.append(pts); dodaj(pts)
    return wyn


@functools.lru_cache(None)
def tlo(): return max((_losuj(2400 + i) for i in range(24)), key=lambda w: sum(map(dl, w)) + 14 * sum(len(l) // 2 - 1 for l in w))   # długie, ale ze skokami jak na wieży


def linie(): return zarysy() + tlo()


@functools.lru_cache(None)
def relief(z_lica):
    """(wkładki sięgające ponad lico — do wycięcia z bazy, białe ścieżki: zlicowane albo z rowkiem 0,4 mm)"""
    if ZLICOWANE:                                # z czystego rzutu 2D (bryła z odcinków zostawiała okruchy)
        s = rzut().simplify(0.005); d = lambda h: s.extrude(h).translate([0, 0, z_lica - GR])
        return d(GR + 1.0), d(GR)
    import wieza_pionowa  # noqa: F401 — ustawia w wieza szerokość 2,03 i głębokość 0,4 zatwierdzonego wzoru
    import wieza as W
    _, wkl, row = W.przekroje()
    zl = lambda prz: m3.Manifold.batch_boolean([W.bryla_paska((l, False, False), prz) for l in linie()], m3.OpType.Add).mirror([0, 0, 1]).translate([0, 0, z_lica])
    w = zl(wkl); pod = m3.Manifold.cube([200, 400, 20]).translate([-50, -50, z_lica - 20])
    return w, (w ^ pod) - zl(row)


def rzut():
    from wymiary import D                       # segment 110 mm: wzór przesunięty na środek (rysowany w układzie 0…100)
    import wieza_pionowa, wieza as W                                                                    # noqa: F401
    s = m3.CrossSection()
    for l in linie():
        z = W.zaokr_zgiecia(l)
        for a, b in zip(z[:-1], z[1:]):
            s += m3.CrossSection.batch_hull([m3.CrossSection.circle(W.REL_R, 24).translate(list(map(float, p))) for p in (a, b)])
    return s.translate([D, 0])


def podglad(plik):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.path import Path as MPath; from matplotlib.patches import PathPatch, Rectangle
    import klapka_slotow as K
    def rys(ax, cs, **kw):
        ps = [np.asarray(p) for p in cs.to_polygons() if len(p) > 2]
        v = np.concatenate([np.vstack([p, p[:1]]) for p in ps]); c = np.concatenate([[1] + [2] * (len(p) - 1) + [79] for p in ps])
        ax.add_patch(PathPatch(MPath(v[:, ::-1] * [1, -1], c), **kw))
    dno = K.segment1_wewn().slice(K.DNO_P - 0.05); ramka = K.segment1_wewn().slice(K.DNO_P + 4.5); wz = rzut()
    fig, axs = plt.subplots(2, 1, figsize=(15, 11.2), facecolor='#120f0b')
    for ax, t in zip(axs, ('po zdjęciu klapki: puste sloty', 'z wstawionymi bateriami (kwadraty 30 × 30)')):
        ax.set_facecolor('#120f0b'); ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(0, 300); ax.set_ylim(-2 * SR, 0); ax.set_title(t, color='#d9c48a', fontsize=13)
        rys(ax, dno, fc='#a39a84', ec='none'); rys(ax, ramka, fc='#8b826d', ec='none'); rys(ax, wz, fc='#f4f1e8', ec='#6d6656', lw=0.7)
    for k, y in enumerate(C):
        axs[1].add_patch(Rectangle((y - A, -SR - A), 30, 30, fc='#6f6a60', ec='#2a2822', lw=1)); axs[1].text(y, -SR, str(k + 1), color='#f4f1e8', fontsize=20, ha='center', va='center')
    plt.tight_layout(); fig.savefig(plik, dpi=85, facecolor='#120f0b'); plt.close(fig)


if __name__ == '__main__':
    import itertools
    q = [_q(l, 0.4) for l in linie()]; m = min(np.sqrt(((a[:, None] - b[None]) ** 2).sum(-1).min()) for a, b in itertools.combinations(q, 2))
    w = rzut(); kw = m3.CrossSection()
    for y in C: kw += m3.CrossSection.square([30, 30], True).translate([SR, y])
    x0, y0, x1, y1 = w.bounds()
    print(f'kresek: {len(zarysy())} zarysów + {len(tlo())} tła, razem {sum(map(dl, linie())):.0f} mm | najmniejszy odstęp osi {m:.2f} | kreski / podstawy baterii {(w ^ kw).area():.3f} mm² | zasięg x {x0:.1f}…{x1:.1f}, y {y0:.1f}…{y1:.1f} (pole {POLE})')
    podglad(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'podglad', 'segment1_wzor.png'))
