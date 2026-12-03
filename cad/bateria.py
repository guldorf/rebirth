# REBIRTH — bateria z pierwiastka (krok 11 „Baterie z pierwiastków”, decyzje autora 2026-12-03). Wydruk testowy, wersja 2.
# Wielkość baterii AA (50,5 mm), przekrój ZAOKRĄGLONY KWADRAT 14,5 × 14,5. Na jednej ściance DWIE LITERY (symbol, np. BI)
# i znaki + (przy wypustce) i − (przy zakrętce). Przewody (+ i −, po 10 cm) wychodzą otworami Ø2,6 na środku obu czół.
#  - Komora w środku OKRĄGŁA (Ø11,4), więc korpus drukuje się LEŻĄC, napisem do góry (bez podpór, napis na górnej ściance).
#  - Dwa warianty napisu:
#      wklęsły (jeden kolor):          bateria_<sym>.stl
#      płaski, w drugim kolorze:       bateria_<sym>_korpus.stl + bateria_<sym>_napis.stl
#        (wczytać OBA pliki naraz w Bambu Studio → „jeden obiekt z wieloma częściami” → części „napis” dać drugi filament;
#         napis to wkładka 0,6 mm równo z powierzchnią).
#  - ZAKRĘTKA (koniec −, ta sama do wszystkich): płytka 1,6 mm + okrągły wtyk 4 mm (luz 0,15), drukowana płytką do stołu.
#  - W środku: rezystor rozpoznawania, dioda 1N4148, biała LED 5 mm + rezystor 150 Ω (2 przewody: + wchodzi, − wychodzi).
#    Na przewodach w środku węzeł (nie przejdzie przez otwór Ø2,6) — odciążenie lutów.
#
# Uruchom: python cad/bateria.py [folder]   (domyślnie cad/stl/baterie). Pliki są już obrócone do druku (leżąco).
# Wymaga: pip install manifold3d trimesh fonttools
import os, sys
import numpy as np, manifold3d as m3
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen

S, R = 14.5, 3.5            # przekrój: kwadrat 14,5 z narożnikami r 3,5
DL = 50.5                   # długość całkowita (jak AA)
KOM_D = 11.4                # okrągła komora (ścianka min. 1,55 mm na środku ścianek)
ZAK_T, ZAK_WTYK, LUZ = 1.6, 4.0, 0.15   # zakrętka: płytka, wtyk, luz wtyku
WYP_D, WYP_H = 5.5, 1.5     # wypustka „+”
DNO = 1.6                   # czoło „+”
OTW = 2.6                   # otwory na przewody
FAZ = 0.6                   # fazki krawędzi czół
NAPIS_H, NAPIS_MAXL, NAPIS_GL = 7.0, 20.0, 0.6
ZNAK = 5.0                  # + i −: długość kreski
FONT = r'C:\Windows\Fonts\COPRGTB.TTF'    # Copperplate Gothic Bold — „grawerowany”, same wielkie litery
SYMBOLE = ['RU', 'TE', 'PR', 'DY', 'YB', 'HF', 'BI', 'SM', 'GD', 'TM']
H = DL - ZAK_T - WYP_H      # korpus bez wypustki i zakrętki: 47,4 mm
LEZ = [[0, 0, 1, 0], [0, -1, 0, 0], [1, 0, 0, 0]]   # do druku: oś baterii → X, ścianka z napisem (+x) → do góry (+Z)


def kwadrat(a, r):
    r = min(r, a / 2 - 0.01)
    return m3.CrossSection.square([a - 2 * r, a - 2 * r], True).offset(r, m3.JoinType.Round, circular_segments=32)


def walec(r, h, r2=None, seg=64):
    return m3.Manifold.cylinder(h, r, r if r2 is None else r2, seg)


def pryzmat_fazka(a, r, h, faz, dol=True, gora=True):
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
    # tekst jako CrossSection: wysokość liter = wys, długość ≤ maxl, środek w (0,0)
    global _font
    if _font is None: _font = TTFont(FONT)
    gs, cmap, hmtx = _font.getGlyphSet(), _font.getBestCmap(), _font['hmtx']
    kontury, x = [], 0.0
    for ch in tekst:
        g = cmap[ord(ch)]
        pen = _Pen(gs); gs[g].draw(pen)
        kontury += [[(px + x, py) for px, py in k] for k in pen.kontury]
        x += hmtx[g][0] + 80
    cs = m3.CrossSection(kontury, m3.FillRule.NonZero)
    b = cs.bounds()
    sk = min(wys / (b[3] - b[1]), maxl / (b[2] - b[0]))
    return cs.translate([-(b[0] + b[2]) / 2, -(b[1] + b[3]) / 2]).scale([sk, sk])


