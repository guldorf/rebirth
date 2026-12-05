# REBIRTH — wyblakłe zdjęcie (krok 9) z prawdziwego zdjęcia pokoju + wersja „odtworzona” w AR (przerysowana, jak rysunek).
# Źródło (prywatne, nie trafia do repo): rekwizyty/zdjecie_zrodlo_PRYWATNY.jpg
# Uruchom: python rekwizyty/generuj_zdjecie.py
#   → docs/ar/zdjecie.png        (bardzo wyblakłe, do druku i znacznik AR)
#     docs/ar/zdjecie-pelne.png  (po odtworzeniu w AR: kolory, kreska jak na rysunku, zaznaczona figurka)
#     docs/ar/zdjecie.json       (miejsce kryjówki: figurka Dr Dooma na dolnej półce, obok kota)
#     rekwizyty/zdjecie_do_druku.pdf (odbitka 15 × 10,5 cm na A4)
# Zdjęcia w ramkach na półkach są rozmyte (twarze nie trafiają do publicznego repo).
# Po zmianie trzeba zrobić nowy znacznik docs/ar/zdjecie.mind.
import json, math, os, random
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps, ImageChops

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SRC = os.path.join(ROOT, 'rekwizyty', 'zdjecie_zrodlo_PRYWATNY.jpg')
W, H, B = 1200, 840, 28                         # odbitka z białym marginesem
CROP = (110, 0, 1422, 899)                       # kadr 1312 × 899 ≈ proporcje okna zdjęcia
PRYWATNE = [(436, 262, 470, 290), (330, 326, 377, 357)]   # zdjęcia w ramkach (w układzie oryginału)
FIGURKA = (386, 345)                             # Dr Doom (zielony), w układzie oryginału

src = Image.open(SRC).convert('RGB')
for box in PRYWATNE:                             # rozmycie zdjęć w ramkach
    reg = src.crop(box).filter(ImageFilter.GaussianBlur(7)); src.paste(reg, box)
kadr = src.crop(CROP)
IW, IH = W - 2 * B, H - 2 * B
sc = IW / kadr.width
kadr = kadr.resize((IW, IH), Image.LANCZOS)
fx, fy = (FIGURKA[0] - CROP[0]) * sc + B, (FIGURKA[1] - CROP[1]) * sc + B
random.seed(2059)

def odbitka(obraz, papier=(246, 241, 228)):
    o = Image.new('RGB', (W, H), papier); o.paste(obraz, (B, B)); return o

# ---------- 1) bardzo wyblakłe — czytelne TYLKO NAROŻNIKI (prośba autora 2026-12-05: zdjęcie było zbyt oczywiste) ----------
# Środek prawie zupełnie wyprany, narożniki zostają jak dawniej. Żeby telefon dalej łapał znacznik, na odbitce są
# MARKERY: albumowe narożniki z ornamentem, okrągła pieczątka fotografa i ząbkowany brzeg z numerem klatki.
g = ImageOps.grayscale(kadr)
g = ImageOps.autocontrast(g, cutoff=1)
def sepia(lo, hi):
    gg = g.point(lambda v: int(lo + (hi - lo) * (v / 255) ** 0.8))
    return ImageOps.colorize(gg, black=(96, 78, 52), white=(250, 240, 214), mid=(196, 178, 140))
sep_rog = Image.blend(sepia(118, 236), kadr.point(lambda v: 150 + v * 0.4), 0.10)
sep_mid = sepia(224, 249)                                                  # środek: prawie nic nie widać
rogi = Image.new('L', (IW, IH), 0); d = ImageDraw.Draw(rogi)
for x, y in [(0, 0), (IW, 0), (0, IH), (IW, IH)]:
    d.ellipse((x - 250, y - 230, x + 250, y + 230), fill=255)
rogi = rogi.filter(ImageFilter.GaussianBlur(70))
sep = Image.composite(sep_rog, sep_mid, rogi)
# plamy, przebarwienia, rysy, kurz
plamy = Image.new('L', (IW, IH), 0); d = ImageDraw.Draw(plamy)
for _ in range(16):
    x, y, r = random.randint(0, IW), random.randint(0, IH), random.randint(40, 180)
    d.ellipse((x - r, y - r, x + r, y + r), fill=random.randint(20, 55))
