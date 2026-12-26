# REBIRTH — uchwyty na drobną elektronikę (autor 2026-12-26: „tak, zaprojektuj”).
#
# Wieża: taca wisi na 3 słupkach pod półką kryptexu, pod podstawką ESP32 (3 wkręty M3 × 10 od góry przez półkę), więc półka, ESP
# i taca składają się na stole i wchodzą do środkowego pierścienia razem, od góry. Na tacy: głośnik, MCP23017, DFPlayer; od spodu ładowarka IP5328P.
# Schowek z trybami: płytka na sterownik silnika ULN2003 (taśma dwustronna, jak podstawka rezystorów).
# Moduły nie były mierzone (różne wersje mają różne wymiary), więc trzymają je opaski zaciskowe do 2,5 mm, a głośnik okrągły
# 28, 32, 36 albo 40 mm siada na swoim stopniu (klej na gorąco dookoła). Szczeliny są przesunięte tak, żeby pasowały też mniejsze płytki.
# Układ: odbita wieża, widok z góry, z od stołu. Pliki: cad/stl/kryptex/taca_elektroniki.stl, cad/stl/schowek_tryby/uln_podstawka.stl
# Uruchom: python cad/uchwyty_elektroniki.py   → STL, kontrole, podgląd cad/podglad/uchwyty_elektroniki.png
import os, sys, math, json, io, contextlib
import numpy as np, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bateria import napis, zapisz, raport

TU = os.path.dirname(os.path.abspath(__file__)); C = m3.CrossSection
Z0, GR, SPOD = 126.0, 3.0, 171.3                    # spód tacy, grubość, spód półki kryptexu (kryptex_klapka.PL_Z0)
Z1 = Z0 + GR; R = 48.0                              # obrys tacy
SLUPKI = [(-40.0, 12.0), (40.0, 12.0), (38.0, -19.0)]; SL_R, PILOT = 4.0, 1.3        # M3 × 10 od góry
GL = (0.0, 24.0); GL_D = (28.0, 32.0, 36.0, 40.0); GL_LUZ, GL_ST, GL_R = 0.6, 1.5, 22.6   # głośnik: środek, średnice, stopień
IP = (0.0, -20.5, 65.0, 32.5, 8.0)                  # ładowarka pod tacą: środek, wymiary (typowe 65 × 32,5; bywa 60 × 30)
MCP = (-17.0, -21.0, 38.0, 23.0)                    # typowy moduł 38 × 23
DFP = (21.0, -21.0, 21.0, 21.0)                     # DFPlayer Mini 20–21 × 21
ZEB = 9.0                                           # żebro pod płytką: piny w dół ok. 8,5
OP = (3.4, 4.0)                                     # szczelina na opaskę: szerokość, długość (zapas na węższe płytki)
UL = (44.0, 35.0, 1.8, 2.5)                         # podstawka ULN2003: szerokość, długość, dno, żebra (płytka 35 × 32 albo 40,5 × 20,3)

un = lambda l: m3.Manifold.batch_boolean(list(l), m3.OpType.Add); vol = lambda a, b: round((a ^ b).volume(), 3)
def pud(x0, x1, y0, y1, z0, z1): return m3.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])
def blok(m, z0, z1): return pud(m[0] - m[2] / 2, m[0] + m[2] / 2, m[1] - m[3] / 2, m[1] + m[3] / 2, z0, z1)
def walec(x, y, r, z0, z1, n=64): return m3.Manifold.cylinder(z1 - z0, r, r, n).translate([x, y, z0])
def opaska(m, x, zap=1.5):
    """para szczelin nad i pod modułem: od 3 mm w głąb obrysu do 1,5 mm poza obrysem"""
    return [pud(x - OP[0] / 2, x + OP[0] / 2, *sorted((m[1] + s * (m[3] / 2 + zap), m[1] + s * (m[3] / 2 + zap - OP[1]))), Z0 - 1, Z1 + 1) for s in (-1, 1)]
