# REBIRTH — przestawienie wydrukowanych kół pod mniejszą pleksę (autor 2026-12-18).
# Koła zostają te same (liczby zębów, wzory, kto z kim się zazębia), zmieniają się tylko miejsca osi: każde koło obraca się
# wokół swojego „ojca” (odległość osi bez zmian), a całość przesuwa się wzdłuż i w poprzek. Nowa płyta z osiami w tryby.py.
# Warunki: koło w pasie, gdzie pod pleksą jest ≥ 7 mm (jak w generuj_tryby.js), oś w pasie płyty (≥ 14 mm) z marginesem,
# koła niezazębione ≥ 1,5 mm od siebie, silnik 28BYJ-48 (korpus Ø28 za płytą) w miejscu z ≥ 33,2 mm, brzegi 3 mm.
# Szuka najlepszego minimalnego zapasu (losowe próby + zachłanne kąty); wynik: cad/tryby_uklad.json (stary: tryby_uklad_177.json).
# Uruchom: python cad/tryby_przestaw.py
import json, math, os, random, shutil
import schowek_tryby_przekroj as _P
_E = os.environ
if _E.get('PLEKSA_GR'): _P.PLEKSA_GR = float(_E['PLEKSA_GR'])
_UK = _P.uklad(float(_E.get('A_OD', _P.A_OD)), float(_E.get('B_OD', _P.B_OD)))
glebokosc, PLEKSA_T = _UK['gl'], _UK['L']
print(f"wariant: pleksa {PLEKSA_T:.1f}, gr. {_P.PLEKSA_GR}, luz do wieży {_UK['luz']:.1f}, pominięte koło {_E.get('POMIN', '-')}")

TU = os.path.dirname(os.path.abspath(__file__))
PLIK = os.path.join(TU, 'tryby_uklad.json'); STARY = os.path.join(TU, 'tryby_uklad_177.json')
if not os.path.exists(STARY): shutil.copy(PLIK, STARY)
U = json.load(open(STARY, encoding='utf-8')); M = U['modul']; K = U['kola']
if os.environ.get('DODAJ'): K = K + [dict(K[-1], nr=len(K), z1=int(os.environ['DODAJ']), ojciec=0, nowe=True)]   # nowe koło (np. Pluton)
if os.environ.get('POMIN'): _pom = {int(x) for x in os.environ['POMIN'].split(',')}; K = [dict(k, nr=i) for i, k in enumerate(k for k in K if k['nr'] not in _pom)]
W, BOK, LUZ, ODST = 300.0, 3.0, 0.15, 1.2
RO = lambda z: M * z / 2 + M
def pas(h):
    s = [i / 4 for i in range(int(PLEKSA_T * 4) + 1)]; ok = [x for x in s if glebokosc(x) >= h]; return min(ok), max(ok)
T7 = pas(6.4); T14 = pas(14.0)                            # tył koła 6 mm pod pleksą + 0,4
PL_T0, PL_T1 = T14[0] + 0.5, T14[1] - 0.5                 # płyta (11–14 mm pod pleksą)
OS_T0, OS_T1 = PL_T0 + 3.6, PL_T1 - 3.6                    # osie ≥ 3,5 od brzegu płyty (jak w tryby.py)

def silnik_ok(su, st):
    best = None
    for s in range(91, 270, 3):
        a = math.radians(s); ct = st + 8 * math.sin(a)
        z = min(glebokosc(ct - 14), glebokosc(ct + 14)) - 33.2
        if best is None or z > best: best = z
    return best

def zapas_kola(k, poz, i):
    u, t = poz[i]; r = RO(k['z1'])
    m = min(u - r - BOK, W - BOK - u - r, t - r - T7[0], T7[1] - t - r, t - OS_T0, OS_T1 - t)
    for j, (uj, tj) in enumerate(poz):
        if j == i or uj is None: continue
        if K[j]['ojciec'] == i or k['ojciec'] == j: continue
        m = min(m, math.hypot(u - uj, t - tj) - r - RO(K[j]['z1']) - ODST)
    return m

