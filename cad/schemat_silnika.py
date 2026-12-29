# REBIRTH — rysunek podłączenia testu silnika: ESP32-S3 schowka → sterownik ULN2003 → silnik 28BYJ-48 (autor 2026-12-28: „pokaż płytkę sterownika”).
# Nóżki jak w docs/tester.js (SCH.step = 38, 39, 40, 41). Wynik: docs/img/silnik_uln2003.png (widać go też w testerze, karta „Tryby w schowku”).
import os, math, sys
from PIL import Image, ImageDraw, ImageFont
from esp_podstawka import LEWE, PRAWE
# Uruchomione z „korba”: drugi rysunek, docs/img/korba_silnik.png — korba KY-040 i silnik na jednym ESP (autor 2026-12-29), plus z 3V3.
TU = os.path.dirname(os.path.abspath(__file__)); KORBA = 'korba' in sys.argv
W, H, CIE = 1900, 1330, '#2a241c'
im = Image.new('RGB', (W, H), '#f7f3ea'); d = ImageDraw.Draw(im)
f = lambda n, b=True: ImageFont.truetype(rf'C:\Windows\Fonts\arial{"bd" if b else ""}.ttf', n)
def tx(x, y, s, n=26, k=CIE, b=True, a='lm'): d.text((x, y), s, font=f(n, b), fill=k, anchor=a)
def kab(p, k, w=10):
    for ww, kk in ((w + 5, '#3a342b'), (w, k)):
        d.line(p, fill=kk, width=ww, joint='curve')
        for q in (p[0], p[-1]): d.ellipse((q[0] - ww / 2, q[1] - ww / 2, q[0] + ww / 2, q[1] + ww / 2), fill=kk)
def rr(b, r, k, o=None, w=2): d.rounded_rectangle(b, r, fill=k, outline=o, width=w)
KOL = {'38': ('IN1', '#f2c81e'), '39': ('IN2', '#ffffff'), '40': ('IN3', '#2f86e0'), '41': ('IN4', '#3fae52'), '5V': ('+', '#e53935'), 'G': ('−', '#222222')}

if not KORBA: tx(40, 52, 'Test silnika: ESP32-S3 → sterownik ULN2003 → silnik 28BYJ-48', 42)
if not KORBA: tx(40, 102, 'Sześć przewodów między płytkami i jedna wtyczka od silnika. Liczą się napisy na płytkach, układ części na Twojej może być trochę inny.', 24, '#5a5042', b=False)

# --- ESP32-S3 (z góry, USB na dole) ---
X0, X1, Y0, KR = 200, 520, 160, 38; yp = lambda k: Y0 + 120 + KR * k; Y1 = yp(21) + 45
rr((X0, Y0, X1, Y1), 14, '#20242a', '#0d0f12', 3)
rr((X0 + 74, Y0 + 14, X1 - 74, Y0 + 330), 6, '#c3c8cd', '#8b9299'); d.rectangle((X0 + 74, Y0 + 14, X1 - 74, Y0 + 80), fill='#2c3138')
for i in range(5): d.line((X0 + 90 + 32 * i, Y0 + 28, X0 + 90 + 32 * i, Y0 + 66), fill='#d9b24a', width=4)
tx((X0 + X1) / 2, Y0 + 200, 'ESP32-S3', 26, '#3a4046', a='mm')
for x, s in ((X0 + 95, 'RST'), (X1 - 95, 'BOOT')): rr((x - 24, 900, x + 24, 948), 6, '#dfe3e6', '#8b9299'); d.ellipse((x - 12, 912, x + 12, 936), fill='#222'); tx(x, 880, s, 15, 'white', a='mm')
for x in (X0 + 95, X1 - 95): rr((x - 38, Y1 - 62, x + 38, Y1 + 12), 10, '#cfd4d8', '#8b9299', 3)
xu = X1 - 95; rr((xu - 30, Y1 + 8, xu + 30, Y1 + 62), 8, '#3a3f45'); d.line((xu, Y1 + 62, xu, H), fill='#3a3f45', width=18)
UZ = {('L', 20): '5V', ('P', 6): '41', ('P', 7): '40', ('P', 8): '39', ('P', 9): '38', ('P', 21): 'G'}
if KORBA: UZ = {k: v for k, v in UZ.items() if v != '5V'} | {('L', 0): '3V3', ('L', 1): '3V3', ('L', 7): '15', ('L', 8): '16', ('L', 21): 'G'}
for st, L, x, xt, a in (('L', LEWE, X0 + 16, X0 + 34, 'lm'), ('P', PRAWE, X1 - 16, X1 - 34, 'rm')):
    for k, n in enumerate(L):
        u = UZ.get((st, k)); y = yp(k); assert u is None or n == u, (n, u)
        d.ellipse((x - 10, y - 10, x + 10, y + 10), fill='#e8c04a' if u else '#8f8463', outline='#6b5a22', width=2)
        tx(xt, y, n, 24 if u else 17, 'white' if u else '#8e959c', a=a)

