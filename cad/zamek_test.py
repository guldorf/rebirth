# REBIRTH — test zamka: kolizje części po złożeniu i czy zasuwka cofa się TYLKO przy właściwym ustawieniu.
# Uruchomienie: python cad/zamek_test.py
import itertools, math, random, sys
from shapely import affinity
import zamek as Z
sys.stdout.reconfigure(encoding='utf-8')

def rec(fn, *a):
    Z.REC.clear(); r = fn(*a); return list(Z.REC)
P = {}
for k, n in enumerate(['zew', 'srod', 'wewn']):
    P[n] = rec(lambda k=k: Z.ring_part(k)[0])
P['srodek'] = rec(lambda: Z.cap_part()[0])
P['korpus'] = rec(lambda: Z.body_part()[0])
P['pokrywa'] = rec(Z.back_part)
P['zasuwka'] = rec(Z.slider_part)
P['zawleczka'] = rec(Z.pin_part)

def overlap(A, B, rotA=0, rotB=0, dyB=0):
    worst = 0
    for sa, a0, a1 in A:
        for sb, b0, b1 in B:
            if min(a1, b1) - max(a0, b0) < 1e-6: continue
            ga = affinity.rotate(sa, -rotA, origin=(0, 0)) if rotA else sa
            gb = affinity.rotate(sb, -rotB, origin=(0, 0)) if rotB else sb
            if dyB: gb = affinity.translate(gb, 0, dyB)
            worst = max(worst, ga.intersection(gb).area)
    return worst

ok = True
print('Kolizje po złożeniu, pierścienie w pozycji zatrzasku (pole wspólne, mm²; ma być ~0):')
ROT = {n: -Z.SLOT[k][(Z.SOL[k] + 3) % Z.N[k]] for k, n in enumerate(['zew', 'srod', 'wewn'])}
for a, b in itertools.combinations(P, 2):
    v = overlap(P[a], P[b], ROT.get(a, 0), ROT.get(b, 0))
    if v > 0.01: ok = False
    if v > 0.01 or a in ('zew', 'zasuwka'): print(f'  {a:9s} × {b:9s}: {v:.3f}')

def ring_rot(k, idx):   # obrót pierścienia k, przy którym glif idx stoi pod znacznikiem (godz. 12)
    return -Z.SLOT[k][idx]
def blocked(rots):     # czy zasuwka cofnięta o TRAVEL zderza się z którymś pierścieniem
    names = ['zew', 'srod', 'wewn']
    return [overlap(P[names[k]], P['zasuwka'], rotA=rots[k], dyB=-Z.TRAVEL) > 0.01 for k in range(3)]

def blocked_o(d):       # wszystkie pierścienie o 1 glif obok: czy cofnięcie o d zderza bolce
    return any(overlap(P[n], P['zasuwka'], rotA=ring_rot(k, (Z.SOL[k] + 1) % Z.N[k]), dyB=-d) > 0.005 for k, n in enumerate(['zew', 'srod', 'wewn']))
good = [ring_rot(k, Z.SOL[k]) for k in range(3)]
print('Właściwe glify → zablokowane pierścienie:', blocked(good), '(ma być [False, False, False])')
ok &= not any(blocked(good))
# każdy inny glif na każdym pierścieniu (pozostałe dobrze) musi blokować
for k in range(3):
    for idx in range(Z.N[k]):
        if idx == Z.SOL[k]: continue
        r = list(good); r[k] = ring_rot(k, idx)
        if not blocked(r)[k]: print('  BŁĄD: puszcza przy pierścieniu', k, 'glif', idx); ok = False
print('Każdy błędny glif blokuje:', 'tak' if ok else 'NIE')
# ruch zawleczki: ile musi się cofnąć zasuwka przy każdym położeniu (pole wspólne < 0,02 mm²) — wyciąganie i wciskanie
def potrzeba(dz):
    pin = [(s, a + dz, b + dz) for s, a, b in P['zawleczka']]
    lo, hi = 0.0, 8.0
    if overlap(pin, P['zasuwka']) <= 0.02: return 0.0
    for _ in range(14):
        m = (lo + hi) / 2
        if overlap(pin, P['zasuwka'], dyB=-m) > 0.02: lo = m
        else: hi = m
    return hi
