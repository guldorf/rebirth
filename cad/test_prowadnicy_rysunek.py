# REBIRTH — rysunek montażu testu przesuwanego segmentu wieży (autor 2027-01-01: „przesuwanie — pokaż na rysunku, jak to zrobić”).
# Części prosto z plików: wieza/test_prowadnicy, segmenty_gwiazdy/segment_1_*, wieza/slizg_L. Mikroprzełącznik poglądowo (obrys W.MIKRO).
# Układ ściany: u (w lewo, patrząc z zewnątrz), v w górę, g w głąb wieży. Uruchom: python cad/test_prowadnicy_rysunek.py
import os, math, io, contextlib
import numpy as np, manifold3d as m3, trimesh
with contextlib.redirect_stdout(io.StringIO()): import wieza as W
from scianka_wzor import wczytaj
from render3d import render
from PIL import Image, ImageDraw, ImageFont
TU = os.path.dirname(os.path.abspath(__file__)); st = lambda f: wczytaj(os.path.join(TU, 'stl', f))
V0 = W.SEG_V_DOL; C = m3.Manifold.cube
SCI = st('wieza/test_prowadnicy.stl')                                  # ścianka: odbita (jak w druku), wyśrodkowana → układ ściany
n = W.os_sciany(4)[0] * np.array([-1.0, 1.0])                           # normalna ściany 4 po odbiciu (jak w pliku)
t = np.array([n[1], -n[0]])                                             # (u, v, g) prawoskrętne, jak w W.na_scianie
SCI = SCI.transform(np.array([[t[0], t[1], 0, 0], [0, 0, 1, 0], [-n[0], -n[1], 0, 0]], float))
b = SCI.bounding_box(); SCI = SCI.translate([-(b[0] + b[3]) / 2, W.Z1 - b[1], -b[2]])   # wycinek jest symetryczny względem środka ściany
SEGC, SEGZ, SL = st('segmenty_gwiazdy/segment_1_czarny.stl'), st('segmenty_gwiazdy/segment_1_zloty.stl'), W.slizg_druk('L')
RC = (-8.9, 166.5)                                                      # oś rolki (u, v): pod garbem, gdy segment jest w górze
def mikro(wcisk=True):
    """obrys 12,8 × 5,8 × 6,5, dźwignia zamocowana u góry, rolka u dołu po stronie ślizgu"""
    u0, u1, v0, v1, g0, g1 = W.MIKRO; k = C([u1 - u0, v1 - v0, g1 - g0]).translate([-u1, v0, g0]); gs = (g0 + g1) / 2; uc = RC[0] if wcisk else RC[0] + 0.9
    dz = W.wiel([(-u0 + 0.2, v1 - 1.5), (-u0 + 0.6, v1 - 1.5), (uc - 0.2, RC[1] + 0.3), (uc - 0.7, RC[1] + 0.3)]).extrude(3.2).translate([0, 0, gs - 1.6])
    ro = m3.Manifold.cylinder(3.2, 2.4, 2.4, 40).translate([uc, RC[1], gs - 1.6])
    nog = sum((C([3.5, 0.6, 3.0]).translate([-u1 - 3.5, v, gs - 1.5]) for v in (v0 + 1.3, (v0 + v1) / 2, v1 - 1.9)), m3.Manifold())
    return k, dz + ro, nog


