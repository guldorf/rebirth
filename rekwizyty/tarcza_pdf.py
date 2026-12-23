# REBIRTH — docelowa tarcza zegara do druku: A4, 2 sztuki po 120 mm (jedna na zapas), linia cięcia. Obraz z rekwizyty/generuj_tarcze.js.
# Uruchom: python rekwizyty/tarcza_pdf.py <tarcza_2400.png>  → docs/ar/zegar.pdf
import os, sys
from PIL import Image, ImageDraw, ImageFont
dpi = 508; mm = dpi / 25.4; A4 = (round(210 * mm), round(297 * mm)); px = round(120 * mm)
t = Image.open(sys.argv[1]).convert('RGB').resize((px, px), Image.LANCZOS)
s = Image.new('RGB', A4, 'white'); d = ImageDraw.Draw(s); f = ImageFont.truetype(r'C:\Windows\Fonts\georgia.ttf', round(3.6 * mm))
for y in (12, 146):
    s.paste(t, (round(45 * mm), round(y * mm)))
d.text((A4[0] // 2, round(276 * mm)), 'REBIRTH — tarcza zegara 120 mm. Druk 100 % (bez dopasowania), papier matowy. Wyciąć po zewnętrznej linii.', font=f, fill=(60, 50, 40), anchor='mm')
s.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'ar', 'zegar.pdf'), resolution=dpi, quality=93); print('docs/ar/zegar.pdf', A4)
