# REBIRTH — karta „Atlas nieba” do druku 3D dyszą 0,4 (autor 2026-12-29: „nie robić atlasa na RFID, tylko po prostu AR”,
#   „zaprojektuj kartę atlasa do druku 3D, na dyszy 0,4 mm”). Zamiast papierowej karteczki z naklejką NFC.
# Karta 50 × 66 × 1,6 mm, dwa kolory: ciemna baza + złoty wzór wpuszczony w lico na 0,6 mm (przód) i 0,4 mm (tył), powierzchnie gładkie.
#   Przód = znacznik AR (docs/ar/atlas.png → atlas.mind): te same liczby co wydruk, więc telefon widzi dokładnie to, co wydrukowane.
#   5 torów z 5 kulami, bez znaków planet i zodiaku (nic nie podpowiada); wzór celowo niesymetryczny, żeby AR znało górę i dół.
# Pliki: cad/stl/atlas/karta_atlas_baza.stl + karta_atlas_zloto.stl = 1 obiekt, przodem do stołu, bez podpór.
# Uruchom: python cad/karta_atlas.py → STL + kontrole + docs/ar/atlas.png + cad/podglad/karta_atlas.png
#   potem: node rekwizyty/generuj_znacznik.js docs/ar/atlas.png docs/ar/atlas.mind <katalog roboczy>
import math, os, random
import numpy as np, manifold3d as m3, trimesh
from PIL import Image, ImageDraw
from fontTools.ttLib import TTFont
import bateria

TU = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(TU, 'stl', 'atlas'); os.makedirs(OUT, exist_ok=True)
W, H, T, GL_P, GL_T, R = 50.0, 66.0, 1.6, 0.6, 0.4, 3.0
LIN = 0.6                                             # najcieńsza linia: pełna ścieżka dyszy 0,4 z zapasem
CS = m3.CrossSection
kolo = lambda x, y, r: CS.circle(r, 64).translate((x, y))
suma = lambda c: CS.batch_boolean(c, m3.OpType.Add)
prost = lambda x0, y0, x1, y1: CS.square((x1 - x0, y1 - y0)).translate((x0, y0))
kreska = lambda a, b, s=LIN: CS.batch_hull([kolo(*a, s / 2), kolo(*b, s / 2)])
def zaokr(m, r=R): return prost(m + r, m + r, W - m - r, H - m - r).offset(r, m3.JoinType.Round, circular_segments=64)
def luk(cx, cy, r, a0, a1, s=LIN):
    n = max(2, int((a1 - a0) / 4)); P = [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]
    return suma([kreska(P[k], P[k + 1], s) for k in range(n)])
def gwiazda(x, y, r, ram, obr, wew=.42):               # ramiona z zaokrąglonym czubkiem — bez ostrzy cieńszych niż dysza
    p = [((r if k % 2 == 0 else r * wew) * math.cos(obr + k * math.pi / ram), (r if k % 2 == 0 else r * wew) * math.sin(obr + k * math.pi / ram)) for k in range(2 * ram)]
    return CS([p], m3.FillRule.NonZero).offset(-.24, m3.JoinType.Round, circular_segments=24).offset(.24, m3.JoinType.Round, circular_segments=24).translate((x, y))
def napis(t, wys, maxl, font, grub=0.0, odst=0.0):
    bateria._font = TTFont('C:/Windows/Fonts/' + font); c = bateria.napis(t, wys, maxl); bateria._font = None
    if odst:                                          # rozstrzelone litery
        cz, x = [], 0.0
        bateria._font = TTFont('C:/Windows/Fonts/' + font)
        for z in t: q = bateria.napis(z, wys, 99); b = q.bounds(); cz.append(q.translate((x - b[0], 0))); x += b[2] - b[0] + odst
        bateria._font = None; c = suma(cz).translate((-(x - odst) / 2, 0))
    return c.offset(grub, m3.JoinType.Round, circular_segments=16) if grub else c


