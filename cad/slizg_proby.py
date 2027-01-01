# REBIRTH — trzy próbki ślizgu segmentu wieży z garbem cofniętym o 2, 3 i 4 mm (autor 2027-01-01: rolka mikroprzełącznika za bardzo
# wystaje, garb nie przechodzi i segmentu nie da się podnieść). Wszystkie 3 w jednym pliku, na każdej wgłębiony numer = cofnięcie w mm.
# Po wyborze wpisać cofnięcie do wieza.py (slizg) dla wszystkich 9 ślizgów i usunąć próbki. Uruchom: python cad/slizg_proby.py
import os, io, contextlib
import numpy as np, manifold3d as m3, trimesh
with contextlib.redirect_stdout(io.StringIO()): import test_prowadnicy_rysunek as T
W = T.W; from bateria import napis
from render3d import render
from PIL import Image, ImageDraw, ImageFont
TU = os.path.dirname(os.path.abspath(__file__)); V = lambda a, b: (a ^ b).volume()

def proba(c):
    nr = napis(str(c), 6.0, 8.0); nr = nr if isinstance(nr, m3.CrossSection) else m3.CrossSection(nr, m3.FillRule.EvenOdd)
    b = nr.bounds(); return W.slizg(-1, c) - nr.translate((1.5 - (b[0] + b[2]) / 2, 8.0 - (b[1] + b[3]) / 2)).extrude(2).translate([0, 0, W.SL_G0 + W.SL_T - 0.5])

if __name__ == '__main__':
    w = lambda m, g=0: m.translate([0, W.SEG_V_DOL + g, 0]); k, r, _ = T.mikro(); kr = np.linspace(0, W.SKOK, 32)
    print('ślizg bez cofnięcia jak w pliku:', round(W.slizg(-1).volume() - trimesh.load(os.path.join(TU, 'stl', 'wieza', 'slizg_L.stl')).volume, 2))
    for c in (0, 2, 3, 4):
        s = proba(c) if c else W.slizg(-1); rc = r.translate([c, 0, 0])
        print(f'cofnięty {c}: części {len(s.decompose())}, / szyjka {V(s, W.segment()):.3f}, / ścianka w ruchu {max(V(w(s, d), T.SCI) for d in kr):.3f}, / obudowa mikro {max(V(w(s, d), k) for d in kr):.3f}',
              f'| garb sięga {-s.bounding_box()[0] if c < 3 else W.GARB[4] - c:.1f}, rolka cofnięta o {c}: najmocniej wciśnięta {max(V(w(s, d), rc) for d in kr):.1f} mm³, w górze {V(w(s, W.SKOK), rc):.2f}, na dole {V(w(s), rc):.2f}')
    cz = [proba(c).translate([18.0 * i, -20, -W.SL_G0]) for i, c in enumerate((2, 3, 4))]; m = sum(cz, m3.Manifold())
    me = m.to_mesh(); t = trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False)
    f = os.path.join(TU, 'stl', 'wieza', 'slizg_L_proby_2_3_4.stl'); t.export(f); t = trimesh.load(f); print('plik', t.is_watertight, t.bounds.round(2).tolist(), 'części', len(m.decompose()))
    F = lambda n, b=1: ImageFont.truetype('arialbd.ttf' if b else 'arial.ttf', n); I = Image.new('RGB', (1400, 860), '#f6f2e9'); d = ImageDraw.Draw(I); INK = '#282218'
    d.text((20, 16), 'Próbki ślizgu: garb cofnięty o 2, 3 i 4 mm', font=F(36), fill=INK); d.text((20, 62), 'Numer na ślizgu mówi, o ile milimetrów garb jest cofnięty. Dziś: wersja z katalogu.', font=F(23, 0), fill=INK)
    for i, c in enumerate((0, 2, 3, 4)):
        s = proba(c) if c else W.slizg(-1); I.paste(render([(s.translate([0, -20, -4]), '#ef8f2c')], 0, 62, 330, 15, (-1.5, 0, 0), 640, tlo=(236, 230, 216)), (20 + 345 * i, 110))
        d.text((20 + 345 * i, 765), 'Dziś' if not c else f'Cofnięty o {c} mm', font=F(28), fill=INK); d.text((20 + 345 * i, 803), f'garb sięga {W.GARB[4] - c:.1f} mm od środka'.replace('.', ','), font=F(21, 0), fill=INK)
    I.save(os.path.join(TU, 'podglad', 'slizg_proby.png'))
