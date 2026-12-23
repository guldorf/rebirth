# REBIRTH — totemy dnia i nocy (krok 12 „Totemy”, decyzja autora 2026-12-03): KOGUT (poranek, zamiast Płomienia) i SOWA (noc).
# Figurki z modeli, które autor ma z MakerWorld (licencje „Standard Digital File License” / „MakerWorld Exclusive License”
# — tylko do własnego użytku): siatek NIE MA w repozytorium, tu jest tylko skrypt. Wynik też zostaje lokalnie.
#  - obie figurki w tej samej skali wysokości: całość (z podstawą) WYS = 50 mm, figurka 45,4 mm (0,4 mm wtopiona w podstawę),
#  - PODSTAWA Ø30 × 5 mm (zmiana autora 2026-12-03, było Ø44 — łatwiej schować); pole na blacie: wgłębienie Ø32 × 1,
#    totem sam „wskakuje” na środek. Figurka wyśrodkowana na swojej STOPIE (nie na obrysie z ogonem / dziobem),
#    fazka 0,5 mm na dole (bez „słoniowej stopy”) i 1 mm na górze,
#  - od spodu na środku GNIAZDO na magnes Ø9,9 × 2,9 → gniazdo Ø10,33 × 4,48 (2026-12-05; wcześniej Ø6,9 × 2,2 → Ø7,2 × 3,4).
#    DEKIELEK na CAŁY SPÓD (2026-12-03): krążek Ø30 × 1 mm z fazką 1 mm na dolnej krawędzi, przyklejany pod podstawę —
#    zakrywa magnes i cały spód (podstawa ma teraz płaski spód bez fazki; totem z dekielkiem ma 51 mm).
#    Biegun NA DOLE (czujnik Halla liniowy pod polem rozpoznaje totem po biegunie): KOGUT — N, SOWA — S.
#    Bez oznaczeń na spodzie (decyzja autora) — biegun sprawdzić przed wklejeniem (kompas / inny magnes / czujnik).
#  - KOGUT (2026-12-05): pogrubione nogi + filar między nogami (łamały się przy zrywaniu podpór) — patrz NOGI_* / FILAR_*,
#  - siatki uproszczone do dokładności 0,015 mm (przy 5 cm i tak niewidoczne), sprawdzone jako szczelne bryły.
#
# Uruchom: python cad/totemy.py [kogut.3mf] [sowa.3mf] [folder]   (zapisuje też cad/stl/testy/test_stopa_totemu.stl)
#   domyślnie: Documents/_MEGA/Bambu/68_Rebirth/gallo_tribal.3mf i sowa.3mf → totem_kogut.stl, totem_sowa.stl,
#   totem_dekielek.stl (Kogut) w tym samym folderze; dekielek SOWY z muszlą: python cad/totemy.py sowa-dekielek → cad/stl/totemy/
# Wymaga: pip install manifold3d trimesh fonttools
import os, re, sys, zipfile
import numpy as np, manifold3d as m3

