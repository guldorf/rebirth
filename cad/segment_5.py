# REBIRTH — segment 5 (podłoga schowka z trybami) z przewodami slotów w środku, przez zawias 1|5 (autor 2026-12-24:
# „a te przewody nie mogą iść poprzez zawiasy?”, „jeżeli będzie ciasno to niech przewody wystają z zewnątrz”).
#   - ostatni knykieć zawiasu (x = 100, y 270…300) ma okno y 283…297: od zewnątrz zostaje nosek 1,4 mm, w środku na wysokości osi
#     przechodzi 14 przewodów — przy składaniu (0…60°) zginają się wokół osi i nie naciągają. Oś (filament) kończy się na y = 279.
#   - kanał 14 × 3,1 w grubości segmentu: od zawiasu pod stopą pleksy, skosem ZA płytę z trybami; tam otwór w wierzchu (wylot do ESP).
#   - kanał zakrywa pokrywka 1,5 mm zlicowana z blatem (ten sam wzór), kilka kropel kleju. Pleksy nie trzeba ciąć.
# Pliki (cad/stl/pudelko_wzor/): segment_5_baza + _sciezki_zewn + _bialy_wewn (1 obiekt, spodem do stołu — zamiast scianka_5_*),
#   segment_5_pokrywka_baza + _bialy (1 obiekt, blatem do stołu — plik obrócony).
# Uruchom: python cad/segment_5.py (po scianka_wzor.py)
import os, sys, math
import numpy as np, manifold3d as m3, trimesh
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scianka_wzor import wczytaj, L, W, T, E, OUT, WGL
import klapka_slotow as K

OKNO = K.WYJ[:2]                                 # y okna zawiasu
KZ0, KZ1 = 1.4, 4.5                              # kanał: dno, spód pokrywki
KW, LEDGE, LUZ = 14.0, 1.3, 0.16                 # szerokość kanału, półka pod pokrywkę, luz pokrywki
YC = sum(OKNO) / 2
TRASA = [(W + 1.0, YC), (72.0, YC), (44.5, 268.0)] # oś kanału
WYLOT = (35.5, 47.5, 260.0, 276.0)               # otwór w wierzchu za płytą z trybami (x, y)
JEZ_X = W - 1.5                                  # pokrywka sięga dotąd (oś zawiasu x = W)
OS_Y = 279.0                                     # koniec otworu na oś zawiasu


def pudlo(x0, x1, y0, y1, z0, z1): return m3.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])
def pr(x0, x1, y0, y1): return m3.CrossSection.square([x1 - x0, y1 - y0]).translate([x0, y0])
def trasa_2d(szer):
    k = lambda p: m3.CrossSection.circle(szer / 2, 48).translate(list(p)); s = m3.CrossSection()
    for a, b in zip(TRASA[:-1], TRASA[1:]): s += m3.CrossSection.batch_hull([k(a), k(b)])
    return s
def kanal_2d(): return (trasa_2d(KW) ^ pr(0, W - 3, 0, 300)) + pr(*WYLOT) + pr(W - 10, W - 3, *OKNO)
def pokr_2d(l=0.0): return ((trasa_2d(KW + 2 * LEDGE) + pr(W - 10, JEZ_X, OKNO[0] - LEDGE, OKNO[1] + LEDGE)) ^ pr(0, JEZ_X, 0, 300)).offset(-l, m3.JoinType.Miter) - pr(*WYLOT).offset(l, m3.JoinType.Miter)


def segment5():
    """(baza, ścieżki od spodu, biały wierzch), (pokrywka baza, pokrywka biały)"""
    b, s, w = (wczytaj(os.path.join(OUT, f'scianka_5_{n}.stl')) for n in ('baza', 'sciezki_zewn', 'bialy_wewn'))
    b += m3.Manifold.cylinder(OKNO[0] - OS_Y, 1.3, 1.3, 24).rotate([-90, 0, 0]).translate([W, OS_Y, T / 2])                 # zaślepka osi przed oknem
    wyc = kanal_2d().extrude(10).translate([0, 0, KZ0]) + pokr_2d().extrude(10).translate([0, 0, KZ1]) + pudlo(W - 5, W + 5, *OKNO, KZ0, 10)
    sk = pudlo(W - 0.5, W + 4, OKNO[0] - LEDGE, OKNO[1] + LEDGE, -1, 10)                                                     # przy samej osi knykieć zostaje cały
    wyc -= sk - pudlo(W - 5, W + 5, *OKNO, KZ0, 10)
    p = pokr_2d(LUZ).simplify(0.002).extrude(T - KZ1).translate([0, 0, KZ1])
    pw = p ^ w; pb = (p ^ (b + w)) - pw
    return (b - wyc, s - wyc, w - wyc), (pb, pw)


