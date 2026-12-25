# REBIRTH — miejsca na 5 kondensatorów 470 µF / 16 V (zmierzone przez autora 2026-12-25: Ø8 × 11,6; ma 9 sztuk).
# Wieża: 4 stojące w narożnikach środkowego pierścienia (pod podstawką ESP), klej na gorąco, nóżkami do góry.
# Schowek z trybami: 1 leży z tyłu płyty z trybami przy końcu USB podstawki ESP.
# Sprawdza kolizje z częściami i rysuje cad/podglad/kondensatory.png. Uruchom: python cad/kondensatory.py
import os, sys, math, io, json, contextlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, manifold3d as m3
import wieza as W, kryptex_klapka as KK, esp_podstawka as E

TU = os.path.dirname(os.path.abspath(__file__)); C = m3.CrossSection
D, H, LUZ, NOZKI = 8.0, 11.6, 0.5, 5.0                 # średnica, wysokość, luz na stronę (klej), miejsce na nóżki i lut
R, Z0 = 55.0, 118.0                                    # środek od osi wieży, spód nad stołem (dolny brzeg pierścienia = 109)
WIEZA = [(108, 'diody w blacie'), (144, 'pasek LED'), (180, 'serwa'), (216, 'serwa')]   # kąt w odbitej wieży (widok z góry), co zasila
SCHOWEK = (129.0, 70.0)                                # u, t — róg leżącego kondensatora na płycie z trybami
un = lambda l: m3.Manifold.batch_boolean(l, m3.OpType.Add); vol = lambda a, b: round((a ^ b).volume(), 3)


