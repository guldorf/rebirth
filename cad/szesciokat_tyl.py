# REBIRTH — TYLNY SZEŚCIOKĄT Z WIEŻĄ (autor 2026-12-23: „zrób”; zastępuje płytę roboczą z szesciokaty_wzor.py).
# Jedna bryła: płyta 6 mm (sześciokąt o boku 106, jak przód) + dziesięciokątny kołnierz 14 mm, na którym stoi wieża
# + 4 knykcie pełnego zawiasu Ø14 (jak w wydrukowanym teście cad/zawias_wiezy.py). Druga połowa zawiasu jest na końcu
# segmentu 2 (cad/segment_2cz.py bierze ją stąd: knykcie_segmentu()).
#   - wieża: 4 wkręty M3 × 12 od środka wieży (uszy pierścienia 1) w słupki kołnierza (Ø2,6),
#   - oś: rurka Ø8 / Ø5,6 × 70 (do 2026-12-30: 76; w teście było 84 — zawias ma 92 mm zamiast 100, bo po bokach są knykcie zawiasów ścianek),
#   - przewody: z wnętrza kołnierza kanałem w płycie do skrajnego knykcia, rurką przez oś i z drugiego końca do wnęki segmentu 2.
#     Rurkę wsuwa się od strony x = 0 segmentu 2, ZANIM dojdzie sąsiednia ścianka.
# Od 2026-12-24 segment ma 110 mm (cad/wymiary.py); zawias i rurka te same, przesunięte na środek (x 9…101).
# Układ: x = szerokość segmentu 2 (0…110), y = od osi zawiasu w głąb sześciokąta, z = 0 spód (zewnątrz pudełka), oś zawiasu z = 7.
#   Zamknięte pudełko: sześciokąt pionowo, wieża leży ścianą 0 na blacie. Otwarte: sześciokąt płasko, wieża stoi.
# Druk: spodem do stołu, bez podpór (knykcie z otworem w kroplę). 3 pliki = 1 obiekt: baza + białe ścieżki (spód) + biała warstwa (góra).
# Uruchom: python cad/szesciokat_tyl.py → cad/stl/pudelko_wzor/szesciokat_tyl_* i podgląd cad/podglad/szesciokat_tyl.png
import os, sys, math
import numpy as np, manifold3d as m3, trimesh
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from szesciokaty_wzor import sciezki_w_obszarze, HEX, MARG, RAMKA, OUT
from scianka_wzor import sciezki_2d, WGL
import wieza as W

TU = os.path.dirname(os.path.abspath(__file__))
T, KOLN = 6.0, 14.0                      # płyta, kołnierz (wieża stoi 20 mm nad spodem, 14 nad blatem)
R, ZO, OTW, LUZ = 7.0, 7.0, 8.4, 0.4     # zawias jak w teście: knykieć Ø14, oś 7 nad spodem, otwór Ø8,4
E = R + LUZ
from wymiary import W as BOK_W, D as DX, AP_OS
X0, X1 = 4.0 + DX, 96.0 + DX                       # zawias (między knykciami długich zawiasów ścianek)
KON, N_WEW = 18.0, 6                     # skrajne knykcie, ile wewnętrznych
RURA_D, RURA_DW = 8.0, 5.6
KAN_B = 9.0                              # szerokość kanałów na przewody (autor 2026-12-30: „Tak, poszerz”; było 6 × 2,6 / 2,8 — 8 żył: 5 V, GND do Ø2,1, 3,3 V, SDA, SCL, diody, 2 serwa — nie wchodziło)
RURA = (X0 + 2.0 + KAN_B, X1 - 2.0 - KAN_B)                      # rurka: x od (koniec w knykciu segmentu) do (opór w knykciu sześciokąta)
OS_Y = 299.2                             # oś zawiasu w układzie segmentu 2 (y); lico sześciokąta staje 0,2 mm za końcem ścianek
W_LICO = -0.8                            # ściana 0 wieży (y); po zamknięciu 0,2 mm nad blatem
YC, XC = W_LICO + W.AP, BOK_W / 2             # środek wieży
YH = AP_OS - 4.0                                # środek sześciokąta = oś pudełka
SR_SL, SR_PIL = 6.0, 1.3                 # słupki pod wkręty wieży: promień, otwór Ø2,6