def ukladaj(rnd, u0, t0):
    poz = [(None, None)] * len(K); poz[0] = (u0, t0)
    m = min(zapas_kola(K[0], poz, 0), silnik_ok(u0, t0))
    for i in range(1, len(K)):
        k = K[i]; o = poz[k['ojciec']]; d = M * (k['z1'] + K[k['ojciec']]['z1']) / 2 + LUZ
        kand = []
        for s in range(0, 360, 4):
            a = math.radians(s); poz[i] = (o[0] + d * math.cos(a), o[1] + d * math.sin(a))
            z = min(zapas_kola(K[j], poz, j) for j in range(i + 1))
            kand.append((z, s))
        kand.sort(reverse=True)
        z, s = kand[min(len(kand) - 1, int(rnd.random() ** 3 * 4))]
        a = math.radians(s); poz[i] = (o[0] + d * math.cos(a), o[1] + d * math.sin(a))
        m = min(m, z)
    return m, poz

def zapas_wszystkich(poz, oj):
    m = silnik_ok(*poz[0])
    for i, k in enumerate(K):
        u, t = poz[i]; r = RO(k['z1'])
        m = min(m, u - r - BOK, W - BOK - u - r, t - r - T7[0], T7[1] - t - r)
        if i: m = min(m, t - OS_T0, OS_T1 - t)
        for j in range(i + 1, len(K)):
            if oj[i] == j or oj[j] == i: continue
            m = min(m, math.hypot(u - poz[j][0], t - poz[j][1]) - r - RO(K[j]['z1']) - ODST)
    return m

def poloz(u0, t0, kol, oj, kat):
    poz = [None] * len(K); poz[0] = (u0, t0)
    for i in kol[1:]:
        o = poz[oj[i]]; d = M * (K[i]['z1'] + K[oj[i]]['z1']) / 2 + LUZ
        poz[i] = (o[0] + d * math.cos(kat[i]), o[1] + d * math.sin(kat[i]))
    return poz

def drzewo(rnd):
    """kolejność, ojcowie, kąty — zachłannie: każde koło do dowolnego już ustawionego, w miejscu z największym zapasem"""
    u0, t0 = rnd.uniform(40, 260), rnd.uniform(71, 90)
    kol = [0] + rnd.sample(range(1, len(K)), len(K) - 1); oj = [-1] * len(K); kat = [0.0] * len(K); poz = [None] * len(K); poz[0] = (u0, t0)
    for n, i in enumerate(kol[1:], 1):
        kand = []
        for o in kol[:n]:
            d = M * (K[i]['z1'] + K[o]['z1']) / 2 + LUZ
            for s_ in range(0, 360, 8):
                a_ = math.radians(s_); p = (poz[o][0] + d * math.cos(a_), poz[o][1] + d * math.sin(a_))
                r = RO(K[i]['z1']); m = min(p[0] - r - BOK, W - BOK - p[0] - r, p[1] - r - T7[0], T7[1] - p[1] - r, p[1] - OS_T0, OS_T1 - p[1])
                for j in kol[:n]:
                    if j != o: m = min(m, math.hypot(p[0] - poz[j][0], p[1] - poz[j][1]) - r - RO(K[j]['z1']) - ODST)
                kand.append((m, o, a_, p))
        kand.sort(key=lambda x: -x[0]); m, o, a_, p = kand[min(len(kand) - 1, int(rnd.random() ** 4 * 6))]
        oj[i], kat[i], poz[i] = o, a_, p
    return kol, oj, kat, poz

