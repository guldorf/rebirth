# REBIRTH — trzy próbki ślizgu segmentu wieży z garbem cofniętym o 2, 3 i 4 mm (autor 2027-01-01: rolka mikroprzełącznika za bardzo
# wystaje, garb nie przechodzi i segmentu nie da się podnieść). Po 3 w jednym pliku, osobno lewe (slizg_L) i prawe (slizg_P), na każdej wgłębiony numer = cofnięcie w mm.
# Po wyborze wpisać cofnięcie do wieza.py (slizg) dla wszystkich 9 ślizgów i usunąć próbki. Uruchom: python cad/slizg_proby.py
import os, io, contextlib
import numpy as np, manifold3d as m3, trimesh
with contextlib.redirect_stdout(io.StringIO()): import test_prowadnicy_rysunek as T
W = T.W; from bateria import napis
from render3d import render
from PIL import Image, ImageDraw, ImageFont
TU = os.path.dirname(os.path.abspath(__file__)); V = lambda a, b: (a ^ b).volume()

def proba(c, st=-1):
    nr = napis(str(c), 6.0, 8.0); nr = nr if isinstance(nr, m3.CrossSection) else m3.CrossSection(nr, m3.FillRule.EvenOdd)
    b = nr.bounds(); return W.slizg_druk('L' if st < 0 else 'P', c) - nr.translate((-1.5 * st - (b[0] + b[2]) / 2, 8.0 - (b[1] + b[3]) / 2)).extrude(2).translate([0, 0, W.SL_G0 + W.SL_T - 0.5])

if __name__ == '__main__':
    w = lambda m, g=0: m.translate([0, W.SEG_V_DOL + g, 0]); k, r, _ = T.mikro(); kr = np.linspace(0, W.SKOK, 32)
    for c in (0, 2, 3, 4):
        s = proba(c) if c else W.slizg_druk('L'); rc = r.translate([c, 0, 0])
        print(f'cofnięty {c}: części {len(s.decompose())}, / szyjka {V(s, W.segment()):.3f}, / ścianka w ruchu {max(V(w(s, d), T.SCI) for d in kr):.3f}, / obudowa mikro {max(V(w(s, d), k) for d in kr):.3f}',
              f'| garb sięga {-s.bounding_box()[0] if c < 3 else W.GARB[4] - c:.1f}, rolka cofnięta o {c}: najmocniej wciśnięta {max(V(w(s, d), rc) for d in kr):.1f} mm³, w górze {V(w(s, W.SKOK), rc):.2f}, na dole {V(w(s), rc):.2f}')
    for st, L in ((-1, 'L'), (1, 'P')):
        cz = [proba(c, st).translate([18.0 * i, -20, -W.SL_G0]) for i, c in enumerate((2, 3, 4))]; m = sum(cz, m3.Manifold())
        me = m.to_mesh(); t = trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False)
        f = os.path.join(TU, 'stl', 'wieza', f'slizg_{L}_proby_2_3_4.stl'); t.export(f); t = trimesh.load(f); print('plik', L, t.is_watertight, t.bounds.round(2).tolist(), 'części', len(m.decompose()))
    # prawy = lustrzane odbicie lewego (poza numerem); w druku ściany 3 i 5 mają slizg_P, reszta slizg_L
    for c in (2, 3, 4): print(f'prawy {c}: / szyjka {V(proba(c, 1), W.segment()):.3f}, różnica od odbicia lewego (tylko nacięcia) {abs(W.slizg(1, c).volume() - V(W.slizg(1, c), W.slizg(-1, c).mirror([1, 0, 0]))):.3f}')
    F = lambda n, b=1: ImageFont.truetype('arialbd.ttf' if b else 'arial.ttf', n); I = Image.new('RGB', (1500, 1290), '#f6f2e9'); d = ImageDraw.Draw(I); INK = '#282218'
    d.text((20, 16), 'Nowe ślizgi: dłuższe, z otworem na wylot', font=F(36), fill=INK); d.text((20, 62), 'Numer = o ile milimetrów garb jest cofnięty. Widok od środka wieży. Cienkie paski zasłaniają szczelinę w ściance.', font=F(23, 0), fill=INK)
    sk = 7.6; H = 660; yv = lambda v: 110 + H / 2 - (v - 20) * sk                  # widok prosto z góry: v → y obrazu
    for j, (st, n) in enumerate(((-1, 'lewy'), (1, 'prawy'))):
        for i, c in enumerate((2, 3, 4)):
            x = 20 + 245 * i + 740 * j; I.paste(render([(proba(c, st).translate([0, -20, -4]), '#ef8f2c')], 0, 89.9, 235, sk, (0, 0, 0), H, tlo=(236, 230, 216)), (x, 110)); d.text((x, 110 + H + 8), f'{n}, garb {c}', font=F(26), fill=INK)
    def ciecie(x, i):
        y = yv(W.PAS_CIECIE[i]); d.line([(x + 78, y), (x + 157, y)], fill='#d02020', width=4); d.text((x + 163, y - 14), str(i), font=F(24), fill='#d02020')
    for i in range(3): ciecie(20 + 245 * i, 0); ciecie(20 + 245 * i, 8); ciecie(760 + 245 * i, 5)
    y = 840; d.text((20, y), 'Dolny pasek skróć nożyczkami tylko na trzech ścianach, przy nacięciu (czerwona linia):', font=F(26), fill=INK)
    for k, s in enumerate(('0 (lewy): ściana z oknem bębna, niżej jest nakrętka śrubokręta', '8 (lewy): ściana z korbą', '5 (prawy): ściana naprzeciwko okna bębna, niżej jest kołnierz śrubokręta', 'Na pozostałych sześciu ścianach paski zostają całe.')): d.text((40, y + 42 + 36 * k), s, font=F(24, 0), fill=INK)
    sz = W.slizg_druk('L', 2)
    for k, (cz, t_) in enumerate((([(sz, '#ef8f2c')], 'Od strony segmentu: otwór na wylot'), ([(sz, '#ef8f2c'), (W.segment(), '#2c2c2e')], 'Złożone: szyjka w otworze, klej od tyłu'))):
        q = [(m.translate([0, -20, -4]).rotate([0, 0, 90]), f) for m, f in cz]; q = q if k else [(m.rotate([180, 0, 0]), f) for m, f in q]
        I.paste(render(q, 20, 50, 715, 8.6, (0, 0, 0), 190, tlo=(236, 230, 216)), (20 + 740 * k, 1045)); d.text((20 + 740 * k, 1242), t_, font=F(24), fill=INK)
    I.save(os.path.join(TU, 'podglad', 'slizg_proby.png'))
