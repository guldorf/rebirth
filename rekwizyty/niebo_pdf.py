# REBIRTH — obraz nieba na klapę schowka do druku (296 × 104 mm, wybór autora 2026-12-23: A — stara mapa).
# Uruchom: python rekwizyty/generuj_niebo.py a 12 ; python rekwizyty/niebo_pdf.py
#   → docs/ar/niebo.png (1776 × 624, obraz i znacznik AR; potem node rekwizyty/generuj_znacznik.js docs/ar/niebo.png docs/ar/niebo.mind)
#   → docs/ar/niebo_A3.pdf (w całości) i docs/ar/niebo_A4.pdf (dwie połowy 148 mm; styk na linii 180° między Panną a Wagą)
import os
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); AR = os.path.join(D, '..', 'docs', 'ar')
im = Image.open(os.path.join(D, 'niebo', 'niebo_a.png')).convert('RGB'); K = im.width / 296; assert im.size == (round(296 * K), round(104 * K))
im.resize((1776, 624), Image.LANCZOS).save(os.path.join(AR, 'niebo.png'))
mm = lambda v: round(v * K); f = ImageFont.truetype(r'C:\Windows\Fonts\georgia.ttf', mm(3.4)); SZ = (60, 50, 40)
def kartka(w, h): s = Image.new('RGB', (mm(w), mm(h)), 'white'); return s, ImageDraw.Draw(s)
def naroza(d, x, y, w, h):
    for a, sx in ((x, -1), (x + w, 1)):
        for b, sy in ((y, -1), (y + h, 1)):
            d.line([mm(a), mm(b + sy * 1), mm(a), mm(b + sy * 6)], fill=0, width=2); d.line([mm(a + sx * 1), mm(b), mm(a + sx * 6), mm(b)], fill=0, width=2)
s, d = kartka(420, 297); s.paste(im, (mm(62), mm(90))); naroza(d, 62, 90, 296, 104)
d.text((mm(210), mm(212)), 'REBIRTH — obraz nieba na klapę schowka, 296 × 104 mm. Druk 100 % (bez dopasowania), papier matowy.', font=f, fill=SZ, anchor='mm')
s.save(os.path.join(AR, 'niebo_A3.pdf'), resolution=K * 25.4, quality=92)
s, d = kartka(210, 297)
for i, y in enumerate((22, 152)):
    s.paste(im.crop((mm(148) * i, 0, mm(148) * (i + 1), im.height)), (mm(31), mm(y))); naroza(d, 31, y, 148, 104)
    d.text((mm(105), mm(y + 113)), ('lewa połowa' if i == 0 else 'prawa połowa') + ' — styk ' + ('z prawej' if i == 0 else 'z lewej'), font=f, fill=SZ, anchor='mm')
d.text((mm(105), mm(284)), 'REBIRTH — obraz nieba, 2 × 148 mm. Druk 100 % (bez dopasowania), papier matowy.', font=f, fill=SZ, anchor='mm')
s.save(os.path.join(AR, 'niebo_A4.pdf'), resolution=K * 25.4, quality=92); print('niebo.png, niebo_A3.pdf, niebo_A4.pdf', round(K * 25.4), 'dpi')
