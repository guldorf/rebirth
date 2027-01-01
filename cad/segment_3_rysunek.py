# REBIRTH — segment 3: gniazda 4 tabliczek fal i soczewki w pasie przed niebem (autor 2026-12-24). Uruchom: python cad/segment_3_rysunek.py
import io, contextlib, os
with contextlib.redirect_stdout(io.StringIO()):
    import numpy as np, manifold3d as m3, segment_2cz as S2, fale as F
from render3d import render
from PIL import Image, ImageDraw, ImageFont
TU = os.path.dirname(os.path.abspath(__file__)); INK = (40, 34, 24); fo = lambda n, b=0: ImageFont.truetype('arialbd.ttf' if b else 'arial.ttf', n)
od = lambda m: m.mirror([0, 0, 1]).translate([0, 0, S2.T]).mirror([1, 0, 0]).translate([S2.W, 0, 0])      # pliki wierzchu są obrócone blatem do stołu
st = lambda n: S2.wczytaj(os.path.join(S2.OUT, f'segment_3_{n}.stl'))
tb = (st('zewn_baza'), None, st('zewn_bialy')); wb = (od(st('wewn_zlote')), od(st('wewn_biale'))); D, B = '#b9a06a', '#fbfaf5'; KOL = ['#d23a2c', '#e8b21e', '#2f9e4f', '#6a3fb5']; z = S2.DNO + .11
seg = [(tb[0], D), (tb[2], B), (wb[0], D), (wb[1], B)]
fale = [(S2._tab().extrude(4).translate([x, y, z]), c) for (x, y), c in zip(S2.S3_TAB, KOL)] + [(S2.soczewka_na_miejscu().extrude(4.5).translate([0, 0, S2.DNO - .39]), '#58b7e6')]
s60, c60 = np.sin(np.radians(41.9)), np.cos(np.radians(41.9))
klapa = m3.Manifold.cube([104, 296, 4]).rotate([0, -41.9, 0]).translate([68.3, 2, 6])
im = Image.new('RGB', (1800, 1180), (246, 242, 233)); d = ImageDraw.Draw(im)
im.paste(render(seg + fale + [(klapa, '#22305c')], -60, 38, 1180, 3.3, (60, 150, 20), 640), (0, 50))
im.paste(render(seg + [fale[0], fale[1]], -60, 50, 600, 6.6, (40, 75, 5), 640), (1190, 50))
d.text((20, 12), 'Segment 3: tabliczki fal i soczewka leżą przed obrazem nieba', font=fo(28, 1), fill=INK); d.text((1190, 14), 'zbliżenie: gniazda i dołek na palec', font=fo(24, 1), fill=INK)
K = 9.0; X0, Z0 = 60, 940; y = S2.S3_TAB[0][1]
def ciecie(m, c, y0=y):
    q = m.translate([0, -y0, 0]).rotate([90, 0, 0]).slice(0); M = Image.new('L', im.size, 0); e = ImageDraw.Draw(M)
    P2 = [np.asarray(p) for p in q.to_polygons()]
    for p in sorted(P2, key=lambda p: -np.ptp(p[:, 0]) * np.ptp(p[:, 1])):
        a = np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]); e.polygon([(X0 + u * K, Z0 + v * K) for u, v in p], fill=255 if a > 0 else 0)
    im.paste(c, (0, 0), M)
d.text((20, 712), 'Przekrój w poprzek segmentu przez gniazdo tabliczki', font=fo(26, 1), fill=INK)
for m, c in [(tb[0], '#94805c'), (tb[2], '#d8d2c2'), (wb[1], '#d8d2c2'), (wb[0], D)] + fale + [(klapa ^ m3.Manifold.cube([200, 400, 15]).translate([0, -10, 0]), '#22305c')]: ciecie(m, c)
P = lambda x, v: (X0 + x * K, Z0 - v * K)
def opis(t, xy, cel): d.line([(xy[0] + 6, xy[1] - 4), cel], fill=INK, width=2); d.ellipse([cel[0] - 5, cel[1] - 5, cel[0] + 5, cel[1] + 5], fill=INK); d.text(xy, t, font=fo(22), fill=INK)
opis('tabliczka 4 mm, 0,3 mm pod blatem', (60, 1010), P(29, z + 2)); opis('ścianka gniazda = sprężynka (ugina się o ok. 0,25 mm)', (330, 1060), P(51.7, 3)); opis('szczelina 0,8 mm', (640, 1110), P(47.8, 2.6))
opis('klapa z niebem', (760, 790), P(76, 13)); d.text((1040, 900), '• wciśnij tabliczkę z góry, garb na ściance ją przytrzyma\n• wyjmowanie: palec w dołek obok tabliczki\n• w zamkniętym pudełku nic ich nie przykrywa,\n   trzymają je tylko sprężynki', font=fo(24), fill=INK, spacing=12)
im.save(os.path.join(TU, 'podglad', 'segment_3_gniazda.png')); print('cad/podglad/segment_3_gniazda.png')