def przod():
    """wzór przodu w układzie (x w prawo, y w GÓRĘ), środek karty (25, 33)"""
    r = random.Random(2036); cx, cy = 25.0, 40.2
    ramka = zaokr(1.8, 2.2) - zaokr(1.8 + .8, 1.6)
    cz = [ramka]
    # podziałka przy ramce jak na astrolabium: kreski różnej długości, każdy bok inny
    for bok, dl, skok in (('d', W, 2.2), ('g', W, 3.1), ('l', H, 2.6), ('p', H, 1.9)):
        q = 6.0
        while q < dl - 6:
            k = r.choice((1.0, 1.0, 1.5, 2.2)); a, b = 2.4, 2.6 + k
            cz.append({'d': kreska((q, a), (q, b)), 'g': kreska((q, H - a), (q, H - b)), 'l': kreska((a, q), (b, q)), 'p': kreska((W - a, q), (W - b, q))}[bok]); q += skok * r.choice((1, 1, 1.5))
    # 5 torów: pełny albo łamany na odcinki różnej długości
    kule = []
    for i, (Rr, kq, a) in enumerate(((5.6, 1.3, 78), (8.9, 1.75, 2), (12.2, 1.5, 305), (15.5, 2.5, 214), (18.6, 2.05, 151))):
        if i % 2 == 0: cz.append(luk(cx, cy, Rr, 0, 360))
        else:
            q = 0.0
            while q < 350: d = r.uniform(9, 46); cz.append(luk(cx, cy, Rr, q, min(q + d, 356), LIN + .1)); q += d + math.degrees(1.5 / Rr)
        kule.append((cx + Rr * math.cos(math.radians(a)), cy + Rr * math.sin(math.radians(a)), kq))
    wz = suma(cz) - suma([kolo(x, y, q + .65) for x, y, q in kule])
    wz += suma([kolo(*k) for k in kule]) + gwiazda(cx, cy, 3.6, 8, .2, .5)
    wz += napis('ATLAS', 6.0, 40, 'palab.ttf', .1, 1.9).translate((25, 14.6)) + napis('NIEBA', 2.9, 30, 'seguisb.ttf', .08, 1.5).translate((25, 8.4))
    # zmyślony gwiazdozbiór i gwiazdy w wolnych miejscach (odstęp min. 0,65 — czarne ścianki też muszą się wydrukować)
    for P in (((6.8, 20.6), (9.8, 23.6), (6.6, 26.4)),):
        g = suma([kreska(P[k], P[k + 1]) for k in range(len(P) - 1)]) + suma([kolo(*p, q) for p, q in zip(P, (1.0, .75, .9, .8))])
        if (g ^ wz.offset(.6, m3.JoinType.Round, circular_segments=16)).area() < .01: wz += g
        else: print('gwiazdozbiór za blisko', P[0])
    pole = zaokr(3.4, 1.0) - prost(5.4, 10.6, 44.6, 18.6) - prost(14.6, 6.2, 35.4, 10.7)   # tytuł zostaje czysty
    for ile, rmin, rmax, typ in ((22, 1.35, 2.0, 'g'), (40, .75, 1.0, 'k'), (150, .4, .6, 'k')):
        k = 0
        for _ in range(4000):
            if k >= ile: break
            x, y, q = r.uniform(3, W - 3), r.uniform(3, H - 3), r.uniform(rmin, rmax)
            e = kolo(x, y, q) if typ == 'k' else gwiazda(x, y, q, r.choice((4, 4, 5, 6)), r.uniform(0, 3), .5)
            if (e - pole).area() > .001 or (e.offset(.65, m3.JoinType.Round, circular_segments=16) ^ wz).area() > .001: continue
            wz += e; k += 1
    return wz


