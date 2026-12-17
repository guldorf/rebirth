# REBIRTH — gniazdo korby w wieży na enkoderze KY-040 (EC11) — 2026-12-13, zamiast AS5600 + magnesu i klocka korba_gniazdo.
# Autor ma moduł KY-040: płytka z enkoderem EC11 (kliki wbudowane, kierunek, przycisk w osi), tuleja M7 × 0,75 z nakrętką,
# oś Ø6 ze ścięciem D. Wymiary ze zdjęć z linijką (typowe EC11) — DO SPRAWDZENIA suwmiarką, zwłaszcza WAL (oś za tuleją).
#
#  - korba_sprzeglo: wciskane na oś D enkodera, od zewnątrz wieży; złoty kołnierz Ø18 obraca się razem z korbą,
#    w nim kwadratowe gniazdo na czop korby (6,6 × 7,0, jak dotychczasowe korba_gniazdo) i magnes 3×2 na dnie;
#  - korba_uchwyt: „mostek” wklejany od środka na ścianę 8 wieży, w płytce otwór na tuleję M7 — enkoder przykręca się nakrętką.
# Korba (cad/korba.py) BEZ ZMIAN — kwadratowy czop, dystans 1,5 opiera się o kołnierz sprzęgła.
#
# Układ: z = 0 wewnętrzna strona ściany 8, z < 0 na zewnątrz (zewn. strona ściany z = −3), z > 0 w głąb wieży; oś = oś z.
# Uruchom: python cad/korba_enkoder.py   → cad/stl/korba/korba_sprzeglo.stl, korba_uchwyt.stl, cad/podglad/korba_enkoder.png
import os, sys
import numpy as np, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import korba as K

SEG = 96
GR = 3.0                                  # ściana wieży
# --- enkoder KY-040 / EC11 (ze zdjęć; typowe) ---
OS_D, OS_PLASKI = 6.0, 4.5                # oś Ø6, przez ścięcie 4,5 mm
WAL = 13.0                                # oś wystaje za czoło tulei — potwierdzone zdjęciem z linijką 2026-12-13 (20 od korpusu − tuleja 7)
TULEJA_D, TULEJA_L = 7.0, 7.0             # gwint M7 × 0,75, długość tulei
NAKR_H, NAKR_S = 2.0, 10.0                # nakrętka M7 (grubość, rozmiar klucza)
KORPUS = (12.5, 13.5, 6.5)                # korpus EC11: szer. × wys. × głęb. (za płytką uchwytu)
PCB = (26.0, 19.0, 1.6)                   # płytka KY-040 (ze zdjęć ok. 26 × 19)
# --- sprzęgło ---
KOLN_R, KOLN_H = 9.0, 1.5                 # złoty kołnierz na zewnątrz ściany (obraca się)
SZCZ = 0.5                                # szczelina kołnierz — ściana
TRZON_R = 6.0                             # trzon w otworze ściany (otwór Ø12,6)
OTW_SC = 2 * TRZON_R + 0.6
GN_K = K.CZOP + 2 * K.LUZ                 # kwadrat gniazda 6,6
GN_GL = K.CZOP_L                          # głębokość = długość czopu (dystans korby opiera się o kołnierz)
DNO = 1.0                                 # przegroda między magnesem a otworem na oś
OTW_GL = 10.0                             # otwór D na oś (głębokość)
LUZ_OS = 0.23                             # otwór Ø6,46, ścięcie 1,73 od osi (autor 2026-12-17 po wydruku: dalej ciężko, +0,1; 2026-12-14: 0,08 → 0,13). Kwadrat na czop korby bez zmian (dobry)
# --- uchwyt ---
PLYTKA_G = 2.5
MOSTEK_W, MOSTEK_H, NOGA = 22.0, 24.0, 2.5   # prześwit między nogami, wysokość, grubość nogi
STOPKA = 5.0                              # stopki do klejenia na ścianie (na boki; 5 mm — przy 6 wchodziły w narożniki dziesięciokąta)

Z_KOLN = -GR - SZCZ - KOLN_H              # czoło kołnierza (strona gracza)
L_SPRZ = KOLN_H + GN_GL + K.MAGNES[1] + DNO + OTW_GL
Z_OTW_DNO = Z_KOLN + KOLN_H + GN_GL + K.MAGNES[1] + DNO   # dno otworu na oś
Z_OS_KON = Z_OTW_DNO + 1.0                # koniec osi 1 mm przed dnem
Z_TULEJA = Z_OS_KON + WAL                 # czoło tulei
Z_PLYTKA = Z_TULEJA + TULEJA_L - PLYTKA_G # płytka uchwytu (strona ściany); enkoder za nią


