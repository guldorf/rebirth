# REBIRTH — karta „Atlas nieba” do druku 3D dyszą 0,4 (autor 2026-12-29: „nie robić atlasa na RFID, tylko po prostu AR”,
#   „zaprojektuj kartę atlasa do druku 3D, na dyszy 0,4 mm”). Zamiast papierowej karteczki z naklejką NFC.
# Karta 50 × 66 × 1,6 mm, dwa kolory: ciemna baza + złoty wzór wpuszczony w lico na 0,6 mm (przód) i 0,4 mm (tył), powierzchnie gładkie.
#   Przód = znacznik AR (docs/ar/atlas.png → atlas.mind): te same liczby co wydruk, więc telefon widzi dokładnie to, co wydrukowane.
#   5 torów z 5 planetami, bez znaków planet i zodiaku (nic nie podpowiada); wzór celowo niesymetryczny, żeby AR znało górę i dół.
#   Od 2026-12-30 (autor: „mniej napaćkana”) przód to rysunek konstrukcyjny: linie 0,9 i 0,6 mm, zamiast ok. 200 gwiazdek tylko 3 i jeden gwiazdozbiór.
# Pliki: cad/stl/atlas/karta_atlas_baza.stl + karta_atlas_zloto.stl = 1 obiekt, przodem do stołu, bez podpór.
# Uruchom: python cad/karta_atlas.py → STL + kontrole + docs/ar/atlas.png + cad/podglad/karta_atlas.png
#   potem: node rekwizyty/generuj_znacznik.js docs/ar/atlas.png docs/ar/atlas.mind <katalog roboczy>
import math, os
import numpy as np, manifold3d as m3, trimesh
from PIL import Image, ImageDraw
from fontTools.ttLib import TTFont
from fontTools.pens.boundsPen import BoundsPen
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


def grot(x, y, kat, dl=2.4, sz=1.5):                   # strzałka wymiarowa, czubek w (x, y)
    c, s = math.cos(math.radians(kat)), math.sin(math.radians(kat))
    return CS.batch_hull([kolo(x - .3 * c, y - .3 * s, .3)] + [kolo(x - dl * c - w * s, y - dl * s + w * c, .15) for w in (sz / 2, -sz / 2)])


