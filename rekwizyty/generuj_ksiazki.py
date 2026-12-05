# REBIRTH — list z tytułami książek (przed finałem). Odtwórca przeszłości patrzy przez soczewkę czasu (ar.html?co=ksiazki):
# zielony laser skanuje kartkę 20 razy (poziomo i pionowo) i powoli pokazuje 4 tytuły wpisane przez mistrza gry w panelu.
# W tych 4 książkach w pokoju leżą karty talentów potrzebne w finale. Tytuły NIE są w plikach (repo publiczne) — tylko w panelu.
# Uruchom: python rekwizyty/generuj_ksiazki.py
#   → docs/ar/ksiazki.png   (list do znacznika AR, 990 × 1400)
#     docs/ar/ksiazki.json  (położenie każdego tytułu na liście + 4 wolne linijki na dopisek z AR)
#     rekwizyty/list_ksiazki_A4.pdf (do druku, A4 300 dpi; kopia docs/ar/ksiazki_A4.pdf dla piaskownicy w panelu)
# Po zmianie: podbić V w docs/ar.html (telefony uczą się znacznika od nowa).
import json, math, os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
TYTULY = [
    'Pan Tadeusz', 'Mały Książę', 'Hobbit, czyli tam i z powrotem', 'W pustyni i w puszczy', 'Akademia pana Kleksa',
    'Dzieci z Bullerbyn', 'Opowieści z Narnii', 'Przygody Tomka Sawyera', 'Ania z Zielonego Wzgórza', 'Krzyżacy',
    'Lalka', 'Quo vadis', 'Chłopcy z Placu Broni', 'Pinokio', 'Kubuś Puchatek',
    'Alicja w Krainie Czarów', 'Władca Pierścieni', 'Mikołajek', 'Dzieci kapitana Granta', 'Robinson Crusoe',
    'Wyspa skarbów', 'Pippi Pończoszanka', 'Tajemniczy ogród', 'Dwadzieścia tysięcy mil podmorskiej żeglugi', 'Sto lat samotności',
    'Mistrz i Małgorzata', 'Ogniem i mieczem', 'Charlie i fabryka czekolady', 'Duma i uprzedzenie', 'Solaris',
]
assert len(TYTULY) == 30
W, H = 2480, 3508                                  # A4, 300 dpi (rysujemy w pełnej rozdzielczości)
AW, AH = 990, 1400                                 # wersja dla AR
K = AW / W
random.seed(2059)

def font(nazwy, rozm):
    for f in nazwy:
        try: return ImageFont.truetype(f, rozm)
        except OSError: pass
    return ImageFont.load_default()
PISMO = lambda r: font(['segoesc.ttf', 'georgiai.ttf'], r)      # „odręczne”
DRUK = lambda r: font(['georgia.ttf', 'times.ttf'], r)
DRUKI = lambda r: font(['georgiai.ttf', 'timesi.ttf'], r)

im = Image.new('RGB', (W, H), (241, 233, 213))
d = ImageDraw.Draw(im, 'RGBA')
# papier: plamy, włókna, kropki (dużo drobnych szczegółów = telefon dobrze trzyma znacznik)
for _ in range(60):
    s = random.uniform(80, 420); x, y = random.uniform(-100, W), random.uniform(-100, H)
    d.ellipse((x, y, x + s, y + s * random.uniform(.5, 1.3)), fill=(150 + random.randint(0, 40), 115 + random.randint(0, 25), 70, random.randint(8, 22)))
for _ in range(1600):
    x, y = random.uniform(0, W), random.uniform(0, H); a = random.uniform(0, 6.28); l = random.uniform(10, 50)
    d.line((x, y, x + l * math.cos(a), y + l * math.sin(a)), fill=(110, 85, 55, random.randint(20, 55)), width=2)
for _ in range(5000):
    x, y = random.randint(0, W - 1), random.randint(0, H - 1); r = random.choice([1, 1, 2, 3])
    d.ellipse((x, y, x + r, y + r), fill=(90, 70, 45, random.randint(40, 120)))
im = im.filter(ImageFilter.GaussianBlur(1.2)); d = ImageDraw.Draw(im, 'RGBA')

INK = (38, 30, 48)                                 # atrament (granatowo-czarny)
M = 230                                            # margines
# ramka ozdobna
for o, w in ((120, 6), (140, 2)):
    d.rectangle((o, o, W - o, H - o), outline=(95, 70, 40, 200), width=w)
for cx, cy in ((120, 120), (W - 120, 120), (120, H - 120), (W - 120, H - 120)):
    d.ellipse((cx - 34, cy - 34, cx + 34, cy + 34), outline=(95, 70, 40, 220), width=5)
    d.ellipse((cx - 12, cy - 12, cx + 12, cy + 12), fill=(95, 70, 40, 220))