MAKS = 4.2                                    # tyle zasuwka może się cofnąć w bramkach pierścieni i w kanale
droga = [(i * 0.25, potrzeba(i * 0.25)) for i in range(0, 53)]
naj = max(d for _, d in droga); skok = max(abs(a[1] - b[1]) for a, b in zip(droga, droga[1:]))
w_kanale = max(overlap(P['korpus'], P['zasuwka'], dyB=-d) for d in (1.0, 2.0, 3.0, naj, MAKS))
przelot = max(overlap([(s, a + dz, b + dz) for s, a, b in P['zawleczka']], P[c]) for dz in (1, 3, 5, 8, 11) for c in ('korpus', 'pokrywa', 'srodek'))
dobre = [overlap(P[n], P['zasuwka'], rotA=good[k], dyB=-MAKS) for k, n in enumerate(['zew', 'srod', 'wewn'])]
print(f'Zasuwka musi się cofnąć o {naj:.2f} mm (miejsce na {MAKS}); największy skok na 0,25 mm ruchu: {skok:.2f} (ma być ok. 0,25 — skos w obie strony)')
print(f'Cofnięta o {MAKS}: pierścienie {[round(x, 3) for x in dobre]}, kanał {w_kanale:.3f}; zawleczka w otworach {przelot:.3f}')
luz = 0.0                                     # przy złym glifie: o ile da się cofnąć, zanim bolec oprze się o rowek
while not blocked_o(luz + 0.02): luz += 0.02
puszcza = next(dz for dz, d in droga if d > luz + 1e-6)
print(f'Zły glif: zasuwka cofa się najwyżej {luz:.2f} mm z {naj:.2f}; zawleczka rusza się o ok. {puszcza:.2f} mm i staje')
ok &= naj <= MAKS - 0.4 and skok < 0.45 and max(dobre) < 0.01 and w_kanale < 0.01 and przelot < 0.01 and luz < 0.6
# sprężyna z długopisu (2026-12-27): walec Ø4,2 od oparcia w korpusie do języka zasuwki, w plastrach co 0,1; zamknięte i maksymalnie cofnięte
def sprezyna(cof, r=2.1, zs=4.15):
    return [(Z.box(-math.sqrt(r * r - min(abs(z - zs), abs(z + 0.1 - zs)) ** 2), Z.SPR_Y0 + 0.01, math.sqrt(r * r - min(abs(z - zs), abs(z + 0.1 - zs)) ** 2), Z.JEZYK_Y - cof - 0.01), z, z + 0.1)
            for z in [zs - r + 0.1 * i for i in range(round(2 * r / 0.1))]]
spr = max(overlap(sprezyna(c), P[n], rotB=ring_rot(q, i) if q is not None else 0) for c in (0.0, MAKS) for n, q, i in [('korpus', None, 0), ('pokrywa', None, 0), ('srodek', None, 0)] + [('wewn', 2, i) for i in range(Z.N[2])])
jez = max(overlap(P[n], P['zasuwka'], rotA=r, dyB=-d) for n, r in (('srodek', 0), ('srodek', 180), ('pokrywa', 0)) for d in (0.0, 1.0, 2.0, naj, MAKS))
print(f'Sprężyna Ø4,2 w komorze: kolizja {spr:.3f}; język zasuwki × środek (także obrócony o 180°) i pokrywa: {jez:.3f}; długość sprężyny {Z.JEZYK_Y - Z.SPR_Y0:.1f} mm zamknięte, {Z.JEZYK_Y - Z.SPR_Y0 - naj:.1f} mm otwarte')
ok &= spr < 0.01 and jez < 0.01
print('WYNIK:', 'OK' if ok else 'SĄ PROBLEMY')