OPASKI = {'ładowarka': (IP, (-22.0, 22.0)), 'MCP23017': (MCP, (-31.0, -8.0)), 'DFPlayer': (DFP, (17.0,))}

def taca():
    t = C.circle(R, 160).extrude(GR).translate([0, 0, Z0])
    for x, y in SLUPKI: t += walec(x, y, SL_R, Z1 - .01, SPOD) + m3.Manifold.cylinder(5, SL_R + 3, SL_R, 64).translate([x, y, Z1 - .01])
    t += walec(*GL, GL_R, Z1 - .01, Z0 + 1.0 + 4 * GL_ST + 1.0, 128)
    ramka = lambda m, dl, w: pud(m[0] - dl / 2, m[0] + dl / 2, m[1] - w / 2, m[1] + w / 2, Z1 - .01, Z1 + ZEB)
    t += ramka(MCP, 30.0, 8.0) + ramka(DFP, 19.0, 11.0)
    t = t ^ C.circle(R, 160).extrude(100).translate([0, 0, Z0 - 1])
    t -= walec(*GL, GL_D[0] / 2 - 1.8, Z0 - 1, Z1 + 1, 96)                                                   # otwór na dźwięk
    for k, d in enumerate(GL_D): t -= walec(*GL, (d + GL_LUZ) / 2, Z0 + 1.0 + k * GL_ST, Z1 + 30, 128)       # stopnie
    t -= pud(-2.5, 2.5, GL[1] - GL_R - 2, GL[1] - 10, Z0 + 1.0 + GL_ST, Z1 + 30)                                   # wyjście przewodów głośnika
    for m, xs in OPASKI.values():
        for x in xs:
            for s in opaska(m, x): t -= s
    for x in (-22.0, 22.0): t -= pud(x - 2.4, x + 2.4, IP[1] - 20, IP[1] + 20, Z1, Z1 + 2.2) ^ pud(-50, 50, -50, 0, Z1, Z1 + 3)  # opaska ładowarki pod żebrami
    for n in ('MCP23017', 'DFPlayer'):                                                                        # rowki od spodu: opaska nie wystaje pod taśmę ładowarki
        m, xs = OPASKI[n]
        for x in xs: t -= pud(x - OP[0] / 2, x + OP[0] / 2, m[1] - m[3] / 2, m[1] + m[3] / 2, Z0 - 1, Z0 + 1.2)
    for y in (-14.0, -28.0): t -= pud(-2.0, 7.5, y - 1.5, y + 1.5, Z0 - 1, Z1 + 1)                            # wentylacja nad ładowarką
    for x, y in SLUPKI: t -= walec(x, y, PILOT, SPOD - 11, SPOD + 1, 32)
    for tx, x, y, r in (('MCP', -35.0, -5.0, 0), ('DF', 31.0, -5.0, 0)): t -= napis(tx, 3.4, 3.4 * len(tx)).rotate(r).extrude(1).translate([x, y, Z1 - 0.5])
    return t

def moduly(gl=40.0):
    k = GL_D.index(gl); zg = Z0 + 1.0 + k * GL_ST
    return {'głośnik': walec(*GL, gl / 2, zg, zg + 3) + walec(*GL, gl / 2 - 4, zg, zg + 20), 'MCP23017': blok(MCP, Z1 + ZEB, Z1 + ZEB + 1.6 + 10), 'DFPlayer': blok(DFP, Z1 + ZEB, Z1 + ZEB + 1.6 + 4),
            'piny DFPlayer': un(pud(DFP[0] - 9, DFP[0] + 9, DFP[1] + s * 8.9 - .4, DFP[1] + s * 8.9 + .4, Z1 + 0.5, Z1 + ZEB) for s in (-1, 1)), 'ładowarka': blok(IP, Z0 - 1.5 - 1.6 - IP[4], Z0 - 1.5)}   # 1,5 = taśma piankowa

