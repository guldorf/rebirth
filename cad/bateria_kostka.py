# REBIRTH — bateria z pierwiastka jako ŚWIECĄCA KOSTKA (decyzja autora 2026-12-05, zamiast walca AA).
# Wzór: sześcian z wyciętymi „ścieżkami” jak na płytce drukowanej, światło z środka prześwituje przez szczeliny.
# Trzy części (szybki druk, bez podpór, ścianki 1,2 mm):
#   1. OBUDOWA  kostka_<sym>_obudowa.stl — góra + 4 boki, otwarta od spodu. Na bokach szczeliny-ścieżki, na górze symbol
#      pierwiastka (Bi, Hf… — bez ścieżek). Drukowana GÓRĄ DO STOŁU (plik już obrócony): ścieżki są tylko pionowe
#      i ze skokami pod 45°, więc żadna szczelina nie ma poziomej krawędzi — bez podpór. Wysepki liter (B, D, R, P, b, d)
#      trzymają cienkie mostki jak w szablonie (inaczej by wypadły).
#   2. WKŁAD    kostka_wklad.stl — góra + 4 boki, OTWARTY OD SPODU (od 2026-12-06; wcześniej otwarty od góry), z półprzezroczystego
#      filamentu (kolor baterii). Zamknięta góra zasłania od środka wycięty symbol (światło prześwituje przez wkład). Wsuwany
#      od spodu w obudowę (luz 0,1 na stronę, ewentualnie kropla kleju). Drukowany górą do stołu (plik już obrócony) — bez podpór.
#   3. DEKIELEK kostka_dekielek.stl — dolna pokrywa zamykająca kostkę, RÓWNO ze spodem obudowy (wchodzi między jej ścianki).
#      Kołnierz od góry wchodzi we wkład (trzyma na wcisk, da się zdjąć — dostęp do LED). W dekielku, PO PRZEKĄTNEJ, gniazdo
#      na połówkę magnetycznego złącza pogo 2-pin (pola stykowe równo ze spodem). Ten sam wkład i dekielek do wszystkich baterii.
#      Nad złączem MOSTEK z klipsem na diodę LED 5 mm (od 2026-12-06): dioda wsuwana z boku w otwarty klips, kołnierz
#      opiera się od spodu mostka, bańka wystaje w górę do środka kostki. Mostek stoi na drugiej przekątnej (nie zasłania
#      złącza z góry przy wkładaniu — złącze wsuwa się pod mostkiem wzdłuż swojej przekątnej). Spód mostka pod 45° — bez podpór.
#      Drukowany płytą do stołu — bez podpór.
#   4. Test gniazda w planszy: kostka_gniazdo_test.stl — płytka z kwadratową wnęką 30,6 i drugą połówką złącza (z pinami)
#      po tej samej przekątnej. Złącze ma magnesy N i S, więc kostka odwrócona o 180° się odpycha, a o 90° nie trafia
#      w styki — wchodzi tylko w jednym ustawieniu.
# Wymiary złącza z rysunku sprzedawcy (część z pinami): korpus 12,5 × 4,0 × 4,0 (w rzeczywistości 13,1 długości), płytka uszu 18,3 długości (w rzeczywistości 19 — zmierzone 2026-12-12) 2 mm od góry,
# otwory Ø1,5 co 15,4. Część z polami (do kostki) ZMIERZYĆ po przyjściu i poprawić stałe ZL_* niżej.
#
# Uruchom: python cad/bateria_kostka.py [folder]   (domyślnie cad/stl/baterie_kostka) + podgląd cad/podglad/bateria_kostka.png
# Wymaga: pip install manifold3d trimesh fonttools matplotlib
import os, sys, math, random, functools
import numpy as np, manifold3d as m3
from fontTools.ttLib import TTFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bateria import _Pen, zapisz, raport

