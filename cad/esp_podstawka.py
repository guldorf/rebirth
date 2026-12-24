# REBIRTH — podstawka na ESP32-S3 z wlutowanymi pinami do schowka z trybami (autor 2026-12-23: „tak, zaprojektuj, wysokość 12,8,
# długość 57,4, długość z anteną 63,5, szerokość 28,2”).
#
# Płytka leży na 6 słupkach między rzędami pinów, więc piny wiszą w powietrzu; trzymają ją 2 zatrzaski (przy pinach, których
# schowek nie używa) i 4 narożniki. Przewody lutowane z boku pinów wychodzą na boki przez rowki naprzeciw używanych pinów.
# Rozstaw rzędów pinów nie był mierzony: podstawka pasuje i do 22,86, i do 25,4 mm.
# Układ: x w poprzek płytki, y wzdłuż (0 = brzeg z USB, 57,4 = brzeg z anteną), z = 0 spód. Przyklejana taśmą dwustronną.
# Od 2026-12-25 (autor: „zmniejsz na długości o 1 mm, przygotuj pod wieżę”): gniazdo o 1 mm krótsze, rowki przy wszystkich pinach
# (jeden plik dla obu płytek: schowek i wieża), 2 otwory na M2 × 5 i 2 okienka na przewód czujnika. W wieży podstawka wisi
# do góry nogami pod półką kryptexu (WIEZA: położenie w odbitej wieży, sprawdzone z serwem, ślizgami i mikroprzełącznikami).
# Plik: cad/stl/schowek_tryby/esp_podstawka.stl
# Uruchom: python cad/esp_podstawka.py   → STL, kontrole, podgląd cad/podglad/esp_podstawka.png
import os, sys, json, io, contextlib
import numpy as np, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bateria import napis, zapisz, raport

TU = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(TU, 'stl', 'schowek_tryby')
PL, PA, PW, PH = 56.4, 62.5, 28.2, 12.8            # wymiary autora (długość 57,4 i 63,5 − 1 mm po próbnym wydruku 2026-12-25), szerokość, wysokość z pinami
PCB, GORA = 1.6, 3.2                               # laminat i najwyższy element nad nim (moduł, USB-C) — typowe, nie mierzone
DNO = 1.2; SL = PH - PCB - GORA + 0.6              # słupki 8,6: piny ok. 8,0 + 0,6 luzu
ZP = DNO + SL; ZG = ZP + PCB                       # spód i wierzch laminatu
LUZ = 0.25                                         # na stronę
X_WEW, X_ZEW = 17.0, 19.4                          # ścianka z rowkami na przewody
ROW, H_SC = 1.35, 4.6                              # rowek na przewód ok. Ø1,2; wysokość ścianki
RAST = 2.54; PIN_Y = lambda k: PL / 2 + (10.5 - k) * RAST          # k = 0 przy antenie … 21 przy USB
# opis pinów DevKitC-1, widok z góry, USB na dole (od anteny do USB)
LEWE = ['3V3', '3V3', 'RST', '4', '5', '6', '7', '15', '16', '17', '18', '8', '3', '46', '9', '10', '11', '12', '13', '14', '5V', 'G']
PRAWE = ['G', 'TX', 'RX', '1', '2', '42', '41', '40', '39', '38', '37', '36', '35', '0', '45', '48', '47', '21', '20', '19', 'G', 'G']
SLOTA, SLOTB = [9, 10, 11, 12, 13, 14, 21], [1, 2, 4, 5, 6, 7, 8]  # docs/tester.js
CO = {'18': 'serwo szufladki', '38': 'silnik IN1', '39': 'silnik IN2', '40': 'silnik IN3', '41': 'silnik IN4', '3V3': '3V3 → rezystory'}
for i in range(7): CO[str(SLOTA[i])] = f'plus slotu {i + 1}'; CO[str(SLOTB[i])] = f'rezystor {SLOTB[i]} (slot {i + 1})'
UZ_L = {k: CO[n] for k, n in enumerate(LEWE) if n in CO and k != 1} | {20: 'zasilanie 5 V', 21: 'masa'}
UZ_P = {k: CO[n] for k, n in enumerate(PRAWE) if n in CO} | {0: 'masa (zapas)', 21: 'masa (zapas)'}
ZATRZ = ((-1, 12.5), (1, 12.5))                    # (strona, środek w numerach pinów): przy pinach 3, 46 i 35, 0 — wolnych w schowku i w wieży
ROWKI = [k for k in range(22) if k not in (12, 13)]
# --- wieża (docs/tester.js → PINY.wieza) ---
WZ = {'1': 'czujnik: bęben', '2': 'czujnik: antena', '4': 'czujnik: wieża stoi', '8': 'I²C SDA', '9': 'I²C SCL', '11': 'serwo bębna', '12': 'serwo klapki kryptexu', '10': 'serwo klapy nieba',
      '13': 'pasek LED wieży', '14': 'LED w blacie', '15': 'korba CLK', '16': 'korba DT', '17': 'DFPlayer TX', '18': 'DFPlayer RX', '21': 'lampka bębna', '7': 'serwo fiolki', '3V3': '3,3 V: czujniki, korba, I²C'}
