# REBIRTH — testowe zakrętki schowka w figurce Dr Dooma (autor 2026-12-21: zakrętka v3 chodzi za luźno).
# Ta sama zakrętka co w cad/doom_schowek.py (gwint 2 mm, w drugą stronę, pierścień 3,8 mm, kubeczek, szczelina na monetę),
# tylko z mniejszym luzem gwintu. Figurka ma luz 0,3; zakrętka v3 miała 0,5 (razem 0,8 — zazębienie tylko 0,3 mm, za luźno),
# v1 miała 0,3 (razem 0,6 — za ciasno). Testy pomiędzy:
#   doom_zakretka_luz035.stl — luz 0,35 (razem 0,65), 1 kropka w środku (na dnie kubeczka)
#   doom_zakretka_luz042.stl — luz 0,42 (razem 0,72), 2 kropki w środku
#   doom_zakretka_luz025.stl — luz 0,25 (razem 0,55), 3 kropki — ciaśniej (autor 2026-12-21)
#   doom_zakretka_luz018.stl — luz 0,18 (razem 0,48), 4 kropki
#   doom_zakretka_luz013.stl — luz 0,13 (razem 0,43), 5 kropek ← WYBRANA (autor 2026-12-22)
#   doom_zakretka_luz008.stl — luz 0,08 (razem 0,38), 6 kropek — najciaśniej
# Skrypt nie potrzebuje modelu figurki (zakrętka jest nasza). Uruchom: python cad/doom_zakretka_test.py → cad/stl/testy/
import os, math
import numpy as np, manifold3d as m3, trimesh

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stl', 'testy'); os.makedirs(OUT, exist_ok=True)
P, GL = 2.0, 1.1                    # jak w doom_schowek.py
D_OTW, L_GW = 38.0, 8.0
H_ZAK, DNO_ZAK = (L_GW - 0.4) / 2, 2.4
SZCZ = (11.0, 1.2)
SEG = 160
WARIANTY = [(0.35, 1), (0.42, 2), (0.25, 3), (0.18, 4), (0.13, 5), (0.08, 6)]   # luz zakrętki, liczba kropek (0,25 … 0,08 — autor 2026-12-21)


def profil(s, rmin, rmax):
    fl = GL * math.tan(math.radians(30)); plaski = (P - 2 * fl) / 2
    s = s % P
    if s < plaski: return rmin
    if s < plaski + fl: return rmin + (rmax - rmin) * (s - plaski) / fl
    if s < 2 * plaski + fl: return rmax
    return rmax - (rmax - rmin) * (s - 2 * plaski - fl) / fl


def gwint(rmax, h):
    rmin = rmax - GL
    pts = [(profil(i / SEG * P, rmin, rmax) * math.cos(2 * math.pi * i / SEG), profil(i / SEG * P, rmin, rmax) * math.sin(2 * math.pi * i / SEG)) for i in range(SEG)]
    return m3.CrossSection([pts]).extrude(h, n_divisions=int(h / P * 48), twist_degrees=360.0 * h / P)


def walec(r, h, r2=None): return m3.Manifold.cylinder(h, r, r if r2 is None else r2, SEG)


def zakretka(luz, kropki):
    r_gw = D_OTW / 2
    z = gwint(r_gw - luz, H_ZAK)
    z = z ^ (walec(r_gw + 2, H_ZAK - 0.9) + walec(r_gw + 2, 0.9, r_gw - GL - 0.5).translate([0, 0, H_ZAK - 0.9]))   # fazka na wejściu
    z -= walec(r_gw - GL - luz - 1.6, L_GW).translate([0, 0, DNO_ZAK])                                              # kubeczek
    z -= m3.Manifold.cube([SZCZ[0], SZCZ[1], 2 * (DNO_ZAK + 1)], True)                                              # szczelina na monetę (na wylot)
    for k in range(kropki):                                                                                          # oznaczenie: kropki W ŚRODKU, na dnie kubeczka (autor 2026-12-21)
        z -= m3.Manifold.sphere(0.9, 24).translate([(k - (kropki - 1) / 2) * (5.0 if kropki <= 4 else 4.0), 9.0, DNO_ZAK])
    return z


if __name__ == '__main__':
    for luz, kropki in WARIANTY:
        m = zakretka(luz, kropki); me = m.to_mesh()
        t = trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False)
        t.apply_translation([0, 0, -t.bounds[0][2]])
        nazwa = f'doom_zakretka_luz{int(round(luz * 100)):03d}.stl'; t.export(os.path.join(OUT, nazwa))
        print(f'{nazwa}: luz {luz} (razem z figurką {0.3 + luz:.2f}), zazębienie {GL - 0.3 - luz:.2f} mm, {kropki} kropk{"a" if kropki == 1 else "i"}, '
              f'{(t.bounds[1] - t.bounds[0]).round(1)}, szczelna {t.is_watertight}')
