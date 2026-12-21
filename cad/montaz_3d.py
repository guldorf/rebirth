# REBIRTH — złożenia 3D grup wydruków do podglądu w przeglądarce (autor 2026-12-21: „przy każdej grupie cała grupa w 3D,
# z rozstrzeleniem, żebym wiedział, jak to jest złożone, z obracaniem widoku”).
# Każda grupa: części w położeniu po złożeniu (z modeli CAD) + kierunek rozstrzelenia + kolor; części kupione (serwo, fiolka…)
# też, oznaczone jako „kupione”. Wynik: docs/montaz/<grupa>.glb (siatki, nazwy = id części) + docs/montaz/<grupa>.json (opis)
# + docs/montaz/index.js (lista grup dla Make). Oglądanie: docs/montaz.html?g=<grupa> (link przy grupie w Make → Wydruki).
# Grupy bez opisanego złożenia strona pokazuje jako części obok siebie (z plików STL w pozycji do druku).
# Uruchom: python cad/montaz_3d.py [grupa …]   (bez argumentów — wszystkie opisane grupy)
import os, sys, json, math
import numpy as np, manifold3d as m3, trimesh

TU = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, TU)
OUT = os.path.join(TU, '..', 'docs', 'montaz'); os.makedirs(OUT, exist_ok=True)


def czesc(id_, m, nazwa, kolor, wybuch=(0, 0, 0), plik=None, kupione=False, przezr=1.0, opis=''):
    return dict(id=id_, m=m, nazwa=nazwa, kolor=kolor, wybuch=list(map(float, wybuch)), plik=plik, kupione=kupione, przezr=przezr, opis=opis)


# ---------------- szkatułka rdzenia (cad/rdzen_szkatulka.py) ----------------
def rdzen():
    import rdzen_szkatulka as R
    K = R.korpus()
    return dict(tytul='Szkatułka rdzenia (schowek pod zamkiem)', skrypt='cad/rdzen_szkatulka.py',
                opis='Na wierzchu przedniego sześciokąta (zamek pod spodem). Bębenek z fiolką schowany (rynna do środka); serwo obraca go o 180° przez 2 koła 1:1 — rynna wychodzi w okno. Nad bębenkiem płyta LED, na górze klosz z PETG.',
                czesci=[
        czesc('korpus', K, 'korpus (klejony do sześciokąta)', '#c9b48a', (0, 0, 0), 'rdzen_korpus.stl'),
        czesc('serwo', R.serwo(), 'serwo SG90 (na boku)', '#3b5a8a', (0, -18, 20), kupione=True),
        czesc('kolo_serwa', R.kolo_serwa(R.SCHOW), 'koło na orczyku serwa', '#b07a3a', (0, -32, 12), 'rdzen_kolo_serwa.stl'),
        czesc('bebenek', R.bebenek(R.SCHOW), 'bębenek z kołem (rynna na fiolkę)', '#e0c06a', (0, -10, 32), 'rdzen_bebenek.stl'),
        czesc('fiolka', R.fiolka(R.SCHOW), 'fiolka Ø10 × 36', '#7fd3c8', (30, 0, 26), kupione=True, przezr=0.75),
        czesc('plyta', R.plyta(), 'płyta LED (diody na wierzchu)', '#f2efe6', (0, 0, 52), 'rdzen_plyta_led.stl'),
        czesc('klosz', R.klosz(), 'klosz PETG (mleczny)', '#fff3c4', (0, 0, 75), 'rdzen_klosz.stl', przezr=0.55),
    ])


GRUPY = {'rdzen': rdzen}


def do_trimesh(m):
    me = m.to_mesh()
    return trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False)


def eksport(g):
    d = GRUPY[g]()
    sc = trimesh.Scene()
    opis = dict(grupa=g, tytul=d['tytul'], skrypt=d['skrypt'], opis=d['opis'], czesci=[])
    for c in d['czesci']:
        t = do_trimesh(c['m']); sc.add_geometry(t, node_name=c['id'], geom_name=c['id'])
        bb = t.bounds
        opis['czesci'].append({k: c[k] for k in ('id', 'nazwa', 'kolor', 'wybuch', 'plik', 'kupione', 'przezr')} | {'mm': [round(float(x), 1) for x in bb[1] - bb[0]]})
    sc.export(os.path.join(OUT, g + '.glb'))
    json.dump(opis, open(os.path.join(OUT, g + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'{g}: {len(opis["czesci"])} części → docs/montaz/{g}.glb ({os.path.getsize(os.path.join(OUT, g + ".glb")) // 1024} kB)')
    return opis


if __name__ == '__main__':
    wybrane = sys.argv[1:] or list(GRUPY)
    for g in wybrane: eksport(g)
    # spis grup ze złożeniem (dla Make): wszystkie pliki .json w docs/montaz
    spis = {}
    for f in sorted(os.listdir(OUT)):
        if f.endswith('.json'):
            o = json.load(open(os.path.join(OUT, f), encoding='utf-8')); spis[o['grupa']] = o['tytul']
    open(os.path.join(OUT, 'index.js'), 'w', encoding='utf-8').write(
        '// REBIRTH — grupy wydruków ze złożeniem 3D (generuje cad/montaz_3d.py; nie edytować ręcznie)\nconst MONTAZ = ' + json.dumps(spis, ensure_ascii=False) + ';\n')
    print('spis: docs/montaz/index.js —', ', '.join(spis))