WYS = 50.0                  # wysokość całego totemu
PODST_D, PODST_H = 30.0, 5.0     # Ø30 (2026-12-03, było 44 — mniejsze łatwiej schować); pole na blacie Ø32 × 1
WTOP = 0.4                  # figurka wtopiona w podstawę
FAZ_DOL, FAZ_GORA = 0.5, 1.0
# 2026-12-05 (autor): magnes Ø9,9 × 2,9 zamiast Ø6,9 × 2,2. Luz w tej samej proporcji co przy sprawdzonym gnieździe
# Ø7,2 × 3,4: średnica +0,3 × 9,9/6,9 = +0,43, wysokość +1,2 × 2,9/2,2 = +1,58 → gniazdo Ø10,33 × 4,48.
MAG_D, MAG_H = 9.9, 2.9
GN_D, GN_H = MAG_D + 0.3 * 9.9 / 6.9, MAG_H + 1.2 * 2.9 / 2.2
DEK_D, DEK_T, DEK_FAZ = PODST_D, 1.0, 1.0   # dekielek na cały spód: Ø30 × 1 mm, fazka 1 mm
UPROSC = 0.015
# 2026-12-05 (autor: nogi Koguta za cienkie, łamią się przy zrywaniu podpór): od podstawy do brzucha (z 5 → 19 mm)
# każdy cienki element (przekrój < 60 mm²) pogrubiony o NOGI_OFF z każdej strony (w warstwach co 0,2 mm, czyli jak druk;
# ostatnie 4 mm pod brzuchem zwęża się do zera — bez progu), a między nogami FILAR (elipsa 5,7 × 6 mm, w górze 80 %),
# który zrasta obie nogi i wchodzi w brzuch. Nogi miały ok. 2 mm², teraz ok. 6,5 mm² każda + filar.
NOGI_Z1, NOGI_OFF, NOGI_MAXA, NOGI_KROK = 19.0, 0.55, 60.0, 0.2
FILAR_D, FILAR_X, FILAR_GORA = 6.0, 5.0, 20.2
BAZA = os.path.join(os.path.expanduser('~'), 'Documents', '_MEGA', 'Bambu', '68_Rebirth')
TOTEMY = [('kogut', 'gallo_tribal.3mf', 'N'), ('sowa', 'sowa.3mf', 'S')]   # biegun magnesu na dole
WZMOCNIJ = {'kogut'}   # figurki z cienkimi nogami (pogrubienie + filar)


def wczytaj_3mf(plik):
    # siatka z pierwszego pliku 3D/Objects/*.model (Bambu Studio); transformacje to tu tylko przesunięcia — środek i tak ustawiamy sami
    with zipfile.ZipFile(plik) as z:
        nazwy = [n for n in z.namelist() if n.startswith('3D/Objects/') and n.endswith('.model')] or ['3D/3dmodel.model']
        b = z.read(nazwy[0])
    v = np.array(re.findall(rb'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"', b), dtype=np.float32)
    f = np.array(re.findall(rb'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"', b), dtype=np.uint32)
    m = m3.Manifold(m3.Mesh(vert_properties=v, tri_verts=f))
    assert m.status() == m3.Error.NoError, ('siatka nieszczelna', plik, m.status())
    return m


def figurka(m, wys):
    bb = m.bounding_box(); s = wys / (bb[5] - bb[2])
    m = m.translate([-(bb[0] + bb[3]) / 2, -(bb[1] + bb[4]) / 2, -bb[2]]).scale([s, s, s]).simplify(UPROSC)
    # środek stopy (przekrój 0,3 mm nad spodem) → na środek podstawy
    st = m.slice(0.3).bounds()
    return m.translate([-(st[0] + st[2]) / 2, -(st[1] + st[3]) / 2, 0])


def wzmocnij_nogi(fig):
    ws, z = [], PODST_H
    while z < NOGI_Z1:
        cz = z + NOGI_KROK / 2
        for c in fig.slice(cz).decompose():
            if c.area() < NOGI_MAXA:
                ws.append(m3.Manifold.extrude(c.offset(NOGI_OFF * min(1.0, (NOGI_Z1 - cz) / 4.0), m3.JoinType.Round), NOGI_KROK + 0.02)
                          .translate([0, 0, z - 0.01]))
        z += NOGI_KROK
    h = FILAR_GORA - PODST_H + 0.3
    filar = m3.Manifold.cylinder(h, FILAR_D / 2, FILAR_D / 2 * 0.8, 48).scale([0.95, 1, 1]).translate([FILAR_X, 0, PODST_H - 0.3])
    return fig + m3.Manifold.batch_boolean(ws, m3.OpType.Add) + filar


