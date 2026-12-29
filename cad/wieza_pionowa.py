# REBIRTH — wieża, WARIANT 2 (autor 2026-12-23): pionowe ścieżki jak na baterii pierwiastka (cad/bateria_kostka.py) — idą prosto w górę,
# ze skokami pod 45° na sąsiedni tor, BEZ kropek na końcach, na zmianę wypukłe i wklęsłe. Wariant 1 (skos 30°, cad/wieza.py) zostaje bez zmian.
# ZATWIERDZONY przez autora 2026-12-23 — wariant 1 jest nieużywany.
# Kształt wieży, zawiasy, łączenia i kanał LED są wspólne (z cad/wieza.py), inny jest tylko wzór.
# Pliki: cad/stl/wieza_v2/ (pierścienie 1 i 3, klapka kryptexu, klucz zasilania — każda para baza + ścieżki = 1 obiekt).
# Reszta części (pierścień 2, segmenty, kielich, wkładka klucza …) z cad/stl/wieza i cad/stl/kryptex.
# Uruchom: python cad/wieza_pionowa.py [podglad]   (podglad = tylko obrazek cad/podglad/wieza_v2.png)
import os, sys, math, random, functools
import numpy as np, manifold3d as m3, trimesh
import wieza as W, kryptex_klapka as KK

TU = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(TU, 'stl', 'wieza_v2')
TOR_N = 6                          # torów na ścianę (co ok. 6,8 mm; na baterii 8 torów na 30 mm)
P = W.BOK / TOR_N
ODST = 0.68 * P                    # najmniejsza odległość osi dwóch ścieżek (równoległe skoki sąsiadów mają 0,71 · P)
ZIARNO, PROBY = 7, 14
W.REL_H, W.REL_R, W.REL_K = 0.4, 1.015, 1.015      # ścieżka 2,03 mm (autor 2026-12-23: dwa razy +20 %; było 1,4 → 1,69), 0,4 mm ponad / pod licem. Po zmianie sprawdzić szczelność plików
_RL = (W.REL_R ** 2 + W.REL_H ** 2) / (2 * W.REL_H)
W.LUK = [(h, math.sqrt(_RL ** 2 - (_RL - W.REL_H + h) ** 2)) for h in (0.0, 0.1, 0.2, 0.28, 0.34, 0.385)]
W.SZER = 1.4                       # tylko do odstępów od otworów — układ ścieżek zostaje ten sam co przy 1,4


def _losuj(ziarno):
    rnd = random.Random(ziarno); S, V, wolne = W.siatka(); odl = np.full(S.shape, 999.0); wyn = {1: [], 3: [], 'K': []}
    X = lambda k: 1.5 * W.BOK + (k + 0.5) * P
    for ob in (1, 3, 'K'):
        a0, a1 = W.S_ZAKR[ob]; k0, k1 = round((a0 / W.BOK - 1.5) * TOR_N), round((a1 / W.BOK - 1.5) * TOR_N) - 1
        z0, z1 = W.ZAKRESY_V[1 if ob == 1 else 3]; zd, zg = (z0, W.Z1) if ob == 1 else (W.Z2, z1)    # przy środkowym pierścieniu część ścieżek dochodzi do łączenia
        for pr in range(1500):
            k = rnd.randint(k0, k1); dlm = (0.55 * (z1 - z0) if pr < 350 else 16 if pr < 900 else 9)      # najpierw długie, potem wypełnianie
            v0 = zd if rnd.random() < 0.45 else rnd.uniform(z0, z1 - dlm)
            v1 = zg if rnd.random() < 0.4 else rnd.uniform(v0 + dlm, max(v0 + dlm, z1))
            if v1 > zg or 0 < zg - v1 < 0.1: continue
            pts = [(X(k), v0)]; v = v0
            for _ in range(rnd.choice([0, 1, 1, 2, 2, 3])):
                if v1 - v - P - 8 <= 0: break
                vj = rnd.uniform(v + 4, v1 - P - 4); ki = rnd.choice([-1, 1])
                if not k0 <= k + ki <= k1: break
                pts += [(X(k), vj), (X(k + ki), vj + P)]; k += ki; v = vj + P
            pts.append((X(k), v1))
            q = np.concatenate([np.linspace(a, b, max(2, int(math.dist(a, b)) + 1)) for a, b in zip(pts[:-1], pts[1:])])
            i, j = np.rint(q[:, 0]).astype(int), np.clip(np.rint(q[:, 1]).astype(int), 0, S.shape[1] - 1)
            if not wolne[i, j].all() or odl[i, j].min() < ODST + 0.4: continue        # 0,4: siatka co 1 mm
            wyn[ob].append((pts, False, False))
            for a, b in zip(pts[:-1], pts[1:]):
                dx, dy = b[0] - a[0], b[1] - a[1]; t = np.clip(((S - a[0]) * dx + (V - a[1]) * dy) / (dx * dx + dy * dy), 0, 1)
                odl = np.minimum(odl, np.hypot(a[0] + t * dx - S, a[1] + t * dy - V))
    return wyn