def uln():
    """płytka 35 × 32: 2 opaski wzdłuż (x); płytka 40,5 × 20,3: 2 opaski w poprzek (y). Od spodu rowki, żeby opaska nie odstawała od taśmy."""
    w, l, d, z = UL; b = C.square([w - 4, l - 4]).offset(2, m3.JoinType.Round, 2.0, 48).translate([2, 2]).extrude(d)
    for x in (9.0, w - 12.0): b += pud(x, x + 3, 3, l - 3, d - .01, d + z)
    for y in (l / 2 - 7, l / 2 + 7):
        for s in (-1, 1): b -= pud(*sorted((w / 2 + s * 18.0, w / 2 + s * 20.0)), y - OP[0] / 2, y + OP[0] / 2, -1, d + 1)
        b -= pud(w / 2 - 18.5, w / 2 + 18.5, y - OP[0] / 2, y + OP[0] / 2, -1, 0.9)
    for x in (w / 2 - 6, w / 2 + 6):
        for s in (-1, 1): b -= pud(x - OP[0] / 2, x + OP[0] / 2, *sorted((l / 2 + s * 10.7, l / 2 + s * 12.7)), -1, d + 1)
        b -= pud(x - OP[0] / 2, x + OP[0] / 2, l / 2 - 11, l / 2 + 11, -1, 0.9)
    return b

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    import wieza as W, kryptex_klapka as KK, esp_podstawka as E, kondensatory as KO
    assert abs(SPOD - KK.PL_Z0) < 1e-6
    T = taca(); U = uln()
    for n, m, p in (('taca wieży', T, os.path.join('kryptex', 'taca_elektroniki.stl')), ('podstawka ULN2003', U, os.path.join('schowek_tryby', 'uln_podstawka.stl'))):
        raport(n, m); assert len(m.decompose()) == 1, n
        zapisz(m.translate([0, 0, -m.bounding_box()[2]]), os.path.join(TU, 'stl', p))
    for g in GL_D:
        M = moduly(g); print(f'głośnik Ø{g:.0f}: moduły / taca', {k: vol(v, T) for k, v in M.items()})
    n = list(M); print('moduły między sobą', [(a, b, vol(M[a], M[b])) for i, a in enumerate(n) for b in n[i + 1:] if vol(M[a], M[b]) > 0])
    ES = E.na_polke(E.podstawka() + un(E.plytka()) + pud(-E.X_ZEW - 3, E.X_ZEW + 3, 0.4, E.PL - 0.4, E.DNO, E.DNO + 5), KK.PL_Z0)
    kor, _, _ = KK.serwo_2d(0); ser = W.odbij(kor.offset(0.5).extrude(22.7).translate([0, 0, KK.LICO - 22.7])); PM = W.odbij(KK.polka(0))
    seg, mik = [], []
    for i in W.SCIANY_SEG:
        for g in (0, 1): seg += list(W.segment_w_wiezy(i, g))
        s = KK.STRONA_MIKRO[i]; u0, u1 = (W.MIKRO[0], W.MIKRO[1]) if s > 0 else (-W.MIKRO[1], -W.MIKRO[0]); mik.append(W.prost_sc(i, u0, u1, *W.MIKRO[2:]))
    P1, P2 = W.odbij(W.pierscien1()), W.odbij(W.pierscien2()); seg, mik = W.odbij(un(seg)), W.odbij(un(mik)); led = W.odbij(W.profil_led())
    sr = walec(0, 0, 16, -65, 65).rotate([90, 0, 0]).translate([0, 0, W.SRUBA_V]); kon = un(KO.walec(a) for a, _ in KO.WIEZA)
    CAL = T + un(M.values())
    oto = {'pierścień 1': P1, 'pierścień 2': P2, 'segmenty i ślizgi': seg, 'mikroprzełączniki': mik, 'profil LED': led, 'śrubokręt': sr, 'kondensatory': kon, 'ESP32 z przewodami': ES, 'serwo kryptexu': ser, 'półka': PM}
    print('taca z modułami / wieża (ma być 0):', {k: vol(CAL, v) for k, v in oto.items()})
    st = P2 + mik + led + seg; ruch = [vol(CAL.translate([0, 0, h]), st) for h in range(0, 62, 2)]; print('wkładanie od góry co 2 mm, największa kolizja:', max(ruch))
    otw = un(walec(x, y, 1.45, KK.PL_Z0 + .1, KK.PL_Z1 - .1, 24) for x, y in SLUPKI); leb = un(walec(x, y, 3.0, KK.PL_Z1 + .05, KK.PL_Z1 + 3.1, 32) for x, y in SLUPKI)
    print('wkręty M3 / półka (0 = trafiają w otwory):', vol(otw, PM), '| łby / półka, serwo:', vol(leb, PM), vol(leb, ser), '| luz łbów do dźwigni:', round(KK.DZ_Z0 - KK.PL_Z1 - 3.0, 1))
    d = CAL.min_gap(ES, 30); print('odstęp modułów od ESP', round(d, 1), 'mm, spód ładowarki z', round(CAL.bounding_box()[2], 1))
    with contextlib.redirect_stdout(io.StringIO()):
        import schowek_tryby_boki as S, szufladka as SZ
        szuf = SZ.szufladka() + SZ.kaseta() + SZ.sg_korpus()
    si = json.load(open(os.path.join(TU, 'tryby_uklad.json'), encoding='utf-8'))['silnik']; P = S.PLYTA['d'][1]; wn = S.wyciagnij(S.WNETRZE, 3.5, 296.5)
    inne = {'szufladka': szuf, 'kostka': S.kostka(), 'dystanse': un(q[2] for q in S.dystanse()), 'silnik': walec(si['u'], si['t'], 16, 0, 20, 48).translate([0, 0, P]), 'ESP z przewodami': S.pudlo(146, 212, 55, 104, P, P + 17),
            'rezystory': S.pudlo(225, 265, 60, 90, P, P + 5), 'kondensator': S.pudlo(129, 138, 70, 88, P, P + 9)}
    Hu = UL[2] + UL[3] + 1.6 + 10.0 + 1.0; ok = []
    for a, b in ((UL[0], UL[1]), (UL[1], UL[0])):
        for u in range(4, int(296 - a), 2):
            for t in range(26, int(134 - b), 2):
                q = S.pudlo(u, u + a, t, t + b, P, P + Hu)
                if q.volume() - vol(q, wn) < 0.5 and all(vol(q, v) < 0.01 for v in inne.values()): ok.append((a, b, u, t))
    print(f'schowek: ULN {UL[0]:.0f} × {UL[1]:.0f} × {Hu:.1f} mieści się w {len(ok)} położeniach, najbliżej silnika ({si["u"]:.0f}, {si["t"]:.0f}):', min(ok, key=lambda q: math.hypot(q[2] + q[0] / 2 - si['u'], q[3] + q[1] / 2 - si['t'])) if ok else 'BRAK')
    # ---------------- podgląd ----------------
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.patches import PathPatch, Circle; from matplotlib.path import Path
    from render3d import render
    plt.rcParams['font.family'] = 'Arial'; fg = plt.figure(figsize=(16, 10), dpi=120, facecolor='#f6f3ec')
    KOL = {'głośnik': '#444444', 'MCP23017': '#2b56a8', 'DFPlayer': '#5a3d9a', 'ładowarka': '#2e7d4f', 'ESP': '#26262c'}
    def rys(ax, cs, fc, z=1, al=1.0, ec='#333'):
        v, c = [], []
        for p in cs.to_polygons(): v += [tuple(q) for q in p] + [tuple(p[0])]; c += [Path.MOVETO] + [Path.LINETO] * (len(p) - 1) + [Path.CLOSEPOLY]
        if v: ax.add_patch(PathPatch(Path(v, c), fc=fc, ec=ec, lw=0.7, zorder=z, alpha=al))
    fg.text(0.03, 0.945, 'Uchwyty na elektronikę', fontsize=26, weight='bold', color='#222')
    fg.text(0.03, 0.91, 'Moduły trzymają opaski zaciskowe do 2,5 mm, głośnik klej na gorąco.', fontsize=15, color='#444')
    M = moduly(40.0); a = fg.add_axes([0.02, 0.05, 0.46, 0.80]); a.axis('off'); a.set_aspect('equal')
    rys(a, W.odbij(W.pierscien2()).slice(140), '#d9cba6', 0); rys(a, T.slice(Z0 + 2), '#cfae5b', 1); rys(a, T.slice(Z1 + 5), '#a8842f', 2)
    for k, tx in (('głośnik', 'głośnik'), ('MCP23017', 'MCP23017'), ('DFPlayer', 'DFPlayer')):
        rys(a, M[k].project(), KOL[k], 3, 0.82); bb = M[k].project().bounds(); a.text((bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2, tx, color='w', ha='center', va='center', fontsize=12 if k != 'DFPlayer' else 10, weight='bold', zorder=6)
    bb = M['ładowarka'].project(); rys(a, bb, 'none', 5, 1, KOL['ładowarka']); a.annotate('ładowarka IP5328P\nod spodu tacy', (0, -36.7), (0, -76), ha='center', va='center', fontsize=13, weight='bold', color=KOL['ładowarka'], arrowprops=dict(arrowstyle='->', color=KOL['ładowarka']), zorder=8)
    for x, y in SLUPKI: a.add_patch(Circle((x, y), 1.6, fc='#c62828', ec='none', zorder=7))
    a.annotate('3 słupki: wkręty M3 × 10', (SLUPKI[0][0], SLUPKI[0][1] + 2), (-34, 74), ha='center', fontsize=13, weight='bold', color='#c62828', arrowprops=dict(arrowstyle='->', color='#c62828'))
    a.set_xlim(-72, 72); a.set_ylim(-84, 82); a.set_title('Taca w wieży, widok z góry', fontsize=17, weight='bold', color='#222')
    b = fg.add_axes([0.50, 0.40, 0.48, 0.48]); b.axis('off'); b.set_aspect('equal')
    bok = lambda m: m.rotate([-90, 0, 0]).project()
    esp = E.na_polke(E.podstawka() + un(E.plytka()), KK.PL_Z0)
    for m, k, z in ((PM, '#8a6d4b', 1), (T, '#cfae5b', 2), (M['głośnik'], KOL['głośnik'], 1), (M['MCP23017'], KOL['MCP23017'], 4), (M['DFPlayer'], KOL['DFPlayer'], 4), (M['ładowarka'], KOL['ładowarka'], 4), (esp, KOL['ESP'], 4)): rys(b, bok(m), k, z, 0.95)
    for z, tx in ((KK.PL_Z0 + 8, 'półka kryptexu'), (163, 'ESP32 w podstawce'), (149, 'moduły'), (127.5, 'taca'), (118, 'ładowarka')): b.text(64, z, tx, fontsize=13, va='center', color='#222')
    b.set_xlim(-62, 118); b.set_ylim(112, 194); b.set_title('Całość od boku: składa się na stole', fontsize=17, weight='bold', color='#222')
    c = fg.add_axes([0.50, 0.03, 0.48, 0.33]); c.axis('off'); c.imshow(render([(T, '#cfae5b'), (U.translate([62, -10, Z0]), '#8fa7c4')], 25, 42, 1000, 5.2, (36, 0, Z0 + 18), 430)); c.set_title('Do druku: taca do wieży i płytka na sterownik silnika', fontsize=15, weight='bold', color='#222')
    fg.savefig(os.path.join(TU, 'podglad', 'uchwyty_elektroniki.png'), facecolor=fg.get_facecolor()); print('podgląd: cad/podglad/uchwyty_elektroniki.png')
