# REBIRTH — fałszywe wnęki bębna w pierścieniu 1 wieży (autor 2026-12-23: „powtórz imitację wnęki w trzech częściach, aby nie było
# oczywiste, gdzie jest teleport”). Okna w ścianach 2, 6 i 8 (osobno, żadne dwie obok siebie — autor 2026-12-23; wcześniej 2, 7, 8) są takie same jak prawdziwe (ściana 0), a za każdym stoi wkładka
# z wypukłym czołem — taki sam łuk Ø90 i ta sama głębokość co bęben w pozycji „pusto”. Drukować z TEGO SAMEGO filamentu co bęben,
# na stojąco (jak bęben), bez podpór. Odpadły: 1 (LED), 3 i 4 (uchwyt klucza), 5 (koszyki 18650), 9 (bęben).
# Czoło ma te same białe paski co bęben w pozycji zerowej (beben.wzor), więc każda wkładka to 2 pliki: baza + ścieżki = 1 obiekt.
# Montaż: pierścień 1 przykręcić do sześciokąta (4 × M3 przez uszy), potem wkładki od środka — stają na uszach — i 2–3 krople kleju
# na gorąco (żeby dało się wyjąć i dojść do wkrętów), na końcu bęben i korba.
# Pliki: cad/stl/wieza_v2/wneka_imitacja_sciana_2_*, _sciana_6_* i _sciana_8_* (_baza + _sciezki).
# Uruchom: python cad/wneki_imitacje.py
import os, sys, math
import numpy as np, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wieza as W, beben as B
from bateria import zapisz, raport

Z0, Z1 = W.USZY_T + 0.1, 69.0               # stoi na uszach (3 mm), kończy się 3,5 mm nad oknem
PODL, STROP = W.OKNO[1] - 0.1, W.OKNO[2] + 0.1   # podłoga i strop schowane tuż za krawędzią okna
US = W.OKNO[0] + 0.05                       # wnętrze wkładki tak szerokie jak okno
SC, BOCZ, LUZ, PRZEGR = 4.2, 1.6, 0.15, 0.6 # grubość czoła i boków, luz do ściany, pół przegrody między sąsiednimi wnękami
GRUPY = {'sciana_2': (2,), 'sciana_6': (6,), 'sciana_8': (8,)}


def _sc(m, i): return m.rotate([0, 0, -36 * i])                              # ze ściany 0 (+y) na ścianę i
def _pr(u0, u1, y0, y1, z0, z1): return m3.Manifold.cube([u1 - u0, y1 - y0, z1 - z0]).translate([u0, y0, z0])
def _wal(r, z0, z1): return B.walec(r, z1 - z0, 0, B.OS_Y, z0, 192)        # łuk bębna


def dol_wkl(sciany):
    """ściana 2 ma uszy w obu narożnikach (wkładka stoi na nich); 6 i 8 tylko w jednym — sięgają do sześciokąta"""
    return Z0 if all(36 * i + s * 18 in W.USZY[0] for i in sciany for s in (-1, 1)) else 0.1