# --- sterownik ULN2003 ---
UX0, UX1, UY0, UY1 = 880, 1360, 330, 860
rr((UX0, UY0, UX1, UY1), 14, '#1f7a4d', '#0f4a2d', 4)
for x, y in ((UX0 + 28, UY0 + 28), (UX1 - 28, UY0 + 28), (UX0 + 28, UY1 - 28), (UX1 - 28, UY1 - 28)): d.ellipse((x - 14, y - 14, x + 14, y + 14), fill='#f7f3ea', outline='#d9b24a', width=5)
tx((UX0 + UX1) / 2, UY0 - 30, 'STEROWNIK ULN2003', 30, a='mm')
for i, s in enumerate('ABCD'):                                             # 4 diody
    x = UX0 + 120 + 80 * i; tx(x, UY0 + 28, s, 20, 'white', a='mm'); d.ellipse((x - 17, UY0 + 45, x + 17, UY0 + 79), fill='#ff5a4d', outline='#8e1b12', width=3); d.ellipse((x - 9, UY0 + 51, x - 1, UY0 + 59), fill='#ffc9c4')
CX0, CX1, CY0, CY1 = 1050, 1180, 440, 700                                    # układ scalony DIP16
for i in range(8):
    y = CY0 + 18 + 32 * i
    for x in (CX0 - 16, CX1): d.rectangle((x, y - 6, x + 16, y + 6), fill='#cfd4d8')
