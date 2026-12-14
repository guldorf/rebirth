# REBIRTH — test druku: zawias PRZEDNIEGO sześciokąta (zamek z glifami) przy blacie (prośba autora 2026-12-14).
# Zamek jest dołożony NA ZEWNĄTRZ końców ścianek (sześciokąt bok 106 zakrywa ścianki, które sięgają 103,5) i ma 12 mm grubości
# — dwa razy więcej niż blat (6 mm). Żeby po rozłożeniu leżał PŁASKO na stole (zamkiem do stołu), oś obrotu musi leżeć tam,
# gdzie obrót o 90° przenosi pionową płytę 12 mm na poziomą 0…12 mm:
#   oś = ZO nad stołem i ZO od twarzy zamka (strony z pierścieniami), czyli 12 − ZO od tyłu zamka.
# Krawędź zamka wystaje 2,2 mm poza zewnętrzną stronę ścianek, więc po rozłożeniu ląduje 2·ZO + 2,2 − 12 od osi w stronę blatu;
# żeby nie nachodziła na koniec blatu, ZO ≤ 4,9 → ZO = 4,5 (1 mm odstępu między krawędzią zamka a końcem blatu).
# Oś jest więc W ŚRODKU grubości zamka (4,5 mm od twarzy, 6,7 mm od krawędzi): knykcie zamka to sam korpus przy krawędzi
# z otworem na oś, a w korpusie są wycięcia na knykcie blatu (widać je na krawędzi twarzy zamka) i fazka od tyłu
# (tylny róg krawędzi zahaczałby przy obrocie o koniec blatu). Wszystko liczone z obrotu: wycięcia = blat „przemieciony”
# po kątach 0…90° z luzem 0,3.
# Oś: filament 1,75 w otworze 2,2 (jak wszystkie zawiasy, zasada autora 2026-12-13), z jednej strony zaślepka 5 mm.
#
# Test = kawałek zamka (trapez 40 mm w głąb, krawędź 106, boki pod 120°, grubość 12) + kawałek segmentu blatu (100 × 40 × 6):
#   zawias_zamka_zamek.stl   — twarzą (stroną pierścieni) do stołu, bez podpór (otwór osi w kształcie kropli)
#   zawias_zamka_segment.stl — spodem do stołu, bez podpór
# Gdy test będzie OK: te same wycięcia, fazkę i otwór osi dodać do korpusu i pokrywy tylnej zamka (cad/zamek.py) — przedruk.
# Sprawdza: obrót 0…90° bez kolizji, po rozłożeniu zamek leży na stole (z = 0) obok blatu, po złożeniu tył zamka 0,2 mm
# od końca blatu, a krawędź 2,2 mm poza jego spodem (jak w pudełku). Podgląd: cad/podglad/zawias_zamka.png
# Uruchom: python cad/zawias_zamka.py
import os, sys, math
import numpy as np, manifold3d as m3, trimesh

TU = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(TU, 'stl', 'testy', 'zawias_zamka'); os.makedirs(OUT, exist_ok=True)

HEX = 106.0                  # bok zamka
L_SEG = 100.0                # szerokość segmentu blatu (= bok sześciokąta osi szwów)
TZ, TB = 12.0, 6.0           # grubość zamka i blatu
WYST = HEX * math.sqrt(3) / 2 - (100 * math.sqrt(3) / 2 + TB / 2)   # o ile krawędź zamka wystaje poza spód ścianki (2,2)
ZO = 4.5                     # oś nad stołem (= od twarzy zamka)
LUZ_K = 0.2                  # po złożeniu: tył zamka od końca blatu
R = 4.5                      # knykcie blatu: promień (nie schodzą pod stół)
OTW = 2.2                    # otwór na oś (filament 1,75)
LUZ = 0.3                    # luz wycięć (promieniowo i między knykciami)
GLEB = 40.0
N_K = 7                      # knykcie: zamek, blat, zamek, blat, zamek, blat, zamek
ZASL = 5.0                   # zaślepka na końcu otworu osi
SEG = 64

# po rozłożeniu: twarz zamka (z = 0) na stole, tył z = TZ; krawędź zamka przy y = Y_E; blat kończy się przy y = Y_B
Y_B = -(TZ - ZO) - LUZ_K     # koniec blatu: po złożeniu tył zamka (TZ − ZO od osi) 0,2 mm od niego
# krawędź zamka: po złożeniu leży WYST poza spodem ścianki (spód blatu z = 0) → po rozłożeniu w y = −(ZO + WYST)
Y_E = -(ZO + WYST)