def pudlo(x0, x1, y0, y1, z0, z1): return m3.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])
def walec_x(r, x0, x1, n=64): return m3.Manifold.cylinder(x1 - x0, r, r, n).rotate([0, 90, 0]).translate([x0, 0, ZO])
def kropla_x(r, x0, x1):
    k = m3.CrossSection.circle(r, 64) + m3.CrossSection([[(-r * 0.7071, r * 0.7071), (0, r * 1.4142), (r * 0.7071, r * 0.7071), (0, 0)]])
    return k.extrude(x1 - x0).transform([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, ZO]])

def knykcie():
    """[(x0, x1, czyj)] od x = 96 do 4; czyj 0 = sześciokąt (ma komorę na przewody przy x = 96), 1 = segment 2 (otwarty koniec przy x = 4)"""
    w = (X1 - X0 - 2 * KON) / N_WEW; gr = [X1, X1 - KON] + [X1 - KON - w * (k + 1) for k in range(N_WEW)] + [X0]
    return [(gr[k + 1] + (LUZ / 2 if k < len(gr) - 2 else 0), gr[k] - (LUZ / 2 if k else 0), k % 2) for k in range(len(gr) - 1)]

def hexagon():                           # bok przy zawiasie poziomo (y = const)
    return m3.CrossSection([[(XC + HEX * math.cos(math.radians(60 * k)), YH + HEX * math.sin(math.radians(60 * k))) for k in range(6)]])

def z_wiezy(m):                          # układ wieży (ściana 0 w stronę +y, dół z = 0) → sześciokąt
    return W.odbij(m).rotate([0, 0, 180]).translate([XC, YC, T + KOLN])   # wieża odbita przy zapisie (autor 2026-12-24: LED po stronie nieba)

def slupki():
    out = []
    for c in W.USZY[0]:
        b = W.kat(W.D(c)); V = W.AIN / W.C18 * b; out.append((V, V - 3.6 * b))
    return out

def obrys_wiezy(d=0.0): return W.dziesieciokat(W.AP + d).rotate(180).translate([XC, YC])

def szesciokat():
    p = hexagon() - m3.CrossSection.square([400, 200]).translate([-150, -200 + 1.5]) - m3.CrossSection.square([X1 - X0 + 2 * LUZ, 40]).translate([X0 - LUZ, E - 40])
    p = p.extrude(T)
    # kołnierz: ściana jak wieża + słupki pod wkręty
    k = W.rura(-KOLN - 0.01, 0)
    for V, H in slupki(): k += W.pryzma(W.dziesieciokat(W.AIN + 0.5) ^ W.kolo(SR_SL, V), -KOLN - 0.01, 0)
    for V, H in slupki(): k -= W.pryzma(W.kolo(SR_PIL, H, 24), -KOLN + 1.0, 1)
    # róg przy pleksie trybów: dół kołnierza mija wargę boku u300 (1,05 mm nad pleksą), wyżej przechodzi skosem w ścięty róg wieży
    d = W.sciecie(k, W.LUZ_PLEKSA + 0.9).trim_by_plane((0, 0, -1.0), 5.0)                          # z −14 … −5
    s = [W.sciecie(k, W.LUZ_PLEKSA + 0.9 - 0.1 * (j + 1)).trim_by_plane((0, 0, 1.0), -5.0 + 0.2 * j).trim_by_plane((0, 0, -1.0), 4.8 - 0.2 * j) for j in range(8)]
    k = m3.Manifold.batch_boolean([d] + s + [W.sciecie(k).trim_by_plane((0, 0, 1.0), -3.4)], m3.OpType.Add)
    k = z_wiezy(k) - pudlo(-50, 150, -10, 0, 0, 2 * R + 0.45)
    for x0, x1, c in knykcie():
        if c == 1: k -= walec_x(R + LUZ + 0.05, x0 - LUZ, x1 + LUZ) + pudlo(x0 - LUZ, x1 + LUZ, -10, E + 0.05, -1, ZO)
    p += k
    for x0, x1, c in knykcie():
        if c == 0: p += walec_x(R, x0, x1) + pudlo(x0, x1, 0, E + 0.5, 0, ZO)
    p -= kropla_x(OTW / 2, X0 - 1, RURA[1]) + walec_x(3.5, RURA[1] - 0.01, X1 - 2)                 # otwór na rurkę, opór, komora Ø7
    p -= pudlo(RURA[1], X1 - 2, 0, E + 0.5, 1.8, 6.0) + pudlo(RURA[1], X1 - 2, E, 36, 1.8, 4.6)    # kanał przewodów w płycie, pod ścianą kołnierza
    p -= pudlo(RURA[1], X1 - 2, 28, 36, 1.8, T + 1)                                                # wyjście w środku kołnierza
    return p

