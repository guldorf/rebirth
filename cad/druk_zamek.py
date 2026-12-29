# REBIRTH — pliki do druku zamka (przedni sześciokąt) ze ścieżkami białymi (2026-12-13).
# Każdy wydruk = jeden plik 3MF, w nim jeden obiekt złożony z części (3MF „components”) — części w różnych kolorach
# leżą już na swoich miejscach. W Bambu Studio: otworzyć 3MF → obiekt ma części → przypisać filamenty wg listy niżej
# (numery slotów AMS są w nazwach części, np. „F2 biały — ścieżki”).
# Sloty: F1 PLA Silk Dual srebrno-złoty · F2 biały silk · F3 czerwony (znacznik) · F4 czarny (glify, środek)
# Źródła: cad/stl/pudelko_wzor/szesciokat_przod_* (szesciokaty_wzor.py) i cad/wejscie/zamek_*.stl (zamek.py).
# Uruchom: python cad/druk_zamek.py → cad/stl/zamek/*.3mf + LISTA.md (autor 2026-12-29: „zawsze wszystko było w stl” — bez osobnego katalogu druk)
import os, zipfile, io
import numpy as np, trimesh, manifold3d as m3

TU = os.path.dirname(os.path.abspath(__file__))
WZ, ZM = os.path.join(TU, 'stl', 'pudelko_wzor'), os.path.join(TU, 'wejscie')
OUT = os.path.join(TU, 'stl', 'zamek'); os.makedirs(OUT, exist_ok=True)
F = {1: 'F1 srebrno-złoty', 2: 'F2 biały', 3: 'F3 czerwony', 4: 'F4 czarny'}

WYDRUKI = [   # (plik, opis ułożenia, [(stl, slot, nazwa części)])
    ('1_korpus_przod.3mf', 'tyłem do stołu, przód (ścieżki) u góry; podpory tylko pod 9 języczkami (od tyłu, łatwo dostępne)',
     [(f'{WZ}/szesciokat_przod_korpus_baza.stl', 1, 'korpus'), (f'{WZ}/szesciokat_przod_korpus_sciezki_zewn.stl', 2, 'ścieżki'),
      (f'{WZ}/szesciokat_przod_korpus_znacznik.stl', 3, 'znacznik')]),
    ('2_pokrywa_tylna.3mf', 'na płasko, stroną zamka do stołu; biała warstwa i zagłębienie na szkatułkę rdzenia u góry',
     [(f'{WZ}/szesciokat_przod_pokrywa_baza.stl', 1, 'pokrywa'), (f'{WZ}/szesciokat_przod_pokrywa_bialy_wewn.stl', 2, 'biała warstwa')]),
    ('3_pierscien_zewnetrzny.3mf', 'przodem do góry', [(f'{ZM}/zamek_pierscien_zew.stl', 1, 'pierścień'), (f'{ZM}/zamek_pierscien_zew_glify.stl', 4, 'glify')]),
    ('4_pierscien_srodkowy.3mf', 'przodem do góry', [(f'{ZM}/zamek_pierscien_srod.stl', 1, 'pierścień'), (f'{ZM}/zamek_pierscien_srod_glify.stl', 4, 'glify')]),
    ('5_pierscien_wewnetrzny.3mf', 'przodem do góry', [(f'{ZM}/zamek_pierscien_wewn.stl', 1, 'pierścień'), (f'{ZM}/zamek_pierscien_wewn_glify.stl', 4, 'glify')]),
    ('6_srodek.3mf', 'przodem do góry', [(f'{ZM}/zamek_srodek.stl', 4, 'środek'), (f'{ZM}/zamek_srodek_wpust.stl', 1, 'wpust')]),
    ('7_zasuwka.3mf', 'na płasko, bolcami do góry, bez podpór; jeden kolor (F1)', [(f'{ZM}/zamek_zasuwka.stl', 1, 'zasuwka')]),
    ('8_zawleczka.3mf', 'pionowo, tyłem (otwór na filament) do stołu, podpora tylko pod uchwytem (wycięcie na zasuwkę ma skosy 45°); najlepiej PETG', [(f'{ZM}/zamek_zawleczka.stl', 1, 'zawleczka')]),
]

