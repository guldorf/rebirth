# REBIRTH — test kliku zamka (autor 2026-12-25: „daj większy klik niż teraz”): krążek podłogi korpusu z 3 języczkami pierścienia
# WEWNĘTRZNEGO, w 2 odmianach (autor: „wyczuwalny przeskok, ale żeby łatwo się przesuwała”): 1 wycięcie na brzegu = języczki 0,8 mm
# (lżej), 2 wycięcia = 1,0 mm (tak jest teraz w korpusie, JEZ_T w zamek.py). Na krążek kładzie się docelowy pierścień wewnętrzny (druk/zamek/5) i środek (6), 2 wkręty M3 × 8 od spodu.
# Uruchom: python cad/zamek_klik.py → cad/stl/testy/zamek_klik_1.stl, _2.stl; rysunek: zamek_klik_rysunek.py
import os, math
import numpy as np, manifold3d as m3, trimesh
import zamek as Z
TU = Z.DIR; K = 2; R = Z.B[2] + 3
def pr(x0, y0, x1, y1): return m3.CrossSection.square([x1 - x0, y1 - y0]).translate([x0, y0])
def kolo(r, x=0, y=0, n=48): return m3.CrossSection.circle(r, n).translate([x, y])
ODMIANY = [(1, 0.8), (2, 1.0)]
def krazek(grub=Z.JEZ_T, wyc=0):
    y = -Z.RD[K]; fp, fs = m3.CrossSection(), m3.CrossSection()
    for a in Z.katy_jez(K):
        fp += pr(-18.02, y - 3.52, 4.02, y + 3.52).rotate(180 - a); fs += (pr(-18, y - 3.5, 4, y + 3.5) - pr(-19, y - 2.5, 3, y + 2.5)).rotate(180 - a)
    znak = m3.CrossSection([[(0, R - 0.5), (2.3, R + 4), (-2.3, R + 4)]])        # znacznik jak na korpusie
    d = kolo(R, n=180) + pr(-5, R - 2, 5, R + 5) - kolo(1.7, 10, 0) - kolo(1.7, -10, 0); zj = 5 - grub
    for i in range(wyc): d -= kolo(1.3, *Z.polar(R, 90 + 5 * (i - (wyc - 1) / 2)))
    m = (d - fp).extrude(zj - 2.0 + 0.01).translate([0, 0, 2.0]) + (d - fs).extrude(5 - zj).translate([0, 0, zj])
    for i in range(round(Z.WYP_H / Z.KROK_D)):
        for a in Z.katy_jez(K):
            m += kolo(Z.wyp_r((i + 1) * Z.KROK_D), *Z.polar(Z.RD[K], a), 24).extrude(Z.KROK_D + 0.01).translate([0, 0, 5 + i * Z.KROK_D - 0.01])
    return m - znak.extrude(1).translate([0, 0, 4.4])
def sila(szer, t, ug, L=18.0, E=2700.0):   # języczek jak belka wsporniczka, PLA: siła osiowa (N), naprężenie (MPa)
    return 3 * E * (szer * t ** 3 / 12) * ug / L ** 3, 1.5 * E * t * ug / L ** 2
if __name__ == '__main__':
    st = math.atan(Z.WYP_H / (Z.WYP_R0 - Z.WYP_R1)); MI = 0.25; prz = (math.tan(st) + MI) / (1 - MI * math.tan(st))   # siła osiowa → siła na obwodzie
    for nr, g in ODMIANY:
        m = krazek(g, nr).translate([0, 0, -2.0]); me = m.to_mesh(); p = os.path.join(TU, 'stl', 'testy', f'zamek_klik_{nr}.stl')
        t = trimesh.Trimesh(me.vert_properties[:, :3], me.tri_verts); t.export(p); t = trimesh.load(p)
        f = [3 * sila(5, g, Z.WYP_H - luz)[0] for luz in (Z.GAP, 0.0)]
        print(f'zamek_klik_{nr}.stl', t.extents.round(1), 'szczelny', t.is_watertight, 'części', len(m.decompose()), f'| język {g}: docisk {f[0]:.1f}–{f[1]:.1f} N, przeskok ok. {f[0] * prz:.1f}–{f[1] * prz:.1f} N na obwodzie, między glifami ok. {f[1] * MI:.1f} N')
    # kolizja z docelowym pierścieniem: w położeniu glifu 0, w połowie drogi wypustki muszą się chować w podłogę
    Z.REC.clear(); Z.ring_part(K); rec = [r for r in Z.REC if r[1] < 6.5]
    from shapely import affinity
    def wsp(obr):
        w = 0
        for i in range(round(Z.WYP_H / Z.KROK_D)):
            zs = 5 + (i + 0.5) * Z.KROK_D
            for s, z0, z1 in rec:
                if z0 < zs < z1: w = max(w, sum(affinity.rotate(s, obr, origin=(0, 0)).intersection(Z.circle(Z.wyp_r((i + 1) * Z.KROK_D), *Z.polar(Z.RD[K], a), 24)).area for a in Z.katy_jez(K)))
        return w
    print('wypustki / pierścień (mm²): na glifach', max(round(wsp(Z.SLOT[K][i]), 3) for i in range(Z.N[K])), '| w połowie między glifami', round(wsp(Z.SLOT[K][0] + 180 / Z.N[K]), 1), '(> 0 = języczki się uginają)')
