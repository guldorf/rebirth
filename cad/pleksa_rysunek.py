# REBIRTH — gdzie przyciąć pleksę schowka na 14 przewodów slotów (autor 2026-12-23). Wynik: cad/podglad/pleksa_ciecie.png
import os, math
from PIL import Image, ImageDraw, ImageFont
TU = os.path.dirname(os.path.abspath(__file__)); f = lambda n, b='bd': ImageFont.truetype(rf'C:\Windows\Fonts\arial{b}.ttf', n)
W, H = 1700, 1500; im = Image.new('RGB', (W, H), '#f6f2e9'); d = ImageDraw.Draw(im); INK, CZ = '#2a241c', '#c62828'
C = 10.0; tx = lambda x, y, s, n=24, k=INK, a='lm', b='bd': d.text((x, y), s, font=f(n, b), fill=k, anchor=a)
tx(40, 40, 'Pleksa schowka z trybami: wytnij jeden narożnik 10 × 10 mm', 40)
# 1. z góry: tył pudełka u góry; 5+6 z lewej, segment 1 z prawej
tx(40, 105, '1. Widok z góry (tył pudełka z wieżą u góry)', 28)
S = 3.0; X0, Y0 = 150, 215; q = lambda t, u: (X0 + t * S, Y0 + (300 - u) * S)
d.rounded_rectangle((*q(60, 312), *q(248, 300.5)), 6, fill='#8c7a5a'); tx(*q(100, 306), 'WIEŻA / TYŁ', 22, 'white', 'mm')
d.rectangle((*q(-3, 300), *q(170, 0)), fill='#d8c8a4', outline='#8c7a5a', width=2)
d.rectangle((*q(171, 300), *q(271, 0)), fill='#b9a37a', outline='#8c7a5a', width=2); tx(*q(221, 150), 'SEGMENT 1', 28, INK, 'mm'); tx(*q(221, 139), 'sloty baterii', 22, INK, 'mm', '')
PL = [(0, 1.75), (148, 1.75), (148, 298.25 - C), (148 - C, 298.25 - C), (148 - C, 298.25), (0, 298.25)]
d.polygon([q(*p) for p in PL], fill='#cfe6f5', outline='#1e5fa8'); d.line([q(*p) for p in PL + PL[:1]], fill='#1e5fa8', width=4)
tx(*q(72, 165), 'PLEKSA', 34, '#1e5fa8', 'mm'); tx(*q(72, 153), '148 × 296,5 mm', 24, '#1e5fa8', 'mm'); tx(*q(72, 60), 'tryby pod spodem', 22, '#1e5fa8', 'mm', '')
d.rectangle((*q(148 - C, 298.25), *q(148, 298.25 - C)), fill=CZ)
for k in range(4): d.line([q(196, 293.9 - 1.3 * k + 1), q(139, 293.9 - 1.3 * k + 1)], fill=('#e53935', '#fb8c00', '#43a047', '#1e88e5')[k], width=3)
cx, cy = q(143, 293.2); d.ellipse((cx - 48, cy - 48, cx + 48, cy + 48), outline=CZ, width=6)
tx(*q(4, 100), '← ścianka 6', 20, INK, 'lm', ''); tx(*q(143, 100), 'dolna krawędź →', 20, INK, 'rm', '')
# 2. zbliżenie
Zx, Zy, K = 1130, 250, 15.0; tx(1080, 105, '2. Zbliżenie narożnika', 28); z = lambda t, u: (Zx + (t - 122) * K, Zy + (298.25 - u) * K)
d.polygon([z(122, 298.25), z(148 - C, 298.25), z(148 - C, 298.25 - C), z(148, 298.25 - C), z(148, 270), z(122, 270)], fill='#cfe6f5'); d.line([z(122, 298.25), z(148 - C, 298.25), z(148 - C, 298.25 - C), z(148, 298.25 - C), z(148, 270)], fill='#1e5fa8', width=5)
a, b = z(148 - C, 298.25), z(148, 298.25 - C); d.rectangle((*a, *b), fill='#f7cfcf', outline=CZ, width=3); tx((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 'wyciąć', 26, CZ, 'mm')
d.line([(a[0], a[1] - 22), (b[0], a[1] - 22)], fill=INK, width=3); tx((a[0] + b[0]) / 2, a[1] - 42, '10 mm', 26, INK, 'mm')
d.line([(b[0] + 22, a[1]), (b[0] + 22, b[1])], fill=INK, width=3); tx(b[0] + 34, (a[1] + b[1]) / 2, '10 mm', 26)
tx(*z(133, 283), 'pleksa', 26, '#1e5fa8', 'mm'); tx(b[0] + 12, z(0, 277)[1], 'dolna', 20, INK, 'lm', ''); tx(b[0] + 12, z(0, 275.4)[1], 'krawędź', 20, INK, 'lm', '')
# 3. z boku
tx(1080, 730, '3. Z boku: przewody wchodzą pod pleksę', 28); G = 3.05; B = (1040, 1150); al = math.radians(32.9)
v = lambda x, y: (B[0] + x * G, B[1] - y * G)                                     # x od ścianki 6 do segmentu 1, y w górę; V56 = (0, 0)
A6 = (-93 * math.cos(math.radians(60)), 93 * math.sin(math.radians(60)))
ox = 47; vv = lambda x, y: v(x + ox, y); L = math.hypot(78 - A6[0], A6[1]); e = ((78 - A6[0]) / L, -A6[1] / L); n = (-e[1], e[0])
d.polygon([vv(0, 0), vv(*A6), vv(A6[0] - 5.2, A6[1] - 3), vv(-3.4, -6), vv(98, -6), vv(98, 0)], fill='#d8c8a4', outline='#8c7a5a')
pk = lambda s, h: vv(A6[0] + e[0] * s + n[0] * h, A6[1] + e[1] * s + n[1] * h)
d.polygon([pk(0, 0), pk(L - C, 0), pk(L - C, 3), pk(0, 3)], fill='#9fcbe8', outline='#1e5fa8'); d.polygon([pk(L - C, 0), pk(L, 0), pk(L, 3), pk(L - C, 3)], outline=CZ)
d.polygon([vv(101, -6), vv(150, -6), vv(150, 7.1), vv(104.5, 7.1), vv(104.5, 0), vv(101, 0)], fill='#b9a37a', outline='#8c7a5a')
d.line([vv(109, 3), vv(103, 3), vv(97, 1.6), vv(70, 1.6), vv(38, 1.6)], fill='#e53935', width=7, joint='curve')
tx(*vv(30, -14), 'segment 5', 22, INK, 'mm'); tx(*vv(127, -14), 'segment 1', 22, INK, 'mm'); tx(*vv(-34, 30), 'ścianka 6', 22, INK, 'rm'); tx(*vv(20, 58), 'pleksa', 24, '#1e5fa8', 'lm'); tx(*vv(74, 20), 'wycięcie', 24, CZ, 'lm'); tx(*vv(40, 6.5), 'przewody', 20, '#e53935', 'mm')
y = 1340
for i, s in enumerate(('To dolny narożnik pleksy po stronie wieży: tam, gdzie pleksa opiera się o segment 5, obok boku z otworem na szufladkę.',
                       'Najpierw przymierz pleksę i zaznacz narożnik markerem. Zdejmij ją i wytnij drobną piłką albo spiłuj, nie łam.')): tx(40, 1395 + 40 * i, s, 25, INK, 'lm', '' if i else 'bd')
im.save(os.path.join(TU, 'podglad', 'pleksa_ciecie.png')); print('ok')