def walec(r, h, r2=None):
    return m3.Manifold.cylinder(h, r, r if r2 is None else r2, SEG)


def sprzeglo():
    """z = 0 czoło kołnierza (druk tą stroną na stole), +z w głąb wieży."""
    s = walec(KOLN_R, KOLN_H) + walec(TRZON_R, L_SPRZ - KOLN_H).translate([0, 0, KOLN_H])
    sq = m3.CrossSection.square([GN_K, GN_K], True)
    s -= sq.extrude(GN_GL + KOLN_H + 0.01).translate([0, 0, -0.01])
    s -= m3.CrossSection.square([GN_K + 2 * K.FAZ] * 2, True).extrude(K.FAZ + 0.01, scale_top=[GN_K / (GN_K + 2 * K.FAZ)] * 2).translate([0, 0, -0.01])
    zm = KOLN_H + GN_GL
    s -= walec(K.MAGNES[0] / 2, K.MAGNES[1] + 0.01).translate([0, 0, zm - 0.01])
    d = (m3.CrossSection.circle(OS_D / 2 + LUZ_OS, SEG)
         ^ m3.CrossSection.square([OS_D + 2, OS_D + 2], True).translate([-(OS_D + 2) / 2 + (OS_PLASKI - OS_D / 2 + LUZ_OS), 0]))
    s -= d.extrude(OTW_GL + 0.01).translate([0, 0, L_SPRZ - OTW_GL])
    s -= walec(OS_D / 2 + LUZ_OS + 0.5, 0.5 + 0.01, OS_D / 2 + LUZ_OS).translate([0, 0, L_SPRZ - 0.5])   # fazka wejścia osi
    return s


def uchwyt():
    """z = 0 stopki (klej na ścianie), płytka z otworem na tuleję na z = Z_PLYTKA."""
    zp = Z_PLYTKA
    w = MOSTEK_W / 2
    u = m3.Manifold.cube([MOSTEK_W + 2 * NOGA, MOSTEK_H, PLYTKA_G]).translate([-w - NOGA, -MOSTEK_H / 2, zp])
    for sx in (-1, 1):
        x0 = w if sx > 0 else -w - NOGA
        u += m3.Manifold.cube([NOGA, MOSTEK_H, zp]).translate([x0, -MOSTEK_H / 2, 0])
        xs = w + NOGA if sx > 0 else -w - NOGA - STOPKA
        u += m3.Manifold.cube([STOPKA, MOSTEK_H, 2.0]).translate([xs, -MOSTEK_H / 2, 0])
        # trójkątne żebro noga–stopka
        tri = m3.CrossSection([[[0, 0], [STOPKA, 0], [0, STOPKA]]]).extrude(1.6).rotate([90, 0, 0])
        for y in (-MOSTEK_H / 2 + 1.6, MOSTEK_H / 2):
            u += (tri if sx > 0 else tri.mirror([1, 0, 0])).translate([(w + NOGA) * sx, y, 0])
    u -= walec(TULEJA_D / 2 + 0.25, PLYTKA_G + 1).translate([0, 0, zp - 0.5])
    return u


def zapisz(obj, plik, druk_rot=None):
    import trimesh
    if druk_rot: obj = obj.rotate(druk_rot)
    me = obj.to_mesh(); v = np.asarray(me.vert_properties)[:, :3]; f = np.asarray(me.tri_verts)
    t = trimesh.Trimesh(v - [0, 0, v[:, 2].min()], f, process=False); t.export(plik)
    return t