@functools.lru_cache(None)
def sciezki_pion():
    """najgęstszy z PROBY losowań (jak na baterii)"""
    return max((_losuj(ZIARNO * 100 + i) for i in range(PROBY)), key=lambda w: sum(W.miara(w[o])[1] for o in w))


# Nad wnękami (autor 2026-12-23): paski idą TYLKO prosto w górę; łuki „w górę, w bok i w dół” są tylko na bębnie i wkładkach (beben.wzor).
# Tak samo nad prawdziwym oknem (ściana 0), żeby go nie zdradzały — dlatego wszystkie wklęsłe (na ścianie 0 wieża leży na blacie).
NAD = ((17.0, None), (11.0, None), (4.6, 73.5))        # (±u, góra; None = do łączenia); środkowe kończą się pod otworem śruby (ściana 0) i korby (ściana 8)
WNEKI = (0,) + W.OKNA_IMIT

def luki():
    wyn = []
    for i in WNEKI:
        s = (i if i > 1 else i + 10) * W.BOK
        for u, v in NAD: wyn += [[(s + z * u, W.OKNO[2] - 1.5), (s + z * u, v or W.Z1)] for z in (-1, 1)]
    return wyn

def _przytnij(pts):
    """fragmenty ścieżki poza ścianami z wnęką (dłuższe niż 9 mm)"""
    out, cur = [], []
    q = [np.array(a) + t * (np.array(b) - np.array(a)) for a, b in zip(pts[:-1], pts[1:]) for t in np.arange(0, 1, 0.1 / math.dist(a, b))] + [np.array(pts[-1])]
    wezly = {(round(x, 3), round(y, 3)) for x, y in pts}
    for p in q:
        if any(abs((p[0] - i * W.BOK + 5 * W.BOK) % (10 * W.BOK) - 5 * W.BOK) < W.BOK / 2 + 1.6 for i in WNEKI): out.append(cur); cur = []
        else: cur.append(p)
    out.append(cur); wyn = []
    for c in out:
        if len(c) < 2: continue
        k = [c[0]] + [p for p in c[1:-1] if (round(p[0], 3), round(p[1], 3)) in wezly] + [c[-1]]; k = [tuple(map(float, p)) for p in k]
        if W.dlugosc(k) >= 9 and all(math.dist(a, b) > 0.3 for a, b in zip(k[:-1], k[1:])): wyn.append(k)
    return wyn


