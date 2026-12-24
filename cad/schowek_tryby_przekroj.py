# REBIRTH — przekrój schowka z trybami po zmniejszeniu (autor 2026-12-18): ścianki 5 i 6 jak segmenty 3 i 4 w schowku pod niebem.
# Ścianka 6 stoi w grze pod 60° — tak samo jak w zamkniętym pudełku — więc mniejszy trójkąt w narożniku 5|6 (ścianka 5,
# ścianka 6, pleksa) jest taki sam w obu stanach i pleksa może zostać na miejscu. Rozmiar dobrany tak, żeby w zamkniętym
# pudełku pleksa (3 mm) nie dotknęła leżącej wieży (dziesięciokąt na segmencie 2). Wcześniej: ścianka 6 pod 55°, pleksa 177
# (nie mieściła się w zamkniętym pudełku).
# Układ jak w tryby.py: t wzdłuż pleksy od GÓRNEJ krawędzi (przy ściance 6, t = 0) do dolnej (przy ściance 5, t = PLEKSA_T),
# glebokosc(t) = odległość od SPODU pleksy do ścianek w głąb (prostopadle do pleksy).
import math

from wymiary import W as BOK       # 110 od 2026-12-24 (trójkąt i pleksa liczone od narożnika 5|6, więc bez zmian)
T = 6.0
PLEKSA_GR = 3.0
A_OD, B_OD = 78.0, 93.0          # pleksa: na ściance 5 A_OD mm od wewn. narożnika 5|6, na ściance 6 B_OD (górna krawędź)
WIEZA_RIN = 123.2 / 2

# Oś zawiasu jest w POŁOWIE grubości ścianki, więc lico wewnętrzne leży T/2 od osi (poprawione 2026-12-24: było T — wszystkie
# luzy w zamkniętym pudełku wychodziły o kilka mm za małe; części liczone od narożnika, więc bez zmian).
Ri = BOK * math.sqrt(3) / 2 - T / 2
Rv = Ri / math.cos(math.radians(30))
def _V(deg): return (Rv * math.cos(math.radians(deg)), Rv * math.sin(math.radians(deg)))
# zamknięte pudełko (środek = 0,0): segment 2 (z wieżą) ma normalną 0°, ścianka 5 = 240°, ścianka 6 = 180°, narożnik 5|6 = 210°
V56, V15, V46 = _V(210), _V(270), _V(150)
OS_WIEZY = (Ri - WIEZA_RIN, 0.0)
def _wzdl(P, Q, d): L = math.dist(P, Q); return (P[0] + (Q[0] - P[0]) * d / L, P[1] + (Q[1] - P[1]) * d / L)

def uklad(a=A_OD, b=B_OD):
    A, B = _wzdl(V56, V15, a), _wzdl(V56, V46, b)
    L = math.dist(A, B); u = ((A[0] - B[0]) / L, (A[1] - B[1]) / L)            # od B (góra, t = 0) do A
    n = (-u[1], u[0])
    if n[0] * (V56[0] - B[0]) + n[1] * (V56[1] - B[1]) < 0: n = (-n[0], -n[1])  # w głąb trójkąta
    def przec(P, d, Q1, Q2):
        ex, ey = Q2[0] - Q1[0], Q2[1] - Q1[1]; den = d[0] * ey - d[1] * ex
        return 1e9 if abs(den) < 1e-12 else ((Q1[0] - P[0]) * ey - (Q1[1] - P[1]) * ex) / den
    def gl(t):
        if t <= 0 or t >= L: return 0.0
        P = (B[0] + u[0] * t, B[1] + u[1] * t)
        return max(0.0, min(x for x in (przec(P, n, V56, V15), przec(P, n, V56, V46)) if x > -1e-9))
    # luz do wieży: odległość osi od spodu pleksy minus pleksa minus obrys dziesięciokąta w tym kierunku
    nc = -(n[0] * (OS_WIEZY[0] - B[0]) + n[1] * (OS_WIEZY[1] - B[1]))
    phi = math.degrees(math.atan2(n[1], n[0]))                                  # kierunek od wieży do pleksy = n
    d = ((phi + 18) % 36) - 18
    # (poprawione 2026-12-24: w kierunku d od normalnej ściany najdalej sięga RÓG dziesięciokąta, nie R/cos d — wcześniej luz wychodził o 1,6 za duży)
    luz = nc - PLEKSA_GR - WIEZA_RIN / math.cos(math.radians(18)) * math.cos(math.radians(18 - abs(d)))
    kat = math.degrees(math.acos(abs(u[0] * math.cos(math.radians(240 - 90)) + u[1] * math.sin(math.radians(240 - 90)))))
    return dict(L=L, gl=gl, luz=luz, A=A, B=B, u=u, n=n)

_U = uklad()
PLEKSA_T = _U['L']
LUZ_WIEZA = _U['luz']
def glebokosc(t): return _U['gl'](t)

if __name__ == '__main__':
    print(f'pleksa {PLEKSA_T:.1f} × 300 (było 177), luz do wieży w zamkniętym pudełku {LUZ_WIEZA:.1f} mm, '
          f'najgłębiej {max(glebokosc(t / 2) for t in range(int(PLEKSA_T * 2))):.1f} mm')
