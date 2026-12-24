# REBIRTH — dwie kartki zza klapki kryptexu (autor 2026-12-24: „Tak, przygotuj”):
#   strona z dziennika Zegarmistrza (A5): 5 zdań z błędnym słowem = kod kryptexu, niżej wiersz totemów
#   karteczka Atlas (50 × 66 mm, składana na pół): w środku ukryta naklejka NFC (do Ø 30 mm)
# Uruchom: python rekwizyty/generuj_kartki.py → strona_dziennika_A4.pdf, karteczka_atlas_A4.pdf (druk 100 %) + podgląd *.png
import math, os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

TU = os.path.dirname(os.path.abspath(__file__))
DPI = 400; MM = DPI / 25.4
px = lambda v: int(round(v * MM))
F = lambda n, mm: ImageFont.truetype('C:/Windows/Fonts/' + n, px(mm))
A4 = (px(210), px(297))
INK = (38, 30, 48); BRAZ = (95, 70, 40); ZLOTO = (214, 176, 92)

KOD = [11, 10, 8, 3, 15]
ZDANIA = [('Kiedy pierwszy raz uruchomiłem maszynę, wszystkie zegary na tej starej wierzy zatrzymały się naraz.', 'wierzy'),
          ('Wskazówki drżały, a z mosiężnego cylindra dobiegał głos, który karze mi czekać na was.', 'karze'),
          ('Zapisałem wtedy wszystko w dzienniku i musiałem warzyć każde słowo.', 'warzyć'),
          ('Maszyna nie morze naprawić przeszłości, ale potrafi ją pokazać tym, którzy patrzą razem.', 'morze'),
          ('Jeśli czytacie te słowa, to znaczy, że pętla znowu się zamyka i tylko wasz chart ducha może ją przerwać.', 'chart')]
WIERSZ = [['Czerwony świt wstaje — to jeszcze nie czas,', 'pomarańczowy ranek niech nie zwiedzie was.', 'Gdy złoto w zenicie rozbłyśnie najjaśniej,', 'kogut niech spocznie, gdzie dzień nie gaśnie.'],
          ['Gdy zmrok zgasi wieżę i noc się rozleje,', 'sowa wciąż czeka, choć nic się nie dzieje.', 'Gdy chłodnym srebrem zabłyśnie nad wami,', 'niech siądzie tam, gdzie noc śpi z gwiazdami.'],
          ['Kto ruszy za wcześnie lub chwilę przeoczy,', 'ten znowu od świtu przez cały dzień kroczy.']]
wyn = [[s.strip('.,') for s in z.split()].index(b) + 1 for z, b in ZDANIA]
assert wyn == KOD, wyn
print('kod ze zdań:', wyn)