A = 30.0                     # bok sześcianu (minimum autora 3 cm; przekątna dna ok. 42 mm, złącze 19 mieści się z zapasem)
SC = 1.2                     # grubość ścianek (obudowa i wkład)
LUZ = 0.10                   # luz wkładu na stronę
# ścieżki na bokach
TOR_N, TOR_KROK = 8, 3.3     # 8 torów co 3,3 mm
SZCZ = 1.4                   # szerokość szczeliny (między szczelinami min. 1,9 mm materiału)
V_MIN, V_MAX = 3.0, 27.0     # ścieżki od 3 mm nad spodem do 3 mm pod górą (pełne pasy przy krawędziach)
ODST = 3.1                   # minimalna odległość osi dwóch ścieżek
# symbol na górze
FONT = r'C:\Windows\Fonts\arialbd.ttf'
NAPIS_H, NAPIS_MAXL, MOSTEK = 12.0, 22.0, 1.0
SYMBOLE = ['Ru', 'Pr', 'Dy', 'Hf', 'Bi', 'Sm', 'Gd']   # od 2026-12-07: 7 baterii (5 w łańcuchu, Gd na awarię, Sm zmyłka); Te, Yb, Tm odpadły
# złącze w dekielku (połówka z polami) — DO ZMIERZENIA
ZL_L, ZL_W, ZL_H = 13.1, 4.0, 4.0        # korpus (zaokrąglone końce); długość zmierzona przez autora 2026-12-12: 13,1 (było 12,5 z rysunku — gniazdo wyszło 12,6)
ZL_UCHO_L, ZL_UCHO_W, ZL_UCHO_T = 19.0, 4.0, 0.8   # płytka uszu: długość (zmierzone przez autora 2026-12-12: 19 mm; było 18,3 z rysunku — gniazdo wyszło 18,5), szerokość, grubość
ZL_UCHO_Z = 2.0              # płytka uszu: jej wierzch 2 mm od czoła złącza
ZL_OTW_R, ZL_OTW = 0.7, 15.4 # kołki Ø1,4 w otwory Ø1,5 uszu, rozstaw 15,4
ZL_LUZ = 0.15


def stadion(l, w):
    r = w / 2
    return m3.CrossSection.square([l - w, w], True) + m3.CrossSection.circle(r, 32).translate([-(l - w) / 2, 0]) + m3.CrossSection.circle(r, 32).translate([(l - w) / 2, 0])


def pudlo(x, y, z, cx=0, cy=0, z0=0):
    return m3.Manifold.cube([x, y, z]).translate([cx - x / 2, cy - y / 2, z0])


# ---------- ścieżki ----------
def _pkt(a, b, c):
    abx, aby = b[0] - a[0], b[1] - a[1]; L = abx * abx + aby * aby
    t = 0.0 if L == 0 else max(0.0, min(1.0, ((c[0] - a[0]) * abx + (c[1] - a[1]) * aby) / L))
    return math.hypot(a[0] + t * abx - c[0], a[1] + t * aby - c[1])


def _odl_odc(p, q, r, s):
    # najmniejsza odległość dwóch odcinków 2D
    d1 = (q[0] - p[0], q[1] - p[1]); d2 = (s[0] - r[0], s[1] - r[1]); rp = (r[0] - p[0], r[1] - p[1])
    den = d1[0] * d2[1] - d1[1] * d2[0]
    if abs(den) > 1e-9:
        t = (rp[0] * d2[1] - rp[1] * d2[0]) / den; u = (rp[0] * d1[1] - rp[1] * d1[0]) / den
        if 0 <= t <= 1 and 0 <= u <= 1: return 0.0
    return min(_pkt(p, q, r), _pkt(p, q, s), _pkt(r, s, p), _pkt(r, s, q))