def pudlo(x0, x1, y0, y1, z0, z1):
    return m3.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])
def walec_x(r, x0, x1, n=SEG):
    return m3.Manifold.cylinder(x1 - x0, r, r, n).rotate([0, 90, 0]).translate([x0, 0, ZO])
def kropla_x(r, x0, x1):     # zamek drukowany twarzą do stołu (z = 0 na dole) → szpic do góry
    k = m3.CrossSection.circle(r, 32) + m3.CrossSection([[(-r * 0.7071, r * 0.7071), (0, r * 1.4142), (r * 0.7071, r * 0.7071), (0, 0)]])
    return k.extrude(x1 - x0).transform([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, ZO]])
def obrot(man, deg):         # zamek obraca się wokół osi; + = składanie (tył zamka w stronę blatu)
    return man.translate([0, 0, -ZO]).rotate([deg, 0, 0]).translate([0, 0, ZO])

X0 = (HEX - L_SEG) / 2       # blat x X0 … X0 + L_SEG (zamek 0 … HEX na krawędzi)
def knykcie():
    w = L_SEG / N_K
    return [(X0 + k * w + (LUZ / 2 if k else 0), X0 + (k + 1) * w - (LUZ / 2 if k < N_K - 1 else 0), k % 2) for k in range(N_K)]   # 0 zamek, 1 blat

def segment():
    p = pudlo(X0, X0 + L_SEG, -GLEB, Y_B, 0, TB)
    for x0, x1, c in knykcie():
        if c != 1: continue
        p += walec_x(R, x0, x1) + pudlo(x0, x1, Y_B - 0.5, 0, 0, ZO)          # knykieć + mostek do płyty
        p += pudlo(x0, x1, Y_B - 0.5, -R * 0.6, 0, TB)
    p -= kropla_x(OTW / 2, X0 - 1, X0 + L_SEG + 1).translate([0, 0, 0])
    return p

def zamek():
    t = math.tan(math.radians(30))
    cs = m3.CrossSection([[(0, Y_E), (HEX, Y_E), (HEX + (GLEB - Y_E) * t, GLEB), (-(GLEB - Y_E) * t, GLEB)]])
    z = cs.extrude(TZ)
    # wycięcia: blat przemieciony po obrocie 0…90° (w układzie zamka = blat obrócony o −θ), powiększony o luz
    seg_gruby = segment_bryla_z_luzem()
    zam = []
    for d in range(0, 91, 3): zam.append(obrot(seg_gruby, -d))
    z -= m3.Manifold.batch_boolean(zam, m3.OpType.Add)
    z -= kropla_x(OTW / 2, -1, HEX - ZASL)                                      # oś: wsuwana od x = 0, zaślepka 5 mm
    return z.as_original().simplify(0.01)                                       # bez drobnych szczelin po sumie obrotów

def segment_bryla_z_luzem():
    p = pudlo(X0 - 1, X0 + L_SEG + 1, -GLEB - 5, Y_B + LUZ, -1, TB + LUZ)
    for x0, x1, c in knykcie():
        if c != 1: continue
        p += walec_x(R + LUZ, x0 - LUZ, x1 + LUZ) + pudlo(x0 - LUZ, x1 + LUZ, Y_B - 1, 0, -1, ZO)
        p += pudlo(x0 - LUZ, x1 + LUZ, Y_B - 1, -R * 0.6 + LUZ, -1, TB + LUZ)
    return p

