# REBIRTH — totemy dnia i nocy (krok 12 „Totemy”, decyzja autora 2026-12-03): KOGUT (poranek, zamiast Płomienia) i SOWA (noc).
# Figurki z modeli, które autor ma z MakerWorld (licencje „Standard Digital File License” / „MakerWorld Exclusive License”
# — tylko do własnego użytku): siatek NIE MA w repozytorium, tu jest tylko skrypt. Wynik też zostaje lokalnie.
#  - obie figurki w tej samej skali wysokości: całość (z podstawą) WYS = 50 mm, figurka 45,4 mm (0,4 mm wtopiona w podstawę),
#  - PODSTAWA Ø30 × 5 mm (zmiana autora 2026-12-03, było Ø44 — łatwiej schować); pole na blacie: wgłębienie Ø32 × 1,
#    totem sam „wskakuje” na środek. Figurka wyśrodkowana na swojej STOPIE (nie na obrysie z ogonem / dziobem),
#    fazka 0,5 mm na dole (bez „słoniowej stopy”) i 1 mm na górze,
#  - od spodu na środku GNIAZDO na magnes jak w antenie Ø6,9 × 2,2 → gniazdo Ø7,2 × 2,4, a pod nim płytkie wgłębienie
#    na DEKIELEK Ø12 × 0,8 mm (osobny wydruk, wciskany z kroplą kleju, równo ze spodem) — magnesu nie widać (prośba autora).
#    Biegun NA DOLE (czujnik Halla liniowy pod polem rozpoznaje totem po biegunie): KOGUT — N, SOWA — S.
#    Bez oznaczeń na spodzie (decyzja autora) — biegun sprawdzić przed wklejeniem (kompas / inny magnes / czujnik).
#  - siatki uproszczone do dokładności 0,015 mm (przy 5 cm i tak niewidoczne), sprawdzone jako szczelne bryły.
#
# Uruchom: python cad/totemy.py [kogut.3mf] [sowa.3mf] [folder]   (zapisuje też cad/stl/testy/test_stopa_totemu.stl)
#   domyślnie: Documents/_MEGA/Bambu/68_Rebirth/gallo_tribal.3mf i sowa.3mf → totem_kogut.stl, totem_sowa.stl,
#   totem_dekielek.stl (×2, ten sam do obu) w tym samym folderze
# Wymaga: pip install manifold3d trimesh fonttools
import os, re, sys, zipfile
import numpy as np, manifold3d as m3

WYS = 50.0                  # wysokość całego totemu
PODST_D, PODST_H = 30.0, 5.0     # Ø30 (2026-12-03, było 44 — mniejsze łatwiej schować); pole na blacie Ø32 × 1
WTOP = 0.4                  # figurka wtopiona w podstawę
FAZ_DOL, FAZ_GORA = 0.5, 1.0
MAG_D, MAG_H = 6.9, 2.2     # magnes jak w antenie
GN_D, GN_H = MAG_D + 0.3, MAG_H + 0.2
DEK_D, DEK_T, DEK_LUZ = 12.0, 0.8, 0.1   # dekielek Ø12 × 0,8; wgłębienie Ø12,2 × 0,8
UPROSC = 0.015
BAZA = os.path.join(os.path.expanduser('~'), 'Documents', '_MEGA', 'Bambu', '68_Rebirth')
TOTEMY = [('kogut', 'gallo_tribal.3mf', 'N'), ('sowa', 'sowa.3mf', 'S')]   # biegun magnesu na dole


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


def podstawa():
    r = PODST_D / 2
    p = (m3.Manifold.cylinder(FAZ_DOL + 0.01, r - FAZ_DOL, r, 128)
         + m3.Manifold.cylinder(PODST_H - FAZ_DOL - FAZ_GORA + 0.02, r, r, 128).translate([0, 0, FAZ_DOL])
         + m3.Manifold.cylinder(FAZ_GORA, r, r - FAZ_GORA, 128).translate([0, 0, PODST_H - FAZ_GORA]))
    p -= m3.Manifold.cylinder(DEK_T + 0.01, DEK_D / 2 + DEK_LUZ, DEK_D / 2 + DEK_LUZ, 96).translate([0, 0, -0.01])   # wgłębienie na dekielek
    p -= m3.Manifold.cylinder(GN_H + 0.01, GN_D / 2, GN_D / 2, 64).translate([0, 0, DEK_T - 0.005])                  # gniazdo magnesu nad nim
    return p