def papier(w, h, ziarno):
    r = random.Random(ziarno); im = Image.new('RGB', (w, h), (240, 230, 207)); d = ImageDraw.Draw(im, 'RGBA')
    for _ in range(34):
        s = r.uniform(.05, .3) * w; x, y = r.uniform(-.1 * w, w), r.uniform(-.1 * h, h)
        d.ellipse((x, y, x + s, y + s * r.uniform(.5, 1.3)), fill=(150 + r.randint(0, 40), 115 + r.randint(0, 25), 70, r.randint(8, 20)))
    im = im.filter(ImageFilter.GaussianBlur(px(2.2))); d = ImageDraw.Draw(im, 'RGBA')
    for _ in range(260):
        x, y, a, l = r.uniform(0, w), r.uniform(0, h), r.uniform(0, 6.28), px(r.uniform(1, 4))
        d.line((x, y, x + l * math.cos(a), y + l * math.sin(a)), fill=(110, 85, 55, r.randint(15, 45)), width=px(.1))
    # ciemniejsze brzegi
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rectangle((px(7), px(7), w - px(7), h - px(7)), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(px(6))); ciemny = Image.new('RGB', (w, h), (205, 180, 135))
    return Image.composite(im, ciemny, m.point(lambda v: 90 + v * 165 // 255))

def lam(d, t, f, szer):
    out, l = [], ''
    for s in t.split():
        n = (l + ' ' + s).strip()
        if d.textlength(n, font=f) <= szer: l = n
        else: out.append(l); l = s
    return out + [l]

def ciecie(d, x0, y0, x1, y1, dl=5, od=3.5):
    for x in (x0, x1):
        for y, s in ((y0, -1), (y1, 1)): d.line((x, y + s * px(od), x, y + s * px(od + dl)), fill=(0, 0, 0), width=px(.12))
    for y in (y0, y1):
        for x, s in ((x0, -1), (x1, 1)): d.line((x + s * px(od), y, x + s * px(od + dl), y), fill=(0, 0, 0), width=px(.12))

# ---------- strona z dziennika, A5 148 × 210 (+ 3 mm spadu) ----------
SP = 3; W, H = px(148 + 2 * SP), px(210 + 2 * SP); o = px(SP)
im = papier(W, H, 2059); d = ImageDraw.Draw(im, 'RGBA')
L, P = o + px(20), W - o - px(12)
for k in range(24):                                           # blade linie dziennika
    y = o + px(20) + k * px(8); d.line((o + px(6), y, W - o - px(6), y), fill=(120, 140, 160, 38), width=px(.15))
d.line((o + px(14), 0, o + px(14), H), fill=(150, 60, 50, 70), width=px(.2))
f = F('segoesc.ttf', 4.35); y = o + px(12.5); LH = px(8)
for z, _ in ZDANIA:
    cy = y + px(3.6); d.ellipse((L - px(10.4), cy - px(1), L - px(8.4), cy + px(1)), outline=INK + (255,), width=px(.3))   # jeden znak = jedno zdanie = jeden pierścień
    for l in lam(d, z, f, P - L): d.text((L, y), l, font=f, fill=INK); y += LH
    y += px(1.6)
d.text((P, y - px(.5)), '— Zegarmistrz, 2059', font=F('segoesc.ttf', 4.35), fill=INK, anchor='ra')
y += px(11.5); s0 = y
sr = (o + px(14) + P) // 2 + px(2)
d.line((L, y, sr - px(9), y), fill=BRAZ + (200,), width=px(.25)); d.line((sr + px(9), y, P, y), fill=BRAZ + (200,), width=px(.25))
sx, r = sr - px(4), px(1.7); d.ellipse((sx - r, y - r, sx + r, y + r), outline=INK + (255,), width=px(.3))   # słońce i księżyc
for k in range(8):
    a = k * math.pi / 4; d.line((sx + math.cos(a) * px(2.4), y + math.sin(a) * px(2.4), sx + math.cos(a) * px(3.4), y + math.sin(a) * px(3.4)), fill=INK + (255,), width=px(.3))
mx = sr + px(4.2); R1, R2, dx = 2.4, 2.1, 1.3
pk = []
x_ = (dx * dx + R1 * R1 - R2 * R2) / (2 * dx); a1 = math.acos(x_ / R1); a2 = math.acos((x_ - dx) / R2)
pk += [(mx + px(R1 * math.cos(a)), y + px(R1 * math.sin(a))) for a in [a1 + (2 * math.pi - 2 * a1) * i / 40 for i in range(41)]]
pk += [(mx + px(dx + R2 * math.cos(a)), y + px(R2 * math.sin(a))) for a in [-a2 - (2 * math.pi - 2 * a2) * i / 40 for i in range(41)]]
d.line(pk + [pk[0]], fill=INK + (255,), width=px(.3), joint='curve')
y += px(5.5); f = F('segoesc.ttf', 3.55)
for zw in WIERSZ:
    for l in zw: d.text((L + px(3), y), l, font=f, fill=INK); assert L + px(3) + d.textlength(l, font=f) < P; y += px(5.6)
    y += px(2.2)
print('wiersz kończy się %.1f mm nad dołem strony' % ((H - o - y) / MM)); assert y < H - o - px(3)
ark = Image.new('RGB', A4, 'white'); X, Y = (A4[0] - W) // 2, (A4[1] - H) // 2; ark.paste(im, (X, Y)); da = ImageDraw.Draw(ark)
x0, y0, x1, y1 = X + o, Y + o, X + W - o, Y + H - o; ciecie(da, x0, y0, x1, y1)
g = F('segoeui.ttf', 2.6)
for t in (1, 2):                                              # zagięcia: 3 × 70 mm i raz na pół (paczuszka 74 × 70)
    yy = y0 + (y1 - y0) * t // 3
    for a, b in ((x0 - px(8.5), x0 - px(4.5)), (x1 + px(4.5), x1 + px(8.5))):
        for q in range(3): da.line((a + (b - a) * q // 3, yy, a + (b - a) * q // 3 + px(.8), yy), fill=(130, 130, 130), width=px(.15))
da.text((A4[0] // 2, A4[1] - px(22)), 'Drukuj w skali 100 %. Wytnij po znacznikach (148 × 210 mm). Złóż na trzy po kreskach, potem na pół: 74 × 70 mm.', font=g, fill=(120, 120, 120), anchor='ma')
ark.save(os.path.join(TU, 'strona_dziennika_A4.pdf'), resolution=DPI, quality=92)
im.crop((o, o, W - o, H - o)).resize((1184, 1680), Image.LANCZOS).save(os.path.join(TU, 'strona_dziennika.png'))

# ---------- karteczka Atlas: przód | tył, składana na pół, naklejka w środku ----------
KW, KH = 50, 66; w, h = px(KW), px(KH)
def noc(ziarno):
    r = random.Random(ziarno); S = px(SP); im = Image.new('RGB', (w + 2 * S, h + 2 * S), (17, 27, 52)); d = ImageDraw.Draw(im, 'RGBA')
    for _ in range(9):
        s = px(r.uniform(14, 34)); x, y = r.uniform(-s, w), r.uniform(-s, h); d.ellipse((x, y, x + s, y + s * .7), fill=(60, 80, 140, 34))
    im = im.filter(ImageFilter.GaussianBlur(px(5))); d = ImageDraw.Draw(im, 'RGBA')
    for _ in range(170):
        x, y, q = r.uniform(0, w + 2 * S), r.uniform(0, h + 2 * S), px(r.choice([.08, .08, .1, .14, .2])); d.ellipse((x - q, y - q, x + q, y + q), fill=(255, 246, 220, r.randint(110, 240)))
    for k, gr in ((2.2, .35), (3.2, .15)): d.rectangle((S + px(k), S + px(k), S + w - px(k), S + h - px(k)), outline=ZLOTO + (255,), width=px(gr))
    return im, d, S
def przod():
    im, d, S = noc(36); cx, cy = S + w // 2, S + px(27)
    for i, R in enumerate((5.2, 8.4, 11.6, 14.8, 18)):            # 5 torów z 5 kropkami (bez znaków planet i bez zodiaku — nic nie podpowiadają)
        R = px(R); d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=ZLOTO + (190,), width=px(.18))
        a = math.radians(-90 + i * 72 + 20 * (i % 2)); x, y, q = cx + R * math.cos(a), cy + R * math.sin(a), px((.9, 1.2, 1.0, 1.7, 1.45)[i]); d.ellipse((x - q, y - q, x + q, y + q), fill=ZLOTO + (255,))
    pk = []
    for k in range(16): a = k * math.pi / 8; R = px(2.9 if k % 2 == 0 else 1.2); pk.append((cx + R * math.cos(a), cy + R * math.sin(a)))
    d.polygon(pk, fill=ZLOTO + (255,))
    f = F('palab.ttf', 6.4); t = 'ATLAS'; sz = sum(d.textlength(c, font=f) for c in t) + px(1.6) * 4; x = cx - sz / 2
    for c in t: d.text((x, S + px(47.5)), c, font=f, fill=ZLOTO); x += d.textlength(c, font=f) + px(1.6)
    d.text((cx, S + px(56)), 'nieba', font=F('palai.ttf', 4), fill=ZLOTO, anchor='ma')
    return im, S
def tyl():
    im, d, S = noc(59); cx, cy = S + w // 2, S + h // 2
    for R, gr in ((11, .3), (12.2, .15)): R = px(R); d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=ZLOTO + (255,), width=px(gr))
    for k in range(24):
        a = k * math.pi / 12; r1, r2 = px(12.2), px(14.6 if k % 6 == 0 else 13.3); d.line((cx + r1 * math.cos(a), cy + r1 * math.sin(a), cx + r2 * math.cos(a), cy + r2 * math.sin(a)), fill=ZLOTO + (255,), width=px(.25))
    d.text((cx, cy), 'Z.', font=F('segoesc.ttf', 7), fill=ZLOTO, anchor='mm')
    f = F('palai.ttf', 3.5); d.text((cx, S + px(9.5)), 'Niebo pamięta', font=f, fill=ZLOTO, anchor='ma'); d.text((cx, S + px(52.5)), 'każdą noc.', font=f, fill=ZLOTO, anchor='ma')
    return im, S
(p, S), (t, _) = przod(), tyl()
sz = Image.new('RGB', (2 * w + 2 * S, h + 2 * S)); sz.paste(t.crop((0, 0, S + w, h + 2 * S)), (0, 0)); sz.paste(p.crop((S, 0, 2 * S + w, h + 2 * S)), (S + w, 0))
ark = Image.new('RGB', A4, 'white'); da = ImageDraw.Draw(ark); X = (A4[0] - sz.width) // 2
for Y in (px(38), px(138)):
    ark.paste(sz, (X, Y)); ciecie(da, X + S, Y + S, X + S + 2 * w, Y + S + h)
    for y in (Y + S - px(8), Y + S + h + px(4)):
        for q in range(4): da.line((X + S + w, y + px(q), X + S + w, y + px(q + .55)), fill=(110, 110, 110), width=px(.15))
g = F('segoeui.ttf', 3)
for i, l in enumerate(['Drukuj w skali 100 %, papier 160–200 g. Na arkuszu są dwie sztuki: jedna na zapas.', '1. Zapisz w naklejce NFC (NTAG213 albo 215, do Ø 30 mm) adres: https://guldorf.github.io/rebirth/atlas.html?nfc=1', '2. Wytnij po znacznikach i zegnij na pół po kreskach, nadrukiem na zewnątrz.', '3. Naklejkę przyklej w środku, za kółkiem z literą Z., potem sklej obie połówki klejem w sztyfcie.', '4. Sprawdź telefonem, zanim włożysz karteczkę do wieży. Nie kładź jej na magnesie ani na metalu.']):
    da.text((px(22), px(228) + i * px(6)), l, font=g, fill=(70, 70, 70))
ark.save(os.path.join(TU, 'karteczka_atlas_A4.pdf'), resolution=DPI, quality=93)
pod = Image.new('RGB', (2 * w + px(8), h), 'white'); pod.paste(p.crop((S, S, S + w, S + h)), (0, 0)); pod.paste(t.crop((S, S, S + w, S + h)), (w + px(8), 0)); pod.save(os.path.join(TU, 'karteczka_atlas.png'))
print('ok')