def knykcie_segmentu():
    """(dodać, odjąć) do końca segmentu 2 — w układzie segmentu (oś y = OS_Y)"""
    d, o = m3.Manifold(), pudlo(X0 - LUZ, X1 + LUZ, -E, 20, -1, 20)
    for x0, x1, c in knykcie():
        if c == 1: d += walec_x(R, x0, x1) + pudlo(x0, x1, -E - 0.5, 0, 0, T)
    d -= kropla_x(OTW / 2, X0 - 1, X1 + 1)
    return d.translate([0, OS_Y, 0]), o.translate([0, OS_Y, 0])

def kanal_segmentu():                    # od końca rurki (KAN_B) do wnęki segmentu
    return (pudlo(X0 + 2, RURA[0], -E - 0.01, 0, 1.6, 4.4) + pudlo(X0 + 2, RURA[0] + 3, -30, -E + 0.01, 1.6, 4.4)).translate([0, OS_Y, 0])

def rura(): return (m3.Manifold.cylinder(RURA[1] - RURA[0], RURA_D / 2, RURA_D / 2, 48) - m3.Manifold.cylinder(200, RURA_DW / 2, RURA_DW / 2, 48).translate([0, 0, -1]))
def rura_w_osi(): return rura().rotate([0, 90, 0]).translate([RURA[0], 0, ZO])

def na_segment(m, kat=90.0):             # sześciokąt → układ segmentu 2; kat 90 = pudełko zamknięte, 0 = otwarte (płasko)
    return m.translate([0, 0, -ZO]).rotate([kat, 0, 0]).translate([0, OS_Y, ZO])

def kolory(p):
    """(baza, białe ścieżki od spodu, biała warstwa od góry)"""
    ob = hexagon() ^ m3.CrossSection.square([400, 400]).translate([-150, E + 2])
    cs = sciezki_2d(sciezki_w_obszarze(ob.offset(-MARG - 1, m3.JoinType.Miter), 503))
    spod = cs.extrude(WGL + 0.01).translate([0, 0, -0.01]) ^ p
    pole = ob.offset(-RAMKA, m3.JoinType.Miter) - obrys_wiezy(1.5)
    cw = sciezki_2d(sciezki_w_obszarze(pole.offset(-MARG, m3.JoinType.Miter), 504))
    gora = (pole - cw).extrude(WGL + 0.01).translate([0, 0, T - WGL]) ^ p
    return p - spod - gora, spod, gora