def przod():
    """wzór przodu w układzie (x w prawo, y w GÓRĘ), środek karty (25, 33). Rysunek konstrukcyjny (autor 2026-12-30: „mniej napaćkana,
    mniej gwiazd, bardziej widok techniczny”): dwie grubości linii — GRUBA 0,9 (2 ścieżki dyszy) i cienka LIN 0,6."""
    G = .9; cx, cy, RZ = 25.0, 41.4, 18.4; YT = 17.4; XT = 34.6
    P = lambda q, a: (cx + q * math.cos(math.radians(a)), cy + q * math.sin(math.radians(a)))
    cz = [zaokr(1.8, 1.4) - zaokr(1.8 + G, .8)]
    # tabelka rysunkowa: tytuł, obok znak rzutowania (stożek ścięty + okręgi) i skala
    cz += [prost(2.2, YT - G / 2, W - 2.2, YT + G / 2), prost(XT - LIN / 2, 2.2, XT + LIN / 2, YT), prost(XT, 9.4 - LIN / 2, W - 2.2, 9.4 + LIN / 2)]
    st = CS([[(36.6, 12.2), (40.0, 11.1), (40.0, 15.7), (36.6, 14.6)]]); cz.append(st - st.offset(-LIN, m3.JoinType.Miter))
    cz += [kolo(43.9, 13.4, 2.3) - kolo(43.9, 13.4, 1.7), kolo(43.9, 13.4, .75)]
    cz += [napis('1', 3.2, 9.5, 'bahnschrift.ttf', .1).translate((37.6, 5.9)), kolo(39.5, 4.9, .45), kolo(39.5, 6.9, .45)]
    osem = [(43.3 + 2.6 * math.cos(t) / (1 + math.sin(t) ** 2), 5.9 + 3.3 * math.sin(t) * math.cos(t) / (1 + math.sin(t) ** 2)) for t in np.linspace(0, 2 * math.pi, 49)]   # ∞
    cz += [kreska(osem[k], osem[k + 1]) for k in range(48)]
    cz += [napis('ATLAS', 6.0, 26.5, 'bahnschrift.ttf', .14, 1.5).translate((18.6, 11.9)), napis('NIEBA', 3.0, 20, 'bahnschrift.ttf', .1, 1.7).translate((18.6, 5.6))]
    # koło podziałki: co 10°, dłuższe co 30°
    cz.append(luk(cx, cy, RZ, 0, 360, G))
    for k in range(36):
        if k * 10 != 50: cz.append(kreska(P(RZ, k * 10), P(RZ + (2.5 if k % 3 == 0 else 1.3), k * 10)))
    # 5 torów cienką linią (te same liczby są w docs/atlas-karta.html — planety w AR krążą nad rysunkiem): pełny / kreskowany
    kule = []
    for i, (Rr, kq, a) in enumerate(((4.9, 1.2, 112), (7.5, 1.55, 8), (10.1, 1.4, 305), (12.7, 1.8, 214), (15.5, 1.7, 146))):
        if i % 2 == 0: cz.append(luk(cx, cy, Rr, 0, 360))
        else:
            n = 4 * round(math.pi * Rr / 2 / 4.6)         # kreski wypadają na osiach
            for k in range(n): cz.append(luk(cx, cy, Rr, 360 / n * (k - .3), 360 / n * (k + .3)))
        kule.append((*P(Rr, a), kq))
    # osie: krótkie znaczniki na przecięciach z torami (nie przy planecie); promień z grotem, wyprowadzony na zewnątrz jak wymiar
    for a in (0, 90, 180, 270):
        for q in (4.9, 7.5, 10.1, 12.7, 15.5):
            if all(math.dist(P(q, a), (x, y)) > kq + 1.9 for x, y, kq in kule): cz.append(kreska(P(q - .75, a), P(q + .75, a)))
    kat = 50.0; cz += [kreska(P(2.9, kat), P(RZ - 1.6, kat)), grot(*P(RZ - G / 2, kat), kat)]
    x1, y1 = P(RZ + 3.2, kat); cz += [kreska(P(RZ, kat), (x1, y1)), kreska((x1, y1), (46.2, y1)), napis('R', 2.9, 5, 'bahnschrift.ttf', .1).translate((44.2, y1 + 2.5))]
    wz = suma(cz) - suma([kolo(x, y, q + .7) for x, y, q in kule])
    wz = suma([c for c in wz.decompose() if c.area() > .5])                     # bez okruchów po wycięciach przy planetach
    # planety: małe pełne, duże jako okrąg z punktem; Słońce jako znak środka (ćwiartki)
    wz += suma([kolo(x, y, q) if q < 1.5 else kolo(x, y, q) - kolo(x, y, q - .65) + (kolo(x, y, .45) if q > 1.75 else CS()) for x, y, q in kule])
    sl = kolo(cx, cy, 2.1); wz += (sl - kolo(cx, cy, 1.5)) + (sl ^ (prost(cx, cy, cx + 3, cy + 3) + prost(cx - 3, cy - 3, cx, cy)))
    # kilka gwiazd w rogach i jeden gwiazdozbiór; nic więcej
    for x, y, q in ((6.6, 59.4, 2.3), (43.6, 22.6, 1.9), (10.9, 61.5, 1.2)): wz += gwiazda(x, y, q, 4, math.pi / 2, .42)
    g = ((5.0, 27.2), (6.0, 21.4), (11.2, 20.6)); wz += suma([kreska(g[k], g[k + 1]) for k in range(2)]) + suma([kolo(*p, q) for p, q in zip(g, (.8, 1.05, .8))])
    return wz


