# REBIRTH — TESTOWA tarcza zegara bez wskazówek (do sprawdzenia AR z korbką w piaskownicy panelu).
# Docelową tarczę zaprojektujemy później; ta ma tylko dużo „zaczepów” dla śledzenia AR (ozdoby, napisy, nieregularne wzory).
# Wynik: docs/ar/zegar-test.png (1200 × 1200, znacznik AR i podgląd) + docs/ar/zegar-test.pdf (do druku: tarcza 12 cm na A4).
# Uruchom: python rekwizyty/generuj_tarcze_testowa.py
import math, os, random
from PIL import Image, ImageDraw, ImageFont

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, '..', 'docs', 'ar')
N = 1200; C = N / 2
rnd = random.Random(2036)
FONT = r'C:\Windows\Fonts\georgia.ttf'; FONTB = r'C:\Windows\Fonts\georgiab.ttf'
def font(sz, b=False): return ImageFont.truetype(FONTB if b else FONT, sz)
INK, BRASS, CREAM, RED = (42, 30, 16), (176, 132, 48), (243, 234, 210), (150, 40, 30)

im = Image.new('RGB', (N, N), (255, 255, 255)); g = ImageDraw.Draw(im)
# tło tarczy
g.ellipse([20, 20, N - 20, N - 20], fill=BRASS)
for k in range(96):                                    # karbowany brzeg (różne długości — więcej punktów charakterystycznych)
    a = k * 2 * math.pi / 96; r1 = 560 if k % 4 else 548
    g.line([(C + r1 * math.sin(a), C - r1 * math.cos(a)), (C + 578 * math.sin(a), C - 578 * math.cos(a))], fill=INK, width=4 if k % 4 else 7)
g.ellipse([62, 62, N - 62, N - 62], fill=CREAM, outline=INK, width=5)
# plamy i włókna papieru (nieregularna faktura)
for _ in range(260):
    x, y = rnd.uniform(90, N - 90), rnd.uniform(90, N - 90)
    if math.hypot(x - C, y - C) > 520: continue
    r = rnd.uniform(2, 9); g.ellipse([x - r, y - r, x + r, y + r], fill=(rnd.randint(205, 230), rnd.randint(190, 215), rnd.randint(150, 180)))
# minutowa podziałka i cyfry rzymskie
ROM = ['XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI']
for m in range(60):
    a = m * 2 * math.pi / 60; r1 = 470 if m % 5 else 440
    g.line([(C + r1 * math.sin(a), C - r1 * math.cos(a)), (C + 505 * math.sin(a), C - 505 * math.cos(a))], fill=INK, width=4 if m % 5 else 10)
for h in range(12):
    a = h * 2 * math.pi / 12; x, y = C + 375 * math.sin(a), C - 375 * math.cos(a)
    g.text((x, y), ROM[h], font=font(64, True), fill=INK, anchor='mm')
# wewnętrzne ozdoby: koła zębate różnej wielkości, gwiazdki, napisy (asymetryczne — AR rozpozna obrót)
def gear(x, y, r, n, col):
    pts = []
    for k in range(n * 2):
        a = k * math.pi / n; rr = r if k % 2 == 0 else r * 0.8
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    g.polygon(pts, fill=col, outline=INK); g.ellipse([x - r * .35, y - r * .35, x + r * .35, y + r * .35], fill=CREAM, outline=INK, width=3)
gear(C - 160, C - 150, 70, 12, BRASS); gear(C + 175, C - 120, 48, 9, (200, 160, 80)); gear(C + 120, C + 190, 85, 14, BRASS)
gear(C - 190, C + 160, 40, 8, (210, 170, 90))
for _ in range(40):
    a = rnd.uniform(0, 2 * math.pi); r = rnd.uniform(120, 300); x, y = C + r * math.cos(a), C + r * math.sin(a)
    s = rnd.uniform(5, 12); g.polygon([(x, y - s), (x + s * .3, y - s * .3), (x + s, y), (x + s * .3, y + s * .3), (x, y + s), (x - s * .3, y + s * .3), (x - s, y), (x - s * .3, y - s * .3)], fill=INK)
g.text((C, C - 250), 'CHRONOS', font=font(54, True), fill=RED, anchor='mm')
g.text((C, C + 255), 'TARCZA TESTOWA · 2059', font=font(30), fill=INK, anchor='mm')
g.text((C - 300, C + 40), 'R·O·L', font=font(28), fill=INK, anchor='mm')
g.text((C + 290, C + 30), 'Nº 36', font=font(30, True), fill=RED, anchor='mm')
# środek (oś wskazówek) — wskazówek NIE ma, pokaże je AR
g.ellipse([C - 26, C - 26, C + 26, C + 26], fill=INK); g.ellipse([C - 9, C - 9, C + 9, C + 9], fill=BRASS)

os.makedirs(OUT, exist_ok=True)
im.save(os.path.join(OUT, 'zegar-test.png'))
# PDF do druku: A4, tarcza 120 mm na środku strony
A4 = (2480, 3508); dpi = 300; px = int(120 / 25.4 * dpi)
page = Image.new('RGB', A4, (255, 255, 255)); page.paste(im.resize((px, px), Image.LANCZOS), ((A4[0] - px) // 2, (A4[1] - px) // 2))
ImageDraw.Draw(page).text((A4[0] // 2, (A4[1] + px) // 2 + 120), 'REBIRTH — tarcza testowa do AR (120 mm). Drukować w skali 100 %.', font=font(42), fill=INK, anchor='mm')
page.save(os.path.join(OUT, 'zegar-test.pdf'), resolution=dpi)
print('OK: docs/ar/zegar-test.png, docs/ar/zegar-test.pdf')