if __name__ == '__main__':
    w = lambda m, g=0: m.translate([0, V0 + g, 0]); k, r, nz = mikro(); S = W.SKOK
    for du in (-.6, -.4, 0, .4, .6): print('du', du, 'segment / ścianka', round((w(SEGC).translate([du, 0, 0]) ^ SCI).volume(), 2), 'ślizg', round((w(SL).translate([du, 0, 0]) ^ SCI).volume(), 2))
    print('w górze: segment, ślizg / ścianka', round((w(SEGC, S) ^ SCI).volume(), 3), round((w(SL, S) ^ SCI).volume(), 3), '| mikro / ścianka', round((k ^ SCI).volume(), 2), '| ślizg / obudowa mikro', max(round((w(SL, d) ^ k).volume(), 2) for d in np.linspace(0, S, 32)))
    print('rolka / garb w górze', round((w(SL, S) ^ r).volume(), 3), 'w trakcie najwięcej', max((round((w(SL, d) ^ r).volume(), 1), round(float(d), 1)) for d in np.linspace(0, S, 63)), '| opuszczony', round((w(SL) ^ r).volume(), 3))
    od = lambda m, g=0.0: m.translate([0, 0, g]).rotate([90, 0, 0])     # v w górę obrazu; azymut 0 = patrzymy od środka wieży
    TLO, INK = (246, 242, 233), (40, 34, 24); fo = lambda n_, b_=0: ImageFont.truetype('arialbd.ttf' if b_ else 'arial.ttf', n_)
    SC, CZ, ZL, PO, NB, RO, SR = '#d6cbb0', '#2c2c2e', '#e0b040', '#ef8f2c', '#5570a5', '#e03c31', '#b8b8b8'
    I = Image.new('RGB', (1800, 1500), TLO); d = ImageDraw.Draw(I); PW, PH = 880, 560
    def panel(nr, x, y, tyt, cz, az, el, sk, sr, strz=(), opisy=(), wys=PH):
        sw = (-0.35, 0.4, 0.85)                                         # światło w układzie patrzącego: z lewej, z góry
        I.paste(render(cz, az, el, PW, sk, sr, wys, swiatlo=sw, tlo=(236, 230, 216)), (x, y + 56))
        d.ellipse([x + 4, y + 6, x + 46, y + 48], fill='#8a6a2c'); d.text((x + 25, y + 27), str(nr), font=fo(28, 1), fill='white', anchor='mm'); d.text((x + 58, y + 27), tyt, font=fo(27, 1), fill=INK, anchor='lm')
        A, E = math.radians(az), math.radians(el); pr = np.array([math.cos(A), math.sin(A), 0]); wg = np.array([-math.sin(A) * math.cos(E), math.cos(A) * math.cos(E), -math.sin(E)]); go = np.cross(pr, wg)
        def P(u, v, g):
            q = np.array([u, -g, v]) - np.array(sr, float); return x + PW / 2 + q @ pr * sk, y + 56 + wys / 2 - q @ go * sk
        for a_, b_ in strz:
            p, q = np.array(P(*a_)), np.array(P(*b_)); k_ = (q - p) / np.linalg.norm(q - p); m_ = np.array([-k_[1], k_[0]])
            d.line([tuple(p), tuple(q - k_ * 14)], fill='#1d6fb8', width=9); d.polygon([tuple(q), tuple(q - k_ * 26 + m_ * 16), tuple(q - k_ * 26 - m_ * 16)], fill='#1d6fb8')
        for (tx, ty), s_, cel in opisy:
            bb = d.multiline_textbbox((x + tx, y + ty), s_, font=fo(23), spacing=5); c_ = P(*cel); px = bb[2] + 6 if c_[0] > bb[2] else bb[0] - 6 if c_[0] < bb[0] else (bb[0] + bb[2]) / 2
            py = (bb[1] + bb[3]) / 2 if not bb[0] <= c_[0] <= bb[2] else (bb[3] + 4 if c_[1] > bb[3] else bb[1] - 4)
            d.line([(px, py), c_], fill=INK, width=2); d.ellipse([c_[0] - 5, c_[1] - 5, c_[0] + 5, c_[1] + 5], fill=INK); d.multiline_text((x + tx, y + ty), s_, font=fo(23), fill=INK, spacing=5)
    d.text((16, 30), 'Test przesuwania segmentu wieży', font=fo(38, 1), fill=INK, anchor='lm')
    d.text((16, 76), 'Do wydruku: test_prowadnicy, segment_1 (czarny + złoty), slizg_L_proby_2_3_4. Do tego mały mikroprzełącznik z rolką i klej na gorąco.', font=fo(24), fill=INK, anchor='lm')
    X1, X2, Y1, Y2 = 10, 910, 110, 760
    seg = lambda g_, s_=0: [(od(w(SEGC, s_), g_), CZ), (od(w(SEGZ, s_), g_ - 0.02), ZL)]
    panel(1, X1, Y1, 'Od przodu: segment w tor, szyjką przez szczelinę', [(od(SCI), SC)] + seg(-34), 222, 16, 6.3, (0, 10, 147),
          [((0, 131, -28), (0, 131, -9))], [((20, 480), 'z tyłu segmentu\njest szyjka', (18.5, 124, -33)), ((665, 90), 'ścianka wieży\n(test_prowadnicy)', (-21, 180, 3)), ((690, 430), 'szczelina', (0, 128, 2.5))])
    panel(2, X2, Y1, 'Od tyłu: ślizg na szyjkę, klej od tyłu w otwór', [(od(SCI), SC), (od(w(SL), 26), PO)] + seg(0), -38, 16, 6.3, (0, -14, 147),
          [((0, 131.6, 27), (0, 131.6, 6))], [((590, 300), 'garb w stronę podkładki,\nbliżej góry', (-7, 139.5, 36)), ((610, 520), 'ślizg nie może się\nprzykleić do ścianki', (4, 116, 30)), ((20, 90), 'podkładka pod\nmikroprzełącznik', (-14, 178, 5))])
    panel(3, X1, Y2, 'Podnieś segment do końca i przyklej mikroprzełącznik', [(od(SCI), SC), (od(w(SL, S)), PO), (od(k), NB), (od(r), RO), (od(nz), SR)] + seg(0, S), 0, 12, 7.0, (0, -8, 147), (),
          [((20, 130), 'mikroprzełącznik\nna klej na gorąco,\nna podkładce', (-15, 172, 10)), ((20, 400), 'rolka tuż pod\ngarbem, lekko\ndociśnięta', (-8.9, 165.5, 9)), ((660, 180), 'garb ślizgu', (-7.5, 171, 9)), ((660, 470), 'ślizg jeździ\nswobodnie', (4, 146, 6))])
    # 4: zbliżenie, dwa położenia obok siebie
    _, r0, _ = mikro(False); x, y = X2, Y2
    d.ellipse([x + 4, y + 6, x + 46, y + 48], fill='#8a6a2c'); d.text((x + 25, y + 27), '4', font=fo(28, 1), fill='white', anchor='mm'); d.text((x + 58, y + 27), 'Tak ma działać (widok od tyłu)', font=fo(27, 1), fill=INK, anchor='lm')
    for j, (s_, rr, t1, t2) in enumerate(((0, r0, 'na dole', 'rolka wolna'), (S, r, 'w górze', 'klik, rolka podpiera garb'))):
        ok = C([44, 66, 40]).translate([-24, 119, -2])
        I.paste(render([(od(SCI ^ ok), SC), (od(w(SEGC, s_) ^ ok), CZ), (od(w(SL, s_) ^ ok), PO), (od(k), NB), (od(rr), RO), (od(nz), SR)], 0, 6, 430, 7.2, (-2, 0, 152), 470, swiatlo=(-0.35, 0.4, 0.85), tlo=(236, 230, 216)), (x + 450 * j, y + 56))
        d.text((x + 215 + 450 * j, y + 552), t1, font=fo(27, 1), fill=INK, anchor='mm'); d.text((x + 215 + 450 * j, y + 586), t2, font=fo(24), fill=INK, anchor='mm')
    d.text((16, 1408), 'Sprawdź: 20 razy w górę i w dół. W górze ma kliknąć i zostać, przy lekkim pociągnięciu ma zejść.', font=fo(25, 1), fill=INK, anchor='lm')
    d.text((16, 1446), 'Opada: przesuń mikroprzełącznik bliżej ślizgu. Nie da się podnieść do końca: odsuń go trochę. Nie klika: przesuń go wyżej albo niżej.', font=fo(24), fill=INK, anchor='lm')
    I.save(os.path.join(TU, 'podglad', 'test_prowadnicy.png')); print('cad/podglad/test_prowadnicy.png')
