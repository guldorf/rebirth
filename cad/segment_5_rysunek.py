# REBIRTH — rysunek: przewody slotów przez zawias 1|5 i kanał w segmencie 5 (autor 2026-12-24). Wynik: cad/podglad/segment_5_przewody.png
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import manifold3d as m3
from PIL import Image, ImageDraw, ImageFont
import segment_5 as G, klapka_slotow as K
from render3d import render
f = lambda n, b='bd': ImageFont.truetype(rf'C:\Windows\Fonts\arial{b}.ttf', n)
im = Image.new('RGB', (1700, 1600), (246, 242, 233)); d = ImageDraw.Draw(im); INK, SEG5, SEG1, BI, PK = '#2a241c', '#a98f63', '#c4ad82', '#f4efe2', '#d98e3a'
KOL = ('#e53935', '#fb8c00', '#c9a200', '#43a047', '#1e88e5', '#8e44ad', '#795548')
tx = lambda x, y, s, n=24, k=INK, a='lm', b='bd': d.text((x, y), s, font=f(n, b), fill=k, anchor=a)
(b, s, w), (pb, pw) = G.segment5(); b1, s1 = K.segment1_zewn(); w1 = K.segment1_wewn(); W = G.W
def przewody(kat):
    """14 przewodów Ø1,2 (2 warstwy po 7) jako rurki: segment 1 → zawias → kanał → wylot"""
    out = []; kul = lambda p: m3.Manifold.sphere(0.6, 12).translate(p)
    for k in range(14):
        q, wa = (k % 7 - 3) * 1.4, (k // 7) * 1.25 - 0.62; z = 2.95 + wa
        p1 = [(W + 60.0, 281.0 + q, 2.5 + wa), (W + 16.0 + q, 281.0 + q, 2.5 + wa), (W + 16.0 + q, G.YC + q, 2.5 + wa), (W + 4.5, G.YC + q, 2.8 + wa)]
        o = lambda p: tuple(G.obrot1(m3.Manifold.cube([.002] * 3, True).translate(p), kat).bounding_box()[i] + .001 for i in range(3))
        pts = [o(p) for p in p1] + [(W, G.YC + q, 3.0 + (wa if kat == 0 else wa * 0.9)), (96.0, G.YC + q, z), (72.0 + 0.35 * q, G.YC + q, z), (47.0 + 0.4 * q, 268.0 + q, z), (41.0 - 0.3 * q, 268.0 + q, z), (37.0, 268.0 + q, 9.0), (30.0, 268.0 + q, 14.0)]
        out.append((sum((m3.Manifold.batch_hull([kul(a), kul(c)]) for a, c in zip(pts[:-1], pts[1:])), m3.Manifold()), KOL[k % 7]))
    return out
WYT = m3.Manifold.cube([160, 90, 60]).translate([15, 218, -10])
def scena(kat, pokr):
    g = lambda m: G.obrot1(m.translate([W, 0, 0]), kat)
    c = [(b, SEG5), (s, BI), (w, BI), (g(b1), SEG1), (g(s1), BI), (g(w1), SEG1)] + ([(pb.translate([0, 0, 0.02]), PK), (pw.translate([0, 0, 0.02]), PK)] if pokr else [])
    return [(m ^ WYT, k) for m, k in c] + [(m ^ WYT, k) for m, k in przewody(kat)]
sr = (92, 262, 3)
tx(30, 34, 'Przewody ze slotów: przez zawias i środkiem segmentu 5', 38)
tx(30, 88, '1. Kanał otwarty: tak układasz 14 przewodów'); im.paste(render(scena(0, False), 0, 52, 830, 8.6 * 0.62, sr, 400), (20, 125))
tx(870, 88, '2. Z pokrywką (pomarańczowa tylko na rysunku)'); im.paste(render(scena(0, True), 0, 52, 830, 8.6 * 0.62, sr, 400), (860, 125))
# przekroje przez okno zawiasu (y = 291,5)
def przekroj(ox, oy, S, kat):
    obr = lambda m: m.rotate([90, 0, 0])                      # x, z → płaszczyzna cięcia
    def rys(m, kol):
        cs = m.translate([0, -G.YC, 0]).rotate([90, 0, 0]).slice(0.0)
        for p in cs.to_polygons():
            if len(p) > 2: d.polygon([(ox + (q[0] - W) * S, oy + q[1] * S) for q in p], fill=kol)
    okno = m3.Manifold.cube([78, 10, 90]).translate([60, G.YC - 5, -10]); g = lambda m: G.obrot1(m.translate([W, 0, 0]), kat)
    z1 = m3.Manifold.cube([34, 10, 40]).translate([0, G.YC - 5, -5])
    rys((b + s + w) ^ okno, SEG5); rys((pb + pw) ^ okno, PK); rys(g((b1 + s1) ^ z1), '#b79c6c'); rys(g(w1 ^ z1), SEG1); rys(G.wiazka(kat, 2.5, 8.4) ^ m3.Manifold.cube([200, 20, 100]).translate([60, G.YC - 10, -20]), '#e53935')
    d.ellipse((ox - 4, oy - 3 * S - 4, ox + 4, oy - 3 * S + 4), fill=INK)
tx(30, 575, '3. Przekrój przez zawias, gra rozłożona'); przekroj(560, 840, 13, 0)
d.line([(30, 842), (1005, 842)], fill='#8a8172', width=3); tx(35, 864, 'stół', 20, '#6d6656', 'lm', '')
tx(130, 735, 'segment 5', 24, INK); tx(800, 640, 'segment 1', 24, INK, 'mm'); tx(330, 735, 'pokrywka', 22, '#a8641c'); tx(130, 890, 'Przewody (czerwone) idą przez oś zawiasu (kropka), ponad 1 mm nad stołem.', 22, '#c62828')
tx(1080, 575, '4. Pudełko złożone (60°)'); przekroj(1330, 1010, 10.5, 60)
tx(1075, 1045, 'Od zewnątrz widać najwyżej skrawek przewodów.', 21, INK, 'lm', '')
y0 = 1110; tx(30, y0, 'Jak złożyć', 30)
for i, t in enumerate(('1. Połącz segmenty 1 i 5 filamentem 1,75. W tym zawiasie filament ma ok. 280 mm, bo kończy się przed oknem.',
                       '2. Przełóż 14 przewodów z segmentu 1 przez okno zawiasu, po 7 obok siebie w dwóch warstwach.',
                       '3. Ułóż je w kanale segmentu 5 i wyprowadź otworem za płytą z trybami do ESP i płytki z rezystorami.',
                       '4. Złóż i rozłóż zawias kilka razy. Przewody mają leżeć luźno, zostaw im 3–4 mm zapasu.',
                       '5. Sprawdź sloty w testerze, dopiero potem włóż pokrywkę i złap ją 3–4 kroplami kleju.',
                       '6. Na końcu bok schowka i pleksa: stają na pokrywce. Pleksy nie trzeba ciąć.')): tx(40, y0 + 52 + 46 * i, t, 25, INK, 'lm', '')
tx(40, y0 + 52 + 46 * 6 + 14, 'Przewody najwyżej Ø1,4 mm razem z izolacją, miękkie (silikon), najlepiej czarne.', 25)
im.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'podglad', 'segment_5_przewody.png')); print('ok')
