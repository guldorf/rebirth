# REBIRTH — montaż schowka z trybami krok po kroku (prośba autora 2026-12-19). Rysuje cad/podglad/schowek_tryby_montaz.png
# (przekroje i widoki 2D) z tych samych brył co skrypty części (schowek_tryby_boki.py, szufladka.py, tryby_uklad.json). Uruchom: python cad/schowek_tryby_montaz.py
import os, sys, io, json, math, contextlib
import numpy as np, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()):
    import schowek_tryby_boki as S, szufladka as SZ
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
TU = os.path.dirname(os.path.abspath(__file__))
UKL = json.load(open(os.path.join(TU, 'tryby_uklad.json'), encoding='utf-8'))
L, V = S.L, S.V
pudlo = S.pudlo
def cyl_d(r, u, t, d0, d1, n=48): return m3.Manifold.cylinder(d1 - d0, r, r, n).translate([u, t, d0])

# części w układzie (u, t, d)
B0, B3, KO = S.bok(0), S.bok(300), S.kostka()
DY = m3.Manifold()
for u, t, s in S.dystanse(): DY += s
T0p, T1p = UKL.get('plyta_t', [28.0, 126.0])
PLYTA = pudlo(3.0, 297.0, T0p, T1p, 11.0, 14.0)
LACZ = S.lacznik()
su, st = UKL['silnik']['u'], UKL['silnik']['t']
SIL = cyl_d(14, su - 8, st, 14.0, 33.0) + cyl_d(4.5, su, st, 10.0, 14.0)
KOLA = m3.Manifold(); OSIE = m3.Manifold()
for k in UKL['kola']:
    ra = UKL['modul'] * (k['z1'] / 2 + 1)
    KOLA += cyl_d(ra, k['u'], k['t'], 2.0, 6.0, 72) - cyl_d(ra * 0.55, k['u'], k['t'], 1.9, 6.1, 48) + cyl_d(4.5, k['u'], k['t'], 2.0, 10.6, 24)
    OSIE += cyl_d(2.0, k['u'], k['t'], 2.5, 11.0, 16)
KAS = SZ.kaseta() + SZ.sg_korpus(); SZU = SZ.szufladka()
PLEKSA = pudlo(S.PL_U0, S.PL_U1, 0.0, L - 0.3, -3.0, 0.0)
def sciana(p, q, gr=3.0):                      # ścianka 5 / 6: pas z wewnętrznej krawędzi p–q, grubość na zewnątrz trójkąta
    dx, dy = q[0] - p[0], q[1] - p[1]; ln = math.hypot(dx, dy); nx, ny = dy / ln, -dx / ln
    c = ((V[0] + L / 2) / 2, V[1] / 3)
    if (c[0] - p[0]) * nx + (c[1] - p[1]) * ny > 0: nx, ny = -nx, -ny
    pts = [p, q, (q[0] + nx * gr, q[1] + ny * gr), (p[0] + nx * gr, p[1] + ny * gr)]
    return S.wyciagnij(m3.CrossSection([pts], m3.FillRule.EvenOdd), 0.0, 300.0)
SCIANY = sciana((-2.0, -1.0), V) + sciana(V, (L + 12, -8.0))

from matplotlib.patches import FancyArrowPatch
def przekroj_t(m, u):  return m.transform([[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, -u]]).slice(0)     # (t, d) w miejscu u
def przekroj_u(m, tt): return m.transform([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, -tt]]).slice(0)    # (u, d) w miejscu t
def rzut(m): return m.project()                                                                       # (u, t) z góry
def wyp(ax, c, fc, ec='#333', lw=0.6, alpha=1.0, dx=0.0, dy=0.0, ls='-', z=1):
    for p in c.to_polygons():
        p = np.array(p)
        if len(p) < 3: continue
        ax.fill(p[:, 0] + dx, p[:, 1] + dy, fc=fc, ec=ec, lw=lw, alpha=alpha, ls=ls, zorder=z)
def strz(ax, a, b, txt=None, kol='#c0392b'):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=14, color=kol, lw=1.6, zorder=9))
    if txt: ax.text(a[0], a[1], txt, color=kol, fontsize=8.5, ha='center', va='bottom' if b[1] > a[1] else 'top', zorder=9)
def opis(ax, xy, txt, kol='#222', **kw): ax.text(*xy, txt, color=kol, zorder=10, **{'fontsize': 8.3, **kw})
WOOD, GREY, BLACK, GOLD, PLEX, HL = '#c9a880', '#9a9a9a', '#2e2e2e', '#d6b04a', '#9fd0ff', '#e8743b'
SC_T = SCIANY
fig, axs = plt.subplots(4, 2, figsize=(17, 21)); axs = axs.ravel()
def pan(i, tytul, opis_txt, d=True, xl=None, yl=None):
    ax = axs[i]; ax.set_title(f'{i + 1}. {tytul}', loc='left', fontsize=11.5, fontweight='bold')
    ax.set_aspect('equal'); ax.grid(alpha=0.15)
    if xl: ax.set_xlim(*xl)
    if yl: ax.set_ylim(*yl)
    if d: ax.invert_yaxis()
    ax.set_xlabel(opis_txt, fontsize=9.5, loc='left', color='#222', labelpad=6)
    return ax