def kontrola():
    S = sprzeglo().translate([0, 0, Z_KOLN]); U = uchwyt()
    os_ = (m3.CrossSection.circle(OS_D / 2, SEG) ^ m3.CrossSection.square([OS_D + 2, OS_D + 2], True).translate([-(OS_D + 2) / 2 + OS_PLASKI - OS_D / 2, 0])).extrude(WAL).translate([0, 0, Z_OS_KON])
    tul = walec(TULEJA_D / 2, TULEJA_L).translate([0, 0, Z_TULEJA])
    nakr = m3.CrossSection.circle(NAKR_S / 2 / np.cos(np.pi / 6), 6).extrude(NAKR_H).translate([0, 0, Z_PLYTKA - NAKR_H])
    sc = m3.Manifold.cube([80, 80, GR]).translate([-40, -40, -GR]) - walec(OTW_SC / 2, GR + 2).translate([0, 0, -GR - 1])
    korb = K.korba().translate([0, 0, Z_KOLN - K.T - K.H_PIASTA])   # tył dystansu korby na czole kołnierza, czop w +z
    wyn = {'sprzęgło/oś': (S ^ os_).volume(), 'sprzęgło/ściana': (S ^ sc).volume(), 'sprzęgło/nakrętka': (S ^ nakr).volume(),
           'sprzęgło/uchwyt': (S ^ U).volume(), 'uchwyt/tuleja': (U ^ tul).volume(), 'korba/sprzęgło': (korb ^ S).volume(),
           'korba/ściana': (korb ^ sc).volume()}
    return wyn, korb