def zapisz(m, nazwa, katalog=OUT):
    m = W.do_stl(m); me = m.to_mesh(); t = trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False)
    f = os.path.join(katalog, nazwa); t.export(f); b = m.bounding_box()
    print(f'  {nazwa:44s} {b[3]-b[0]:6.1f} × {b[4]-b[1]:6.1f} × {b[5]-b[2]:5.1f} mm  {m.volume()/1000:6.1f} cm³  części {len(m.decompose())}  szczelne {trimesh.load(f).is_watertight}')


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    kol = lambda a, b: round((a ^ b).volume(), 3)
    H = szesciokat(); b, s, g = kolory(H)
    zapisz(b, 'szesciokat_tyl_baza.stl'); zapisz(s, 'szesciokat_tyl_sciezki_zewn.stl'); zapisz(g, 'szesciokat_tyl_bialy_wewn.stl'); zapisz(rura(), 'szesciokat_tyl_rura.stl')
    print('kontrole (mm³):')
    P1 = z_wiezy(W.pierscien1()); print('  wieża (pierścień 1) / sześciokąt:', kol(P1, H), '| rurka / sześciokąt:', kol(rura_w_osi(), H))
    for V, Hc in slupki():
        w = z_wiezy(W.pryzma(W.kolo(1.5, Hc, 24), -8.0, 3.0)); print('  wkręt M3 × 12: przechodzi przez ucho', kol(w, P1) == 0, '| trzyma w kołnierzu na', round(kol(w, H) / (math.pi * (1.5 ** 2 - 1.3 ** 2)), 1), 'mm')
    import segment_2cz as S2
    tacka, wz, *_ = S2.segment(2); SEG = tacka + wz
    dr = [m.translate([DX, 0, 0]) for m in (pudlo(85.2, 93.8, 0.5, 34, 1.9, 4.5), pudlo(85.2, 93.8, 30, 34, 2.3, 30), pudlo(20, 84, -1.5, 1.5, 5.5, 8.5), pudlo(83, 93, -1.5, 1.5, 5.5, 8.5), pudlo(85.2, 93.8, 0.5, 2.5, 3.8, 8))]
    print('  przewody: droga kołnierz → knykieć → oś wolna w sześciokącie:', [kol(x, H) for x in dr], '| oś → wnęka segmentu 2:', kol(pudlo(6.2 + DX, 14.8 + DX, 262, OS_Y - 0.5, 1.7, 4.3), tacka), kol(pudlo(6.6 + DX, 14.8 + DX, 262, 272, 1.8, 4.2), wz))
    WIEZA = z_wiezy(W.pryzma(W.dziesieciokat(W.AP), 0, W.KORP + W.DACH))
    print('  rurka / segment 2:', kol(na_segment(rura_w_osi(), 0), SEG))
    naj = max((kol(na_segment(H, a), SEG), kol(na_segment(WIEZA, a), SEG), a) for a in range(0, 91, 5))
    print('  otwieranie 0…90°: największa kolizja sześciokąta i wieży z segmentem 2:', naj)
    for nazwa, a in (('otwarte', 0), ('zamknięte', 90)):
        bb = na_segment(WIEZA, a).bounding_box(); print(f'  {nazwa}: wieża z od {bb[2]:.1f} (blat = 6), y od {bb[1]:.1f}')
    # ---------------- podgląd ----------------
    from PIL import Image, ImageDraw, ImageFont
    from render3d import render
    G, B, Z, D = '#d0a653', '#fbfaf5', '#b98a3a', '#7d6a4a'
    s2 = S2.segment(2); tb = s2[2]; wb = s2[3]
    seg = [(tb[0], D), (tb[2], B), (wb[0], D), (wb[1], B)]
    hexo = lambda a: [(na_segment(b, a), G), (na_segment(s, a), B), (na_segment(g, a), B), (na_segment(rura_w_osi(), a), '#c9ccd2')]
    im = Image.new('RGB', (1800, 1130), (246, 242, 233)); d = ImageDraw.Draw(im); fo = lambda n, r: ImageFont.truetype(n, r)
    im.paste(render(seg + hexo(0), 35, 42, 1180, 2.55, (XC, 262, 5), 860), (0, 60))
    im.paste(render(seg + hexo(0), 0, 90, 600, 4.6, (XC, 306, 5), 420), (1190, 90))
    im.paste(render(seg, 0, 90, 600, 4.0, (XC, 160, 5), 560), (1190, 560))
    d.text((20, 14), 'Tylny sześciokąt z wieżą: płyta + kołnierz + pełny zawias, pudełko otwarte (wieża staje na kołnierzu)', font=fo('arialbd.ttf', 26), fill=(40, 34, 24))
    f18 = fo('arial.ttf', 20)
    d.text((1190, 62), 'zawias z góry: na przemian sześciokąt / segment 2', font=f18, fill=(40, 34, 24))
    d.text((1190, 530), 'segment 2 z góry: gładki blat (gniazda tabliczek są w segmencie 3)', font=f18, fill=(40, 34, 24))
    d.text((20, 940), '• wieża: 4 wkręty M3 × 12 od środka wieży w słupki kołnierza\n• oś: rurka Ø8 × 70, przewody z kołnierza kanałem w płycie do rurki i dalej do wnęki segmentu 2\n'
                      '• rurkę wsunąć od wolnej strony segmentu 2, zanim dojdzie sąsiednia ścianka\n• wierzch segmentu 2: z tyłu języczek w szparę, z przodu 2 wkręty', font=f18, fill=(40, 34, 24), spacing=8)
    im.save(os.path.join(TU, 'podglad', 'szesciokat_tyl.png')); print('podgląd: cad/podglad/szesciokat_tyl.png')