y = 290
d.text((M, y), 'Moi drodzy,', font=PISMO(92), fill=INK); y += 270
TRESC = ['w moim czasie nikt już nie drukuje książek. Spisałem z pamięci',
         'te, które kiedyś stały na Waszych półkach. Cztery z nich',
         'przechowają to, czego będziecie potrzebować na samym końcu.',
         'Których? Tego nie mogę napisać zwykłym atramentem.']
for l in TRESC:
    d.text((M, y), l, font=PISMO(56), fill=INK); y += 100
y += 50
d.line((M, y, W - M, y), fill=(95, 70, 40, 200), width=3); y += 18
d.text((W / 2, y + 10), '·  B I B L I O T E K A  ·', font=DRUK(48), fill=(95, 70, 40), anchor='ma'); y += 100
d.line((M, y, W - M, y), fill=(95, 70, 40, 200), width=3); y += 50

# 30 tytułów w dwóch kolumnach, z numerami i kropkami do brzegu kolumny
rows = []
F = DRUKI(50); FN = DRUK(44)
KOL = [(M + 10, W / 2 - 50), (W / 2 + 50, W - M - 10)]
RH = 90
for i, t in enumerate(TYTULY):
    k, j = divmod(i, 15); x0, x1 = KOL[k]; yy = y + j * RH
    nr = str(i + 1) + '.'
    d.text((x0 + 70, yy + 8), nr, font=FN, fill=(95, 70, 40), anchor='ra')
    # długie tytuły zmniejszamy, by mieściły się w kolumnie
    f = F; rozm = 50
    while d.textlength(t, font=f) > (x1 - x0 - 110) and rozm > 30: rozm -= 2; f = DRUKI(rozm)
    d.text((x0 + 90, yy + (50 - rozm) / 2), t, font=f, fill=INK)
    tw = d.textlength(t, font=f)
    kx = x0 + 90 + tw + 16
    while kx < x1 - 10: d.ellipse((kx, yy + 46, kx + 5, yy + 51), fill=(95, 70, 40, 150)); kx += 22
    rows.append({'t': t, 'b': [round((x0 + 20) * K), round((yy - 8) * K), round((x1 - x0 - 10) * K), round((RH - 10) * K)]})
y += 15 * RH + 40
d.line((M, y, W - M, y), fill=(95, 70, 40, 200), width=3); y += 70

# dopisek: 4 puste linijki (tu soczewka pokaże tytuły z panelu)
d.text((M, y), 'P.S.', font=PISMO(60), fill=INK); y += 110
slots = []
for i in range(4):
    yy = y + i * 115
    d.text((M + 10, yy + 18), '❦' if i % 2 == 0 else '❧', font=font(['seguisym.ttf', 'georgia.ttf'], 54), fill=(95, 70, 40, 170))
    for kx in range(M + 100, W - M, 26): d.line((kx, yy + 96, kx + 12, yy + 96), fill=(95, 70, 40, 140), width=3)
    slots.append([round((M + 100) * K), round((yy + 8) * K), round((W - 2 * M - 100) * K), round(90 * K)])
y += 4 * 115 + 10
d.text((W - M, y), 'Z.', font=PISMO(90), fill=INK, anchor='ra')
# pieczątka z kołem zębatym (dodatkowy punkt zaczepienia dla AR), w prawym górnym rogu
cx, cy, R = W - M - 190, 370, 140
for a in range(0, 360, 15):
    r1 = math.radians(a - 4); r2 = math.radians(a + 4)
    d.polygon([(cx + R * math.cos(r1), cy + R * math.sin(r1)), (cx + (R + 26) * math.cos(r1), cy + (R + 26) * math.sin(r1)),
               (cx + (R + 26) * math.cos(r2), cy + (R + 26) * math.sin(r2)), (cx + R * math.cos(r2), cy + R * math.sin(r2))], fill=(120, 40, 60, 120))
d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=(120, 40, 60, 140), width=8)
d.ellipse((cx - R + 30, cy - R + 30, cx + R - 30, cy + R - 30), outline=(120, 40, 60, 120), width=4)
d.text((cx, cy - 34), 'EX LIBRIS', font=DRUK(40), fill=(120, 40, 60, 150), anchor='ma')
d.text((cx, cy + 14), '2059', font=DRUK(46), fill=(120, 40, 60, 150), anchor='ma')

im.save(os.path.join(ROOT, 'rekwizyty', 'list_ksiazki_A4.pdf'), resolution=300)
im.save(os.path.join(ROOT, 'docs', 'ar', 'ksiazki_A4.pdf'), resolution=300)   # ta sama kartka do druku z piaskownicy w panelu
ar = im.resize((AW, AH), Image.LANCZOS)
ar.save(os.path.join(ROOT, 'docs', 'ar', 'ksiazki.png'))
json.dump({'w': AW, 'h': AH, 'rows': rows, 'slots': slots}, open(os.path.join(ROOT, 'docs', 'ar', 'ksiazki.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print('ok, dopisek od y =', round(slots[0][1]), 'do', round(slots[-1][1] + slots[-1][3]))
