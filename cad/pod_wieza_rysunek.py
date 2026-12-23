# REBIRTH — rysunek: gdzie leżą 4 tabliczki fal i soczewka (gniazda w wierzchu segmentu 2, pod leżącą wieżą). Uruchom: python cad/pod_wieza_rysunek.py
import io, contextlib, os
with contextlib.redirect_stdout(io.StringIO()):
    import manifold3d as m3, wieza as W, segment_2cz as S2, szesciokat_tyl as H, fale as F
from render3d import render
from PIL import Image, ImageDraw, ImageFont
s2 = S2.segment(2); tb, wb = s2[2], s2[3]; D, B = '#7d6a4a', '#fbfaf5'
seg = [(tb[0], D), (tb[2], B), (wb[0], D), (wb[1], B)]
KOL = ['#d23a2c', '#e8b21e', '#2f9e4f', '#6a3fb5']; z = S2.DNO + .11
rz = [(H.pudlo(-15, 15, -15, 15, 0, 4).translate([x, y, z]), c) for (x, y), c in zip(S2.S2_TAB, KOL)] + [(F.do_cs(F.soczewka_2d()).extrude(4.5).translate([*S2.S2_SOCZ, S2.DNO - .39]), '#58b7e6')]
b, s, g = H.kolory(H.szesciokat()); wie = H.z_wiezy(W.pryzma(W.dziesieciokat(W.AP), 0, W.KORP + W.DACH) - W.pryzma(W.dziesieciokat(W.AP - 3), 3, W.KORP))
hexo = lambda a: [(H.na_segment(m, a), c) for m, c in ((b, '#d0a653'), (s, B), (g, B))]; wieza = lambda a: [(H.na_segment(wie, a), '#e9e2d0')]
fo = lambda n, r: ImageFont.truetype(n, r); INK = (40, 34, 24); im = Image.new('RGB', (1800, 1220), (246, 242, 233)); d = ImageDraw.Draw(im)
im.paste(render(seg + rz + hexo(90) + wieza(90), 35, 30, 880, 1.75, (50, 190, 75), 620), (10, 60))
im.paste(render(seg + rz + hexo(0) + wieza(0), 35, 30, 880, 1.4, (50, 260, 110), 620), (910, 60))
d.text((20, 16), '1. Pudełko zamknięte: wieża LEŻY na segmencie 2', font=fo('arialbd.ttf', 28), fill=INK); d.text((920, 16), '2. Gracze stawiają wieżę: gniazda się odsłaniają', font=fo('arialbd.ttf', 28), fill=INK)
# przekrój w poprzek przez dwa gniazda (y = 97,5), pudełko zamknięte
d.text((20, 700), '3. Przekrój zamkniętego pudełka przez dwa gniazda (skala jak w modelu)', font=fo('arialbd.ttf', 28), fill=INK)
y = S2.S2_TAB[0][1]; K = 9.0; X0, Z0 = 450, 1150
def ciecie(m, c):
    q = m.translate([0, -y, 0]).rotate([90, 0, 0]).slice(0)      # po obrocie: x, z
    M = Image.new('L', im.size, 0); e = ImageDraw.Draw(M)
    for p in sorted(q.to_polygons(), key=lambda p: -abs(sum(a[0] * b_[1] - b_[0] * a[1] for a, b_ in zip(p, list(p[1:]) + [p[0]])))):
        ar = sum(a[0] * b_[1] - b_[0] * a[1] for a, b_ in zip(p, list(p[1:]) + [p[0]])); e.polygon([(X0 + a[0] * K, Z0 + a[1] * K) for a in p], fill=255 if ar > 0 else 0)
    im.paste(c, (0, 0), M)
gora = m3.Manifold.cube([400, 400, 46]).translate([-150, 0, -5])
for m, c in [(H.na_segment(wie, 90) ^ gora, '#b9ad91'), (tb[0], D), (tb[2], '#d8d2c2'), (wb[0], '#94805c'), (wb[1], '#d8d2c2')] + rz: ciecie(m, c)
f = fo('arial.ttf', 23)
def opis(t, xy, cel):
    d.line([xy, cel], fill=INK, width=2); d.ellipse([cel[0] - 5, cel[1] - 5, cel[0] + 5, cel[1] + 5], fill=INK); lewo = xy[0] < 900; d.text((xy[0] + (-8 if lewo else 8), xy[1]), t, font=f, fill=INK, anchor='rm' if lewo else 'lm')
P = lambda x, z_: (X0 + x * K, Z0 - z_ * K)
opis('tabliczka fali', (330, 1030), P(24, z + 2)); opis('tabliczka fali', (1420, 990), P(76, z + 2))
opis('ściana leżącej wieży\n(przykrywa gniazda)', (330, 880), P(37.6, S2.T + 1.6)); opis('segment 2', (1420, 1100), P(94, 2))
d.text((X0 + 50 * K, 850), 'środek wieży (tu nic nie ma z falami)', font=fo('ariali.ttf', 26), fill=(120, 105, 80), anchor='mm')
im.save(os.path.join(H.TU, 'podglad', 'pod_wieza.png')); print('cad/podglad/pod_wieza.png', S2.T, S2.DNO)