rr((CX0, CY0, CX1, CY1), 6, '#1b1b1d', '#000'); d.pieslice((CX0 + 50, CY0 - 14, CX0 + 80, CY0 + 14), 0, 180, fill='#3b3b3f')
t = Image.new('RGBA', (240, 40), (0, 0, 0, 0)); ImageDraw.Draw(t).text((120, 20), 'ULN2003', font=f(28), fill='#d5d8db', anchor='mm'); t = t.rotate(90, expand=True); im.paste(t, (int((CX0 + CX1) / 2 - 20), int((CY0 + CY1) / 2 - 120)), t)
yi = {'IN4': 455, 'IN3': 520, 'IN2': 585, 'IN1': 650}; XI = UX0 + 26
rr((XI - 20, 425, XI + 20, 680), 4, '#1b1b1d')
for s, y in yi.items(): d.rectangle((XI - 9, y - 9, XI + 9, y + 9), fill='#e8c04a'); tx(XI + 30, y, s, 26, 'white')
XM, XP, YZ = UX0 + 110, UX0 + 180, UY1 - 34                                 # zasilanie i zworka
X3, X4 = XP + 70, XP + 140                                                  # 4 piny w rzędzie: −, +, i dwa piny zworki
rr((XM - 30, YZ - 20, X4 + 30, YZ + 20), 4, '#1b1b1d')
for x, s in ((XM, '−'), (XP, '+'), (X3, ''), (X4, '')): d.rectangle((x - 9, YZ - 9, x + 9, YZ + 9), fill='#e8c04a'); tx(x, YZ - 42, s, 38, 'white', a='mm')
kab([(X3, YZ), (X3, YZ - 46), (X4, YZ - 46), (X4, YZ)], '#ff8f1f', 9); tx((X3 + X4) / 2 + 52, YZ - 62, 'połącz', 21, 'white'); tx((X3 + X4) / 2 + 52, YZ - 36, 'te dwa', 21, 'white')
GX0, GY0, GY1 = UX1 - 86, 470, 690                                          # gniazdo silnika
rr((GX0, GY0, UX1 + 6, GY1), 6, '#f4f2ea', '#a9a493', 3)
ZY = [GY0 + 30 + 40 * i for i in range(5)]
# --- silnik ---
MX, MY, R = 1690, 580, 150
for y, k in zip(ZY, ('#2f6fd6', '#f08bb4', '#f2c81e', '#f28a1e', '#d8322b')): kab([(GX0 + 40, y), (UX1 + 50, y), (UX1 + 90, MY + (y - 580) * .45), (MX - R + 10, MY + (y - 580) * .45)], k, 8)
rr((GX0 + 22, GY0 + 10, GX0 + 62, GY1 - 10), 5, '#ffffff', '#a9a493', 3)
rr((MX - 30, MY - R - 42, MX + 30, MY + R + 42), 28, '#aeb3b8', '#7b8288', 3)
for y in (MY - R - 16, MY + R + 16): d.ellipse((MX - 13, y - 13, MX + 13, y + 13), fill='#f7f3ea', outline='#7b8288', width=3)
rr((MX - R - 22, MY - 62, MX - R + 50, MY + 62), 8, '#2f6fd6', '#1c4a97', 3); d.ellipse((MX - R, MY - R, MX + R, MY + R), fill='#c9ced3', outline='#7b8288', width=4)
d.ellipse((MX + 20, MY - 34, MX + 88, MY + 34), fill='#b4babf', outline='#7b8288', width=3); d.ellipse((MX + 34, MY - 20, MX + 74, MY + 20), fill='#d9b24a', outline='#7a6020', width=3); d.rectangle((MX + 32, MY - 21, MX + 41, MY + 21), fill='#b4babf'); d.rectangle((MX + 67, MY - 21, MX + 76, MY + 21), fill='#b4babf')
tx(MX, UY0 - 30, 'SILNIK 28BYJ-48', 30, a='mm'); tx(MX - 20, 812, 'Biała wtyczka silnika', 22, '#5a5042', b=False, a='mm'); tx(MX - 20, 842, 'pasuje tylko w jedną stronę.', 22, '#5a5042', b=False, a='mm')

# --- przewody ESP → sterownik ---
def pasek(x, y, s, k):
    w = d.textlength(s, font=f(21)); j = k in ('#ffffff', '#f2c81e'); rr((x - w / 2 - 12, y - 18, x + w / 2 + 12, y + 18), 9, k, '#3a342b', 2); tx(x, y, s, 21, CIE if j else 'white', a='mm')
for i, n in enumerate(('41', '40', '39', '38')):
    s, k = KOL[n]; y0, y1 = yp(PRAWE.index(n)), yi[s]; kab([(X1 - 16, y0), (600, y0), (660, y1), (XI, y1)], k); pasek(765, y1, f'{n} → {s}', k)
yg = yp(21); kab([(X1 - 16, yg), (XM, yg), (XM, YZ)], '#222222'); pasek(740, yg, 'G → −', '#222222')
y5 = yp(20); yd = Y1 + 105
if not KORBA: kab([(X0 + 16, y5), (90, y5), (90, yd), (XP, yd), (XP, YZ)], '#e53935'); pasek(740, yd, '5V → +', '#e53935')
rr((xu - 9, yd + 12, xu + 9, H + 5), 0, '#3a3f45'); tx(xu + 26, H - 40, 'USB do komputera', 22, '#5a5042', b=False)