def wiazka(kat, h=2.6, w=13.0):
    """14 przewodów (2 warstwy po 7 × Ø1,2 = 8,4 × 2,4, tu z zapasem 13 × 2,6) przez zawias złożony o kąt; układ segmentu 5"""
    z = (KZ0 + KZ1) / 2; o = m3.Manifold.cylinder(w, h / 2, h / 2, 32).rotate([-90, 0, 0]).translate([W, YC - w / 2, T / 2])
    kl = lambda x, zz: m3.Manifold.cylinder(w, h / 2, h / 2, 32).rotate([-90, 0, 0]).translate([x, YC - w / 2, zz])
    a = m3.Manifold.batch_hull([kl(80.0, z), kl(96.5, z)]) + m3.Manifold.batch_hull([kl(96.5, z), o])
    f = lambda m: obrot1(m, kat)
    zs = (K.SKORA + K.WYJ[2]) / 2
    return a + m3.Manifold.batch_hull([o, f(kl(W + 4.5, zs))]) + f(m3.Manifold.batch_hull([kl(W + 4.5, zs), kl(W + 14.0, zs - 0.15)]))
def obrot1(m, kat): return m.translate([-W, 0, -T / 2]).rotate([0, -kat, 0]).translate([W, 0, T / 2])                      # segment 1 (już przesunięty o +100) do środka pudełka


def zapisz(m, nazwa, obrot=False):
    import wieza as WI
    if obrot: m = m.mirror([0, 0, 1]).translate([0, 0, T]).mirror([1, 0, 0]).translate([W, 0, 0])
    me = WI.do_stl(m).to_mesh(); t = trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False)
    p = os.path.join(OUT, nazwa); t.export(p); t = trimesh.load(p); print(f'  {nazwa:36s} {t.extents.round(1)} {abs(t.volume)/1000:.1f} cm³ szczelny {t.is_watertight}')


def kontrole():
    kol = lambda a, b: round((a ^ b).volume(), 3)
    (b, s, w), (pb, pw) = segment5(); S5 = b + s + w; P = pb + pw
    print('  segment 5 / pokrywka', kol(S5, P), '| części:', len(S5.decompose()), '+', len(P.decompose()), '| pokrywka nad blat', round(P.bounding_box()[5] - T, 3), '| spada w dół (półki trzymają)', kol(S5, P.translate([0, 0, -0.3])) > 0)
    b1, s1 = K.segment1_zewn(); w1 = K.segment1_wewn(); S1 = (b1 + s1 + w1).translate([W, 0, 0])
    print('  segment 1: części tacki', len((b1 + s1).decompose()), 'wierzchu', len(w1.decompose()), '| tacka / wierzch', kol(b1 + s1, w1))
    for kat in (0, 15, 30, 45, 60):
        z1 = obrot1(S1, kat); wi = wiazka(kat)
        print(f'  zawias {kat:2d}°: segment 1 / segment 5 + pokrywka {kol(z1, S5 + P)} | wiązka 13 × 2,6 / segment 5 {kol(wi, S5)}, pokrywka {kol(wi, P)}, segment 1 {kol(wi, z1)} | najniżej {wi.bounding_box()[2]:.2f} mm nad stołem')
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()): import schowek_tryby_boki as S, szufladka as SZ
    V, O = np.array(S.V), np.array(S.OS56); e = (np.array((S.L, 0.0)) - V); e /= np.linalg.norm(e); n = np.array((-e[1], e[0]))
    if n @ (np.array(S.SRODEK) - V) < 0: n = -n
    M = np.array([[0, e[0], e[1], -(O @ e)], [1, 0, 0, 0], [0, n[0], n[1], T - (V @ n)]])            # (u, t, d) schowka → układ segmentu 5
    T0p, T1p = 28.0, 126.0; pl = S.pudlo(*S.PLYTA['u'], T0p, T1p, *S.PLYTA['d']).transform(M); plx = S.pudlo(S.PL_U0, S.PL_U1, 0.0, S.L - 0.3, -3.0, 0.0).transform(M)
    inne = {'kostka': S.kostka(), 'kaseta + szufladka + serwo': SZ.kaseta() + SZ.szufladka() + SZ.sg_korpus(), 'dystanse': sum((q[2] for q in S.dystanse()), m3.Manifold())}
    wyl = pr(*WYLOT).extrude(6.0).translate([0, 0, T])
    print('  wylot 12 × 16, 6 mm nad nim: ' + ', '.join(f'{k} {kol(wyl, m.transform(M))}' for k, m in inne.items()), '| płyta z trybami', kol(wyl, pl), f'| płyta przy blacie x {pl.bounding_box()[3]:.1f}, stopa pleksy x {plx.bounding_box()[3]:.1f}, odkryty pas do zawiasu {W - plx.bounding_box()[3]:.1f} mm')
    ds = [q[2].transform(M) for q in S.dystanse()]; pk = pokr_2d().extrude(1).translate([0, 0, T])
    print('  stopy dystansów na pokrywce / nad wylotem:', kol(sum(ds, m3.Manifold()), pk), kol(sum(ds, m3.Manifold()), wyl), '| boki / pokrywka (stoją na niej):', kol(S.bok(300).transform(M), pk))


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    (b, s, w), (pb, pw) = segment5()
    for m, n, o in ((b, 'segment_5_baza.stl', False), (s, 'segment_5_sciezki_zewn.stl', False), (w, 'segment_5_bialy_wewn.stl', False),
                    (pb, 'segment_5_pokrywka_baza.stl', True), (pw, 'segment_5_pokrywka_bialy.stl', True)): zapisz(m, n, o)
    kontrole()