WZ_L = {k: WZ[n] for k, n in enumerate(LEWE) if n in WZ and k != 1} | {20: 'zasilanie 5 V', 21: 'masa'}
WZ_P = {k: WZ[n] for k, n in enumerate(PRAWE) if n in WZ} | {0: 'masa (zapas)', 21: 'masa (zapas)'}
SRUBY = ((-4.5, 14.5), (4.5, PL - 14.5))           # M2 × 5, łeb pod laminatem
OKIENKA = ((0.0, 8.7), (0.0, PL - 8.7)); R_OK = 4.0  # przewód A3144 kryptexu wychodzi z półki wprost do środka podstawki
WIEZA = (72.0, -6.0, -21.0)                        # obrót i środek płytki pod półką kryptexu (odbita wieża, widok z góry)
def na_polke(m, spod):
    """podstawka do góry nogami, dnem do spodu półki (z = spod)"""
    return m.translate([0, -PL / 2, 0]).rotate([0, 180, 0]).rotate([0, 0, WIEZA[0]]).translate([WIEZA[1], WIEZA[2], spod])
def otwory_polki():
    """środki wkrętów w układzie odbitej wieży (x, y)"""
    a = np.radians(WIEZA[0]); c, s = np.cos(a), np.sin(a)
    return [(WIEZA[1] - x * c - (y - PL / 2) * s, WIEZA[2] - x * s + (y - PL / 2) * c) for x, y in SRUBY]

def pud(x0, x1, y0, y1, z0, z1): return m3.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])
def profil_y(pkt, y0, y1):
    """wielokąt (x, z) wyciągnięty wzdłuż y"""
    cs = m3.CrossSection([np.array(pkt, float)], m3.FillRule.NonZero)
    return cs.extrude(y1 - y0).rotate([90, 0, 0]).translate([0, y1, 0])

def podstawka():
    y0, y1 = -LUZ - 2.2, PL + LUZ + 2.2
    b = m3.CrossSection.square([2 * X_ZEW - 3, y1 - y0 - 3]).offset(1.5, m3.JoinType.Round, 2.0, 48).translate([-X_ZEW + 1.5, y0 + 1.5]).extrude(DNO)
    for s in (-1, 1):
        for y in (6.0, PL / 2, PL - 6.0): b += pud(*sorted((s * 7.0, s * 9.4)), y - 3.5, y + 3.5, DNO - 0.1, ZP)      # słupki
        for a, c in ((y0, -LUZ), (PL + LUZ, y1)): b += pud(*sorted((s * 11.6, s * 15.6)), a, c, DNO - 0.1, ZG + 0.2)     # narożniki
        sc = pud(*sorted((s * X_WEW, s * X_ZEW)), 0.4, PL - 0.4, DNO - 0.1, DNO + H_SC)
        for k in ROWKI: sc -= pud(-25, 25, PIN_Y(k) - ROW / 2, PIN_Y(k) + ROW / 2, DNO, DNO + H_SC + 1)
        b += m3.Manifold.batch_boolean([q for q in sc.decompose()], m3.OpType.Add)
    xi = PW / 2 + LUZ; z = ZG + 0.15
    for s, k in ZATRZ:
        p = [(xi, DNO - 0.1), (xi + 2.3, DNO - 0.1), (xi + 1.3, DNO + 1.2), (xi + 1.3, z + 2.0), (xi + 0.5, z + 2.0), (PW / 2 - 0.5, z + 0.6), (PW / 2 - 0.5, z), (xi, z)]
        if s < 0: p = [(-x, q) for x, q in p][::-1]
        b += profil_y(p, PIN_Y(k) - 2.5, PIN_Y(k) + 2.5)
    for x, y in SRUBY: b -= m3.Manifold.cylinder(DNO + 1, 1.2, 1.2, 32).translate([x, y, -0.5])
    for x, y in OKIENKA: b -= m3.Manifold.cylinder(DNO + 1, R_OK, R_OK, 48).translate([x, y, -0.5])
    b -= napis('USB', 3.0, 4.0).extrude(1).translate([0, 20.5, DNO - 0.5]); b -= napis('ANT', 3.0, 4.0).extrude(1).translate([0, PL - 20.5, DNO - 0.5])
    return b

