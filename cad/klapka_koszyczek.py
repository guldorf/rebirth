# REBIRTH — koszyczki na magnesy 10 mm (Ø9,9 × 2,9) do torów klapki slotów (autor 2026-12-31: „zrób je takie jak dla magnesów 6,9 mm, tylko okrągłe,
# i druga wersja z takimi samymi koszyczkami, ale z podstawą prostokątną ze ściętymi krawędziami … magnesy chodzą ciężko, już mi nie zależy na klikach”, „ale chcę użyć magnesów 10 mm”).
# Kształt: klapka_slotow.suwak(x, y, w): w = 1 kołnierz okrągły Ø14,4, w = 2 prostokątny 14,4 × 12 ze ściętymi narożnikami; pod kołnierzem ta sama
# okrągła piasta Ø11,4 z gniazdem na magnes. Kołnierz jeździ wprost w torze pokrywy (luz 0,4 z każdej strony) — BEZ wkładki toru i bez języczków
# (wkładki i zatrzaski z 27–29.12 usunięte). Od 2027-01-01 tory w trójkącie, fazy co 17 mm (klapka_slotow.TORY); koszyczki bez zmian, oba dojeżdżają do nowiu i pełni.
# Pliki: cad/stl/sloty/klapka_koszyczek_okragly.stl, klapka_koszyczek_prostokatny.stl (po 3 + 1 zapasowy, kołnierzem do stołu, bez podpór).
# Podgląd: cad/podglad/klapka_koszyczek_magnes.png
import os, sys, numpy as np, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import klapka_slotow as K
from bateria import zapisz
TU = os.path.dirname(os.path.abspath(__file__))
WERSJE = ((1, 'okragly'), (2, 'prostokatny'))


def kontrole(P, O):
    fix = P + O - K.bez_garbow(); n0, s0 = K.rygle(0, 0); ruch = [K.rygle(d, d) for d in np.linspace(0, K.SKOK, 9)]
    for w, nazwa in WERSJE:
        S = K.suwak(0, 0, w); m = 0.0; st = []; A = 3 * K.FAZA
        zas = min(max(d for d in np.arange(A - 1, A + 1.5, .1) if K.kol(K.suwak(x, c + d, w), fix) < 1e-4) for x, c in K.TORY)
        for x, c in K.TORY:
            for dz in (0, -0.26):                                          # przy pokrywie / na dnie
                for dx in (-0.38, 0, 0.38):                                # od brzegu do brzegu toru
                    for d in np.linspace(-A, A, 19):
                        q = K.suwak(x + dx, c + d, w).translate([0, 0, dz]); m = max(m, K.kol(q, fix), K.kol(q, n0), K.kol(q, s0))
        dob = sum((K.suwak(*K.poz(i, k), w) for i, k in enumerate(K.KSIEZYC)), m3.Manifold())
        for i in range(3):
            for k in range(7):
                if k != K.KSIEZYC[i]:
                    x, y = K.poz(i, k); st.append(next((d for d in np.arange(0, 6.05, .1) if K.kol(K.suwak(x + .38, y, w), K.rygle(d, 0)[0]) > .02), 99))
        print(f'{nazwa}: części {len(S.decompose())}, magnes w gnieździe {K.kol(S, K.magnes(0, 0)):.3f}, zasięg ±{zas:.2f} (fazy skrajne ±{A:.0f}), jazda po torze {m:.3f}, '
              f'dobra kombinacja otwiera ({max(K.kol(dob, a) + K.kol(dob, b) for a, b in ruch):.3f}), zła zatrzymuje rygle po {min(st):.1f}–{max(st):.1f} mm z {K.WYS_R:.0f}')