# 1 — przekrój przy u = 1,5: bok_u0
ax = pan(0, 'bok_u0 → klej do ścianek 5 i 6 (koniec przy silniku)', 'Przekrój poprzeczny. Bok stoi w środku końca ścianek (sześciokąt przykręcasz na zewnątrz).\nRowek na pleksę od środka (u góry), płytkie wycięcie na koniec płyty z osiami.', xl=(-15, 175), yl=(-15, 55))
wyp(ax, przekroj_t(SC_T, 1.0), GREY); wyp(ax, przekroj_t(B0, 0.5), HL)
wyp(ax, przekroj_t(PLEKSA, 2.5), PLEX, alpha=0.7); wyp(ax, przekroj_t(PLYTA, 4.0), 'none', ec='#2a2', ls='--')
opis(ax, (60, 8), 'rowek na pleksę ↑', '#c0392b'); opis(ax, (40, 20.5), 'wycięcie na płytę', '#2a2'); opis(ax, (128, 32), 'ścianka 5'); opis(ax, (8, 30), 'ścianka 6')
# 2 — płyta z góry
ax = pan(1, 'Płyta z osiami: łącznik, silnik, 8 dystansów', 'Widok od tyłu płyty (strona silnika). Płyta lewa + prawa na styk, łącznik 4 × M3.\nSilnik 2 × M3 (łeb od przodu).\nDystanse 1–8 z koszyczka (numer też na płaskiej stronie): wkręt M3 × 10 od przodu przez płytę w słupek,\nskosem stopy do ścianki. 1–4 są jednakowe (5,7 mm), 5–8 też (7,2 mm).', d=False, xl=(-5, 305), yl=(12, 140))
wyp(ax, rzut(PLYTA), BLACK); wyp(ax, rzut(OSIE), '#888', lw=0.2)
ax.plot([152, 152], [T0p, T1p], color='w', lw=1, ls='--')
wyp(ax, rzut(LACZ), HL); wyp(ax, rzut(SIL), '#6f8fb0'); wyp(ax, rzut(DY), HL)
opis(ax, (152, 18), 'szew + łącznik', ha='center', va='top'); opis(ax, (su - 8, st - 22), 'silnik 28BYJ', 'w', ha='center')
for i, (u, t, s) in enumerate(S.numeruj(S.dystanse())):
    ax.add_patch(plt.Circle((u, t), 5.2, fc='w', ec='#e8743b', lw=1.5, zorder=8)); opis(ax, (u, t), str(i + 1), '#c0392b', ha='center', va='center', fontweight='bold', fontsize=10)
