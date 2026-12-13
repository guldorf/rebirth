# REBIRTH — test druku: PEŁNY gruby zawias wieży z przewodami w osi (prośba autora 2026-12-13: „wieża będzie ciężka”).
# Tylny sześciokąt (z wieżą, bok 100) obraca się na zawiasie przy krawędzi segmentu stołu: przy otwieraniu pudełka kładzie
# się płasko i wieża staje, przy zamykaniu staje pionowo (90°). Zawias na CAŁEJ długości boku 100 mm, knykcie naprzemiennie.
#
# Test = cały zawias + kawałek sześciokąta (trapez 40 mm w głąb — boki pod 120° jak w sześciokącie) + kawałek segmentu stołu
# (pas 40 mm, grubość 6 jak ścianki pudełka):
#   zawias_szesciokat.stl — kawałek sześciokąta z 4 knykciami (w tym skrajny z komorą na przewody)
#   zawias_segment.stl    — kawałek segmentu z 4 knykciami (skrajny: otwarty — tędy wsuwa się rurkę)
#   zawias_rura.stl       — oś: rurka Ø8 / Ø5,6 × 84 (albo kupna rurka aluminiowa / mosiężna 8 × 1 — wtedy w środku Ø6)
#   zawias_zatyczka.stl   — zatyczka Ø8,5 × 2 na otwarty koniec (wcisnąć / wkleić po przełożeniu przewodów)
# Knykcie Ø14, otwór Ø8,4 (kropla — bez podpór), luz między knykciami 0,4, krawędź płyty 7,4 od osi (luz 0,4 do knykcia).
# Oś 7 mm nad spodem: knykcie stoją na stole razem z płytami, nad wierzch blatu wystają 8 mm.
# Przewody: wchodzą od strony wieży kanałem w skrajnym knykciu sześciokąta (komora przed końcem rurki), idą rurką
# i wychodzą kanałem w skrajnym knykciu segmentu (za końcem rurki), dalej rowkiem w wierzchu płyty (w pudełku: pod spodem).
# Druk: obie części płasko, spodem do stołu (pliki tak ustawione), bez podpór; rurka pionowo; zatyczka płasko.
# Sprawdza: obrót sześciokąta 0…95° bez kolizji z segmentem, wszystkie STL szczelne. Podgląd: cad/podglad/zawias_wiezy.png
# Uruchom: python cad/zawias_wiezy.py
import os, sys, math
import numpy as np, manifold3d as m3, trimesh

TU = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(TU, 'stl', 'testy', 'zawias_wiezy'); os.makedirs(OUT, exist_ok=True)

L = 100.0                    # długość zawiasu = bok sześciokąta wieży
T = 6.0                      # grubość płyt (jak ścianki pudełka)
R = 7.0                      # knykieć Ø14
ZO = R                       # oś nad spodem
OTW = 8.4                    # otwór na rurkę Ø8
LUZ = 0.4                    # między knykciami i od knykcia do krawędzi płyty
E = R + LUZ                  # krawędź płyty od osi
GLEB = 40.0                  # kawałek płyty w głąb
KON = 18.0                   # skrajne knykcie (z komorą / kanałem na przewody)
N_WEW = 6                    # knykcie wewnętrzne
RURA_D, RURA_DW = 8.0, 5.6
RURA_X0, RURA_X1 = 8.0, 92.0 # rurka: od oporu w knykciu sześciokąta do kanału w knykciu segmentu
KAN_W = 6.0                  # kanał na przewody
SEG = 64

def pudlo(x0, x1, y0, y1, z0, z1):
    return m3.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])

def walec_x(r, x0, x1, n=SEG):               # walec wzdłuż osi zawiasu
    return m3.Manifold.cylinder(x1 - x0, r, r, n).rotate([0, 90, 0]).translate([x0, 0, ZO])