@functools.lru_cache(None)
def ciete():
    """(ścieżki, typy) po wymianie wzoru na ścianach z wnęką na łuki; typ wypukła / wklęsła jak w całej ścieżce"""
    L, T = {}, {}
    for o, linie in sciezki_pion().items():
        L[o], T[o] = [], []
        for l, ty in zip(linie, typy_pion()[o]):
            for k in (_przytnij(l[0]) if o == 1 else [l[0]]): L[o].append((k, False, False)); T[o].append(ty)
    L[1] += [(l, False, False) for l in luki()]; T[1] += ['wkl'] * len(luki())
    return L, T


@functools.lru_cache(None)
def typy_pion():
    """wypukłe / wklęsłe na przemian z sąsiadami; zawsze wklęsłe na ścianie 0 (na niej wieża leży na blacie) i na kluczu zasilania;
    ścieżki stykające się przez środkowy pierścień w tym samym torze mają ten sam typ"""
    LIN = sciezki_pion(); el = [(o, k) for o in (1, 3, 'K') for k in range(len(LIN[o]))]; us = W.SC_USB * W.BOK + W.KL_U
    doly = {round(LIN[1][k][0][-1][0], 2): (1, k) for k in range(len(LIN[1])) if LIN[1][k][0][-1][1] == W.Z1}
    para = {(o, k): doly.get(round(LIN[o][k][0][0][0], 2)) for o, k in el if o != 1 and LIN[o][k][0][0][1] == W.Z2}
    q = {e: np.concatenate([np.linspace(a, b, max(2, int(math.dist(a, b) / 2) + 1)) for a, b in zip(LIN[e[0]][e[1]][0][:-1], LIN[e[0]][e[1]][0][1:])]) for e in el}
    typ = {}
    zakaz = lambda p: p[:, 0].max() > 9.5 * W.BOK - 2.5 or ((abs(p[:, 0] - us) < W.KL_W / 2 + 3) & (p[:, 1] < W.KL_V0 + W.KL_H + 3)).any()
    for e in el:
        if zakaz(q[e]):
            typ[e] = -1
            if para.get(e): typ[para[e]] = -1
    for e in sorted((e for e in el if e not in typ), key=lambda e: (q[e][:, 0].mean(), q[e][:, 1].mean())):
        if e in typ: continue
        if para.get(e) in typ: typ[e] = typ[para[e]]; continue
        g = sum(z / max(math.sqrt(((q[e][:, None] - q[r][None]) ** 2).sum(-1).min()), 4.0) ** 2 for r, z in typ.items() if r != e)
        typ[e] = 1 if g <= 0 else -1
        if para.get(e): typ[para[e]] = typ[e]
    return {o: ['wyp' if typ[(o, k)] > 0 else 'wkl' for k in range(len(LIN[o]))] for o in (1, 3, 'K')}


_pasek = W.bryla_paska
W.bryla_paska = lambda l, prz: _pasek((l[0], False, False), prz)      # bez kropek także na dachu
W.sciezki_skos, W.typy_paskow = (lambda: ciete()[0]), (lambda: ciete()[1])


def zapisz_pare(baza, sc, nazwa, obrot, dz=True):
    baza, sc = W.odbij(baza), W.odbij(sc)                  # autor 2026-12-24: LED po stronie nieba
    bb = (baza.rotate([180, 0, 0]) if obrot else baza).bounding_box(); d = [-(bb[0] + bb[3]) / 2, -(bb[1] + bb[4]) / 2, -bb[2]]
    for m, n in ((baza, nazwa + '_baza.stl'), (sc, nazwa + '_sciezki.stl')):
        mm = W.do_stl((m.rotate([180, 0, 0]) if obrot else m).translate(d)); me = mm.to_mesh()
        trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False).export(os.path.join(OUT, n))
        b = mm.bounding_box(); t = trimesh.load(os.path.join(OUT, n))
        print(f'  {n:32s} {b[3]-b[0]:6.1f} × {b[4]-b[1]:6.1f} × {b[5]-b[2]:6.1f} mm {mm.volume()/1000:7.2f} cm³  szczelny po wczytaniu: {t.is_watertight}')