@functools.lru_cache(None)
def sciezki(ziarno):
    # Ścieżki na jednej ściance (u = poziomo 0..A, v = wysokość 0..A). Tylko pionowe odcinki i skoki pod 45° — przy druku
    # górą do stołu każda krawędź szczeliny jest pionowa albo pod 45°, więc nie potrzeba podpór. Wybiera najgęstszy z 40 losowań.
    tory = [A / 2 + (i - (TOR_N - 1) / 2) * TOR_KROK for i in range(TOR_N)]
    najl, najd = None, -1
    for proba in range(40):
        rnd = random.Random(ziarno * 1000 + proba); linie = []
        for _ in range(250):
            i = rnd.randrange(TOR_N)
            v0 = V_MIN if rnd.random() < 0.45 else rnd.uniform(V_MIN, V_MAX - 9)
            v1 = V_MAX if rnd.random() < 0.35 else rnd.uniform(v0 + 7, V_MAX)
            pts = [(tory[i], v0)]; v = v0
            for _ in range(rnd.choice([1, 1, 2, 2, 3])):       # 1–3 skoki o jeden tor
                vj = rnd.uniform(v + 2.0, v1 - TOR_KROK - 2.0) if v1 - v - TOR_KROK - 4 > 0 else None
                kier = rnd.choice([-1, 1])
                if vj is None or not 0 <= i + kier < TOR_N: break
                pts += [(tory[i], vj), (tory[i + kier], vj + TOR_KROK)]; i += kier; v = vj + TOR_KROK
            pts.append((tory[i], v1))
            if v1 - v0 < 6: continue
            seg = list(zip(pts[:-1], pts[1:]))
            if all(_odl_odc(a, b, c, d) >= ODST for (a, b) in seg for l in linie for (c, d) in zip(l[:-1], l[1:])):
                linie.append(pts)
        dl = sum(math.dist(a, b) for l in linie for a, b in zip(l[:-1], l[1:]))
        if dl > najd: najd, najl = dl, linie
    return najl


def szczeliny_2d(linie):
    r = SZCZ / 2; cs = m3.CrossSection()
    for l in linie:
        for a, b in zip(l[:-1], l[1:]):
            cs += m3.CrossSection.batch_hull([m3.CrossSection.circle(r, 24).translate(a), m3.CrossSection.circle(r, 24).translate(b)])
    return cs


# ---------- symbol ----------
_font = None
def symbol(tekst):
    # litery jako CrossSection (środek w 0,0), z mostkami do wysepek (szablon)
    global _font
    if _font is None: _font = TTFont(FONT)
    gs, cmap, hmtx = _font.getGlyphSet(), _font.getBestCmap(), _font['hmtx']
    kontury, x = [], 0.0
    for ch in tekst:
        g = cmap[ord(ch)]; pen = _Pen(gs); gs[g].draw(pen)
        kontury += [[(px + x, py) for px, py in k] for k in pen.kontury]; x += hmtx[g][0] + 60
    cs = m3.CrossSection(kontury, m3.FillRule.NonZero)
    b = cs.bounds(); sk = min(NAPIS_H / (b[3] - b[1]), NAPIS_MAXL / (b[2] - b[0]))
    cs = cs.translate([-(b[0] + b[2]) / 2, -(b[1] + b[3]) / 2]).scale([sk, sk])
    gora = cs.bounds()[3] + 1
    most = m3.CrossSection()
    for p in cs.to_polygons():
        p = np.asarray(p); pole = 0.5 * np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1])
        if pole < 0:                                   # dziura w literze = wysepka obudowy → mostek w górę
            cx, cy = p[:, 0].mean(), p[:, 1].mean()
            most += m3.CrossSection.square([MOSTEK, gora - cy]).translate([cx - MOSTEK / 2, cy])
    return cs - most


# ---------- części ----------
def obudowa(sym, ziarna=(11, 23, 37, 51)):
    o = pudlo(A, A, A) - pudlo(A - 2 * SC, A - 2 * SC, A - SC + 0.01, z0=-0.01)
    gl = SC + 1.0
    for k, z in enumerate(ziarna):
        s = szczeliny_2d(sciezki(z)).extrude(gl)
        s = s.transform([[0, 0, -1, A / 2 + 0.5], [1, 0, 0, -A / 2], [0, 1, 0, 0]])     # na ściankę +x
        o -= s.rotate([0, 0, 90 * k])
    o -= symbol(sym).extrude(SC + 1).translate([0, 0, A - SC - 0.5])
    return o