def podglad(P, O):
    import render3d as R; from PIL import Image, ImageDraw, ImageFont
    F = lambda s, b=True: ImageFont.truetype(rf'C:\Windows\Fonts\arial{"bd" if b else ""}.ttf', s)
    I = Image.new('RGB', (1800, 1130), (246, 242, 233)); q = ImageDraw.Draw(I); TX = lambda x, y, s, n=24, b=False, a='lm': q.text((x, y), s, font=F(n, b), fill='#222', anchor=a)
    TX(40, 48, 'Koszyczki na magnesy 10 mm — dwie wersje, bez kliku', 40, True); TX(40, 98, 'Te same co 31.12. Koszyczek kłaść wprost w tor pokrywy, kołnierzem do niej.', 26)
    od = lambda m: m.rotate([180, 0, 0]); ZOL, ZIE, SZ, KR = '#d9b23c', '#5f9e78', '#8d97a3', '#e9e6dc'; mg = K.magnes(0, 0)
    for x, w, kol, s in ((30, 1, ZOL, 'Wersja 1: okrągła'), (520, 2, ZIE, 'Wersja 2: prostokąt ze ściętymi rogami')):
        TX(x + 235, 165, s, 26, True, 'mm'); I.paste(R.render([(od(K.suwak(0, 0, w)), kol), (od(mg).translate([0, 0, 4.5]), SZ)], 25, 38, 470, 24, (0, 0, -1.5), wys=430), (x, 195))
    ys = K.poz(1, 3)[1]; pp = P ^ K.ext(K.prost(15, K.FX + 1, ys - 42, ys + 42), -1, 10); cz = [(od(pp), KR)]
    for k, w, kol in ((3, 1, ZOL), (4, 2, ZIE)):
        x, y = K.poz(1, k); cz += [(od(K.suwak(x, y, w)), kol), (od(K.magnes(x, y)), SZ)]
    TX(1400, 165, 'W torze (pokrywa wierzchem w dół)', 26, True, 'mm'); I.paste(R.render(cz, 35, 50, 760, 11, (28, -ys, -4), wys=430), (1020, 195))
    s, x0, z0 = 46, 80, 1060
    def rys(m, kol):
        c = m.translate([0, -K.poz(1, 4)[1], 0]).rotate([-90, 0, 0]).slice(0.0); im = Image.new('L', I.size, 0); dd = ImageDraw.Draw(im); ps = [[(x0 + (a - 18) * s, z0 - b * s) for a, b in p] for p in c.to_polygons()]
        ar = lambda p: sum(u[0] * v[1] - v[0] * u[1] for u, v in zip(p, p[1:] + p[:1]))
        for p in sorted(ps, key=lambda p: -abs(ar(p))): dd.polygon(p, fill=255 if ar(p) < 0 else 0)
        I.paste(Image.new('RGB', I.size, kol), (0, 0), im)
        for p in ps: q.line(p + p[:1], fill='#333', width=2)
    ok = K.ext(K.prost(18, 60, -200, 200), -1, 10); x, y = K.poz(1, 4)
    for m, kol in ((P ^ ok, KR), (O ^ ok, '#cfd3d6'), (K.rygle(0, 0)[0] ^ ok, '#7fb0d8'), (K.suwak(x, y, 2), ZIE), (K.magnes(x, y), SZ)): rys(m, kol)
    TX(80, 690, 'Przekrój w poprzek toru: koszyczek nie dotyka płyty rygli, dopóki nikt nie kręci pokrętłem', 24, True)
    for j, (kol, t) in enumerate(((ZIE, 'koszyczek (tu wersja 2)'), (SZ, 'magnes 10 mm (Ø9,9 × 2,9), klej'), (KR, 'pokrywa (nowa)'), ('#7fb0d8', 'płyta rygli (nowa)'), ('#cfd3d6', 'obudowa (nowa)'))):
        q.rectangle((1230, 795 + 42 * j, 1262, 823 + 42 * j), fill=kol, outline='#333', width=2); TX(1280, 810 + 42 * j, t, 24)
    I.save(os.path.join(TU, 'podglad', 'klapka_koszyczek_magnes.png')); print('podgląd ok')


if __name__ == '__main__':
    P = sum(K.pokrywa(), m3.Manifold()); O = K.obudowa()
    for w, nazwa in WERSJE:
        d = K._do_stl(K.suwak(0, 0, w).rotate([180, 0, 0]))
        zapisz(sum((d.translate([18 * j, 0, 0]) for j in range(4)), m3.Manifold()), os.path.join(TU, 'stl', 'sloty', f'klapka_koszyczek_{nazwa}.stl'))
    kontrole(P, O); podglad(P, O)
