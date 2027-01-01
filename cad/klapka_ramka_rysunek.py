# REBIRTH — rysunek: jak obrócić ramkę segmentu 1 pod nową klapkę (2027-01-01). Uruchom: python cad/klapka_ramka_rysunek.py → cad/podglad/klapka_ramka_obrot.png
import os
import manifold3d as m3
from PIL import Image, ImageDraw, ImageFont
import klapka_slotow as K
TU = os.path.dirname(os.path.abspath(__file__)); f = lambda n, b=0: ImageFont.truetype('arialbd.ttf' if b else 'arial.ttf', n)
TLO, INK, JZ, ZI, CZ, SZ = (246, 242, 233), (40, 34, 24), '#a98d5c', '#2e8b57', '#c0392b', '#8d8d93'
I = Image.new('RGB', (1500, 1330), TLO); d = ImageDraw.Draw(I); S = 4.6
d.text((24, 18), 'Segment 1: obróć ramkę o 180°, reszta zostaje', font=f(38, 1), fill=INK)
d.text((24, 70), 'Widok z góry; wkręty wchodzą od spodu dna. Wydrukowanej ramki nie trzeba drukować od nowa.', font=f(26), fill=INK)
ra = K.segment1_czesci()[2]; kon = ra.slice(K.DNO_P + 5.5); kie = (kon - ra.slice(K.DNO_P + 2.0))                 # obrys i kieszenie zaczepów
def widok(y0, obrot, tyt):
    q = lambda x, y: (60 + y * S, y0 + 46 + x * S * 0.94)
    o = (lambda x, y: (K.SZ_W - x, 300 - y)) if obrot else (lambda x, y: (x, y))
    d.text((60, y0), tyt, font=f(28, 1), fill=INK)
    for p in sorted(kon.to_polygons(), key=lambda p: -abs(p[:, 0].max() - p[:, 0].min())): d.polygon([q(*o(x, y)) for x, y in p], fill=JZ if abs(p[:, 0].max() - p[:, 0].min()) > 95 else TLO, outline=INK)
    for p in kie.decompose():
        if p.area() > 20: a = p.bounds(); d.polygon([q(*o(x, y)) for x, y in ((a[0], a[1]), (a[2], a[1]), (a[2], a[3]), (a[0], a[3]))], fill='#4a3a28')
    return q
q = widok(130, True, 'Było: dwie kieszenie zaczepów od strony trybów')
q = widok(690, False, 'Ma być: dwie kieszenie od strony segmentu 2 (blatu)')
for x, y in K.SKR:
    a, b = q(x, y); k = ZI if (x, y) in K.SKR_STARA else CZ if (x, y) not in K.SKR_R else '#e0a030'
    d.ellipse((a - 15, b - 15, a + 15, b + 15), fill=k, outline='white', width=3)
for y0 in (130, 690):
    d.text((750, y0 + 282), 'otwór na klapkę', font=f(24), fill=SZ, anchor='mm')
    d.text((750, y0 + 46 + 125), 'strona trybów (segment 5)', font=f(24, 1), fill='#6b5236', anchor='mm'); d.text((750, y0 + 46 + 350), 'strona blatu (segment 2)', font=f(24, 1), fill='#6b5236', anchor='mm')
for j, (k, t) in enumerate(((ZI, '4 wkręty M2 × 8 w te otwory: w starej ramce już są'), (CZ, 'tu wkrętu NIE dawaj: wszedłby w kieszeń zaczepu'), ('#e0a030', '3 wkręty dodatkowe, tylko jeśli ramka odstaje: nawierć w niej Ø1,7 na 4 mm'))):
    d.ellipse((60, 1206 + 38 * j, 86, 1232 + 38 * j), fill=k); d.text((102, 1219 + 38 * j), t, font=f(25), fill=INK, anchor='lm')
I.save(os.path.join(TU, 'podglad', 'klapka_ramka_obrot.png')); print('ok ramka')
