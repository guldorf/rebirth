# REBIRTH — prawdziwe części do modelu 3D na stronie (docs/model.html), autor 2026-12-31: „ma jeszcze stare modele, np. klapkę od pogo
# czy mocowanie wieży”. Zamiast brył rysowanych ręcznie model bierze siatki wprost z plików do druku (cad/stl) i z klapka_slotow.py.
# Każda część: ramka (grupa w modelu, w której leży), id części z legendy, kolor, siatka uproszczona o 0,06 mm.
# Wynik: docs/model_czesci.bin = [uint32 długość nagłówka][nagłówek JSON][wierzchołki int16 × 1/80 mm + trójkąty uint16/uint32].
# Ramki (układ modelu: x w prawo, y w górę, z do przodu; wierzch blatu y = 0):
#   plansza — świat; s4 — segment 4 od osi 3|4; s6 — ścianka 6 od osi 5|6; tyl — od osi zawiasu wieży; przod — od osi zawiasu zamka;
#   klapka — od środka klapki slotów; tryby — układ pleksy (u, −t, na zewnątrz); kolo_N — środek koła N; dach — wieża (dół korpusu y = 14)
# Uruchom po zmianie segmentów, sześciokątów, klapki slotów, zamka, trybów albo kielicha: python cad/model_czesci.py (montaz_3d.py robi to sam)
import os, sys, json, math, struct
import numpy as np, trimesh, manifold3d as m3
TU = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, TU)
ZL, JZ, BI, MO, CI = '#bfa463', '#cbb079', '#f4f1ea', '#b08a48', '#2a1d10'


def st(n, kat='stl'):
    t = trimesh.load(os.path.join(TU, kat, n)); t.merge_vertices()
    m = m3.Manifold(m3.Mesh(np.asarray(t.vertices, np.float32), np.asarray(t.faces, np.uint32)))
    assert not m.is_empty(), n
    return m


