# REBIRTH — etykieta na fiolkę z antidotum (autor 2026-12-26: fiolka po perfumach ma napisy i logo, których nie da się zmyć).
# Pełna owijka: 25,5 mm = obwód fiolki Ø7,5 (23,6) + zakładka 1,9; napisy biegną WZDŁUŻ fiolki. Trzy długości i dwa kolory.
# Drukować na NIEPRZEZROCZYSTEJ folii/papierze samoprzylepnym, skala 100 %. Uruchom: python rekwizyty/generuj_etykiete_fiolki.py
import math, os
from PIL import Image, ImageDraw, ImageFont
TU = os.path.dirname(os.path.abspath(__file__)); DPI = 600; mm = lambda v: int(round(v * DPI / 25.4))
OBW, ZAK = math.pi * 7.5, 1.9
F = lambda n, v: ImageFont.truetype('C:/Windows/Fonts/' + n, mm(v))
STYLE = {'jasna': ((250, 249, 244), (24, 28, 34), (200, 30, 36)), 'ciemna': ((22, 25, 31), (240, 236, 224), (226, 176, 60))}

def etykieta(dl, styl):
    """x = wzdłuż fiolki, y = dookoła; zakładka (tło) na dole"""
    tlo, tusz, akc = STYLE[styl]; w, h = mm(dl), mm(OBW + ZAK); im = Image.new('RGB', (w, h), tlo); d = ImageDraw.Draw(im)
    def napis(y, t, font, wys, kol, szer=0.88):
        while d.textlength(t, font=F(font, wys)) > w * szer: wys -= 0.05
        d.text((w / 2, mm(y)), t, font=F(font, wys), fill=kol, anchor='mm')
    for i in range(-3, int(dl / 1.5) + 3):                                    # pasek ostrzegawczy
        x = mm(i * 3.0); d.polygon([(x, mm(2.6)), (x + mm(1.5), mm(2.6)), (x + mm(3.1), mm(1.0)), (x + mm(1.6), mm(1.0))], fill=akc)
    napis(6.6, 'ANT-36', 'arialbd.ttf', 6.0, tusz); napis(10.9, 'ANTIDOTUM', 'arialbd.ttf', 2.5, akc)
    d.line([(w * 0.06, mm(12.9)), (w * 0.94, mm(12.9))], fill=tusz, width=mm(0.15))
    napis(14.6, 'przeciw wirusowi CH-36', 'arial.ttf', 1.9, tusz); napis(17.1, 'PRÓBKA 1  ·  3 XI 2036', 'consolab.ttf', 2.0, tusz)
    napis(19.6, 'nie otwierać  ·  jedna dawka', 'arial.ttf', 1.7, tusz)
    x = w * 0.12; k = 7
    while x < w * 0.88:                                                       # ozdobny „kod kreskowy”
        k = (k * 37 + 11) % 101; s = mm(0.2 + 0.2 * (k % 3)); d.rectangle([x, mm(21.2), min(x + s, w * 0.88), mm(23.0)], fill=tusz); x += s + mm(0.25 + 0.15 * (k % 2))
    return im

A4 = Image.new('RGB', (mm(210), mm(297)), 'white'); d = ImageDraw.Draw(A4)
d.text((mm(15), mm(12)), 'REBIRTH — etykieta na fiolkę z antidotum', font=F('arialbd.ttf', 5), fill=(30, 30, 30))
for i, t in enumerate(['Druk 100 % (bez dopasowania do strony) na NIEPRZEZROCZYSTEJ folii samoprzylepnej, najlepiej matowej.',
                       'Wybierz długość, która zakrywa wszystkie napisy. Utnij po cienkiej linii, przyklej prosto i zawiń dookoła (zakładka 1,9 mm).',
                       'Szkło przed klejeniem odtłuść. Magnes i zaślepkę przyklej dopiero po etykiecie.']):
    d.text((mm(15), mm(21 + 5 * i)), t, font=F('arial.ttf', 3.1), fill=(70, 70, 70))
y = 44
for styl in STYLE:
    for r in range(2):
        x = 15
        for dl in (24, 30, 36, 40):
            e = etykieta(dl, styl); A4.paste(e, (mm(x), mm(y))); d.rectangle([mm(x) - 1, mm(y) - 1, mm(x) + e.width, mm(y) + e.height], outline=(150, 150, 150))
            d.text((mm(x), mm(y + OBW + ZAK + 1)), f'{dl} mm', font=F('arial.ttf', 2.8), fill=(110, 110, 110)); x += dl + 8
        y += 35
d.line([(mm(15), mm(y + 6)), (mm(65), mm(y + 6))], fill=(0, 0, 0), width=mm(0.3)); d.text((mm(67), mm(y + 4.3)), 'ta kreska ma mieć dokładnie 50 mm', font=F('arial.ttf', 3), fill=(70, 70, 70))
A4.save(os.path.join(TU, 'etykieta_fiolki_A4.pdf'), resolution=DPI)
def walec(e, obrot):
    """podgląd na fiolce: widoczna połowa obwodu"""
    H = mm(7.5); out = Image.new('RGB', (e.width, H)); px, po = e.load(), out.load(); ob = mm(OBW)
    for j in range(H):
        a = math.asin(max(-1, min(1, (j + .5) / H * 2 - 1))); s = int((a / (2 * math.pi) * ob + obrot * ob)) % ob; c = 0.45 + 0.55 * math.cos(a * 0.9)
        for i in range(e.width): po[i, j] = tuple(int(v * c) for v in px[i, s])
    return out
P = Image.new('RGB', (mm(100), mm(36)), (246, 242, 233)); q = ImageDraw.Draw(P)
for k, styl in enumerate(STYLE):
    for m_, ob in enumerate((0.31, 0.72)):
        x0, y0 = 4 + 48 * k, 4 + 15 * m_; q.rounded_rectangle([mm(x0), mm(y0), mm(x0 + 41), mm(y0 + 7.5)], mm(1.2), fill=(190, 222, 220), outline=(120, 150, 150), width=3)
        P.paste(walec(etykieta(36, styl), ob), (mm(x0 + 2.5), mm(y0)))
q.text((mm(4), mm(31.5)), 'Góra: przód fiolki, dół: tył. Etykieta 36 mm na fiolce 41 mm.', font=F('arial.ttf', 2.4), fill=(70, 60, 45))
os.makedirs(os.path.join(TU, '..', 'cad', 'podglad'), exist_ok=True); P.resize((P.width // 2, P.height // 2)).save(os.path.join(TU, '..', 'cad', 'podglad', 'etykieta_fiolki.png')); print('ok')