def zapisz(man, nazwa):
    me = man.to_mesh(); v = np.asarray(me.vert_properties)[:, :3].copy(); v[:, 2] -= v[:, 2].min()
    plik = os.path.join(OUT, nazwa); trimesh.Trimesh(v, me.tri_verts, process=False).export(plik)
    return trimesh.load(plik).is_watertight

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    print(f'krawędź zamka wystaje poza spód ścianki o {WYST:.2f} mm; oś {ZO} mm nad stołem; '
          f'po rozłożeniu: koniec blatu y = {Y_B:.1f}, krawędź zamka y = {Y_E:.1f} (odstęp {Y_E - Y_B:.1f} mm)')
    assert Y_E - Y_B >= 0.5, 'krawędź zamka nachodzi na koniec blatu'
    for x0, x1, c in knykcie(): print(f'  knykieć {x0:6.2f}–{x1:6.2f}  {"zamek" if c == 0 else "blat"}')
    B, Z = segment(), zamek()
    ok = {'zawias_zamka_zamek.stl': zapisz(Z, 'zawias_zamka_zamek.stl'), 'zawias_zamka_segment.stl': zapisz(B, 'zawias_zamka_segment.stl')}
    for n, w in ok.items(): print(f'  {n:26s} szczelne {w}')
    assert all(ok.values())
    print(f'  genus: zamek {Z.genus()}, blat {B.genus()}; objętość {Z.volume() / 1000:.1f} + {B.volume() / 1000:.1f} cm³')
    naj = 0
    for d in range(0, 91, 1):
        v = (obrot(Z, d) ^ B).volume(); naj = max(naj, v)
        if v > 1e-3: print(f'  KOLIZJA przy {d}°: {v:.3f} mm³')
    print(f'obrót 0…90°: największa kolizja {naj:.4f} mm³'); assert naj < 1e-3
    bz = Z.bounding_box(); print(f'rozłożony: zamek z {bz[2]:.2f}…{bz[5]:.2f} (na stole), blat z 0…{TB}')
    assert abs(bz[2]) < 1e-6
    Zc = obrot(Z, 90); bc = Zc.bounding_box()
    print(f'złożony: tył zamka y = {bc[1]:.2f} (koniec blatu {Y_B:.2f}), krawędź zamka z = {bc[2]:.2f} (spód blatu 0 → wystaje {-bc[2]:.2f})')
    # ubytek w zamku przy krawędzi (żeby ocenić przeróbkę korpusu)
    pelny = m3.CrossSection([[(0, Y_E), (HEX, Y_E), (HEX + (GLEB - Y_E) * math.tan(math.radians(30)), GLEB), (-(GLEB - Y_E) * math.tan(math.radians(30)), GLEB)]]).extrude(TZ)
    ub = pelny - Z; bb = ub.bounding_box()
    print(f'wycięcia w zamku sięgają {bb[4] - Y_E:.1f} mm od krawędzi, objętość {ub.volume() / 1000:.2f} cm³')
    # ---------- podgląd ----------
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    fig = plt.figure(figsize=(16, 7.5), facecolor='#16120d')
    for i, (deg, tyt) in enumerate(((0, 'pudełko otwarte: zamek płasko, twarzą do stołu'), (90, 'pudełko zamknięte: zamek pionowo, na zewnątrz końca blatu'))):
        ax = fig.add_subplot(1, 2, i + 1, projection='3d'); ax.set_axis_off(); ax.set_facecolor('#16120d')
        tri, kol = [], []
        for m, c in ((obrot(Z, deg), '#c9a24a'), (B, '#6f5a43')):
            me = m.refine_to_length(2.5).to_mesh(); v = np.asarray(me.vert_properties)[:, :3]; t = v[np.asarray(me.tri_verts)]
            n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-9
            sw = np.clip(0.35 + 0.65 * (n @ np.array([0.4, -0.55, 0.75])), 0.15, 1)
            tri.append(t); kol.append(np.c_[np.array(matplotlib.colors.to_rgb(c)) * sw[:, None], np.ones(len(sw))])
        ax.add_collection3d(Poly3DCollection(np.concatenate(tri), facecolors=np.concatenate(kol), linewidths=0))
        ax.set_xlim(-20, 126); ax.set_ylim(-45, 45); ax.set_zlim(-5, 45); ax.set_box_aspect((146, 90, 50)); ax.view_init(28, -60)
        ax.set_title(tyt, color='#e8dcc0', fontsize=12)
    fig.suptitle(f'Test zawiasu zamka: oś {ZO} mm nad stołem, w środku grubości zamka; {N_K} knykci, oś filament 1,75  (złoty = kawałek zamka 12 mm, brązowy = kawałek blatu 6 mm)',
                 color='#c9a24a', fontsize=12)
    plt.tight_layout(); plt.savefig(os.path.join(TU, 'podglad', 'zawias_zamka.png'), dpi=80, facecolor='#16120d')
    print('zapisano', OUT, 'i podglad/zawias_zamka.png')