def zbierz():
    import klapka_slotow as K, szesciokat_tyl as T, zawias_zamka as Z, wieza as W
    from wymiary import W as SZ
    cz = []
    def d(ramka, id_, m, kolor, M=None):
        cz.append((ramka, id_, m if M is None else m.transform(np.asarray(M, float)[:3, :4]), kolor))
    seg = lambda x0, y=-6.0, z=150.0: [[1, 0, 0, x0], [0, 0, 1, y], [0, -1, 0, z]]                       # układ segmentu → model
    odw = lambda m: m.rotate([0, 180, 0]).translate([SZ, 0, 6])                                          # wierzch zapisany blatem do stołu
    PW = 'pudelko_wzor/'
    # blat: segmenty 1–4
    b, s = K.segment1_zewn(); dn, sc, ra = K.segment1_czesci(); S1 = seg(-2 * SZ)
    for id_, m, k in (('blat', b, ZL), ('blat', s, BI), ('sloty', dn, ZL), ('sloty', sc, BI), ('sloty', ra, ZL)): d('plansza', id_, m, k, S1)
    for n, ramka, S in ((2, 'plansza', seg(-SZ)), (3, 'plansza', seg(0)), (4, 's4', seg(0, -3.0))):
        for q, k in (('zewn_baza', ZL), ('zewn_sciezki', BI), ('zewn_bialy', BI)): d(ramka, 'blat', st(f'{PW}segment_{n}_{q}.stl'), k, S)
        for q, k in (('wewn_zlote', ZL), ('wewn_biale', BI)): d(ramka, 'blat', odw(st(f'{PW}segment_{n}_{q}.stl')), k, S)
    # ścianki 5 (pod trybami) i 6 (podniesiona)
    for q, k in (('baza', ZL), ('sciezki_zewn', BI), ('bialy_wewn', BI)):
        d('plansza', 'schowek', st(f'{PW}segment_5_{q}.stl'), k, seg(-3 * SZ)); d('s6', 'schowek', st(f'{PW}scianka_6_{q}.stl'), k, seg(-SZ, -3.0))
    for q, k in (('baza', ZL), ('bialy', BI)): d('plansza', 'schowek', odw(st(f'{PW}segment_5_pokrywka_{q}.stl')), k, seg(-3 * SZ))
    # tylny sześciokąt: płyta, kołnierz = mocowanie wieży, zawias z rurką
    H = [[1, 0, 0, -SZ / 2], [0, 0, 1, -T.ZO], [0, -1, 0, 0]]; t = st(PW + 'szesciokat_tyl_baza.stl')
    kn = t ^ T.pudlo(-200, 300, -20, T.R + 0.05, -1, 30); r = t - T.pudlo(-200, 300, -20, T.R + 0.05, -1, 30); g = T.pudlo(-300, 400, -50, 400, T.T + 0.01, 60)
    d('tyl', 'zawias-tyl', kn, ZL, H); d('tyl', 'tyl', r - g, ZL, H); d('tyl', 'podstawa', r ^ g, ZL, H)
    d('tyl', 'tyl', st(PW + 'szesciokat_tyl_sciezki_zewn.stl'), BI, H); d('tyl', 'tyl', st(PW + 'szesciokat_tyl_bialy_wewn.stl'), BI, H)
    d('tyl', 'zawias-tyl', T.rura_w_osi(), '#9a9a9a', H)
    # przedni sześciokąt z zamkiem: układ zamka (przód z = 12) → układ testu zawiasu → segment 2 → model, od osi zawiasu
    e = lambda p: np.array(Z.na_zamek(m3.Manifold.cube([1, 1, 1], True).translate(p)).bounding_box()).reshape(2, 3).mean(0)
    o = e([0, 0, 0]); A = np.eye(4); A[:3, :3] = np.array([e([100, 0, 0]) - o, e([0, 100, 0]) - o, e([0, 0, 100]) - o]).T / 100; A[:3, 3] = o
    na_test = np.linalg.inv(A); Mz = np.array([[-1, 0, 0, SZ / 2], [0, 0, 1, -Z.ZO], [0, 1, 0, 0], [0, 0, 0, 1.0]]) @ na_test; assert np.linalg.det(Mz[:3, :3]) > 0.99
    for q, k in (('baza', ZL), ('sciezki_zewn', BI), ('znacznik', '#e53935')): d('przod', 'zamek', st(f'{PW}szesciokat_przod_korpus_{q}.stl'), k, Mz)
    for q, k in (('baza', ZL), ('bialy_wewn', BI)): d('przod', 'zamek', st(f'{PW}szesciokat_przod_pokrywa_{q}.stl').rotate([180, 0, 0]).translate([0, 0, 2]), k, Mz)
    for q, k in (('zew', '#c9a24a'), ('srod', '#b8693a'), ('wewn', '#e0c06a')):                          # z pierścieni samo lico (1,2 mm) z glifami
        d('przod', 'zamek', st(f'zamek_pierscien_{q}.stl', 'wejscie').slice(11.6).simplify(0.05).extrude(1.2).translate([0, 0, 10.8]), k, Mz)
        d('przod', 'zamek', st(f'zamek_pierscien_{q}_glify.stl', 'wejscie').slice(11.6).simplify(0.03).extrude(0.8).translate([0, 0, 11.22]), CI, Mz)
    for q, k in (('srodek', CI), ('srodek_wpust', '#c9a24a')): d('przod', 'zamek', st(f'zamek_{q}.stl', 'wejscie').slice(11.6).simplify(0.03).extrude(1.2 if q == 'srodek' else 0.82).translate([0, 0, 10.8 if q == 'srodek' else 11.2]), k, Mz)
    # klapka slotów: zamknięta, układ klapki
    KM = [[-1, 0, 0, 0], [0, 0, 1, K.DNO_P - 6.0], [0, 1, 0, 0]]; w, zn = K.pokrywa(); n, s = K.rygle(0, 0)
    for m, k in ((K.obudowa(), JZ), (w, JZ), (zn, CI), (K.znacznik()[0], CI), (K.znacznik()[1], MO), (K.uchwyt(1), MO), (K.uchwyt(-1), MO), (n, MO), (s, MO), (K.pokretlo(), MO), (K.pokretlo_znak(), CI), (K.tarcza(K.KAT), '#b8693a')): d('klapka', 'sloty', m, k, KM)
    for i in range(3): d('klapka', 'sloty', K.suwak(*K.poz(i, 0)), '#a55a2e', KM)                        # suwaki na nowiu
    # tryby: koła na osiach, płyta, boki, szufladka
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        import schowek_tryby_boki as S, szufladka as SF, schowek_niebo as N
        nb = N.bryly()
    ob = lambda m: m.rotate([180, 0, 0]); KOL = ['#b8693a', '#a55a2e', '#c9a24a', '#8c6a3a']
    kola = json.load(open(os.path.join(TU, 'tryby_uklad.json'), encoding='utf-8'))['kola']
    for k in kola: d(f'kolo_{k["nr"]}', 'schowek', ob(st(f"tryby/kolo_{k['nr']:02d}_z{k['z1']}" + ('_silnik' if k['ojciec'] == -1 else '') + '.stl')), KOL[k['nr'] % 4])
    d('tryby', 'schowek', st('tryby/plyta.stl').translate([0, 0, -14]), '#1a140e')
    for m, k in ((S.bok(0), '#8a6a35'), (S.bok(300), '#8a6a35'), (S.kostka(), '#8a6a35'), (SF.kaseta(), '#8a6a35'), (SF.szufladka(), '#c9a24a')): d('tryby', 'schowek', ob(m), k)
    # schowek pod niebem: klapa, listwa zawiasu, zaślepki końców, uchwyt serwa
    for q, k in (('klapa', '#8a6a35'), ('listwa', MO), ('zaslepki', '#8a6a35'), ('uchwyt', '#8a6a35')): d('plansza', 'planety', nb[q], k, [[1, 0, 0, 0], [0, 1, 0, -6], [0, 0, 1, -150]])
    # kielich anteny na dachu wieży (odbity jak cała wieża)
    d('dach', 'antena', W.odbij(W.kielich()), '#d4a640', [[1, 0, 0, 0], [0, 0, 1, 14], [0, -1, 0, 0]])
    dane = dict(kola=[dict(nr=k['nr'], u=k['u'], t=k['t'], z=k['z1'], ojciec=k['ojciec']) for k in kola], os_tyl=[150 - T.OS_Y, T.ZO - 6], wieza=[T.T - T.ZO, -T.YC],
                os_przod=[150 - Z.Y_B, Z.ZO - 6], rdzen=[Z.YC - 23.0, 12 - Z.ZO - 0.6], klapka_x=K.SRO - 2 * SZ,
                niebo=dict(a=[N.A[0], N.A[1] - 6], u=N.KL_U, n=N.KL_N, gr=N.KL_T))
    return cz, dane


