# REBIRTH — miniatury wszystkich plików STL do listy wydruków w Make Rebirth (2026-12-19).
# Dla każdego pliku z cad/stl/**/*.stl i *.3mf (tylko te w gicie) rysuje mały podgląd (rzut ukośny, cieniowanie płaskie,
# malarski algorytm) do docs/wydruki/<folder>__<plik>.png i zapisuje listę docs/wydruki.js (folder, plik, wymiary).
# Szybciej, tylko zmienione:  python cad/wydruki_podglady.py wieza/ klapka_kryptexu   (fragmenty ścieżek; reszta zostaje z poprzedniej listy)
# Uruchom po każdej zmianie STL:  python cad/wydruki_podglady.py   (wymaga: trimesh, numpy, pillow)
import os, sys, subprocess, json, math
import numpy as np, trimesh
from PIL import Image, ImageDraw

TU = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(TU)
OUT = os.path.join(REPO, 'docs', 'wydruki'); os.makedirs(OUT, exist_ok=True)
W, H, SS = 220, 160, 2                       # miniatura i nadpróbkowanie
MAX_TRI = 300000
# pliki zastąpione usunięto z cad/stl 2026-12-25 (autor: „stare pliki usuń, żebym się nie pomylił”); ścianki 1–5 leżą w cad/wejscie (tylko dla skryptów)
NIEUZYWANE = set()


def pliki():
    r = subprocess.run(['git', 'ls-files', 'cad/stl'], cwd=REPO, capture_output=True, text=True, encoding='utf-8')
    return sorted(p for p in r.stdout.splitlines() if p.lower().endswith(('.stl', '.3mf')) and p not in NIEUZYWANE)


def obrot(v):
    a, b = math.radians(-35), math.radians(-60)          # obrót wokół z, potem pochylenie
    rz = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
    rx = np.array([[1, 0, 0], [0, math.cos(b), -math.sin(b)], [0, math.sin(b), math.cos(b)]])
    return v @ rz.T @ rx.T


KOLORY = {'F1': (201, 162, 74), 'F2': (236, 232, 222), 'F3': (190, 50, 40), 'F4': (70, 66, 62)}      # filamenty z druk_zamek.py


def wczytaj_3mf(sciezka):
    """(siatka, kolor każdego trójkąta) — pliki z druk_zamek.py: części w kolorach już na miejscach"""
    import zipfile, xml.etree.ElementTree as ET
    N = '{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}'; V, T, K, n = [], [], [], 0
    for o in ET.fromstring(zipfile.ZipFile(sciezka).read('3D/3dmodel.model')).iter(N + 'object'):
        if o.find(N + 'mesh') is None: continue
        v = [[float(q.get(a)) for a in 'xyz'] for q in o.iter(N + 'vertex')]; t = [[int(q.get(a)) + n for a in ('v1', 'v2', 'v3')] for q in o.iter(N + 'triangle')]
        V += v; T += t; n += len(v); K += [KOLORY.get(o.get('name', '')[:2], KOLORY['F1'])] * len(t)
    return trimesh.Trimesh(np.array(V), np.array(T), process=False), np.array(K, float)


def rysuj(sciezka, png):
    if sciezka.lower().endswith('.3mf'): m, kolor = wczytaj_3mf(sciezka)
    else: m = trimesh.load(sciezka, force='mesh', process=False); kolor = None
    bb = m.bounds; wym = bb[1] - bb[0]
    f = np.asarray(m.faces)
    if kolor is None: kolor = np.tile((201.0, 162.0, 74.0), (len(f), 1))
    if len(f) > MAX_TRI: w = np.random.default_rng(1).choice(len(f), MAX_TRI, replace=False); f, kolor = f[w], kolor[w]
    v = obrot(np.asarray(m.vertices) - (bb[0] + bb[1]) / 2)
    tri = v[f]
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    dl = np.linalg.norm(n, axis=1); ok = dl > 1e-12; tri, n, dl, kolor = tri[ok], n[ok], dl[ok], kolor[ok]; n = n / dl[:, None]
    widoczne = n[:, 2] > 0                                  # oko patrzy z +z
    tri, n, kolor = tri[widoczne], n[widoczne], kolor[widoczne]
    swiatlo = np.array([-0.4, 0.5, 0.75]); swiatlo /= np.linalg.norm(swiatlo)
    jas = 0.35 + 0.65 * np.clip(n @ swiatlo, 0, 1)
    xy = tri[:, :, :2]
    lo, hi = xy.reshape(-1, 2).min(0), xy.reshape(-1, 2).max(0)
    sk = min((W - 16) / max(hi[0] - lo[0], 1e-6), (H - 16) / max(hi[1] - lo[1], 1e-6)) * SS
    srodek = (lo + hi) / 2
    px = (xy - srodek) * sk; px[:, :, 1] *= -1; px += [W * SS / 2, H * SS / 2]
    kolej = np.argsort(tri[:, :, 2].mean(1))                # od najdalszych
    if sciezka.lower().endswith('.3mf'):                     # kilka kolorów w jednej powierzchni: głębia liczona dla każdego piksela
        ob = np.full((H * SS, W * SS, 3), (246, 242, 233), float); gl = np.full((H * SS, W * SS), -1e9)
        for i in range(len(px)):
            (ax, ay), (bx, by), (cx, cy) = px[i]; mian = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
            x0, x1 = max(int(min(ax, bx, cx)), 0), min(int(max(ax, bx, cx)) + 1, W * SS - 1); y0, y1 = max(int(min(ay, by, cy)), 0), min(int(max(ay, by, cy)) + 1, H * SS - 1)
            if abs(mian) < 1e-9: continue
            X, Y = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)
            a = ((by - cy) * (X - cx) + (cx - bx) * (Y - cy)) / mian; b = ((cy - ay) * (X - cx) + (ax - cx) * (Y - cy)) / mian; c = 1 - a - b
            z = a * tri[i, 0, 2] + b * tri[i, 1, 2] + c * tri[i, 2, 2]; g = gl[y0:y1 + 1, x0:x1 + 1]
            q = (a >= -1e-6) & (b >= -1e-6) & (c >= -1e-6) & (z > g); g[q] = z[q]; ob[y0:y1 + 1, x0:x1 + 1][q] = np.minimum(kolor[i] * jas[i] + (0, 0, 20), 255)
        Image.fromarray(ob.astype(np.uint8)).resize((W, H), Image.LANCZOS).save(png, optimize=True); return [round(float(x), 1) for x in wym]
    im = Image.new('RGB', (W * SS, H * SS), (246, 242, 233)); d = ImageDraw.Draw(im)
    for i in kolej:
        c = jas[i]; r, g, b = kolor[i]; kol = (int(r * c), int(g * c), min(255, int(b * c + 20)))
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
        fh.write('// REBIRTH — lista wszystkich plików do druku (generuje cad/wydruki_podglady.py; nie edytować ręcznie)\n')
        fh.write('const WYDRUKI = ' + json.dumps(lista, ensure_ascii=False, separators=(',', ':')).replace('},{', '},\n{') + ';\n')
    print(len(lista), 'plików')
