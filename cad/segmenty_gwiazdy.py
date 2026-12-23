# REBIRTH — 9 segmentów wieży z gwiazdozbiorami do druku dwiema dyszami (autor 2026-12-23):
#   czarne tło i reszta segmentu = dysza 0,4; złote gwiazdy i linie = dysza 0,2, wpuszczone w lico na 0,6 mm (lico zupełnie gładkie).
# Kształt segmentu z cad/wieza.py (37 × 40 × 1,5 + szyjka), wzór z cad/segmenty_wzor.json (node rekwizyty/generuj_gwiazdozbiory.js) —
# te same liczby co znaczniki AR, więc telefon rozpoznaje dokładnie to, co wydrukowane.
# Pliki: cad/stl/segmenty_gwiazdy/ — segment_<n>_czarny + segment_<n>_zloty (razem 1 obiekt, licem do stołu, bez podpór)
#   oraz komplet_czarny + komplet_zloty (9 sztuk na jednym stole). Z tyłu wgłębiony numer 1–9 (w wieży niewidoczny).
# Uruchom: python cad/segmenty_gwiazdy.py [katalog na obrazy znaczników]
import os, sys, json
import numpy as np, manifold3d as m3, trimesh
from PIL import Image, ImageDraw
import wieza as W
from bateria import napis

TU = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(TU, 'stl', 'segmenty_gwiazdy'); os.makedirs(OUT, exist_ok=True)
GL = 0.6                                             # głębokość złotego wzoru
DANE = json.load(open(os.path.join(TU, 'segmenty_wzor.json'), encoding='utf-8')); SZER = DANE['szer']
CS = m3.CrossSection


def zloto_2d(s):
    """wzór w układzie segmentu (u, v). Oś u rośnie w LEWO, patrząc z zewnątrz — stąd u = 18,5 − x; v = 40 − y"""
    P = lambda x, y: (W.SEG_W / 2 - x, W.SEG_H - y)
    kolo = lambda x, y, r: CS.circle(r, 48).translate(P(x, y))
    cz = [kolo(*g) for g in s['gwiazdy'] + s['tlo']]
    for a, b, c, d in s['linie']:
        cz.append(CS.batch_hull([kolo(a, b, SZER / 2), kolo(c, d, SZER / 2)]))
    return CS.batch_boolean(cz, m3.OpType.Add)


def para(s):
    z2 = zloto_2d(s); z = z2.extrude(GL)
    nr = napis(str(s['n']), 6.0, 8.0)                # z tyłu, w rogu — tam, gdzie nie ma szyjki ani ślizgu
    nr = nr if isinstance(nr, CS) else CS(nr, m3.FillRule.EvenOdd)
    b = nr.bounds(); nr = nr.translate((-13.5 - (b[0] + b[2]) / 2, 6.0 - (b[1] + b[3]) / 2))
    cialo = W.segment() - nr.extrude(1.0).translate([0, 0, W.SEG_T - 0.4])
    return cialo - z, z, z2, cialo


def stl(m, nazwa, dx=0, dy=0):
    me = m.translate([dx, dy, 0]).to_mesh()
    t = trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False)
    t.export(os.path.join(OUT, nazwa)); return t


def obraz(s, px=15):
    """wzór z zewnątrz jako obraz 555 × 600 px (15 px/mm), rysowany wprost z danych — do znacznika AR"""
    k = px * 4; im = Image.new('RGB', (37 * k, 40 * k), '#121212'); d = ImageDraw.Draw(im); Z = '#d8a63a'
    for a, b, c, e in s['linie']: d.line([(a * k, b * k), (c * k, e * k)], fill=Z, width=round(SZER * k))
    for x, y, r in s['gwiazdy'] + s['tlo']: d.ellipse([(x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k], fill=Z)
    return im.resize((37 * px, 40 * px), Image.LANCZOS)


def lico(m, px=15):
    """lico (przekrój z = 0,3) widziane OD SPODU, czyli tak, jak gracz widzi segment w wieży"""
    im = Image.new('L', (37 * px * 2, 40 * px * 2), 0); d = ImageDraw.Draw(im); T = lambda p: [((W.SEG_W / 2 - x) * 2 * px, (W.SEG_H - y) * 2 * px) for x, y in p]
    pl = m.slice(0.3).to_polygons(); pole = lambda p: 0.5 * float(np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]))
    for p in sorted(map(np.asarray, pl), key=lambda p: -abs(pole(p))): d.polygon(T(p), fill=255 if pole(p) > 0 else 0)
    return im.resize((37 * px, 40 * px), Image.LANCZOS)


if __name__ == '__main__':
    kc, kz, obr = [], [], []
    for i, s in enumerate(DANE['segmenty']):
        c, z, z2, cialo = para(s); n = s['n']
        tc, tz = stl(c, f'segment_{n}_czarny.stl'), stl(z, f'segment_{n}_zloty.stl')
        cz2 = CS.square((W.SEG_W, W.SEG_H)).translate((-W.SEG_W / 2, 0)) - z2
        otw = lambda q, d: (q - q.offset(-d / 2, m3.JoinType.Round, circular_segments=32).offset(d / 2 + 0.01, m3.JoinType.Round, circular_segments=32)).area()
        im = obraz(s); a, b = np.asarray(im)[:, :, 0] > 120, np.asarray(lico(z)) > 128
        print(f"{n} {s['nazwa']:10s} szczelne {tc.is_watertight and tz.is_watertight}  nachodzenie {(c ^ z).volume():.4f}  razem − segment {(c.volume() + z.volume() - cialo.volume()):.4f}  "
              f"złoto za wąskie dla 0,2: {otw(z2, 0.22):.3f} mm²  czarne za wąskie dla 0,4: {otw(cz2, 0.42):.2f} mm²  lico różni się od wzoru: {100 * (a != b).mean():.2f} %")
        x, y = (1 - i % 3) * 42.0, (1 - i // 3) * 45.0
        kc.append(c.translate([x, y, 0])); kz.append(z.translate([x, y, 0])); obr.append(im)
        if len(sys.argv) > 1: im.save(os.path.join(sys.argv[1], f'n{n}.png'))
    for k, n in ((kc, 'komplet_czarny.stl'), (kz, 'komplet_zloty.stl')):
        m = m3.Manifold.batch_boolean(k, m3.OpType.Add); t = stl(m, n); print(n, t.extents.round(1), 'szczelny', t.is_watertight, 'z min', t.bounds[0][2])
    ark = Image.new('RGB', (3 * 575 + 20, 3 * 620 + 20), '#8a6b45')
    for i, im in enumerate(obr): ark.paste(im, (20 + (i % 3) * 575, 20 + (i // 3) * 620))
    ark.resize((ark.width // 2, ark.height // 2), Image.LANCZOS).save(os.path.join(TU, 'podglad', 'segmenty_gwiazdy.png'))