def main():
    cz, dane = zbierz(); spis, bufor, raz = [], b'', 0
    for ramka, id_, m, kolor in cz:
        me = m.simplify(0.06).to_mesh(); v = np.asarray(me.vert_properties)[:, :3]; f = np.asarray(me.tri_verts)
        q = np.round(v * 80).astype(np.int64); assert abs(q).max() < 32767, (ramka, id_)
        t = np.uint16 if len(v) < 65536 else np.uint32; pv, pf = q.astype('<i2').tobytes(), f.astype(t).tobytes()
        pv += b'\0' * (-len(pv) % 4); pf += b'\0' * (-len(pf) % 4)
        spis.append(dict(ramka=ramka, id=id_, kolor=kolor, v=len(v), f=len(f), o=len(bufor), i=4 if t is np.uint32 else 2)); bufor += pv + pf; raz += len(f)
    h = json.dumps(dict(dane=dane, czesci=spis), separators=(',', ':')).encode(); h += b' ' * (-len(h) % 4)
    p = os.path.join(TU, '..', 'docs', 'model_czesci.bin'); open(p, 'wb').write(struct.pack('<I', len(h)) + h + bufor)
    print(f'model_czesci.bin: {len(spis)} części, {raz} trójkątów, {os.path.getsize(p) // 1024} kB', dane['os_tyl'], dane['wieza'], dane['os_przod'], dane['rdzen'], dane['klapka_x'])
    return cz


if __name__ == '__main__':
    for ramka, id_, m, kolor in main():
        if '-v' in sys.argv: print(ramka.ljust(9), id_.ljust(11), kolor, m.simplify(0.06).num_tri(), [round(x, 1) for x in m.bounding_box()])