def kropla_x(r, x0, x1):                     # otwór poziomy bez podpór: koło + szpic do góry (45°)
    k = m3.CrossSection.circle(r, SEG) + m3.CrossSection([[(-r * 0.7071, r * 0.7071), (0, r * 1.4142), (r * 0.7071, r * 0.7071), (0, 0)]])
    # przekrój w płaszczyźnie (y, z) → wyciągnięcie wzdłuż x
    return k.extrude(x1 - x0).transform([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, ZO]])

def knykcie():
    """[(x0, x1, czyj)] — czyj 0 = sześciokąt, 1 = segment; naprzemiennie, skrajne dłuższe."""
    w = (L - 2 * KON) / N_WEW
    gr = [0.0, KON] + [KON + w * (k + 1) for k in range(N_WEW)] + [L]
    gr = sorted(set(round(g, 4) for g in gr))
    out = []
    for k in range(len(gr) - 1):
        x0 = gr[k] + (LUZ / 2 if k > 0 else 0); x1 = gr[k + 1] - (LUZ / 2 if k < len(gr) - 2 else 0)
        out.append((x0, x1, k % 2))
    return out

def plyta_szesciokat():
    # trapez: krawędź przy zawiasie długości L, boki pod 120° (jak sześciokąt) → w głąb szerzej o 2·d·tg30°
    t = math.tan(math.radians(30))
    cs = m3.CrossSection([[(0, E), (L, E), (L + (GLEB - E) * t, GLEB), (-(GLEB - E) * t, GLEB)]])
    return cs.extrude(T)

def plyta_segment():
    return pudlo(-8, L + 8, -GLEB, -E, 0, T)

def czesc(czyj):
    p = plyta_szesciokat() if czyj == 0 else plyta_segment()
    s = 1 if czyj == 0 else -1
    for x0, x1, c in knykcie():
        if c != czyj: continue
        p += walec_x(R, x0, x1)
        p += pudlo(x0, x1, min(0, s * (E + 0.5)), max(0, s * (E + 0.5)), 0, ZO)     # mostek knykieć–płyta
    if czyj == 0:
        # koniec od strony wieży: zaślepka 2 mm, komora Ø7 na przewody (x 2…8), opór rurki w x = 8, kanał do wierzchu płyty
        p -= kropla_x(OTW / 2, RURA_X0, L + 1)
        p -= walec_x(3.5, 2.0, RURA_X0 + 0.01)                                          # komora Ø7 (węższa = opór rurki)
        p -= pudlo(2.0, 2.0 + KAN_W, 0, E + 14, ZO - 3, ZO + 3)                         # kanał z komory w stronę płyty
        p -= pudlo(2.0, 2.0 + KAN_W, E, GLEB - 6, T - 2.5, T + 10)                      # rowek w wierzchu płyty
    else:
        p -= kropla_x(OTW / 2, -1, L + 1)
        # koniec od strony stołu: otwór na wylot (tędy wsuwa się rurkę), za końcem rurki kanał do płyty
        p -= pudlo(RURA_X1, RURA_X1 + KAN_W, -(E + 14), 0, ZO - 3, ZO + 3)
        p -= pudlo(RURA_X1, RURA_X1 + KAN_W, -(GLEB - 6), -E, T - 2.5, T + 10)
    return p

def rura():
    return (m3.Manifold.cylinder(RURA_X1 - RURA_X0, RURA_D / 2, RURA_D / 2, 48)
            - m3.Manifold.cylinder(RURA_X1 - RURA_X0 + 2, RURA_DW / 2, RURA_DW / 2, 48).translate([0, 0, -1]))

def zatyczka():
    return m3.Manifold.cylinder(2.0, 8.5 / 2, 8.5 / 2, 48)

def obrot(man, deg):        # sześciokąt obraca się wokół osi zawiasu (płyta do góry)
    return man.translate([0, 0, -ZO]).rotate([deg, 0, 0]).translate([0, 0, ZO])