def tyl():
    """tył w układzie widzianym z tyłu (x w prawo, y w górę)"""
    cx, cy = 25.0, 33.0
    cz = [zaokr(1.8, 2.2) - zaokr(1.8 + .8, 1.6), kolo(cx, cy, 11.6) - kolo(cx, cy, 10.8)]
    for k in range(24):
        a = k * math.pi / 12; p = lambda q: (cx + q * math.cos(a), cy + q * math.sin(a)); cz.append(kreska(p(12.6), p(16.0 if k % 6 == 0 else 13.8), .7))
    cz += [napis('Z.', 9.0, 14, 'segoescb.ttf', .1).translate((cx, cy)), napis('Niebo pamięta', 4.6, 38, 'palabi.ttf', .17).translate((cx, 56)), napis('każdą noc.', 4.6, 38, 'palabi.ttf', .17).translate((cx, 10))]
    return suma(cz)


def zapisz(m, n):
    me = m.to_mesh(); t = trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False); t.export(os.path.join(OUT, n)); return t
def rys(cs, px, tlo, zl):
    S = 4; im = Image.new('L', (int(W * px * S), int(H * px * S)), 0); d = ImageDraw.Draw(im); pole = lambda p: .5 * float(np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]))
    for p in sorted(map(np.asarray, cs.to_polygons()), key=lambda p: -abs(pole(p))): d.polygon([(x * px * S, (H - y) * px * S) for x, y in p], fill=255 if pole(p) > 0 else 0)
    im = im.resize((int(W * px), int(H * px)), Image.LANCZOS); return Image.composite(Image.new('RGB', im.size, zl), Image.new('RGB', im.size, tlo), im)


if __name__ == '__main__':
    P, Q, obr = przod(), tyl(), zaokr(0)
    lustro = lambda c: c.mirror((1, 0)).translate((W, 0))
    # przodem do stołu: wzór przodu widziany od spodu = odbity w pliku; tył od góry = wprost
    zp, zt = lustro(P).extrude(GL_P), Q.extrude(GL_T).translate([0, 0, T - GL_T])
    zl = zp + zt; baza = obr.extrude(T) - zl
    tb, tz = zapisz(baza, 'karta_atlas_baza.stl'), zapisz(zl, 'karta_atlas_zloto.stl')
    otw = lambda q, d: (q - q.offset(-d / 2, m3.JoinType.Round, circular_segments=32).offset(d / 2 + .01, m3.JoinType.Round, circular_segments=32)).area()
    print('szczelne', tb.is_watertight, tz.is_watertight, '| nachodzenie', round((baza ^ zl).volume(), 4), '| razem − karta', round(baza.volume() + zl.volume() - obr.volume() if hasattr(obr, 'volume') else baza.volume() + zl.volume() - obr.area() * T, 4), '| wymiar', tb.extents.round(2))
    for n, c in (('przód', P), ('tył', Q)): print(n, f'złoto {100 * c.area() / obr.area():.0f} %, za wąskie dla dyszy 0,4: złoto {otw(c, .42):.2f} mm², baza {otw(obr - c, .42):.2f} mm²; odstęp od krawędzi {min(c.bounds()[0], c.bounds()[1]):.2f}')
    a = rys(P, 12, '#141a2c', '#d8a63a'); a.save(os.path.join(TU, '..', 'docs', 'ar', 'atlas.png'))
    x = rys(lustro(m3.CrossSection(zl.slice(.3).to_polygons(), m3.FillRule.EvenOdd)), 12, '#141a2c', '#d8a63a')
    print('przekrój pliku a znacznik AR, różnica', round(100 * (np.abs(np.asarray(a).astype(int) - np.asarray(x)).max(axis=2) > 90).mean(), 3), '%')
    A, B = rys(P, 12, '#141a2c', '#d8a63a'), rys(Q, 12, '#141a2c', '#d8a63a'); m = rys(obr, 12, '#cfc6b4', '#ffffff').convert('L').point(lambda v: 255 if v > 230 else 0)
    k = Image.new('RGB', (2 * A.width + 120, A.height + 80), '#cfc6b4'); k.paste(A, (40, 40), m); k.paste(B, (A.width + 80, 40), m); k.save(os.path.join(TU, 'podglad', 'karta_atlas.png'))