def podglad(plik):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle, Polygon
    fig, ax = plt.subplots(figsize=(11, 6.2))
    def pr(x0, x1, y0, y1, **kw): ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, **kw))
    Z = '#d4af5a'
    # ściana wieży (przekrój przez oś, poziomo: z w prawo, y w górę)
    for s in (-1, 1): pr(-GR, 0, s * OTW_SC / 2, s * 30, fc='#cfc8b8', ec='#666', lw=0.8)
    ax.text(-GR / 2, 27, 'ściana 8\n3 mm', ha='center', fontsize=8)
    # sprzęgło
    z0 = Z_KOLN
    for s in (-1, 1):
        pr(z0, z0 + KOLN_H, s * GN_K / 2, s * KOLN_R, fc=Z, ec='#7a6230', lw=0.8)
        pr(z0 + KOLN_H, z0 + L_SPRZ, s * GN_K / 2 if True else 0, s * TRZON_R, fc=Z, ec='#7a6230', lw=0.8)
    pr(z0 + KOLN_H + GN_GL + K.MAGNES[1], z0 + L_SPRZ - OTW_GL, -OS_D / 2, OS_D / 2, fc=Z, ec='#7a6230', lw=0.8)
    pr(z0 + KOLN_H + GN_GL, z0 + KOLN_H + GN_GL + K.MAGNES[1], -GN_K / 2, GN_K / 2, fc=Z, ec='#7a6230', lw=0.8)
    pr(z0 + KOLN_H + GN_GL, z0 + KOLN_H + GN_GL + K.MAGNES[1], -1.6, 1.6, fc='#555', ec='k', lw=0.5)
    # korba (czop + dystans + ramię)
    zc = Z_KOLN
    pr(zc - K.H_PIASTA, zc, -K.R_PIASTA, K.R_PIASTA, fc='#8c8c8c', ec='k', lw=0.6)
    pr(zc - K.H_PIASTA - K.T, zc - K.H_PIASTA, -K.R_PIASTA, K.L + K.R_KONIEC, fc='#8c8c8c', ec='k', lw=0.6)
    pr(zc - K.H_PIASTA - K.T - K.H_UCHW, zc - K.H_PIASTA - K.T, K.L - K.R_UCHW, K.L + K.R_UCHW, fc='#8c8c8c', ec='k', lw=0.6)
    pr(zc, zc + K.CZOP_L, -K.CZOP / 2, K.CZOP / 2, fc='#a5a5a5', ec='k', lw=0.6)
    ax.text(zc - 8, K.L + 6, 'korba (bez zmian)', fontsize=8.5, ha='center')
    # enkoder: oś, tuleja, nakrętka, korpus, płytka KY-040
    pr(Z_OS_KON, Z_TULEJA, -OS_D / 2, OS_D / 2, fc='#c8c8c8', ec='#444', lw=0.6)
    pr(Z_TULEJA, Z_TULEJA + TULEJA_L, -TULEJA_D / 2, TULEJA_D / 2, fc='#9a9a9a', ec='#444', lw=0.6)
    pr(Z_PLYTKA - NAKR_H, Z_PLYTKA, -NAKR_S / 2 * 1.15, NAKR_S / 2 * 1.15, fc='#777', ec='k', lw=0.6)
    zt = Z_TULEJA + TULEJA_L
    pr(zt, zt + KORPUS[2], -KORPUS[1] / 2, KORPUS[1] / 2, fc='#b9bcc0', ec='#444', lw=0.6)
    pr(zt + KORPUS[2], zt + KORPUS[2] + PCB[2], -PCB[1] / 2 - 3, PCB[1] / 2 + 3, fc='#1d1d1d', ec='k', lw=0.6)
    ax.text(zt + KORPUS[2] + 3, 0, 'KY-040\n(enkoder EC11\nna płytce)', fontsize=8.5, va='center')
    # uchwyt (przekrój: płytka + nogi poza płaszczyzną → kreskowane)
    for s in (-1, 1): pr(Z_PLYTKA, Z_PLYTKA + PLYTKA_G, s * (TULEJA_D / 2 + 0.25), s * MOSTEK_H / 2, fc='#efece4', ec='#555', lw=0.8)
    for s in (-1, 1): pr(0, Z_PLYTKA, s * MOSTEK_H / 2 - (1.2 if s > 0 else -1.2), s * MOSTEK_H / 2, fc='none', ec='#777', lw=0.6, ls='--')
    ax.text(Z_PLYTKA / 2 + 9, MOSTEK_H / 2 + 2.2, 'korba_uchwyt (mostek, nogi po bokach — kreskowane), wklejony w ścianę', fontsize=8, ha='center', color='#555')
    ax.text(Z_KOLN + L_SPRZ / 2 + 6, -19, f'korba_sprzeglo Ø{2 * KOLN_R:.0f} / Ø{2 * TRZON_R:.0f} × {L_SPRZ:.1f} mm (złote)\nwciskane na oś D, kręci się z korbą', fontsize=8.5, ha='center', color='#7a6230')
    ax.annotate('magnes 3×2', xy=(z0 + KOLN_H + GN_GL + 1, 0), xytext=(z0 + KOLN_H + GN_GL - 2, -24), fontsize=8, arrowprops=dict(arrowstyle='-', lw=0.6))
    ax.annotate(f'nakrętka M7\n(z kompletu)', xy=(Z_PLYTKA - 1, -6), xytext=(Z_PLYTKA - 6, -26), fontsize=8, arrowprops=dict(arrowstyle='-', lw=0.6))
    ax.annotate('', xy=(Z_OS_KON, 9.5), xytext=(Z_TULEJA, 9.5), arrowprops=dict(arrowstyle='<->', color='#c0392b', lw=0.8))
    ax.text((Z_OS_KON + Z_TULEJA) / 2, 10.3, f'oś za tuleją {WAL:.0f} mm', ha='center', fontsize=8, color='#c0392b')
    ax.text(-GR - 12, -28, 'NA ZEWNĄTRZ\n(gracz)', fontsize=9, ha='center', color='#555'); ax.text(Z_PLYTKA, -32, 'WNĘTRZE WIEŻY', fontsize=9, color='#555')
    ax.set_title('REBIRTH — gniazdo korby na enkoderze KY-040: przekrój przez oś (ściana 8, 85 mm nad dołem korpusu)', fontsize=10.5)
    ax.set_xlim(-28, Z_PLYTKA + 26); ax.set_ylim(-34, 30); ax.set_aspect('equal'); ax.axis('off')
    plt.tight_layout(); plt.savefig(plik, dpi=120)


if __name__ == '__main__':
    TU = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(TU, 'stl', 'korba'); os.makedirs(out, exist_ok=True)
    for nazwa, obj in [('korba_sprzeglo', sprzeglo()), ('korba_uchwyt', uchwyt())]:
        t = zapisz(obj, os.path.join(out, nazwa + '.stl'))
        print(f'{nazwa:16s}', 'szczelny' if t.is_watertight else 'NIESZCZELNY', 'wymiary', np.round(t.extents, 1), 'genus', obj.genus())
    wyn, _ = kontrola()
    for k, v in wyn.items(): print(f'  kolizja {k:20s} {v:.3f} mm³')
    print(f'czoło kołnierza z = {Z_KOLN:.1f}, koniec osi {Z_OS_KON:.1f}, czoło tulei {Z_TULEJA:.1f}, płytka uchwytu {Z_PLYTKA:.1f}…{Z_PLYTKA + PLYTKA_G:.1f}, '
          f'tył płytki KY-040 ok. {Z_TULEJA + TULEJA_L + KORPUS[2] + PCB[2] + 2.5:.0f} mm od ściany (z pinami kątowymi)')
    podglad(os.path.join(TU, 'podglad', 'korba_enkoder.png'))