def nawis(nazwa, gladka, para, obrot):
    """pole powierzchni licowej z nawisem > 55° dodane przez ścieżki (mm²)"""
    w = []
    for m in (gladka, para[0] + para[1]):
        me = (m.rotate([180, 0, 0]) if obrot else m).to_mesh(); t = trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False)
        c, n = t.triangles_center, t.face_normals
        w.append(t.area_faces[(np.hypot(c[:, 0], c[:, 1]) > W.AP - 1.2) & (n[:, 2] < -math.sin(math.radians(55))) & (c[:, 2] > t.bounds[0, 2] + 0.05)].sum())
    print(f'  nawisy > 55° na licu, {nazwa}: gładka {w[0]:.1f}, ze ścieżkami {w[1]:.1f} mm²')


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); os.makedirs(OUT, exist_ok=True)
    LIN, TYP = ciete()
    for o, n in ((1, 'pierścień 1'), (3, 'pierścień 3'), ('K', 'klapka')):
        m = W.miara(LIN[o]); print(f'{n}: {m[0]} ścieżek, {m[1]} mm, {m[2]} zgięć, wypukłe {TYP[o].count("wyp")}, wklęsłe {TYP[o].count("wkl")}')
    P1, P2, P3 = W.pierscien1(), W.pierscien2(), W.pierscien3(); BS, LS, LOK = W.sciezki_scian(); BD, _ = W.sciezki_dachu()
    A1, A3, AD = W.zloz(P1, BS[1], True), W.zloz(P3, BS[3], True), W.zloz(W.dach(), BD, True); KL = KK.klapka()

    # ---------------- podgląd (python wieza_pionowa.py pliki = bez obrazka) ----------------
    if 'pliki' not in sys.argv:
        from PIL import Image, ImageDraw, ImageFont
        from render3d import render
        ZL, SR, BI, CZ = '#c9a24a', '#9d9da3', '#f7f5ee', '#2b2b2f'
        seg = m3.Manifold.batch_boolean([W.segment_w_wiezy(i, False)[0] for i in W.SCIANY_SEG], m3.OpType.Add)
        import wneki_imitacje as WI, beben as BE
        wn = [(q, k) for m in [WI.para(n) for n in WI.GRUPY] + [(BE.beben(),) + BE.drzwi()] for q, k in zip(m, ('#8a6b45', ZL, BI))]
        cz = wn + [(A1[0], ZL), (A1[1], BI), (P2, SR), (seg, CZ), (A3[0], ZL), (A3[1], BI), (AD[0], ZL), (AD[1], BI), (KL[0], ZL), (KL[1], BI)]
        odb = lambda c: [(W.odbij(q), k) for q, k in c]        # podgląd taki jak druk: LED po stronie nieba
        ar = Image.new('RGB', (1900, 960), (246, 242, 233)); d = ImageDraw.Draw(ar); f = lambda n, b='': ImageFont.truetype(rf'C:\Windows\Fonts\arial{b}.ttf', n)
        d.text((30, 22), 'Wieża, wariant 2 — pionowe ścieżki jak na baterii: raz wypukłe, raz wklęsłe (0,4 mm), bez kropek', font=f(28, 'bd'), fill='#2a241c')
        for x, az in ((10, 288), (560, 108)): ar.paste(render(odb(cz), az, 16, 540, 2.95, (0, 0, 128), 860), (x, 80))
        ar.paste(render(odb([(A1[0], ZL), (A1[1], BI)] + wn), 108, 10, 740, 7.4, (0, 0, 58), 780), (1130, 90)); d.text((1130, 885), 'dolny pierścień: wnęki osobno, nad nimi paski prosto w górę', font=f(22), fill='#5a5146')
        ar.save(os.path.join(TU, 'podglad', 'wieza_v2.png')); print('podgląd: cad/podglad/wieza_v2.png')
    if 'podglad' in sys.argv: sys.exit()

    # ---------------- pliki ----------------
    print('pliki (cad/stl/wieza_v2):')
    KZ, KWK = W.klucz_zasilania(), W.klucz_wklad(); lk = LOK[(1, W.SC_USB)]
    assert (lk[0] ^ KZ).volume() < 1e-6, 'wypukła ścieżka na kluczu'
    KZp = W.zloz(KZ, (m3.Manifold(),) + lk[1:])
    # Autor 2026-12-29: filament duo ma inny kolor z przodu i z tyłu, więc KAŻDA część leży w pliku tak, jak stoi w wieży: dołem do stołu
    # i odwrócona w tę samą stronę (góra stołu drukarki = ściana 0). Dwa nawisy przy samym stole mają wbudowany klocek podporowy (szczelina 0,2).
    ucho_kl = (KK.ucho_2d() - KK.pas(KK.SCIANY_KL).offset(0.4)).extrude(KK.UCHO_Z0 - 0.2 - KK.KL_Z0).translate([0, 0, KK.KL_Z0])      # pod uchem popychacza
    v0 = KZ.bounding_box()[1]
    trzp = m3.Manifold.cube([W.ST_W - 1.0, W.ST_V0 + W.KL_OFF - 0.2 - v0, W.KL_L - W.GR - 0.4]).translate([W.KL_U - (W.ST_W - 1.0) / 2, v0, W.GR + 0.4])   # pod trzpieniem klucza
    nsc = lambda m: W.na_scianie(W.SC_USB, m)
    print('  klocki podporowe / części (mm³):', round((ucho_kl ^ (KL[0] + KL[1])).volume(), 3), round((trzp ^ KZ).volume(), 3))
    zapisz_pare(*A1, 'wieza_1_dol', False); zapisz_pare(*A3, 'wieza_3_pierscien', False); zapisz_pare(*AD, 'wieza_4_dach', False)
    zapisz_pare(KL[0] + ucho_kl, KL[1], 'klapka_kryptexu', False); zapisz_pare(nsc(KZp[0] + trzp), nsc(KZp[1]), 'klucz_zasilania', False)
    for f in ('wieza_3_gora_baza.stl', 'wieza_3_gora_sciezki.stl'):          # stara wersja z dachem, drukowana do góry nogami
        if os.path.exists(os.path.join(OUT, f)): os.remove(os.path.join(OUT, f))

    # ---------------- kontrole ----------------
    kol = lambda a, b: round((a ^ b).volume(), 3); R1, R3, K_ = A1[0] + A1[1], A3[0] + A3[1] + AD[0] + AD[1], KL[0] + KL[1]
    print('kontrole (mm³): baza / ścieżki', [kol(*x) for x in (A1, A3, AD, KL, KZp)], '| dach / pierścień 3', kol(AD[0], A3[0]), '| pierścienie 1/2, 2/3', kol(R1, P2), kol(P2, R3))
    print('  klapka zamknięta / pierścień 2, 3:', kol(K_, P2), kol(K_, R3), '| otwarta 25, 50, 75°:',
          [(kol(o, R3), kol(o, P2)) for th in (25, 50, 75) for o in [K_.translate([-KK.H[0], -KK.H[1], 0]).rotate([0, 0, th * (1 if KK.TH[-1] > 0 else -1)]).translate([KK.H[0], KK.H[1], 0])]])
    print('  klucz zasilania / pierścień 1:', kol(W.na_scianie(W.SC_USB, KZp[0] + KZp[1] + KWK), R1), '| profil LED / pierścienie 1, 3:', kol(W.profil_led(), R1), kol(W.profil_led(), R3))
    y0 = max((A + B).bounding_box()[4] for A, B in (A1, A3, KL)); print(f'  ściana 0 (leży na blacie) wystaje ponad lico: {y0 - W.AP:.3f} mm')
    nawis('pierścień 1', P1, A1, False); nawis('pierścień 3', P3, A3, False)
