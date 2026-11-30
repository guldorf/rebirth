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
print('WYNIK:', 'OK' if ok else 'SĄ PROBLEMY')