def podstawa():
    r = PODST_D / 2
    # płaski spód (bez fazki — fazkę ma dekielek, który zakrywa cały spód), fazka 1 mm na górze
    p = (m3.Manifold.cylinder(PODST_H - FAZ_GORA + 0.01, r, r, 128)
         + m3.Manifold.cylinder(FAZ_GORA, r, r - FAZ_GORA, 128).translate([0, 0, PODST_H - FAZ_GORA]))
    p -= m3.Manifold.cylinder(GN_H + 0.01, GN_D / 2, GN_D / 2, 64).translate([0, 0, -0.01])                          # gniazdo magnesu od spodu
    return p


def dekielek():
    # krążek Ø30 × 1 mm na cały spód, fazka 1 mm na dolnej (widocznej) krawędzi: na stole Ø28, na górze Ø30 (= podstawa)
    return m3.Manifold.cylinder(DEK_T, DEK_D / 2 - DEK_FAZ, DEK_D / 2, 128)


# ---------- SOWA: dekielek z muszlą ślimaka (autor 2026-12-23) = podpowiedź Fibonacciego do kroku „tabliczki” ----------
# Ten sam krążek Ø30 × 1 co dekielek obu totemów, ale z muszlą w drugim kolorze, zlicowaną ze spodem (0,4 mm). Drukować
# razem (sowa_dekielek + sowa_dekielek_muszla jako 1 obiekt), spodem do stołu. Kogut zostaje ze zwykłym dekielkiem.
# Własna geometria (bez siatek z MakerWorld), dlatego jest w repo: cad/stl/totemy/.
MU_H, MU_R = 0.4, 12.6            # grubość wkładki, promień koła, w którym mieści się rysunek (płaski spód ma Ø28)


def muszla():
    obr, wz = 2.15, 3.0           # zwoje i ile razy promień rośnie na zwój; mniej komór niż w dużej wersji, żeby dysza 0,4 zdążyła
    p = lambda o: 10.0 * wz ** (o - obr) * np.array([np.cos(2 * np.pi * o), np.sin(2 * np.pi * o)])
    osie = [([p(o) for o in np.linspace(0.18, obr, 200)], 0.95)]
    def przegroda(o, w):
        a, b = p(o), p(o - 1); d = b - a; n = np.array([-d[1], d[0]])
        osie.append(([a + d * u + n * 0.28 * np.sin(np.pi * u) for u in np.linspace(0, 1, 14)], w))
    przegroda(obr - 0.02, 0.95)
    k = 1.2
    while k < obr - 0.25: przegroda(k, 0.7); k += 0.125
    pkt = np.vstack([np.array(o) for o, _ in osie]); c = pkt.mean(0)
    for i in range(4000): j = np.argmax(np.hypot(*(pkt - c).T)); c = c + (pkt[j] - c) / (i + 2)      # środek najmniejszego koła
    s = (MU_R - 0.5) / np.hypot(*(pkt - c).T).max()
    czesci = []
    for os_, w in osie:
        q = (np.array(os_) - c) * s
        for a, b in zip(q, q[1:]):
            czesci.append(m3.CrossSection.batch_hull([m3.CrossSection.circle(w / 2, 20).translate(list(a)), m3.CrossSection.circle(w / 2, 20).translate(list(b))]))
    cs = m3.CrossSection.batch_boolean(czesci, m3.OpType.Add).simplify(0.01).mirror([1, 0])          # lustro: ogląda się od spodu
    return m3.Manifold.extrude(cs, MU_H)


def sowa_dekielek(out=None):
    out = out or os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stl', 'totemy'); os.makedirs(out, exist_ok=True)
    m = muszla(); d = dekielek() - m
    print('sowa_dekielek: bryły', len(d.decompose()), '+', len(m.decompose()), '| wspólne', round((d ^ m).volume(), 4), 'mm³ | braki',
          round((dekielek() - d - m).volume(), 4), 'mm³ | muszla', [round(v, 1) for v in m.bounding_box()])
    zapisz(d, os.path.join(out, 'sowa_dekielek.stl')); zapisz(m, os.path.join(out, 'sowa_dekielek_muszla.stl'))