def wkladka(sciany):
    pelna, pusta = m3.Manifold(), m3.Manifold()
    Z0 = dol_wkl(sciany)
    srodek = W.pryzma(W.dziesieciokat(W.AIN - LUZ), Z0, Z1)
    for i in sciany:
        u = US + BOCZ
        pelna += _sc(_pr(-u, u, W.AIN - 9, W.AIN, Z0, Z1) - _wal(B.R - SC, Z0 - 1, Z1 + 1), i)
        v = _pr(-US, US, W.AIN - 9, W.AIN + 1, PODL, STROP) - _wal(B.R, 0, 80)
        for s in (-1, 1):                                                       # przegroda w dwusiecznej narożnika od strony sąsiedniej wnęki
            if (i + (1 if s > 0 else -1)) % 10 in sciany:
                n = W.kat(W.D(18 * s)); t = np.array([n[1], -n[0]]) * s          # dwusieczna i kierunek „na zewnątrz” sektora
                a = PRZEGR * t * -1
                kl = [tuple(a - 5 * n), tuple(a + 90 * n), tuple(a + 90 * n - 90 * t), tuple(a - 5 * n - 90 * t)]
                v ^= W.pryzma(W.wiel(kl), 0, 80)
        pusta += _sc(v, i)
    m = (pelna ^ srodek) - pusta
    for c in W.USZY[0]:                                                         # żebra uszu i łby wkrętów M3
        b = W.kat(W.D(c)); V = W.AIN / W.C18 * b
        m -= m3.Manifold.batch_hull([W.pryzma(W.kolo(W.USZY_R + 0.3, V), 0, 3.1), W.pryzma(W.kolo(0.9, V - 0.2 * b), 9.3, 9.4)])
        m -= W.pryzma(W.kolo(3.0, V - 3.6 * b), 0, 6.1)
    rama, wew = W.koszyki_2d(); m -= W.pryzma((rama + wew).offset(0.3, m3.JoinType.Miter), -1, 90)   # koszyki 18650 za ścianą 5
    if Z0 < 1: m -= W.pryzma(B.obrys_dolu().offset(0.3, m3.JoinType.Round), -1, B.Z_DOL + B.PL_T + 0.3)          # płyta dolna bębna
    cz = sorted(m.decompose(), key=lambda q: -q.volume()); return cz[0]


def wkladki(): return {n: wkladka(s) for n, s in GRUPY.items()}


def para(n):
    """(wkładka z wgłębieniem — 1 kolor, baza drzwi, paski drzwi); drzwi dokładane, takie same jak na bębnie (autor 2026-12-29)"""
    i, = GRUPY[n]; bz, sc = B.drzwi(str(i))
    return wkladka(GRUPY[n]) - _sc(B.wglebienie(PODL + 0.02, STROP - 0.02), i), _sc(bz, i), _sc(sc, i)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); out = os.path.join(W.TU, 'stl', 'wieza_v2'); P1 = W.pierscien1()
    kos = m3.Manifold()
    kos += W.pryzma(W.koszyki_2d()[1], 0, 79)
    inne = {'pierścień 1': P1, 'bęben + 1 mm': B.walec(B.R + 1, 75, 0, B.OS_Y), 'płyty bębna': B.dol() + B.gora(), 'serwo': B.serwo_obrys(), 'koszyki': kos,
            'korba': W.prost_sc(W.SC_KORBA, -18.5, 18.5, 73, 97, W.GR + 0.01, W.GR + 38)}
    for n, m in wkladki().items():
        raport(n, m); assert m.status() == m3.Error.NoError
        print('  kolizje (mm³):', {k: round((m ^ q).volume(), 2) for k, q in inne.items()})
        for i in GRUPY[n]:                                                      # patrząc przez okno na wprost: wszędzie czoło wkładki, na głębokości bębna
            tyl = [min((round(W.AP - p, 2) for p in np.linspace(W.AP, W.AIN - 9, 230) if not (_sc(m, -i) ^ _pr(u - .05, u + .05, p - .05, p + .05, z - .05, z + .05)).is_empty()), default=None)
                   for z in (8, 35, 64) for u in (-17, -9, 0, 9, 17)]
            print(f'  ściana {i}: głębokość czoła przy u −17…17 (z 8, 35, 64):', tyl, '| bęben:', [round(W.AP - B.OS_Y - math.sqrt(B.R ** 2 - u * u), 2) for u in (-17, -9, 0, 9, 17)])
        w, bz, sc = para(n); print('  wkładka / drzwi:', round((w ^ (bz + sc)).volume(), 3), '| drzwi / pierścień 1:', round(((bz + sc) ^ P1).volume(), 3), '| w kawałkach:', len(w.decompose()))
        zapisz(W.do_stl(W.odbij(w.translate([0, 0, -dol_wkl(GRUPY[n])]))), os.path.join(out, f'wneka_imitacja_{n}.stl'))      # stoi i patrzy tak jak w wieży (filament duo)
        for kon in ('baza', 'sciezki'):                                         # stara wersja z paskami wtopionymi w czoło
            if os.path.exists(f := os.path.join(out, f'wneka_imitacja_{n}_{kon}.stl')): os.remove(f)
