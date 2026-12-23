# REBIRTH — czytelny schemat połączeń: 7 slotów baterii, płytka z rezystorami 10 kΩ, ESP32-S3 schowka (autor 2026-12-23).
# Nóżki jak w docs/tester.js i esp32/rebirth_tester (SLOT 9,10,11,12,13,14,21 1,2,4,5,6,7,8). Wynik: cad/podglad/schemat_slotow.png
import os
from PIL import Image, ImageDraw, ImageFont
TU = os.path.dirname(os.path.abspath(__file__))
A, B = (9, 10, 11, 12, 13, 14, 21), (1, 2, 4, 5, 6, 7, 8)
BAT = ('BI', 'HF', 'DY', 'PR', 'RU', 'GD', '—')
KOL = ('#e53935', '#fb8c00', '#c9a200', '#43a047', '#1e88e5', '#8e44ad', '#795548')
f = lambda n, b=True: ImageFont.truetype(rf'C:\Windows\Fonts\arial{"bd" if b else ""}.ttf', n)
W, H, TLO, CIE, ESP, POM = 1840, 1500, '#f7f3ea', '#2a241c', '#16324f', '#ef6c00'
im = Image.new('RGB', (W, H), TLO); d = ImageDraw.Draw(im)
def tx(x, y, s, n=26, k=CIE, b=True, a='mm'): d.text((x, y), s, font=f(n, b), fill=k, anchor=a)
def pin(x, y, s, sz=150): d.rounded_rectangle((x - sz / 2, y - 27, x + sz / 2, y + 27), 12, fill=ESP); tx(x, y, s, 28, 'white')
def kab(*p, k, w=9): d.line(p, fill=k, width=w, joint='curve')

tx(40, 48, 'Sloty baterii — co z czym połączyć', 44, a='lm')
d.rounded_rectangle((1240, 24, 1300, 72), 10, fill=ESP); tx(1316, 48, '= nóżka ESP32-S3 (szukaj tego napisu na płytce)', 22, b=False, a='lm')
X = [215 + 235 * i for i in range(7)]
# płytka z rezystorami
d.rounded_rectangle((90, 190, 1745, 560), 24, fill='#e4dac3', outline='#a89872', width=3)
tx(95, 168, 'PŁYTKA Z REZYSTORAMI', 24, '#7a6a48', a='lm')
kab((X[0], 235), (X[6], 235), k=POM, w=11); kab((X[6], 235), (X[6], 130), k=POM, w=11); pin(X[6], 125, '3V3')
tx(X[6] - 95, 125, 'jeden wspólny przewód 3,3 V', 24, POM, a='rm')
for i, x in enumerate(X):
    k = KOL[i]
    kab((x, 235), (x, 440), k='#8b9299', w=6); d.ellipse((x - 9, 226, x + 9, 244), fill=POM)
    d.rounded_rectangle((x - 24, 275, x + 24, 390), 12, fill='#8fc1e3', outline='#3d6f94', width=3)      # 10 kΩ 1 %: brązowy, czarny, czarny, czerwony, brązowy
    for y, c in zip((290, 310, 330, 350, 373), ('#6b3a1e', '#111', '#111', '#c62828', '#6b3a1e')): d.rectangle((x - 22, y - 5, x + 22, y + 5), fill=c)
    tx(x + 34, 332, '10 kΩ', 22, a='lm')
    kab((x, 440), (x + 62, 500), (x + 62, 640), k=k); pin(x + 45, 655, f'GPIO {B[i]}', 128)                  # G: do ESP
    kab((x, 440), (x - 55, 500), (x - 55, 815), k=k)                                                        # S: do minusa slotu
    d.ellipse((x - 15, 425, x + 15, 455), fill='#cfd4d8', outline='#5c6469', width=3)
    d.rounded_rectangle((x - 100, 790, x + 100, 1000), 20, fill='white', outline=k, width=6)               # slot
    tx(x, 878, f'SLOT {i + 1}', 30); tx(x, 918, BAT[i] if i < 6 else 'pusty', 30 if i < 6 else 24, k)
    for cx, s, c in ((x - 55, '–', CIE), (x + 55, '+', '#c62828')):
        cy = 812 if s == '–' else 978
        d.ellipse((cx - 23, cy - 23, cx + 23, cy + 23), fill='#d9b24a', outline=c, width=4); tx(cx, cy - 1, s, 34, c)
    kab((x + 55, 1002), (x + 55, 1090), k=k); pin(x + 45, 1110, f'GPIO {A[i]}', 140)

# opis
y = 1185; d.line((40, y - 20, W - 40, y - 20), fill='#c8bda4', width=3)
for j, s in enumerate(('W każdej kolumnie są tylko 3 połączenia:',
                       '1.  PLUS slotu  →  prosto do ESP (GPIO 9, 10, 11, 12, 13, 14, 21). Omija płytkę.',
                       '2.  MINUS slotu  →  dolna nóżka rezystora na płytce, a stamtąd drugi przewód  →  ESP (GPIO 1, 2, 4, 5, 6, 7, 8).',
                       '3.  Górne nóżki wszystkich 7 rezystorów razem  →  jeden przewód  →  3V3 w ESP.')):
    tx(40, y + 15 + 46 * j, s, 27, b=j == 0, a='lm')
tx(40, y + 215, 'GND i 5 V nie podłączaj do slotów. GPIO 3 zostaje wolne. Plus = ten pin złącza, który trafia na plus baterii (sprawdź Rutenem).', 24, '#b23b1e', a='lm')
tx(40, y + 262, 'Razem: 14 żył ze slotów (7 plusów + 7 minusów), 7 przewodów płytka → GPIO i 1 przewód 3V3.', 24, b=False, a='lm')
im.save(os.path.join(TU, 'podglad', 'schemat_slotow.png')); print('ok')