def zapisz(obj, plik):
    import trimesh
    me = obj.to_mesh(); v = np.asarray(me.vert_properties)[:, :3]; f = np.asarray(me.tri_verts)
    trimesh.Trimesh(v - [0, 0, v[:, 2].min()], f, process=False).export(plik)


if __name__ == '__main__':
    sowa_dekielek()
    if sys.argv[1:] == ['sowa-dekielek']: sys.exit()          # tylko dekielek z muszlą (nie potrzebuje modeli z MakerWorld)
    pliki = sys.argv[1:3] if len(sys.argv) > 2 else [os.path.join(BAZA, p) for _, p, _ in TOTEMY]
    out = sys.argv[3] if len(sys.argv) > 3 else os.path.dirname(pliki[0])
    for (nazwa, _, biegun), plik in zip(TOTEMY, pliki):
        fig = figurka(wczytaj_3mf(plik), WYS - PODST_H + WTOP).translate([0, 0, PODST_H - WTOP])
        if nazwa in WZMOCNIJ:
            przed = [round(c.area(), 1) for c in fig.slice(10.2).decompose()]
            fig = wzmocnij_nogi(fig)
            print(f'   {nazwa}: nogi na wys. 10 mm - przekroje {przed} mm2 -> {[round(c.area(), 1) for c in fig.slice(10.2).decompose()]} mm2')
        stopa = fig.slice(PODST_H + 0.3).bounds()
        rmax = max(np.hypot(*np.asarray(k)[:, :2].T).max() for k in fig.slice(PODST_H + 0.3).to_polygons())
        assert rmax < PODST_D / 2 - 1.0, ('stopa figurki wystaje poza podstawę', nazwa, rmax)
        t = podstawa() + fig
        bb = t.bounding_box()
        print(f'{nazwa:6s} {bb[3]-bb[0]:5.1f} × {bb[4]-bb[1]:5.1f} × {bb[5]-bb[2]:5.1f} mm  {t.volume()/1000:5.2f} cm³  trójkątów {t.num_tri()}  '
              f'ok={t.status() == m3.Error.NoError}  stopa figurki x {stopa[0]:.1f}..{stopa[2]:.1f} y {stopa[1]:.1f}..{stopa[3]:.1f}  magnes {biegun} w dół, stopa do r {rmax:.1f} mm')
        zapisz(t, os.path.join(out, f'totem_{nazwa}.stl'))
        if nazwa == 'kogut':   # kontrola złożenia: dekielek pod podstawą, magnes w gnieździe na dekielku
            dk = dekielek().translate([0, 0, -DEK_T]); mag = m3.Manifold.cylinder(MAG_H, MAG_D / 2, MAG_D / 2, 64)
            print('   kolizja dekielek/podstawa:', round((t ^ dk).volume(), 4), 'mm³, magnes/podstawa:', round((t ^ mag).volume(), 4),
                  'mm³, magnes/dekielek:', round((dk ^ mag).volume(), 4), 'mm³, luz nad magnesem:', round(GN_H - MAG_H, 2), 'mm')
    zapisz(dekielek(), os.path.join(out, 'totem_dekielek.stl')); print('dekielek Ø', DEK_D, '×', DEK_T, 'mm, fazka', DEK_FAZ, 'mm (2 szt.)')
    # wydruk testowy (bez figurek, można go wrzucić do repo): podstawa + kawałek blatu z polem Ø(PODST_D+2) × 1
    pole = m3.Manifold.cube([PODST_D + 10, PODST_D + 10, 4], True).translate([PODST_D + 10, 0, 2])
    pole -= m3.Manifold.cylinder(1.11, PODST_D / 2 + 1, PODST_D / 2 + 1, 128).translate([PODST_D + 10, 0, 3])
    test = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stl', 'testy', 'test_stopa_totemu.stl')
    zapisz(podstawa() + pole + dekielek().translate([0, -PODST_D / 2 - 10, 0]), test); print('test podstawy:', test)