if __name__ == '__main__':
    rnd = random.Random(2059); naj = None
    for proba in range(int(os.environ.get('PROBY', 1500))):
        kol, oj, kat, poz = drzewo(rnd)
        m = zapas_wszystkich(poz, oj)
        if naj is None or m > naj[0]: naj = (m, kol, oj, kat, poz[0]); print(f'drzewo {proba}: zapas {m:.2f}')
    for start in range(int(os.environ.get('STARTY', 6))):
        m, kol, oj, kat, (u0, t0) = naj; kat = list(kat); cur = m; temp = 2.0
        for it in range(30000):
            u1, t1, k1 = u0, t0, list(kat)
            if rnd.random() < 0.15: u1 += rnd.gauss(0, 5); t1 += rnd.gauss(0, 2)
            else: i = rnd.randrange(1, len(K)); k1[i] += rnd.gauss(0, 0.3)
            z = zapas_wszystkich(poloz(u1, t1, kol, oj, k1), oj)
            if z > cur or rnd.random() < math.exp((z - cur) / temp):
                u0, t0, kat, cur = u1, t1, k1, z
                if cur > naj[0]: naj = (cur, kol, oj, list(kat), (u0, t0))
            temp = max(0.01, temp * 0.9997)
        print(f'wyżarzanie {start}: najlepszy {naj[0]:.2f}')
    m, kol, oj, kat, (u0, t0) = naj; poz = poloz(u0, t0, kol, oj, kat)
    obr = [1.0] * len(K)
    for i in kol[1:]: obr[i] = obr[oj[i]] * K[oj[i]]['z1'] / K[i]['z1']
    K = [dict(k, ojciec=oj[i], obroty=round(obr[i], 3)) for i, k in enumerate(K)]
    print(f'pleksa {PLEKSA_T:.1f} mm; pas kół (≥ 6,4 mm) t {T7[0]:.1f}–{T7[1]:.1f}, płyta t {PL_T0:.1f}–{PL_T1:.1f}; najmniejszy zapas {m:.2f} mm')
    # co ogranicza (5 najmniejszych zapasów)
    lst = [('silnik', silnik_ok(*poz[0]))]
    for i, k in enumerate(K):
        u, t = poz[i]; r = RO(k['z1'])
        lst += [(f'koło {i} z{k["z1"]} u-', u - r - BOK), (f'koło {i} u+', W - BOK - u - r), (f'koło {i} t góra', t - r - T7[0]), (f'koło {i} t dół', T7[1] - t - r)]
        if i: lst += [(f'oś {i} płyta góra', t - OS_T0), (f'oś {i} płyta dół', OS_T1 - t)]
        for j in range(i + 1, len(K)):
            if K[j]['ojciec'] == i or k['ojciec'] == j: continue
            lst.append((f'koła {i}–{j}', math.hypot(u - poz[j][0], t - poz[j][1]) - r - RO(K[j]['z1']) - ODST))
    print('ogranicza:', sorted(lst, key=lambda x: x[1])[:8])
    assert m >= 0.5, 'koła nie mieszczą się pod mniejszą pleksą'
    if os.environ.get('TYLKO_TEST'): raise SystemExit
    # zegar AR: tarcza Ø96 na pleksie — miejsce, gdzie zasłania najmniej kół (może wchodzić na pas ramki)
    ZR = U['zegar']['r']; zeg = None
    for zu in range(int(ZR), int(W - ZR) + 1, 3):
        for zt in range(int(ZR), int(PLEKSA_T - ZR) + 1, 3):
            zas = sum(max(0.0, ZR + RO(K[i]['z1']) - math.hypot(zu - u, zt - t)) for i, (u, t) in enumerate(poz))
            if zeg is None or zas < zeg[0]: zeg = (zas, zu, zt)
    nowe = dict(U); nowe['pleksa'] = [300, round(PLEKSA_T, 1)]
    nowe['zegar'] = {'u': zeg[1], 't': zeg[2], 'r': ZR}; nowe['silnik'] = {'u': round(poz[0][0], 2), 't': round(poz[0][1], 2)}
    nowe['kola'] = [dict(k, u=round(poz[i][0], 2), t=round(poz[i][1], 2)) for i, k in enumerate(K)]
    nowe['plyta_t'] = [round(PL_T0, 1), round(PL_T1, 1)]
    json.dump(nowe, open(PLIK, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('zapisano cad/tryby_uklad.json; zegar', nowe['zegar'], 'silnik', nowe['silnik'])