def plytka(rz=25.4, dol=PH - PCB - GORA):
    """atrapa: laminat, moduł z anteną, 2 × USB-C, 44 piny"""
    lam = pud(-PW / 2, PW / 2, 0, PL, ZP, ZG); mod = pud(-9, 9, PA - 25.5, PA, ZG, ZG + GORA)
    usb = m3.Manifold.batch_boolean([pud(x - 4.5, x + 4.5, -1.0, 6.4, ZG, ZG + GORA) for x in (-5.6, 5.6)], m3.OpType.Add)
    pin = [pud(s * rz / 2 - .32, s * rz / 2 + .32, PIN_Y(k) - .32, PIN_Y(k) + .32, ZP - dol, ZG + 1) for s in (-1, 1) for k in range(22)]
    pin += [pud(s * rz / 2 - 1.27, s * rz / 2 + 1.27, PIN_Y(21) - 1.27, PIN_Y(0) + 1.27, ZP - 2.5, ZP) for s in (-1, 1)]
    return lam, mod, usb, m3.Manifold.batch_boolean(pin, m3.OpType.Add)

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); B = podstawka(); raport('podstawka ESP', B); assert len(B.decompose()) == 1
    zapisz(B, os.path.join(OUT, 'esp_podstawka.stl')); vol = lambda a, b: round((a ^ b).volume(), 3)
    for rz in (22.86, 25.4):
        for dol in (PH - PCB - GORA, 8.5):
            print(f'rzędy {rz}, piny w dół {dol:.1f}: kolizje laminat/moduł/USB/piny z podstawką', [vol(B, q) for q in plytka(rz, dol)], '| pin nad dnem', round(ZP - dol - DNO, 2))
    lam = plytka()[0]
    print('podparcie', round((B.slice(ZP - .05) ^ lam.slice(ZP + .5)).area(), 1), 'mm² | zatrzask trzyma przy podniesieniu o 1 mm:', vol(B, lam.translate([0, 0, 1.0])), '| przesunięcie ±1 mm wzdłuż:', [vol(B, lam.translate([0, d, 0])) for d in (-1, 1)],
          '| obrót/przechył w bok:', [vol(B, lam.translate([d, 0, 0])) for d in (-1, 1)])
    H = ZG + GORA; bb = B.bounding_box(); print(f'całość {bb[3] - bb[0]:.1f} × {bb[4] - bb[1]:.1f}, z anteną {PA - bb[1]:.1f}, wysokość z płytką {max(H, bb[5]):.1f}')
    if 'wieza' in sys.argv:
        import wieza as W, kryptex_klapka as KK
        P2, P3 = W.odbij(W.pierscien2()), W.odbij(W.pierscien3()); kor, _, _ = KK.serwo_2d(0); PM = W.odbij(KK.polka(0)); sz = m3.Manifold(); mk = m3.Manifold()
        for i in W.SCIANY_SEG:
            for g in (0, 1): sz += sum(W.segment_w_wiezy(i, g), m3.Manifold())
            s = KK.STRONA_MIKRO[i]; u0, u1 = (W.MIKRO[0], W.MIKRO[1]) if s > 0 else (-W.MIKRO[1], -W.MIKRO[0]); mk += W.prost_sc(i, u0, u1, W.MIKRO[2], W.MIKRO[3], W.MIKRO[4], W.MIKRO[5])
        ser = W.odbij(kor.offset(0.5).extrude(22.7).translate([0, 0, KK.LICO - 22.7])); sr = m3.Manifold.cylinder(130, 16, 16, 48).rotate([90, 0, 0]).translate([0, 65, W.SRUBA_V])
        zest = B + m3.Manifold.batch_boolean(list(plytka()), m3.OpType.Add) + pud(-X_ZEW - 3, X_ZEW + 3, 0.4, PL - 0.4, DNO, DNO + 5)      # z miejscem na przewody 3 mm z boku
        Zw = na_polke(zest, KK.PL_Z0); lok = na_polke(B, KK.PL_Z0)
        print('wieża, pod półką kryptexu: / pierścień 2, 3, profil LED, segmenty i ślizgi, mikroprzełączniki, serwo, półka, śrubokręt:',
              [vol(Zw, q) for q in (P2, P3, W.odbij(W.profil_led()), W.odbij(sz), W.odbij(mk), ser, PM, sr)], '| sięga w dół do z', round(Zw.bounding_box()[2], 1))
        print('  wkładanie półki z ESP od góry (co 2 mm do +16): pierścień 2 i mikroprzełączniki', max(vol(na_polke(zest, KK.PL_Z0 + h), P2 + W.odbij(mk)) for h in range(0, 17, 2)))
        hal = KK.slupki_xy()[1]; hz = m3.Manifold.cylinder(1.0, 1.7, 1.7, 24).translate([-hal[0], hal[1], KK.PL_Z0 - 1.1])
        wk = sum((m3.Manifold.cylinder(5, 0.75, 0.75, 16).translate([x, y, KK.PL_Z0 - DNO]) for x, y in otwory_polki()), m3.Manifold())
        print('  przewód czujnika kryptexu / podstawka (0 = trafia w okienko):', vol(hz, lok), '| wkręty Ø1,5 / półka (0 = trafiają w otwory):', vol(wk, PM), '/ podstawka:', vol(wk, lok),
              '| przestrzał otworów w półce:', [round((m3.Manifold.cylinder(2.8, 1.5, 1.5, 24).translate([x, y, KK.PL_Z0 + 0.1]) ^ PM).volume() / (2.8 * np.pi * 1.5 ** 2), 2) for x, y in otwory_polki()])
    if 'miejsce' in sys.argv:
        from rezystory_slotow import SZER, DL, GR
        with contextlib.redirect_stdout(io.StringIO()):
            import schowek_tryby_boki as S, szufladka as SZ
            szuf = SZ.szufladka() + SZ.kaseta() + SZ.sg_korpus()
        si = json.load(open(os.path.join(TU, 'tryby_uklad.json'), encoding='utf-8'))['silnik']; D = S.PLYTA['d'][1]; wn = S.wyciagnij(S.WNETRZE, 3.5, 296.5)
        inne = szuf + S.kostka() + m3.Manifold.batch_boolean([d[2] for d in S.dystanse()], m3.OpType.Add) + m3.Manifold.cylinder(20, 22, 22, 48).translate([si['u'], si['t'], D])
        def dobre(a, b, h, us, kr=(4, 3)):
            r = []
            for u in range(4, 297 - a, kr[0]):
                for t in range(24, 132 - b, kr[1]):
                    q = S.pudlo(u, u + a, t, t + b, D, D + h)
                    if us: q += S.pudlo(u, u + a, t - us, t + b + us, D, D + 6.5)      # przewody wychodzące na boki
                    if q.volume() - (q ^ wn).volume() < 0.5 and (q ^ inne).volume() < 0.01: r.append((u, t))
            return r
        ob = lambda a, sa, b, sb: a[0] + sa + 1 <= b[0] or b[0] + sb + 1 <= a[0]
        L, W_ = int(np.ceil(PA - bb[1])), int(np.ceil(bb[3] - bb[0])); m = dobre(int(SZER), int(DL), GR + 1, 0); ul = dobre(35, 32, 12, 0); e = dobre(L, W_, max(H, bb[5]) + 0.3, 5)
        uk = [(a, b, c) for a in m for b in e if ob(a, SZER, b, L) for c in ul if ob(a, SZER, c, 35) and ob(b, L, c, 35)]
        print(f'schowek: ESP {L} × {W_} + 5 mm na przewody z obu stron, płytka rezystorów, ULN2003:', len(e), 'miejsc,', len(uk), 'wspólnych ustawień', sorted({b for _, b, _ in uk})[:12])
    # ---------------- podgląd ----------------
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Rectangle, PathPatch
    from matplotlib.path import Path; from render3d import render
    def rys(ax, cs, fc, ec='none', lw=0.6, z=1):
        v, c = [], []
        for p in cs.to_polygons():
            p = np.asarray(p); v += list(p) + [p[0]]; c += [Path.MOVETO] + [Path.LINETO] * (len(p) - 1) + [Path.CLOSEPOLY]
        ax.add_patch(PathPatch(Path(v, c), fc=fc, ec=ec, lw=lw, zorder=z))
    TECZA = ['#e53935', '#ff9800', '#d4a800', '#43a047', '#1e88e5', '#8e44ad', '#795548']
    def kolor(op, n):
        for i in range(7):
            if op.endswith(f'slotu {i + 1}') or op.endswith(f'(slot {i + 1})'): return TECZA[i]
        return {'3V3': '#ef6c00', '5V': '#c62828', 'G': '#222222'}.get(n, '#00838f')
    GRW = {'serwo': '#8e44ad', 'czujnik': '#1e88e5', 'I²C': '#43a047', 'pasek': '#e67e00', 'LED': '#e67e00', 'korba': '#795548', 'DFPlayer': '#00838f', 'lampka': '#c9a100'}
    def kolor_w(op, n): return {'3V3': '#ef6c00', '5V': '#c62828', 'G': '#222222'}.get(n) or next((c for g, c in GRW.items() if op.startswith(g)), '#00838f')
    def widok_wieza():
        import kryptex_klapka as KK, wieza as W
        z = lambda m: m.rotate([0, 180, 0])                                    # patrzymy od spodu półki
        P = W.odbij(KK.polka(0)); lam, mod, usb, pin = plytka(); w = lambda m: z(na_polke(m, KK.PL_Z0))
        return render([(z(P), '#c9bda6'), (w(B), '#8f8577'), (w(lam), '#1d5b4a'), (w(mod), '#c4c9cc'), (w(usb), '#9aa0a4'), (w(pin), '#d4a800')], 25, 48, 760, 5.6, (0, 0, -KK.PL_Z0 + 2), 480)
    WSP = ['1. Przylutuj przewody z boku pinów, nisko, i załóż koszulki.', '2. Wciśnij płytkę, aż oba zatrzaski (czerwone) klikną.']
    for TYT, UL, UP, KOL, OBR, KROKI, PLIK in (
        ('REBIRTH — podstawka na ESP32-S3: SCHOWEK z trybami', UZ_L, UZ_P, kolor, lambda: render([(B, '#d9cfbd')], 35, 32, 760, 8.6, (0, PL / 2, 5), 480),
         WSP + ['3. Przewody ok. Ø1,2 mm wciśnij w rowki.', '4. Spód przyklej taśmą dwustronną do tyłu płyty z trybami.', 'Porównaj numery z napisami na swojej płytce!'], 'esp_podstawka.png'),
        ('REBIRTH — podstawka na ESP32-S3: WIEŻA', WZ_L, WZ_P, kolor_w, widok_wieza,
         ['1. Pustą podstawkę przykręć 2 × M2 × 5 od spodu półki kryptexu.', '2. Przylutuj przewody z boku pinów, nisko, i załóż koszulki.', '3. Wciśnij płytkę, aż oba zatrzaski (czerwone) klikną.', '4. Przewody wciśnij w rowki i prowadź w dół wieży.', 'Porównaj numery z napisami na swojej płytce!'], 'esp_podstawka_wieza.png')):
        fig = plt.figure(figsize=(19, 11.4), facecolor='#f6f1e8'); T = fig.text
        T(0.025, 0.95, TYT, fontsize=23, weight='bold')
        ax = fig.add_axes([0.01, 0.02, 0.60, 0.91]); ax.set_xlim(-46, 46); ax.set_ylim(-4, 67); ax.set_aspect('equal'); ax.axis('off')
        rys(ax, B.slice(0.3), '#d9cfbd', '#6d6354'); rys(ax, B.slice(DNO + 2), '#8f8577', '#5a5146', z=2)
        ax.add_patch(Rectangle((-PW / 2, 0), PW, PL, fc='#1d2b2a', ec='#000', zorder=4)); ax.add_patch(Rectangle((-9, PA - 25.5), 18, 25.5, fc='#b9bec2', ec='#555', zorder=5))
        ax.add_patch(Rectangle((-9, PA - 6), 18, 6, fc='#2d3b3a', ec='#555', zorder=6)); ax.text(0, PA - 3, 'antena', color='w', ha='center', va='center', fontsize=12, zorder=7)
        ax.text(0, 47, 'ESP32-S3', ha='center', fontsize=16, weight='bold', zorder=7)
        for x in (-5.6, 5.6): ax.add_patch(Rectangle((x - 4.5, -1), 9, 7.4, fc='#c9ccce', ec='#555', zorder=6)); ax.text(x, 2.6, 'USB-C', ha='center', va='center', fontsize=10, zorder=7)
        rys(ax, B.slice(ZG + 0.6), '#c62828', '#7f1010', z=8)
        for s, nazwy, uz in ((-1, LEWE, UL), (1, PRAWE, UP)):
            for k, n in enumerate(nazwy):
                y = PIN_Y(k); on = k in uz and 'zapas' not in uz[k]; kol = KOL(uz.get(k, ''), n)
                ax.add_patch(Circle((s * 12.7, y), 0.75, fc='#e8c84a' if on else '#6b6b55', ec='none', zorder=9))
                ax.text(s * 11.4, y, {'G': 'GND'}.get(n, n), ha='left' if s < 0 else 'right', va='center', fontsize=9.5, color='w' if on else '#8b9a98', weight='bold' if on else 'normal', zorder=9)
                if on:
                    ax.plot([s * 12.9, s * 22.5], [y, y], color=kol, lw=6, zorder=8.5, solid_capstyle='round')
                    ax.text(s * 23.6, y, uz[k], ha='right' if s < 0 else 'left', va='center', fontsize=13, weight='bold', color=kol)
        a2 = fig.add_axes([0.605, 0.53, 0.385, 0.40]); a2.axis('off')
        a2.imshow(OBR())
        a3 = fig.add_axes([0.625, 0.335, 0.35, 0.19]); a3.set_xlim(-26, 26); a3.set_ylim(-3, 17); a3.set_aspect('equal'); a3.axis('off')
        prz = lambda m, y: m.rotate([-90, 0, 0]).slice(-y)          # (x, y, z) → (x, z)
        fl = lambda cs: cs
        rys(a3, fl(prz(B, PIN_Y(12.5))), '#b5ab9b', '#6d6354', z=2); rys(a3, fl(prz(B, 6.0)), '#e2d9c8', '#b5ab9b', z=1)
        a3.add_patch(Rectangle((-PW / 2, ZP), PW, PCB, fc='#1d5b4a', zorder=4)); a3.add_patch(Rectangle((-9, ZG), 18, GORA, fc='#b9bec2', zorder=4))
        for s in (-1, 1): a3.add_patch(Rectangle((s * 12.7 - .4, ZP - 8), .8, 8, fc='#d4a800', zorder=4)); a3.add_patch(Rectangle((s * 12.7 - 1.27, ZP - 2.5), 2.54, 2.5, fc='#222', zorder=5))
        a3.plot([13.1, 22], [3.4, 3.4], color='#1e88e5', lw=5, zorder=6, solid_capstyle='round'); a3.add_patch(Circle((13.2, 3.4), .8, fc='#cfd3d6', ec='#777', zorder=7))
        a3.text(0, -2.6, f'przekrój: piny wiszą nad dnem, przewody wychodzą bokiem · razem {ZG + GORA:.1f} mm'.replace('.', ','), ha='center', fontsize=12.5, color='#5a5146')
        kr = KROKI
        for k, s in enumerate(kr): T(0.625, 0.275 - 0.047 * k, s, fontsize=15.5, weight='bold' if k == 4 else 'normal', color='#c62828' if k == 4 else '#2a241c')
        fig.savefig(os.path.join(TU, 'podglad', PLIK), dpi=95, facecolor=fig.get_facecolor()); plt.close(fig); print('cad/podglad/' + PLIK)