KOL_H = 3.0                  # kołnierz dekielka wchodzący we wkład
# dioda LED 5 mm (4 nóżki, przezroczysta — zdjęcie autora 2026-12-06)
LED_D, LED_KOL_D, LED_KOL_H, LED_L = 5.0, 5.8, 1.0, 8.6   # bańka, kołnierz, wysokość kołnierza, długość bez nóżek
# 2026-12-06 (autor, po wydruku testowym): mostek o 4 mm niżej, dioda STOI NA nim (bez klipsa), tylko szczelina na druciki,
# szerokość o połowę mniejsza (8 → 4 mm), kształt łuku zamiast ramki — delikatny, mniej zasłania światło.
LED_Z = 12.4                 # wierzch łuku = spód kołnierza diody (dawniej wierzch mostka 16,4; bańka sięga ok. 21,0; sufit wnętrza wkładu 27,6)
MOST_W, MOST_U = 4.0, 10.0   # szerokość łuku, połowa rozstawu stóp łuku (zewn.)
LUK_B, LUK_GR, LUK_KORONA = 13.0, 1.8, 1.9   # półoś pionowa zewn. elipsy (ścięta płasko na LED_Z), grubość nóg u dołu, grubość korony
SZCZ_DR, SZCZ_DR_L = 1.5, 6.0  # szczelina na druciki diody w koronie łuku: szerokość, długość (wzdłuż łuku)


def wklad():
    # góra zamknięta, spód otwarty; stoi na dekielku (z = SC), wierzch dotyka sufitu obudowy
    a = A - 2 * SC - 2 * LUZ; h = A - 2 * SC
    return pudlo(a, a, h, z0=SC) - pudlo(a - 2 * SC, a - 2 * SC, h - SC + 0.01, z0=SC - 0.01)


def dekielek():
    a = A - 2 * SC - 2 * LUZ
    d = pudlo(a, a, SC)                                                   # płyta równo ze spodem obudowy
    ki = a - 2 * SC - 2 * LUZ                                             # kołnierz we wkład (luz 0,1 na stronę)
    d += pudlo(ki, ki, KOL_H, z0=SC - 0.01) - pudlo(ki - 2 * SC, ki - 2 * SC, KOL_H + 0.1, z0=SC - 0.05)
    # gniazdo złącza po przekątnej: podest, przelot na korpus, półka na uszy, 2 kołki w otwory uszu
    pod = stadion(ZL_UCHO_L + 4, ZL_W + 5).extrude(ZL_H)
    kor = stadion(ZL_L + 2 * ZL_LUZ, ZL_W + 2 * ZL_LUZ).extrude(ZL_H + 1).translate([0, 0, -0.5])
    ucho = stadion(ZL_UCHO_L + 2 * ZL_LUZ, ZL_UCHO_W + 2 * ZL_LUZ + 0.4).extrude(ZL_H).translate([0, 0, ZL_UCHO_Z])
    kolki = sum((m3.Manifold.cylinder(1.4, ZL_OTW_R, ZL_OTW_R * 0.8, 20).translate([s * ZL_OTW / 2, 0, ZL_UCHO_Z]) for s in (-1, 1)), m3.Manifold())
    g = (pod - kor - ucho + kolki).rotate([0, 0, 45])
    return d + g - kor.rotate([0, 0, 45]) + most_led()


def most_led():
    # łuk na przekątnej -45° (prostopadle do złącza): półelipsa zewn. ścięta płasko na LED_Z (półka pod kołnierz diody),
    # w środku półelipsa wewn.; w koronie szczelina na druciki (dioda stoi na łuku, nóżki idą w dół do złącza)
    z0, n = 0.5, 48
    ai, bi = MOST_U - LUK_GR, LED_Z - z0 - LUK_KORONA
    zew = [(MOST_U * math.cos(math.pi * i / n), z0 + LUK_B * math.sin(math.pi * i / n)) for i in range(n + 1)]   # od +u do −u (przeciwnie do zegara)
    zew = [(u, min(z, LED_Z)) for u, z in zew]
    wew = [(ai * math.cos(math.pi * i / n), z0 + bi * math.sin(math.pi * i / n)) for i in range(n, -1, -1)]      # od −u do +u
    pr = zew + wew
    m = m3.CrossSection([pr]).extrude(MOST_W).translate([0, 0, -MOST_W / 2]).rotate([90, 0, 0])
    szcz = pudlo(SZCZ_DR_L, SZCZ_DR, LUK_KORONA + 2, z0=LED_Z - LUK_KORONA - 1)   # szczelina przez koronę, wzdłuż łuku
    return (m - szcz).rotate([0, 0, -45])