def zapisz(man, nazwa):
    me = man.to_mesh(); v = np.asarray(me.vert_properties)[:, :3].copy(); v[:, 2] -= v[:, 2].min()
    plik = os.path.join(OUT, nazwa); trimesh.Trimesh(v, me.tri_verts, process=False).export(plik)
    return trimesh.load(plik).is_watertight

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    for x0, x1, c in knykcie(): print(f'  knykieć {x0:6.2f}–{x1:6.2f}  {"sześciokąt" if c == 0 else "segment"}')
    S, B = czesc(0), czesc(1)
    ok = {'zawias_szesciokat.stl': zapisz(S, 'zawias_szesciokat.stl'), 'zawias_segment.stl': zapisz(B, 'zawias_segment.stl'),
          'zawias_rura.stl': zapisz(rura(), 'zawias_rura.stl'), 'zawias_zatyczka.stl': zapisz(zatyczka(), 'zawias_zatyczka.stl')}
    for n, w in ok.items(): print(f'  {n:24s} szczelne {w}')
    assert all(ok.values())
    print(f'  genus: sześciokąt {S.genus()}, segment {B.genus()}; objętość {S.volume() / 1000:.1f} + {B.volume() / 1000:.1f} cm³')
    naj = 0
    for d in range(0, 96, 5):
        v = (obrot(S, d) ^ B).volume(); naj = max(naj, v)
        if v > 1e-3: print(f'  KOLIZJA przy {d}°: {v:.3f} mm³')
    print(f'obrót 0…95°: największa kolizja {naj:.4f} mm³')
    assert naj < 1e-3
    R_os = rura().rotate([0, 90, 0]).translate([RURA_X0, 0, ZO])   # rurka w osi
    assert (R_os ^ S).volume() < 1e-3 and (R_os ^ B).volume() < 1e-3, 'rurka koliduje'
    # ---------- podgląd ----------
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    fig = plt.figure(figsize=(16, 7.5), facecolor='#16120d')
    for i, (deg, tyt) in enumerate(((0, 'pudełko otwarte: sześciokąt płasko (wieża stoi)'), (90, 'pudełko zamknięte: sześciokąt pionowo'))):
        ax = fig.add_subplot(1, 2, i + 1, projection='3d'); ax.set_axis_off(); ax.set_facecolor('#16120d')
        tri, kol = [], []
        for m, c in ((obrot(S, deg), '#b8693a'), (B, '#6f5a43'), (R_os, '#d9d2c4')):
            me = m.refine_to_length(2.5).to_mesh(); v = np.asarray(me.vert_properties)[:, :3]; t = v[np.asarray(me.tri_verts)]   # drobne trójkąty — poprawna kolejność rysowania
            n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-9
            sw = np.clip(0.35 + 0.65 * (n @ np.array([0.4, -0.55, 0.75])), 0.15, 1)
            tri.append(t); kol.append(np.c_[np.array(matplotlib.colors.to_rgb(c)) * sw[:, None], np.ones(len(sw))])
        ax.add_collection3d(Poly3DCollection(np.concatenate(tri), facecolors=np.concatenate(kol), linewidths=0))
        ax.set_xlim(-30, 130); ax.set_ylim(-45, 50); ax.set_zlim(-5, 50); ax.set_box_aspect((160, 95, 55)); ax.view_init(28, -60)
        ax.set_title(tyt, color='#e8dcc0', fontsize=12)
    fig.suptitle('Test zawiasu wieży: pełny na 100 mm, knykcie Ø14 naprzemiennie, rurka Ø8 z przewodami w osi  (miedziany = kawałek sześciokąta, brązowy = kawałek segmentu stołu)',
                 color='#c9a24a', fontsize=12)
    plt.tight_layout(); plt.savefig(os.path.join(TU, 'podglad', 'zawias_wiezy.png'), dpi=80, facecolor='#16120d')
    print('zapisano', OUT, 'i podglad/zawias_wiezy.png')