def dekielek():
    # krążek Ø12 × 0,8 z fazką 0,2 na górnej krawędzi (łatwiej wcisnąć); drukowany płasko — dół wydruku = widoczny spód totemu
    return (m3.Manifold.cylinder(DEK_T - 0.2 + 0.01, DEK_D / 2, DEK_D / 2, 96)
            + m3.Manifold.cylinder(0.2, DEK_D / 2, DEK_D / 2 - 0.2, 96).translate([0, 0, DEK_T - 0.2]))


def zapisz(obj, plik):
    import trimesh
    me = obj.to_mesh(); v = np.asarray(me.vert_properties)[:, :3]; f = np.asarray(me.tri_verts)
    trimesh.Trimesh(v - [0, 0, v[:, 2].min()], f, process=False).export(plik)


if __name__ == '__main__':
    pliki = sys.argv[1:3] if len(sys.argv) > 2 else [os.path.join(BAZA, p) for _, p, _ in TOTEMY]
    out = sys.argv[3] if len(sys.argv) > 3 else os.path.dirname(pliki[0])
    for (nazwa, _, biegun), plik in zip(TOTEMY, pliki):
        fig = figurka(wczytaj_3mf(plik), WYS - PODST_H + WTOP).translate([0, 0, PODST_H - WTOP])
        stopa = fig.slice(PODST_H + 0.3).bounds()
        rmax = max(np.hypot(*np.asarray(k)[:, :2].T).max() for k in fig.slice(PODST_H + 0.3).to_polygons())
        assert rmax < PODST_D / 2 - 1.0, ('stopa figurki wystaje poza podstawę', nazwa, rmax)
        t = podstawa() + fig
        bb = t.bounding_box()
        print(f'{nazwa:6s} {bb[3]-bb[0]:5.1f} × {bb[4]-bb[1]:5.1f} × {bb[5]-bb[2]:5.1f} mm  {t.volume()/1000:5.2f} cm³  trójkątów {t.num_tri()}  '
              f'ok={t.status() == m3.Error.NoError}  stopa figurki x {stopa[0]:.1f}..{stopa[2]:.1f} y {stopa[1]:.1f}..{stopa[3]:.1f}  magnes {biegun} w dół, stopa do r {rmax:.1f} mm')
        zapisz(t, os.path.join(out, f'totem_{nazwa}.stl'))
        if nazwa == 'kogut':   # kontrola złożenia: dekielek w wgłębieniu, magnes w gnieździe
            dk = dekielek(); mag = m3.Manifold.cylinder(MAG_H, MAG_D / 2, MAG_D / 2, 64).translate([0, 0, DEK_T])
            print('   kolizja dekielek/podstawa:', round((t ^ dk).volume(), 4), 'mm³, magnes/podstawa:', round((t ^ mag).volume(), 4),
                  'mm³, magnes/dekielek:', round((dk ^ mag).volume(), 4), 'mm³, luz nad magnesem:', round(GN_H - MAG_H, 2), 'mm')
    zapisz(dekielek(), os.path.join(out, 'totem_dekielek.stl')); print('dekielek Ø', DEK_D, '×', DEK_T, 'mm (2 szt.)')
    # wydruk testowy (bez figurek, można go wrzucić do repo): podstawa + kawałek blatu z polem Ø(PODST_D+2) × 1
    pole = m3.Manifold.cube([PODST_D + 10, PODST_D + 10, 4], True).translate([PODST_D + 10, 0, 2])
    pole -= m3.Manifold.cylinder(1.11, PODST_D / 2 + 1, PODST_D / 2 + 1, 128).translate([PODST_D + 10, 0, 3])
    test = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stl', 'testy', 'test_stopa_totemu.stl')
    zapisz(podstawa() + pole + dekielek().translate([0, -PODST_D / 2 - 10, 0]), test); print('test podstawy:', test)
