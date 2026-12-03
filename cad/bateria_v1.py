# REBIRTH — bateria z pierwiastka, WERSJA 1 (druk PIONOWY) — zostawiona na życzenie autora 2026-12-03, z symbolem (2 litery)
# zamiast pełnej nazwy. Wersja 2 (okrągła komora, druk na leżąco, napis w drugim kolorze): cad/bateria.py.
# Wielkość baterii AA (50,5 mm), ale przekrój ZAOKRĄGLONY KWADRAT 14,5 × 14,5. Na DWÓCH przeciwległych ściankach wklęsły SYMBOL pierwiastka
# (2 litery) i na każdej z nich znaki + (przy wypustce) i − (przy zakrętce). Przewody (+ i −, po 10 cm) wychodzą otworami Ø2,6 na środku obu czół.
#  - KORPUS: końcówka + zamknięta, z wypustką jak w baterii; drukowany otwartym końcem do stołu (dach komory skośny — bez podpór).
#  - ZAKRĘTKA (koniec −): płytka 1,6 mm + wtyk 4 mm w komorę (luz 0,15 na stronę: wciskana, ewentualnie kropla kleju).
#  - W środku (komora 12,1 × 12,1 × ok. 41 mm): rezystor rozpoznawania, dioda 1N4148, biała LED 5 mm + rezystor 150 Ω.
#    Ścianka 1,2 mm z półprzezroczystego filamentu przepuszcza światło; litery są wklęsłe na 0,6 mm, więc świecą jaśniej.
#    Na przewodach w środku węzeł (nie przejdzie przez otwór Ø2,6) — odciążenie lutów.
#
# Uruchom: python cad/bateria_v1.py [folder]   (domyślnie cad/stl/baterie/v1)
#   → bateria_<sym>.stl (10 korpusów: RU … TM), bateria_zakretka.stl (ta sama do wszystkich)
# Wymaga: pip install manifold3d trimesh fonttools
import math, os, sys
import numpy as np, manifold3d as m3
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen

S, R = 14.5, 3.5            # przekrój: kwadrat 14,5 z narożnikami r 3,5
W = 1.2                     # ścianka
DL = 50.5                   # długość całkowita (jak AA)
ZAK_T, ZAK_WTYK, LUZ = 1.6, 4.0, 0.15   # zakrętka: płytka, wtyk, luz wtyku
WYP_D, WYP_H = 5.5, 1.5     # wypustka „+”
DACH = 1.6                  # grubość czoła „+” nad komorą (plus skos 5 mm)
OTW = 2.6                   # otwory na przewody
FAZ = 0.6                   # fazki krawędzi czół
NAPIS_H, NAPIS_MAXL, NAPIS_GL = 7.0, 20.0, 0.6
FONT = r'C:\Windows\Fonts\COPRGTB.TTF'    # Copperplate Gothic Bold — „grawerowany”, same wielkie litery
PIERWIASTKI = ['RU', 'TE', 'PR', 'DY', 'YB', 'HF', 'BI', 'SM', 'GD', 'TM']
H = DL - ZAK_T - WYP_H      # korpus bez wypustki i zakrętki: 47,4 mm


def kwadrat(a, r):
    r = min(r, a / 2 - 0.01)
    return m3.CrossSection.square([a - 2 * r, a - 2 * r], True).offset(r, m3.JoinType.Round, circular_segments=32)


def walec(r, h, r2=None, seg=48):
    return m3.Manifold.cylinder(h, r, r if r2 is None else r2, seg)


def pryzmat_fazka(a, r, h, faz, dol=True, gora=True):
    # zaokrąglony kwadrat o wysokości h z fazkami na krawędziach czół
    k = a - 2 * faz
    s = kwadrat(a, r).extrude(h - (faz if dol else 0) - (faz if gora else 0)).translate([0, 0, faz if dol else 0])
    if dol: s += kwadrat(k, r - faz).extrude(faz + 0.01, scale_top=[a / k, a / k])
    if gora: s += kwadrat(a, r).extrude(faz + 0.01, scale_top=[k / a, k / a]).translate([0, 0, h - faz - 0.01])
    return s


class _Pen(BasePen):
    def __init__(self, gs):
        super().__init__(gs); self.kontury, self.k = [], None
    def _moveTo(self, p): self.k = [p]
    def _lineTo(self, p): self.k.append(p)
    def _curveToOne(self, p1, p2, p3):
        p0 = self.k[-1]
        for i in range(1, 9):
            t = i / 8; u = 1 - t
            self.k.append((u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0], u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1]))
    def _qCurveToOne(self, p1, p2):
        p0 = self.k[-1]
        for i in range(1, 7):
            t = i / 6; u = 1 - t
            self.k.append((u * u * p0[0] + 2 * u * t * p1[0] + t * t * p2[0], u * u * p0[1] + 2 * u * t * p1[1] + t * t * p2[1]))
    def _closePath(self):
        if self.k and len(self.k) > 2: self.kontury.append(self.k)
        self.k = None
    _endPath = _closePath