def dioda():
    # dioda do podglądu i kontroli kolizji (bez nóżek); stoi kołnierzem na łuku (spód kołnierza = LED_Z)
    k = m3.Manifold.cylinder(LED_KOL_H, LED_KOL_D / 2, LED_KOL_D / 2, 40).translate([0, 0, LED_Z + 0.01])
    b = m3.Manifold.cylinder(LED_L - LED_KOL_H - LED_D / 2, LED_D / 2, LED_D / 2, 40).translate([0, 0, LED_Z + LED_KOL_H])
    return k + b + m3.Manifold.sphere(LED_D / 2, 40).translate([0, 0, LED_Z + LED_L - LED_D / 2])


def gniazdo_test():
    # płytka 40 × 40 × 9: wnęka 30,6 × 3 mm, w jej dnie złącze z pinami (czoło korpusu równo z dnem wnęki)
    p = pudlo(40, 40, 9) - pudlo(A + 0.6, A + 0.6, 3.01, z0=6)
    kor = stadion(ZL_L + 2 * ZL_LUZ, ZL_W + 2 * ZL_LUZ).extrude(ZL_H + 0.01).translate([0, 0, 6 - ZL_H])
    ucho = stadion(ZL_UCHO_L + 2 * ZL_LUZ, ZL_UCHO_W + 2 * ZL_LUZ + 0.4).extrude(ZL_UCHO_Z + ZL_UCHO_T + 0.01).translate([0, 0, 6 - ZL_UCHO_Z - ZL_UCHO_T])
    przelot = stadion(ZL_L - 2, 2.4).extrude(3).translate([0, 0, -0.5])     # nóżki pinów i przewody w dół
    kolki = sum((m3.Manifold.cylinder(1.4, ZL_OTW_R, ZL_OTW_R * 0.8, 20).translate([s * ZL_OTW / 2, 0, 6 - ZL_UCHO_Z - ZL_UCHO_T]) for s in (-1, 1)), m3.Manifold())
    return p - (kor + ucho + przelot - kolki).rotate([0, 0, 45])   # bez rowka pod spodem (2026-12-06) — przewody wychodzą przelotem w dół


# ---------- podgląd ----------
def podglad(plik, wsz):
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    fig = plt.figure(figsize=(16, 9), facecolor='#120f0b')
    def mesz(ax, m, dz, kol, alfa=1):
        me = m.to_mesh(); v = np.asarray(me.vert_properties)[:, :3] + [0, 0, dz]; f = np.asarray(me.tri_verts)
        tri = v[f]; n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-9
        sw = np.clip(0.35 + 0.65 * (n @ np.array([0.4, -0.5, 0.75])), 0.15, 1)
        c = np.array(matplotlib.colors.to_rgb(kol)); pc = Poly3DCollection(tri, facecolors=np.c_[c * sw[:, None], np.full(len(sw), alfa)], linewidths=0)
        ax.add_collection3d(pc)
    ax = fig.add_subplot(1, 2, 1, projection='3d', facecolor='#120f0b'); ax.set_axis_off()
    ob, wk, dk, gn = wsz
    mesz(ax, gn, -52, '#5a4530'); mesz(ax, dk, -24, '#8a7a66'); mesz(ax, dioda(), -24, '#e8f4ff', 0.8); mesz(ax, wk, 6, '#ffb347', 0.9); mesz(ax, ob, 44, '#d8d4cc')
    ax.set_xlim(-25, 25); ax.set_ylim(-25, 25); ax.set_zlim(-52, 76); ax.set_box_aspect((1, 1, 2.6)); ax.view_init(18, -58)
    ax.set_title('rozstrzelenie: obudowa · wkład (kolor baterii) · dekielek ze złączem · test gniazda', color='#c9a24a', fontsize=12)
    # siatka obudowy: 4 boki + góra, ścieżki „świecą”
    ax2 = fig.add_subplot(1, 2, 2, facecolor='#120f0b'); ax2.set_aspect('equal'); ax2.set_axis_off()
    from matplotlib.path import Path
    from matplotlib.patches import PathPatch
    def rysuj(cs, dx, dy, kol):          # wielokąty z dziurami (parzysto-nieparzyście)
        pol = [np.asarray(p) + [dx, dy] for p in cs.to_polygons()]
        if not pol: return
        v = np.concatenate([np.vstack([p, p[:1]]) for p in pol]); k = np.concatenate([[Path.MOVETO] + [Path.LINETO] * (len(p) - 1) + [Path.CLOSEPOLY] for p in pol])
        ax2.add_patch(PathPatch(Path(v, k), color=kol, lw=0))
    for k, z in enumerate((11, 23, 37, 51)):
        ax2.add_patch(plt.Rectangle((k * (A + 2), 0), A, A, color='#2c2620')); rysuj(szczeliny_2d(sciezki(z)), k * (A + 2), 0, '#ffb347')
        ax2.text(k * (A + 2) + A / 2, -3, f'bok {k + 1}', color='#9c8e74', ha='center', fontsize=9)
    ax2.add_patch(plt.Rectangle((A + 2, A + 2), A, A, color='#2c2620')); rysuj(symbol('Gd'), A + 2 + A / 2, A + 2 + A / 2, '#ffb347')
    ax2.text(A + 2 + A / 2, 2 * A + 5, 'góra: symbol', color='#9c8e74', ha='center', fontsize=9)
    ax2.add_patch(plt.Rectangle((2 * (A + 2), A + 2), A, A, color='#3a2a1a'))
    zl = stadion(ZL_UCHO_L, ZL_UCHO_W).rotate(45); rysuj(zl, 2 * (A + 2) + A / 2, A + 2 + A / 2, '#8a8f96')
    rysuj(stadion(ZL_L, ZL_W).rotate(45), 2 * (A + 2) + A / 2, A + 2 + A / 2, '#c9a24a')
    ax2.text(2 * (A + 2) + A / 2, 2 * A + 5, 'spód: złącze po przekątnej', color='#9c8e74', ha='center', fontsize=9)
    ax2.set_xlim(-3, 4 * (A + 2)); ax2.set_ylim(-8, 2 * A + 10)
    ax2.set_title('siatka obudowy (szczeliny pionowe i pod 45° — druk górą do stołu bez podpór)', color='#c9a24a', fontsize=12)
    plt.tight_layout(); fig.savefig(plik, dpi=110, facecolor=fig.get_facecolor()); plt.close(fig)