def wiersz(t, duza, x, y, font='bahnschrift.ttf', grub=.08):
    """wiersz tekstu o stałej wielkości: duza = wysokość wielkiej litery, y = linia pisma, x = środek"""
    f = TTFont('C:/Windows/Fonts/' + font); g, c = f.getGlyphSet(), f.getBestCmap()
    def zakres(q):
        w = []
        for ch in q:
            pen = BoundsPen(g); g[c[ord(ch)]].draw(pen)
            if pen.bounds: w += [pen.bounds[1], pen.bounds[3]]
        return min(w), max(w)
    d, u = zakres(t); k = duza / zakres('N')[1]
    return napis(t, (u - d) * k, 99, font, grub).translate((x, y + (u + d) / 2 * k))


def tyl():
    """tył w układzie widzianym z tyłu (x w prawo, y w górę): ten sam mechanizm w widoku z boku (autor 2026-12-30: „a druga strona?”).
    Ramiona proste, planety na ich końcach na różnych wysokościach (wygięte w górę wyglądały jak świecznik)."""
    G = .9; cx, YT, XT, YS = 25.0, 17.4, 34.6, 53.4        # YS = Słońce na szczycie kolumny
    cz = [zaokr(1.8, 1.4) - zaokr(1.8 + G, .8), prost(2.2, YT - G / 2, W - 2.2, YT + G / 2), prost(XT - LIN / 2, 2.2, XT + LIN / 2, YT)]
    for t, y in (('Niebo', 12.6), ('pamięta', 8.5), ('każdą noc.', 4.4)): cz.append(wiersz(t, 2.9, 18.6, y))
    cz.append(napis('Z.', 8.4, 10.5, 'segoescb.ttf', .1).translate((41.1, 9.6)))
    pod = CS([[(14.5, 21.4), (35.5, 21.4), (32.5, 25.2), (17.5, 25.2)]]); cz.append(pod - pod.offset(-G, m3.JoinType.Miter))
    kol = prost(cx - 1.5, 24.9, cx + 1.5, YS - 2.4) - prost(cx - 1.5 + LIN, 25.1, cx + 1.5 - LIN, YS - 3.0)
    RAM = ((15.5, 1.7, -1, 29.6), (12.7, 1.8, 1, 33.8), (10.1, 1.4, -1, 38.0), (7.5, 1.55, 1, 42.2), (4.9, 1.2, -1, 46.4))   # te same tory co z przodu
    kule = [(cx + zn * Rr, y, kq) for Rr, kq, zn, y in RAM]
    for Rr, kq, zn, y in RAM:
        cz += [kreska((cx + zn * 1.4, y), (cx + zn * (Rr - kq + .2), y)), prost(cx - 2.3, y - .8, cx + 2.3, y + .8)]   # ramię i tuleja na kolumnie
        cz.append(kreska((cx - zn * 2.3, y), (cx - zn * 3.6, y), G))                                                  # przeciwwaga
    # oś symetrii nad Słońcem
    cz += [kreska((cx, 57.2), (cx, 58.9)), kolo(cx, 60.2, .4), kreska((cx, 61.5), (cx, 62.0))]
    # wymiar wysokości H: linie pomocnicze, linia wymiarowa z grotami
    cz += [kreska((29.4, YS), (45.4, YS)), kreska((37.2, 21.7), (45.4, 21.7)), kreska((43.8, 23.0), (43.8, YS - 1.2)), grot(43.8, YS - .4, 90), grot(43.8, 22.1, 270)]
    cz.append(napis('H', 2.9, 5, 'bahnschrift.ttf', .1).translate((41.2, 44.0)))
    wz = suma(cz) + kol
    wz += suma([kolo(x, y, q) if q < 1.5 else kolo(x, y, q) - kolo(x, y, q - .65) + (kolo(x, y, .45) if q > 1.75 else CS()) for x, y, q in kule])
    wz += kolo(cx, YS, 2.8) - kolo(cx, YS, 2.1) + kolo(cx, YS, .8)
    for x, y, q in ((6.6, 59.4, 2.3), (10.9, 61.5, 1.2), (42.6, 59.2, 1.9), (6.9, 45.6, 1.5)): wz += gwiazda(x, y, q, 4, math.pi / 2, .42)
    return suma([c for c in wz.decompose() if c.area() > .3])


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