plamy = plamy.filter(ImageFilter.GaussianBlur(45))
sep = Image.composite(Image.new('RGB', (IW, IH), (236, 214, 160)), sep, plamy)
d = ImageDraw.Draw(sep)
for _ in range(11):                               # rysy
    x, y = random.randint(0, IW), random.randint(0, IH); a = random.uniform(-0.4, 0.4) + math.pi / 2; L = random.randint(80, 320)
    d.line((x, y, x + L * math.cos(a), y + L * math.sin(a)), fill=(252, 248, 236), width=1)
for _ in range(700):                              # kurz
    x, y = random.randint(0, IW - 1), random.randint(0, IH - 1); c = random.choice([(255, 252, 240), (150, 130, 100)])
    d.point((x, y), fill=c)
sep = sep.filter(ImageFilter.GaussianBlur(0.8))
wyb = odbitka(sep, (243, 236, 220))
# --- markery dla AR ---
from PIL import ImageFont
def font(n, rozm):
    for f in (n, 'georgia.ttf', 'arial.ttf'):
        try: return ImageFont.truetype(f, rozm)
        except OSError: pass
    return ImageFont.load_default()
d = ImageDraw.Draw(wyb)
for i in range(0, W, 14):                         # ząbkowany brzeg (jak stara odbitka)
    d.polygon([(i, 0), (i + 7, 9), (i + 14, 0)], fill=(255, 255, 255)); d.polygon([(i, H), (i + 7, H - 9), (i + 14, H)], fill=(255, 255, 255))
for j in range(0, H, 14):
    d.polygon([(0, j), (9, j + 7), (0, j + 14)], fill=(255, 255, 255)); d.polygon([(W, j), (W - 9, j + 7), (W, j + 14)], fill=(255, 255, 255))
NAR = 92
for (x, y, sx, sy) in [(0, 0, 1, 1), (W, 0, -1, 1), (0, H, 1, -1), (W, H, -1, -1)]:    # albumowe narożniki
    tri = [(x + sx * 10, y + sy * 10), (x + sx * (10 + NAR), y + sy * 10), (x + sx * 10, y + sy * (10 + NAR))]
    d.polygon(tri, fill=(58, 40, 26))
    for k in range(1, 5):                         # tłoczone linie i kropki — dużo cech dla AR
        o = 10 + k * 15
        d.line([(x + sx * (10 + 4), y + sy * o), (x + sx * o, y + sy * (10 + 4))], fill=(140, 110, 70), width=2)
    for k in range(6):
        d.ellipse((x + sx * (18 + k * 11) - 2, y + sy * 18 - 2, x + sx * (18 + k * 11) + 2, y + sy * 18 + 2), fill=(190, 160, 110))
f1, f2 = font('georgiab.ttf', 22), font('georgia.ttf', 15)
pc = (int(W * 0.20), int(H * 0.70))                # okrągła pieczątka fotografa (wyblakły fiolet), w dolnej części kadru
pd = Image.new('RGBA', (W, H), (0, 0, 0, 0)); q = ImageDraw.Draw(pd)
for rr, wdt in [(84, 4), (74, 2), (40, 2)]:
    q.ellipse((pc[0] - rr, pc[1] - rr, pc[0] + rr, pc[1] + rr), outline=(92, 60, 130, 140), width=wdt)
for t, yy, fnt in [('ATELIER', -62, f2), ('2059', -14, f1), ('CHRONOS', 46, f2)]:
    tw = q.textlength(t, font=fnt); q.text((pc[0] - tw / 2, pc[1] + yy), t, font=fnt, fill=(92, 60, 130, 155))
for k in range(12):                                # kropki na obwodzie
    an = k * math.pi / 6; q.ellipse((pc[0] + 79 * math.cos(an) - 2, pc[1] + 79 * math.sin(an) - 2, pc[0] + 79 * math.cos(an) + 2, pc[1] + 79 * math.sin(an) + 2), fill=(92, 60, 130, 150))
wyb = Image.alpha_composite(wyb.convert('RGBA'), pd.rotate(-12, center=pc)).convert('RGB')
d = ImageDraw.Draw(wyb)
d.text((W - 260, H - 26), 'No 0417 · klatka 23', font=f2, fill=(120, 104, 80))       # numer klatki na marginesie
wyb.save(os.path.join(ROOT, 'docs', 'ar', 'zdjecie.png'))