def walec(kat): return m3.Manifold.cylinder(H + NOZKI, D / 2 + LUZ, D / 2 + LUZ, 48).translate([R * math.cos(math.radians(kat)), R * math.sin(math.radians(kat)), Z0])


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    L = []
    for i in W.SCIANY_SEG:
        for g in (0, 1): L += list(W.segment_w_wiezy(i, g))
        s = KK.STRONA_MIKRO[i]; u0, u1 = (W.MIKRO[0], W.MIKRO[1]) if s > 0 else (-W.MIKRO[1], -W.MIKRO[0])
        L.append(W.prost_sc(i, u0, u1, W.MIKRO[2], W.MIKRO[3], W.MIKRO[4], W.MIKRO[5]))
    esp = E.na_polke(E.podstawka() + un(list(E.plytka())), KK.PL_Z0); led = W.odbij(W.profil_led()); ringi = [W.odbij(W.pierscien1()), W.odbij(W.pierscien2())]
    sr = m3.Manifold.cylinder(130, 16, 16, 48).rotate([90, 0, 0]).translate([0, 65, W.SRUBA_V])
    czesci = ringi + [led, W.odbij(un(L)), esp, W.odbij(KK.polka(0)), sr]; ks = [walec(a) for a, _ in WIEZA]
    print('wieża: kondensatory / pierścień 1, 2, profil LED, segmenty + ślizgi + mikroprzełączniki, ESP, półka kryptexu, śrubokręt:', [max(vol(k, q) for k in ks) for q in czesci],
          '| góra z nóżkami z', Z0 + H + NOZKI, '— ESP zaczyna się od', round(esp.bounding_box()[2], 1))
    from beben import LICO_Z, SG_H
    print('  serwo bębna sięga z', round(LICO_Z + SG_H, 1), '(niżej niż', Z0, ')')
    with contextlib.redirect_stdout(io.StringIO()):
        import schowek_tryby_boki as S, szufladka as SZ
        szuf = SZ.szufladka() + SZ.kaseta() + SZ.sg_korpus()
    si = json.load(open(os.path.join(TU, 'tryby_uklad.json'), encoding='utf-8'))['silnik']; P = S.PLYTA['d'][1]; wn = S.wyciagnij(S.WNETRZE, 3.5, 296.5)
    u, t = SCHOWEK; k5 = S.pudlo(u, u + D + 2 * LUZ, t, t + H + NOZKI + 1, P, P + D + 2 * LUZ)
    inne = [('szufladka z serwem', szuf), ('kostka', S.kostka()), ('dystanse', un([d[2] for d in S.dystanse()])), ('silnik', m3.Manifold.cylinder(20, 22, 22, 48).translate([si['u'], si['t'], P])),
            ('ESP z przewodami', S.pudlo(146, 212, 55, 104, P, P + 17)), ('ULN2003', S.pudlo(28, 63, 64, 96, P, P + 12)), ('rezystory', S.pudlo(225, 265, 60, 90, P, P + 5))]
    print('schowek: poza wnętrzem', round(k5.volume() - vol(k5, wn), 2), '| kolizje', {n: vol(k5, q) for n, q in inne})

    # ---------------- rysunek ----------------
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Rectangle, PathPatch; from matplotlib.path import Path
    plt.rcParams['font.family'] = 'Arial'; fg = plt.figure(figsize=(16, 9.4), dpi=125, facecolor='#f6f3ec')
    def rys(ax, cs, fc, z=1, al=1.0):
        v, c = [], []
        for p in cs.to_polygons(): v += [tuple(q) for q in p] + [tuple(p[0])]; c += [Path.MOVETO] + [Path.LINETO] * (len(p) - 1) + [Path.CLOSEPOLY]
        if v: ax.add_patch(PathPatch(Path(v, c), fc=fc, ec='#333', lw=0.5, zorder=z, alpha=al))
    fg.text(0.03, 0.945, 'Gdzie przykleić 5 kondensatorów 470 µF', fontsize=25, weight='bold', color='#222')
    fg.text(0.03, 0.905, 'Klej na gorąco. Pasek na obudowie = minus. Dłuższa nóżka = plus.', fontsize=15, color='#444')
    a = fg.add_axes([0.02, 0.06, 0.46, 0.80]); a.axis('off'); a.set_aspect('equal'); zp = Z0 + 6
    rys(a, ringi[1].slice(zp), '#cfae5b', 2); rys(a, led.slice(zp), '#bcd6e6', 3); rys(a, W.odbij(un(L)).slice(zp), '#777', 2)
    pb = esp.project(); rys(a, pb, '#3f6f52', 1, 0.25); b = pb.bounds(); a.text((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, 'wyżej: podstawka\nz ESP32', ha='center', va='center', fontsize=13, color='#2f5a40')
    for n, (k, co) in enumerate(WIEZA, 1):
        x, y = R * math.cos(math.radians(k)), R * math.sin(math.radians(k)); a.add_patch(Circle((x, y), D / 2, fc='#c62828', ec='#222', zorder=5)); a.text(x, y, str(n), ha='center', va='center', color='w', fontsize=13, weight='bold', zorder=6)
        q = 74 / R; a.text(x * q, y * q, co, ha='right' if x < -20 else 'center', va='center', fontsize=14, weight='bold', color='#c62828')
    a.text(0, 65.5, '', fontsize=1); a.text(12, 68, 'ściana z oknem bębna', ha='left', va='center', fontsize=12, color='#444'); a.annotate('', (3, 61.5), (11, 67), arrowprops=dict(arrowstyle='->', color='#444'))
    lb = led.slice(zp).bounds(); a.annotate('profil LED', ((lb[0] + lb[2]) / 2 - 3, (lb[1] + lb[3]) / 2 + 3), (-78, 62), fontsize=12, color='#444', arrowprops=dict(arrowstyle='->', color='#444'))
    a.set_xlim(-108, 72); a.set_ylim(-74, 82); a.set_title('WIEŻA: środkowy pierścień, widok z góry', fontsize=16, weight='bold', color='#222')
    a.text(0, -71, f'Stoją w narożnikach, nóżkami do góry, spód {Z0 - W.Z1:.0f} mm nad dolnym brzegiem pierścienia.', ha='center', fontsize=13, color='#444')
    b = fg.add_axes([0.52, 0.45, 0.46, 0.40]); b.axis('off'); b.set_aspect('equal')
    b.add_patch(Rectangle((3, 28), 294, 98, fc='#e4d3a4', ec='#333'))
    for (x0, x1, y0, y1), fc, tx in (((28, 63, 64, 96), '#2e7d4f', 'sterownik\nsilnika'), ((146, 212, 60, 99), '#3f6f52', 'ESP32 w podstawce'), ((225, 265, 66, 84), '#a07c3a', 'rezystory')):
        b.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc=fc, ec='#222')); b.text((x0 + x1) / 2, (y0 + y1) / 2, tx, ha='center', va='center', color='w', fontsize=10.5)
    b.add_patch(Rectangle((u + LUZ, t + LUZ), D, H, fc='#c62828', ec='#222')); b.text(u + LUZ + D / 2, t + LUZ + H / 2, '5', color='w', ha='center', va='center', fontsize=12, weight='bold')
    b.annotate('serwo szufladki', (u + 4, t), (96, 44), fontsize=14, weight='bold', color='#c62828', arrowprops=dict(arrowstyle='->', color='#c62828'), ha='center')
    b.set_xlim(300, 0); b.set_ylim(132, 22); b.set_title('SCHOWEK: tył płyty z trybami, kondensator leży', fontsize=16, weight='bold', color='#222')
    c = fg.add_axes([0.52, 0.05, 0.46, 0.34]); c.axis('off'); c.set_aspect('equal'); c.set_xlim(0, 120); c.set_ylim(0, 48)
    c.text(60, 45, 'Podłączenie każdego z nich', ha='center', fontsize=16, weight='bold', color='#222')
    c.plot([8, 112], [36, 36], color='#d32f2f', lw=4); c.plot([8, 112], [8, 8], color='#222', lw=4); c.text(7, 38, '+5 V', fontsize=13, weight='bold', color='#d32f2f'); c.text(7, 3.2, 'GND (masa)', fontsize=13, weight='bold', color='#222')
    for x, tx in ((38, '1, 2, 5: po jednym'), (82, None), (96, None)):
        c.plot([x, x], [36, 27], color='#d32f2f', lw=2.5); c.plot([x, x], [17, 8], color='#222', lw=2.5); c.add_patch(Rectangle((x - 4, 17), 8, 10, fc='#26304a', ec='#111')); c.add_patch(Rectangle((x - 4, 17), 8, 2.6, fc='#dfe3ea', ec='#111')); c.text(x, 18.2, '–', ha='center', va='center', fontsize=12, weight='bold'); c.text(x, 24, '+', ha='center', va='center', fontsize=13, color='w', weight='bold')
        if tx: c.text(x + 6, 22, tx, fontsize=13, va='center', color='#222')
    c.text(102, 22, '3 i 4: razem', fontsize=13, va='center', color='#222')
    fg.savefig(os.path.join(TU, 'podglad', 'kondensatory.png'), facecolor=fg.get_facecolor()); print('podgląd: cad/podglad/kondensatory.png')