if __name__ == '__main__':
    tu = os.path.dirname(os.path.abspath(__file__))
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(tu, 'stl', 'baterie_kostka')
    os.makedirs(out, exist_ok=True)
    for f in os.listdir(out):
        if f.startswith('kostka_') and f.endswith('.stl'): os.remove(os.path.join(out, f))
    wk = wklad(); raport('wklad', wk); zapisz(wk.rotate([180, 0, 0]), os.path.join(out, 'kostka_wklad.stl'))     # góra do stołu
    dk = dekielek(); raport('dekielek', dk); zapisz(dk, os.path.join(out, 'kostka_dekielek.stl'))
    gn = gniazdo_test(); raport('gniazdo_test', gn); zapisz(gn, os.path.join(out, 'kostka_gniazdo_test.stl'))
    for s in SYMBOLE:
        o = obudowa(s); raport(s + ' obudowa', o)
        zapisz(o.rotate([180, 0, 0]), os.path.join(out, f'kostka_{s.lower()}_obudowa.stl'))     # góra do stołu
    o = obudowa('Gd')
    print('kolizje mm³ — wkład/obudowa:', round((o ^ wk).volume(), 4), '| dekielek/obudowa:', round((o ^ dk).volume(), 4),
          '| dekielek/wkład:', round((wk ^ dk).volume(), 4), '| spód dekielka z:', round(dk.bounding_box()[2], 3),
          '| spód obudowy z:', round(o.bounding_box()[2], 3), '| wierzch wkładu z:', round(wk.bounding_box()[5], 3),
          '| sufit obudowy od środka z:', A - SC, '| części kostki:', (o + wk + dk).decompose().__len__())
    led = dioda(); print('dioda — kolizja z dekielkiem:', round((led ^ dk).volume(), 4), '| z wkładem:', round((led ^ wk).volume(), 4),
          '| wierzch bańki z:', round(led.bounding_box()[5], 2), '| sufit wnętrza wkładu z:', A - 2 * SC)
    podglad(os.path.join(tu, 'podglad', 'bateria_kostka.png'), (o, wk, dk, gn))
    print('ok')