def model_xml(czesci):
    o = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<model unit="millimeter" xml:lang="pl-PL" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">',
         '<resources>']
    for i, (m, nazwa) in enumerate(czesci, 1):
        o.append(f'<object id="{i}" type="model" name="{nazwa}"><mesh><vertices>')
        o += [f'<vertex x="{x:.4f}" y="{y:.4f}" z="{z:.4f}"/>' for x, y, z in m.vertices]
        o.append('</vertices><triangles>')
        o += [f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in m.faces]
        o.append('</triangles></mesh></object>')
    n = len(czesci) + 1
    o.append(f'<object id="{n}" type="model" name="obiekt"><components>')
    o += [f'<component objectid="{i}"/>' for i in range(1, n)]
    o += ['</components></object>', '</resources>', f'<build><item objectid="{n}"/></build>', '</model>']
    return '\n'.join(o)

CT = ('<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
      '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
      '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
RELS = ('<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')

lista = ['# REBIRTH — zamek do druku (ścieżki białe)', '',
         'Pliki 3MF: każdy to jeden wydruk; części w kolorach są już na swoich miejscach (jeden obiekt z kilkoma częściami).',
         'W Bambu Studio przypisz filamenty częściom według nazw: **F1 PLA Silk Dual srebrno-złoty · F2 biały silk · F3 czerwony · F4 czarny**.',
         'Wygenerowane przez `python cad/druk_zamek.py` z aktualnych STL (po zmianie zamka uruchomić najpierw `zamek.py`, `szesciokaty_wzor.py`).', '',
         '| plik | części i filamenty | ułożenie | wymiary |', '|---|---|---|---|']
for plik, ulozenie, czesci in WYDRUKI:
    siatki = []
    for stl, slot, nazwa in czesci:
        m = trimesh.load(stl)              # scala powtórzone wierzchołki STL
        if not m.is_watertight:            # STL z zamek.py to sklejone plastry — scalić w jedną bryłę
            mm = m3.Manifold(m3.Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))
            pl = mm.decompose(); mm = m3.Manifold.batch_boolean(pl, m3.OpType.Add).to_mesh()
            s = trimesh.Trimesh(mm.vert_properties[:, :3], mm.tri_verts)
            if stl.endswith('zamek_zawleczka.stl'):   # dużo cienkich plastrów skosu — bryła od nowa z tych samych przekrojów, zakładka 0,004 mm
                import zamek as Z
                Z.REC.clear(); Z.pin_part(); br = []
                for ks, z0, z1 in Z.REC:
                    cs = m3.CrossSection([np.asarray(r.coords)[:-1] for r in [ks.exterior, *ks.interiors]], m3.FillRule.EvenOdd)
                    br.append(cs.extrude(z1 - z0 + (0.004 if z1 < Z.ZT + 4 else 0)).translate([0, 0, z0]))
                mm = m3.Manifold.batch_boolean(br, m3.OpType.Add).to_mesh()
                s = trimesh.Trimesh(mm.vert_properties[:, :3], mm.tri_verts)
            if s.is_watertight and abs(s.volume - trimesh.load(stl, process=False).volume) < 0.01 * s.volume:
                m = s; print(f'  {os.path.basename(stl)}: plastry scalone w jedną bryłę')
            else:                          # styk plastrów na płasko — zostaje jak w STL (slicer naprawia przy wczytaniu)
                print(f'  {os.path.basename(stl)}: plastry zostają jak w STL (slicer je scali)')
        siatki.append((m, f'{F[slot]} — {nazwa}'))
    zmin = min(m.vertices[:, 2].min() for m, _ in siatki)          # całość na stole
    lo = np.min([m.bounds[0] for m, _ in siatki], axis=0); hi = np.max([m.bounds[1] for m, _ in siatki], axis=0)
    srodek = (lo + hi) / 2
    for m, _ in siatki: m.vertices = m.vertices - [srodek[0], srodek[1], zmin]
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml', CT); z.writestr('_rels/.rels', RELS); z.writestr('3D/3dmodel.model', model_xml(siatki))
    open(os.path.join(OUT, plik), 'wb').write(buf.getvalue())
    wym = hi - lo
    lista.append(f'| `{plik}` | ' + ', '.join(n for _, n in siatki) + f' | {ulozenie} | {wym[0]:.0f} × {wym[1]:.0f} × {wym[2]:.1f} mm |')
    print(f'{plik:28s} części {len(siatki)}  {wym[0]:.0f} × {wym[1]:.0f} × {wym[2]:.1f} mm  {len(buf.getvalue()) / 1e6:.1f} MB')
lista += ['', 'Do złożenia potrzebny też filament (lub pręt mosiężny Ø2) jako oś szwu w zawleczce — opis w `cad/README.md`, „Zamek z glifami”.']
open(os.path.join(OUT, 'LISTA.md'), 'w', encoding='utf-8').write('\n'.join(lista) + '\n')
print('zapisano', OUT)