_font = None
def napis(tekst, wys, maxl):
    # tekst jako CrossSection: wysokość wielkich liter = wys, długość ≤ maxl, środek w (0,0)
    global _font
    if _font is None: _font = TTFont(FONT)
    gs, cmap, hmtx = _font.getGlyphSet(), _font.getBestCmap(), _font['hmtx']
    kontury, x = [], 0.0
    for ch in tekst:
        g = cmap[ord(ch)]
        pen = _Pen(gs); gs[g].draw(pen)
        kontury += [[(px + x, py) for px, py in k] for k in pen.kontury]
        x += hmtx[g][0] + 60
    cs = m3.CrossSection(kontury, m3.FillRule.NonZero)
    b = cs.bounds()
    sk = min(wys / (b[3] - b[1]), maxl / (b[2] - b[0]))
    return cs.translate([-(b[0] + b[2]) / 2, -(b[1] + b[3]) / 2]).scale([sk, sk])


def na_scianke(cs, glebokosc, strona, z_srodek):
    # wklęsły napis na ściance +x (strona = 1) albo −x (strona = −1), tekst biegnie wzdłuż osi baterii (od − do +)
    t = cs.extrude(glebokosc + 0.01)
    if strona > 0:
        M = [[0, 0, 1, S / 2 - glebokosc], [0, -1, 0, 0], [1, 0, 0, z_srodek]]
    else:
        M = [[0, 0, -1, -S / 2 + glebokosc], [0, 1, 0, 0], [1, 0, 0, z_srodek]]
    return t.transform(M)


def korpus(nazwa):
    # z = 0 (koniec −, otwarty) … H (czoło +), wypustka do H + WYP_H
    k = pryzmat_fazka(S, R, H, FAZ, dol=False, gora=True)
    k += walec(WYP_D / 2, WYP_H + 0.01, seg=48).translate([0, 0, H - 0.01])
    a = S - 2 * W
    z_skos = H - DACH - 5.0
    kom = kwadrat(a, R - W).extrude(z_skos + 0.01).translate([0, 0, -0.01])
    kom += m3.Manifold.hull(kwadrat(a, R - W).extrude(0.01).translate([0, 0, z_skos]) + m3.CrossSection.square([3, 3], True).extrude(0.01).translate([0, 0, H - DACH]))
    k -= kom
    k -= walec(OTW / 2, 10, seg=32).translate([0, 0, H - 8])
    # po obu stronach (ścianki +x i −x) to samo: symbol na środku, „+” przy wypustce, „−” przy zakrętce (zmiana autora 2026-12-03)
    kreska = m3.CrossSection.square([6, 1.4], True)
    for strona in (1, -1):
        k -= na_scianke(napis(nazwa, NAPIS_H, NAPIS_MAXL), NAPIS_GL, strona, H / 2)
        k -= na_scianke(kreska + kreska.rotate(90), NAPIS_GL, strona, H - 6)   # „+”
        k -= na_scianke(kreska, NAPIS_GL, strona, 6)                            # „−”
    return k


def zakretka():
    # płytka (z = 0 … ZAK_T, od zewnątrz fazka) + wtyk w komorę; drukowana płytką do stołu
    z = pryzmat_fazka(S, R, ZAK_T, FAZ * 0.8, dol=True, gora=False)
    a = S - 2 * W - 2 * LUZ
    z += kwadrat(a, R - W - LUZ).extrude(ZAK_WTYK - 0.4 + 0.01).translate([0, 0, ZAK_T - 0.01])
    z += kwadrat(a, R - W - LUZ).extrude(0.4, scale_top=[(a - 0.6) / a] * 2).translate([0, 0, ZAK_T + ZAK_WTYK - 0.4])
    z -= kwadrat(a - 2 * 1.2, R - W - LUZ - 1.2).extrude(ZAK_WTYK + 0.01).translate([0, 0, ZAK_T + 0.01])   # wtyk pusty w środku: miejsce na węzeł
    z -= walec(OTW / 2, ZAK_T + 1, seg=32).translate([0, 0, -0.5])
    return z


def zapisz(obj, plik):
    import trimesh
    me = obj.to_mesh(); v = np.asarray(me.vert_properties)[:, :3]; f = np.asarray(me.tri_verts)
    trimesh.Trimesh(v - [0, 0, v[:, 2].min()], f, process=False).export(plik)


def raport(n, m):
    bb = m.bounding_box()
    print(f'{n:22s} {bb[3]-bb[0]:5.1f} × {bb[4]-bb[1]:5.1f} × {bb[5]-bb[2]:5.1f} mm  {m.volume()/1000:5.2f} cm³  genus {m.genus()}  ok={m.status() == m3.Error.NoError}')


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stl', 'baterie', 'v1')
    os.makedirs(out, exist_ok=True)
    zk = zakretka(); raport('zakretka', zk); zapisz(zk, os.path.join(out, 'bateria_zakretka.stl'))
    for n in PIERWIASTKI:
        k = korpus(n); raport(n, k); zapisz(k, os.path.join(out, 'bateria_' + n.lower() + '.stl'))
    # złożenie: zakrętka odwrócona pod korpusem (płytka z = −ZAK_T … 0, wtyk w komorze)
    zl = zk.rotate([180, 0, 0]).translate([0, 0, ZAK_T])
    k = korpus('PR')
    print('kolizja zakrętki z korpusem:', round((k ^ zl.translate([0, 0, -ZAK_T])).volume(), 3), 'mm³  | długość po złożeniu:', round(H + WYP_H + ZAK_T, 2), 'mm',
          '| komora:', round(S - 2 * W, 1), '×', round(S - 2 * W, 1), '× ok.', round(H - DACH - 5 - ZAK_WTYK, 1), 'mm wolnego (bez skosu)')
