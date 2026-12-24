# REBIRTH — miniatury wszystkich plików STL do listy wydruków w Make Rebirth (2026-12-19).
# Dla każdego pliku z cad/stl/**/*.stl (tylko te w gicie) rysuje mały podgląd (rzut ukośny, cieniowanie płaskie,
# malarski algorytm) do docs/wydruki/<folder>__<plik>.png i zapisuje listę docs/wydruki.js (folder, plik, wymiary).
# Szybciej, tylko zmienione:  python cad/wydruki_podglady.py wieza/ klapka_kryptexu   (fragmenty ścieżek; reszta zostaje z poprzedniej listy)
# Uruchom po każdej zmianie STL:  python cad/wydruki_podglady.py   (wymaga: trimesh, numpy, pillow)
import os, sys, subprocess, json, math
import numpy as np, trimesh
from PIL import Image, ImageDraw

TU = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(TU)
OUT = os.path.join(REPO, 'docs', 'wydruki'); os.makedirs(OUT, exist_ok=True)
W, H, SS = 220, 160, 2                       # miniatura i nadpróbkowanie
MAX_TRI = 60000
# ścianki 1–5 to tylko wejście dla segment1_*, segment_2…4_* i segment_5_* (drukuje się tamte)
# pliki zastąpione, zostają w repo, ale nie ma ich na liście wydruków: wieża wariant 1 (skośne paski) — autor zatwierdził wariant 2 (stl/wieza_v2) 2026-12-23
NIEUZYWANE = {'cad/stl/wieza/' + n for n in ('wieza_1_dol_baza.stl', 'wieza_1_dol_bialy.stl', 'wieza_3_gora_baza.stl', 'wieza_3_gora_bialy.stl', 'klucz_zasilania_baza.stl', 'klucz_zasilania_bialy.stl')} \
    | {f'cad/stl/pudelko_wzor/scianka_{n}_{c}.stl' for n in range(1, 6) for c in ('baza', 'sciezki_zewn', 'bialy_wewn')} \
    | {'cad/stl/kryptex/klapka_kryptexu.stl', 'cad/stl/kryptex/klapka_kryptexu_linie.stl'}


def pliki():
    r = subprocess.run(['git', 'ls-files', 'cad/stl'], cwd=REPO, capture_output=True, text=True, encoding='utf-8')
    return sorted(p for p in r.stdout.splitlines() if p.lower().endswith('.stl') and p not in NIEUZYWANE)


def obrot(v):
    a, b = math.radians(-35), math.radians(-60)          # obrót wokół z, potem pochylenie
    rz = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
    rx = np.array([[1, 0, 0], [0, math.cos(b), -math.sin(b)], [0, math.sin(b), math.cos(b)]])
    return v @ rz.T @ rx.T


def rysuj(sciezka, png):
    m = trimesh.load(sciezka, force='mesh', process=False)
    bb = m.bounds; wym = bb[1] - bb[0]
    f = np.asarray(m.faces)
    if len(f) > MAX_TRI: f = f[np.random.default_rng(1).choice(len(f), MAX_TRI, replace=False)]
    v = obrot(np.asarray(m.vertices) - (bb[0] + bb[1]) / 2)
    tri = v[f]
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    dl = np.linalg.norm(n, axis=1); ok = dl > 1e-12; tri, n, dl = tri[ok], n[ok], dl[ok]; n = n / dl[:, None]
    widoczne = n[:, 2] > 0                                  # oko patrzy z +z
    tri, n = tri[widoczne], n[widoczne]
    swiatlo = np.array([-0.4, 0.5, 0.75]); swiatlo /= np.linalg.norm(swiatlo)
    jas = 0.35 + 0.65 * np.clip(n @ swiatlo, 0, 1)
    xy = tri[:, :, :2]
    lo, hi = xy.reshape(-1, 2).min(0), xy.reshape(-1, 2).max(0)
    sk = min((W - 16) / max(hi[0] - lo[0], 1e-6), (H - 16) / max(hi[1] - lo[1], 1e-6)) * SS
    srodek = (lo + hi) / 2
    px = (xy - srodek) * sk; px[:, :, 1] *= -1; px += [W * SS / 2, H * SS / 2]
    kolej = np.argsort(tri[:, :, 2].mean(1))                # od najdalszych
    im = Image.new('RGB', (W * SS, H * SS), (246, 242, 233)); d = ImageDraw.Draw(im)
    for i in kolej:
        c = jas[i]; kol = (int(201 * c), int(162 * c), int(74 * c + 20))
        d.polygon([tuple(p) for p in px[i]], fill=kol)
    im.resize((W, H), Image.LANCZOS).save(png, optimize=True)
    return [round(float(x), 1) for x in wym]


if __name__ == '__main__':
    lista = []; tylko = sys.argv[1:]; stare = {}
    if tylko:
        js = open(os.path.join(REPO, 'docs', 'wydruki.js'), encoding='utf-8').read()
        stare = {x['p']: x for x in json.loads(js[js.index('['):js.rindex(']') + 1])}
    for p in pliki():
        cz = p.split('/'); folder = cz[2] if len(cz) > 3 else ''; plik = cz[-1]
        nazwa_png = (folder + '__' if folder else '') + plik[:-4] + '.png'
        if tylko and p in stare and not any(k in p for k in tylko): lista.append(stare[p]); continue
        try:
            wym = rysuj(os.path.join(REPO, p), os.path.join(OUT, nazwa_png))
        except Exception as e:
            print('!!', p, e); continue
        lista.append({'g': folder, 'f': plik, 'p': p, 'png': nazwa_png, 'mm': wym})
        print(f'{p:60s} {wym}')
    # usuń miniatury plików, których już nie ma
    zostaw = {x['png'] for x in lista}
    for n in os.listdir(OUT):
        if n.endswith('.png') and n not in zostaw: os.remove(os.path.join(OUT, n))
    with open(os.path.join(REPO, 'docs', 'wydruki.js'), 'w', encoding='utf-8') as fh:
        fh.write('// REBIRTH — lista wszystkich plików STL (generuje cad/wydruki_podglady.py; nie edytować ręcznie)\n')
        fh.write('const WYDRUKI = ' + json.dumps(lista, ensure_ascii=False, separators=(',', ':')).replace('},{', '},\n{') + ';\n')
    print(len(lista), 'plików')