opis(ax, (300, 20.5), 'ścianka 6 → numery 1–4', '#666', ha='right', va='top'); opis(ax, (300, 133), 'ścianka 5 → numery 5–8', '#666', ha='right', va='bottom')
# 3 — kaseta: przekrój u = 280
ax = pan(2, 'Kaseta szufladki → klej do tyłu płyty', 'Przekrój przy u = 280. Najpierw szufladka do kasety (żebro w szczelinę dna), potem serwo SG90,\norczyk 11 mm w 0° do tyłu. Kasetę podkładką (u góry) przyklej do tyłu płyty, kołnierzem przy końcu płyty (u = 296,5).', xl=(20, 135), yl=(-6, 48))
wyp(ax, przekroj_t(SC_T, 280), GREY); wyp(ax, przekroj_t(PLYTA, 280), BLACK)
wyp(ax, przekroj_t(KAS, 280), HL); wyp(ax, przekroj_t(SZU, 280), GOLD)
opis(ax, (104, 12.5), '← podkładka = klej', '#c0392b'); opis(ax, (30, 12.8), 'płyta', 'w'); opis(ax, (83, 22), 'szufladka', ha='center')
# 4 — płyta do schowka: przekrój przy dystansach u = 291
ax = pan(3, 'Płyta do schowka', 'Przekrój przy u = 291. Klej na stopy dystansów (ścięte do ścianek 5 i 6), włóż płytę od góry,\nkoniec przy silniku w wycięcie bok_u0, dociśnij. Płyta wypada 11–14 mm pod pleksą.', xl=(-15, 175), yl=(-28, 50))
wyp(ax, przekroj_t(SC_T, 291), GREY)
for m, c in ((PLYTA, BLACK), (DY, HL), (KAS, '#d08a5a'), (SZU, GOLD)): wyp(ax, przekroj_t(m, 291), c, dy=-20, alpha=0.35, ls=':')
for m, c in ((PLYTA, BLACK), (DY, HL), (KAS, '#d08a5a'), (SZU, GOLD)): wyp(ax, przekroj_t(m, 291), c)
strz(ax, (74, -22), (74, -4)); opis(ax, (10, 25), 'klej na stopy', '#c0392b')
# 5 — kostka: przekrój u = 292 + bok jako przymiar
ax = pan(4, 'Kostka z magnesami → klej w narożnik 5|6', 'Wklej po 2 magnesy 6×3 w kostkę i w bok_u300, przeciwnymi biegunami (mają się przyciągać).\nPrzyczep kostkę magnesami do boku, załóż bok na koniec schowka i wklej kostkę — bok służy za przymiar.', xl=(20, 135), yl=(-6, 48))
wyp(ax, przekroj_t(SC_T, 292), GREY); wyp(ax, przekroj_t(PLYTA, 292), BLACK); wyp(ax, przekroj_t(KAS, 292), '#d08a5a'); wyp(ax, przekroj_t(SZU, 292), GOLD)
wyp(ax, przekroj_t(KO, 292), HL)
for (t, d) in S.MAGNESY: ax.add_patch(plt.Circle((t, d), 3.0, fc='#777', ec='k', zorder=6))
opis(ax, (100, 36), '2 magnesy 6×3', '#444')
# 6 — koła z góry
ax = pan(5, 'Koła na osie', 'Widok z góry (pod pleksą). Każde koło na swoją oś według układu (cad/podglad/tryby.png),\nkoło z19 wciśnij na wałek silnika. Sprawdź, czy wszystkie kręcą się lekko od silnika.', d=False, xl=(-5, 305), yl=(-5, 155))
wyp(ax, rzut(PLYTA), BLACK)
for k in UKL['kola']: wyp(ax, rzut(cyl_d(UKL['modul'] * (k['z1'] / 2 + 1), k['u'], k['t'], 2, 6, 72)), HL, ec='#5a2a10', lw=0.8, alpha=0.6)
for k in UKL['kola']: opis(ax, (k['u'], k['t']), f"z{k['z1']}", 'k', ha='center', va='center', fontweight='bold')
ax.plot([0, 300, 300, 0, 0], [0, 0, L, L, 0], color='#888', lw=0.8, ls='--'); opis(ax, (2, L + 2), 'obrys pleksy', '#666')
# 7 — pleksa: przekrój wzdłuż (u, d) przy t = 75
ax = pan(6, 'Pleksa 296,5 × 148 × 3 → wsuń w rowek bok_u0', 'Przekrój wzdłuż schowka. Pleksę wsuwasz od strony graczy (u = 300) po wierzchu boków,\naż wejdzie 2 mm w rowek bok_u0. Tnij ją na 296,5 mm, nie 300.', xl=(-15, 345), yl=(-12, 48))
wyp(ax, przekroj_u(B0, 75), WOOD); wyp(ax, przekroj_u(PLYTA, 75), BLACK); wyp(ax, przekroj_u(KOLA, 75), GOLD, lw=0.3)
wyp(ax, przekroj_u(KAS, 75), '#d08a5a'); wyp(ax, przekroj_u(SZU, 75), GOLD); wyp(ax, przekroj_u(SIL, 89), '#6f8fb0')
wyp(ax, przekroj_u(PLEKSA, 75), PLEX, dx=40, ec='#3a7bbf'); strz(ax, (330, -8), (290, -8), 'wsuń')
# 8 — gotowe: przekrój wzdłuż przy t = 80 (szufladka)
ax = pan(7, 'bok_u300 na magnesy → gotowe', 'Bok wchodzi rowkiem na koniec pleksy, magnesy z kostką go trzymają, szufladka wychodzi przez otwór.\nSerwis: podważ bok za wargę nad pleksą, zdejmij, wysuń pleksę.', xl=(180, 320), yl=(-8, 48))
for m, c in ((PLYTA, BLACK), (KOLA, GOLD), (KAS, '#d08a5a'), (SZU, GOLD), (PLEKSA, PLEX), (KO, WOOD)): wyp(ax, przekroj_u(m, 82), c, lw=0.4)
wyp(ax, przekroj_u(B3, 82), HL)
opis(ax, (302, 21), '← szufladka', '#333'); opis(ax, (284, 42), 'kostka', '#333', ha='center')
fig.suptitle('REBIRTH — montaż schowka z trybami (pomarańczowe = część z danego kroku; u — wzdłuż schowka, t — wzdłuż pleksy, d — w głąb)', fontsize=13)
fig.subplots_adjust(left=0.03, right=0.99, top=0.965, bottom=0.04, hspace=0.32, wspace=0.08)
out = os.path.join(TU, 'podglad', 'schowek_tryby_montaz.png'); fig.savefig(out, dpi=80); print('zapisano', out)