if KORBA:                                                                   # szersza kartka, z lewej korba
    DX = 520; im2 = Image.new('RGB', (W + DX, H), '#f7f3ea'); im2.paste(im, (DX, 0)); im, d = im2, ImageDraw.Draw(im2)
    tx(40, 52, 'Korba kręci silnikiem — wszystko na jednym ESP32-S3', 42)
    tx(40, 102, 'Dziesięć przewodów i jedna wtyczka od silnika. Liczą się napisy na płytkach.', 24, '#5a5042', b=False)
    KX0, KX1, KY0, KY1 = 60, 380, 420, 800; rr((KX0, KY0, KX1, KY1), 14, '#26303c', '#10151b', 4); tx((KX0 + KX1) / 2, KY0 - 30, 'KORBA KY-040', 30, a='mm')
    rr((KX0 + 24, KY0 + 95, KX0 + 204, KY0 + 285), 10, '#c3c8cd', '#7b8288', 3); cx, cy = KX0 + 114, KY0 + 190
    d.ellipse((cx - 62, cy - 62, cx + 62, cy + 62), fill='#aeb3b8', outline='#7b8288', width=3); d.ellipse((cx - 36, cy - 36, cx + 36, cy + 36), fill='#e4e7ea', outline='#7b8288', width=3); d.rectangle((cx + 18, cy - 30, cx + 38, cy + 30), fill='#aeb3b8')
    tx(cx, KY0 + 320, 'oś korby', 22, 'white', b=False, a='mm')
    pk = {'CLK': 470, 'DT': 540, 'SW': 610, '+': 680, 'GND': 750}; px = KX1 - 24; rr((px - 20, 440, px + 20, 780), 4, '#1b1b1d')
    for s, y in pk.items(): d.rectangle((px - 9, y - 9, px + 9, y + 9), fill='#e8c04a'); tx(px - 32, y, s, 26, 'white' if s != 'SW' else '#8e959c', a='rm')
    ex = DX + X0 + 16; OR = '#ff8f1f'
    kab([(px, pk['+']), (450, pk['+']), (450, yp(1)), (ex, yp(1))], OR)
    kab([(px, pk['CLK']), (610, pk['CLK']), (650, yp(7)), (ex, yp(7))], '#f2c81e'); kab([(px, pk['DT']), (610, pk['DT']), (650, yp(8)), (ex, yp(8))], '#ffffff')
    kab([(px, pk['GND']), (450, pk['GND']), (450, yp(21)), (ex, yp(21))], '#222222')
    pasek(535, pk['CLK'], 'CLK → 15', '#f2c81e'); pasek(535, pk['DT'], 'DT → 16', '#ffffff'); pasek(575, yp(1), '+ → 3V3', OR); pasek(575, yp(21), 'GND → G', '#222222')
    xr, yr = DX + 850, UY1 + 50                                              # plus sterownika: drugi pin 3V3, górą nad ESP
    kab([(ex, yp(0)), (660, yp(0)), (660, 138), (xr, 138), (xr, yr), (DX + XP, yr), (DX + XP, YZ)], OR); pasek(DX + 690, 138, '3V3 → +', OR)
    yd = Y1 + 105; xu += DX; W += DX
# --- kolejność ---
x, y = W - 770, 960; rr((x - 30, y - 45, W - 30, H - 30), 18, '#fffdf7', '#c8bda4', 3); tx(x, y, 'Kolejność', 28)
KROKI = ('1. Odłącz USB i połącz przewody jak na rysunku.', '2. Wciśnij wtyczkę silnika w białe gniazdo.', '3. Dwa piny bez „−” i „+” połącz ze sobą (zworka).', '4. Podłącz USB, w testerze karta „Korba kręci', '    trybami — na jednym ESP” i „Start testu”.', '5. Kręć korbą: silnik idzie za nią w obie strony.') if KORBA else ('1. Odłącz USB i połącz przewody jak na rysunku.', '2. Wciśnij wtyczkę silnika w białe gniazdo.', '3. Dwa piny bez „−” i „+” połącz ze sobą (zworka).', '4. Podłącz USB, w testerze „Start testu”,', '    potem „¼ obrotu →”. Diody A–D migają,', '    a wałek obraca się o ćwierć obrotu.')
for i, s in enumerate(KROKI): tx(x, y + 46 + 36 * i, s, 24, b=False)
tx(x, y + 272, 'Nigdy nie łącz „+” z „−”.', 24, '#b23b1e'); tx(x, y + 306, 'Plus z 3V3 tylko na tę próbę. W grze silnik dostaje 5 V.' if KORBA else 'To ESP nie daje 5 V z USB: na krótką próbę plus z 3V3.', 24, '#b23b1e')
p = os.path.join(TU, '..', 'docs', 'img', 'korba_silnik.png' if KORBA else 'silnik_uln2003.png'); im.save(p, optimize=True); print('ok', os.path.getsize(p) // 1024, 'kB')