# ---------- 2) odtworzone w AR: przerysowane, jak rysunek tuszem i akwarelą ----------
import cv2, numpy as np                                                 # rysunek: OpenCV (stylizacja + kontury tuszem)
bgr = cv2.cvtColor(np.array(kadr), cv2.COLOR_RGB2BGR)
farba = cv2.stylization(bgr, sigma_s=45, sigma_r=0.35)                  # płaskie plamy koloru jak akwarela
for _ in range(2): farba = cv2.bilateralFilter(farba, 9, 60, 9)
szary = cv2.medianBlur(cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY), 5)
kontur = cv2.adaptiveThreshold(szary, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 11, 6)   # 0 = kreska
kontur = cv2.morphologyEx(kontur, cv2.MORPH_CLOSE, np.ones((2, 2), np.uint8))                     # bez pojedynczych kropek
kontur = cv2.GaussianBlur(kontur, (3, 3), 0)
drobna = cv2.stylization(bgr, sigma_s=8, sigma_r=0.15)                  # półki: drobniejszy pędzel, żeby figurka była czytelna
maska = np.zeros(szary.shape, np.float32)
cv2.ellipse(maska, (int(fx - B), int(fy - B - 20)), (95, 85), 0, 0, 360, 1.0, -1)
maska = cv2.GaussianBlur(maska, (0, 0), 18)[..., None]
farba = (farba * (1 - maska) + drobna * maska).astype(np.uint8)
farba = cv2.addWeighted(farba, 0.82, np.full_like(farba, 250), 0.18, 0)                           # jaśniej, jak akwarela na papierze
rysunek = (farba.astype(np.float32) * (0.25 + 0.75 * kontur[..., None] / 255.0)).astype(np.uint8)
rys = Image.fromarray(cv2.cvtColor(rysunek, cv2.COLOR_BGR2RGB))
rys = ImageEnhance.Color(rys).enhance(1.25)
papier = Image.new('RGB', (IW, IH), (250, 244, 230)); pd = ImageDraw.Draw(papier)
for _ in range(2500):
    x, y = random.randint(0, IW - 1), random.randint(0, IH - 1); pd.point((x, y), fill=(232, 222, 200))
rys = ImageChops.multiply(rys, papier.filter(ImageFilter.GaussianBlur(0.6)))
# figurka zaznaczona odręcznie: kilka nierównych okręgów + strzałka z napisem
d = ImageDraw.Draw(rys)
cx, cy = fx - B, fy - B
for k in range(3):
    pts = []
    for i in range(80):
        a = i / 79 * 2 * math.pi * 1.08 + k * 0.7
        rr = 26 + 3 * math.sin(a * 3 + k) + random.uniform(-1, 1)
        pts.append((cx + rr * 0.9 * math.cos(a), cy - 4 + rr * 1.25 * math.sin(a)))
    d.line(pts, fill=(196, 30, 24), width=2)
sx, sy, ex, ey = cx + 180, cy - 150, cx + 40, cy - 36            # strzałka z prawej góry
pts = [(sx + (ex - sx) * t + 18 * math.sin(t * math.pi), sy + (ey - sy) * t - 10 * math.sin(t * math.pi)) for t in [i / 30 for i in range(31)]]
d.line(pts, fill=(196, 30, 24), width=4)
ang = math.atan2(ey - pts[-3][1], ex - pts[-3][0])
for s in (-0.5, 0.5):
    d.line((ex, ey, ex - 22 * math.cos(ang + s), ey - 22 * math.sin(ang + s)), fill=(196, 30, 24), width=4)
pel = odbitka(rys)
pel.save(os.path.join(ROOT, 'docs', 'ar', 'zdjecie-pelne.png'))

json.dump({'w': W, 'h': H, 'spot': [round(fx), round(fy), 44], 'label': 'figurka'}, open(os.path.join(ROOT, 'docs', 'ar', 'zdjecie.json'), 'w'))
# odbitka do druku: 15 × 10,5 cm na środku A4 (300 dpi)
a4 = Image.new('RGB', (2480, 3508), 'white'); ow = int(150 / 25.4 * 300); oh = int(ow * H / W)
a4.paste(wyb.resize((ow, oh), Image.LANCZOS), ((2480 - ow) // 2, 500))
a4.save(os.path.join(ROOT, 'rekwizyty', 'zdjecie_do_druku.pdf'), resolution=300)
print('figurka w kadrze:', round(fx), round(fy))