def oznaczenia(sym):
    # symbol na środku, „−” przy zakrętce (z ≈ 0), „+” przy wypustce (z ≈ H); oś x przekroju = oś baterii
    kreska = m3.CrossSection.square([ZNAK, 1.3], True)
    return (napis(sym, NAPIS_H, NAPIS_MAXL).translate([H / 2, 0])
            + (kreska + kreska.rotate(90)).translate([H - 6.5, 0])
            + kreska.translate([6.5, 0]))


def na_scianke(cs, gl):
    # przekrój → bryła wchodząca w ściankę +x na głębokość gl (oś x przekroju → oś baterii z; widok z +x: z w prawo, −y w górę)
    return cs.extrude(gl + 0.01).transform([[0, 0, 1, S / 2 - gl], [0, -1, 0, 0], [1, 0, 0, 0]])


def bryla():
    # z = 0 (koniec −, otwarty) … H (czoło +), wypustka do H + WYP_H; okrągła komora
    k = pryzmat_fazka(S, R, H, FAZ, dol=False, gora=True)
    k += walec(WYP_D / 2, WYP_H + 0.01, seg=48).translate([0, 0, H - 0.01])
    k -= walec(KOM_D / 2, H - DNO + 0.01).translate([0, 0, -0.01])
    k -= walec(OTW / 2, 10, seg=32).translate([0, 0, H - 8])
    return k


def korpus(sym, plaski=False):
    k = bryla()
    lit = na_scianke(oznaczenia(sym), NAPIS_GL)
    if not plaski:
        return k - lit, None
    return k - lit, lit ^ k            # korpus z wnęką + wkładka równo z powierzchnią


def zakretka():
    z = pryzmat_fazka(S, R, ZAK_T, FAZ * 0.8, dol=True, gora=False)
    r = KOM_D / 2 - LUZ
    z += walec(r, ZAK_WTYK - 0.4 + 0.01).translate([0, 0, ZAK_T - 0.01])
    z += walec(r, 0.4, r - 0.3).translate([0, 0, ZAK_T + ZAK_WTYK - 0.4])
    z -= walec(r - 1.2, ZAK_WTYK + 0.01).translate([0, 0, ZAK_T + 0.01])      # wtyk pusty: miejsce na węzeł
    z -= walec(OTW / 2, ZAK_T + 1, seg=32).translate([0, 0, -0.5])
    return z


def zapisz(obj, plik, dz=None):
    import trimesh
    me = obj.to_mesh(); v = np.asarray(me.vert_properties)[:, :3]; f = np.asarray(me.tri_verts)
    if dz is None: dz = v[:, 2].min()
    trimesh.Trimesh(v - [0, 0, dz], f, process=False).export(plik)


def raport(n, m):
    bb = m.bounding_box()
    print(f'{n:24s} {bb[3]-bb[0]:5.1f} × {bb[4]-bb[1]:5.1f} × {bb[5]-bb[2]:5.1f} mm  {m.volume()/1000:5.3f} cm³  genus {m.genus()}  ok={m.status() == m3.Error.NoError}')


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stl', 'baterie')
    os.makedirs(out, exist_ok=True)
    for f in os.listdir(out):
        if f.startswith('bateria_') and f.endswith('.stl'): os.remove(os.path.join(out, f))
    zk = zakretka(); raport('zakretka', zk); zapisz(zk, os.path.join(out, 'bateria_zakretka.stl'))
    for s in SYMBOLE:
        n = s.lower()
        k, _ = korpus(s); k = k.transform(LEZ); raport(s + ' (wklęsły)', k); zapisz(k, os.path.join(out, f'bateria_{n}.stl'))
        k, w = korpus(s, True); k, w = k.transform(LEZ), w.transform(LEZ)
        dz = k.bounding_box()[2]
        raport(s + ' korpus + napis', k); raport('   napis', w)
        zapisz(k, os.path.join(out, f'bateria_{n}_korpus.stl'), dz); zapisz(w, os.path.join(out, f'bateria_{n}_napis.stl'), dz)
        print('   kolizja korpus/napis:', round((k ^ w).volume(), 4), 'mm³, wierzch napisu = wierzch korpusu:', round(w.bounding_box()[5] - k.bounding_box()[5], 3))
    k, _ = korpus('PR')
    print('kolizja zakrętki z korpusem:', round((k ^ zk.rotate([180, 0, 0])).volume(), 3), 'mm³ | długość po złożeniu:', round(H + WYP_H + ZAK_T, 2),
          'mm | komora Ø', KOM_D, '× ok.', round(H - DNO - ZAK_WTYK, 1), 'mm wolnego')
