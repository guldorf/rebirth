# REBIRTH — plan 2D: pasy na zewnątrz ścianek rozchodzą się w stronę zamka (autor 2026-12-26). Tylko rysunek, bez STL.
# Przy sześciokącie z wieżą (v = 300) wzór jest dokładnie taki jak w scianka_wzor.py, w stronę zamka (v = 0) odstępy między pasami rosną,
# a grubość pasa zostaje (2,03 mm). Pas, który doszedłby do zawiasu, kończy się przed nim (margines jak dotąd).
# Uruchom: python cad/scianka_pasy_plan.py → cad/podglad/scianka_pasy_plan.png
import os, math
import numpy as np
import scianka_wzor as S
from scianka_wzor import W, L, E, MARG_U, SZER, ZIARNA

V_START = 270.0          # do tego miejsca od strony wieży wzór bez zmian
MIN_KAW = 30.0           # krótszych resztek nie zostawiamy

def rozstaw(v, s):
    """ile razy odstęp jest większy niż przy wieży: 1 przy wieży … s przy zamku, bez załamania na początku"""
    t = max(0.0, min(1.0, (V_START - v) / V_START)); return 1 + (s - 1) * t ** 1.35

def rozejdz(linie, s):
    """łamane ze scianka_wzor.sciezki → gładkie pasy rozchodzące się od osi ścianki; przycięte przy zawiasach"""
    lim = W / 2 - E - MARG_U + 0.01; out = []
    for l in linie:
        z = S.zaokr_zgiecia(l); kaw = []
        for a, b in zip(z[:-1], z[1:]):
            n = max(1, int(math.dist(a, b) / 1.5))
            for i in range(n + 1):
                u, v = a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n
                x = (u - W / 2) * rozstaw(v, s)
                if abs(x) <= lim: kaw.append((x + W / 2, v))
                elif kaw: out.append(kaw); kaw = []
        if kaw: out.append(kaw)
    return [k for k in out if sum(math.dist(p, q) for p, q in zip(k[:-1], k[1:])) >= (MIN_KAW if s > 1 else 0)]

def rzut(linie):
    m3 = S.m3; r = SZER / 2; k = lambda p: m3.CrossSection.circle(r, 20).translate([float(p[0]), float(p[1])])
    return m3.CrossSection.batch_boolean([m3.CrossSection.batch_hull([k(a), k(b)]) for l in linie for a, b in zip(l[:-1], l[1:])], m3.OpType.Add).simplify(0.01)

def najm_przerwa(linie):
    """najmniejsza odległość między krawędziami dwóch różnych pasów"""
    P = [np.asarray(l) for l in linie]; d = 1e9
    for i in range(len(P)):
        for j in range(i): d = min(d, np.sqrt(((P[i][:, None] - P[j][None]) ** 2).sum(-1)).min())
    return d - SZER

if __name__ == '__main__':
    from PIL import Image, ImageDraw, ImageFont
    f = lambda r, b=False: ImageFont.truetype('C:/Windows/Fonts/' + ('georgiab.ttf' if b else 'georgia.ttf'), r)
    TLO, PAS, RAM = (196, 176, 128), (250, 249, 243), (110, 88, 44)
    warianty = [('Teraz', 'pasy równoległe na całej długości', None), ('A — delikatnie', 'przy zamku odstępy 1,5 raza większe', 1.5), ('B — mocniej', 'przy zamku odstępy 2 razy większe', 2.0)]
    sk, SS = 2.0, 2; k = sk * SS; szer = int(6 * W * k); wys = int(L * k); lew, prz = 60 * SS, 175 * SS
    im = Image.new('RGB', (szer + 2 * lew, 110 * SS + 3 * (wys + prz)), (255, 255, 255)); d = ImageDraw.Draw(im)
    d.text((lew, 26 * SS), 'Pasy na zewnątrz pudełka — 6 ścianek rozłożonych obok siebie, widok z zewnątrz', font=f(26 * SS, True), fill=(40, 32, 20))
    y0 = 105 * SS
    baza = {n: S.sciezki(ZIARNA[n][0]) for n in range(1, 7)}
    for nazwa, opis, s in warianty:
        d.text((lew, y0), nazwa, font=f(24 * SS, True), fill=(40, 32, 20)); dx = d.textlength(nazwa + '  ', font=f(24 * SS, True))
        d.text((lew + dx, y0 + 4 * SS), opis, font=f(19 * SS), fill=(90, 78, 58))
        ZAM, WIE = 'strona zamka', 'strona wieży'
        y1 = y0 + 66 * SS; d.text((lew + szer / 2, y1 - 6 * SS), ZAM, font=f(18 * SS), fill=(150, 40, 30), anchor='mb')
        razem = 0
        for n in range(1, 7):
            x0 = lew + (n - 1) * W * k
            d.rectangle((x0, y1, x0 + W * k, y1 + wys), fill=TLO, outline=RAM, width=2 * SS)
            li = rozejdz(baza[n], s or 1.0)
            for pol in sorted(rzut(li).to_polygons(), key=lambda p: -abs(np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]))):
                pole = np.sum(pol[:, 0] * np.roll(pol[:, 1], -1) - np.roll(pol[:, 0], -1) * pol[:, 1])
                d.polygon([(x0 + p[0] * k, y1 + p[1] * k) for p in pol], fill=PAS if pole > 0 else TLO)
            razem += len(li); print(nazwa, 'ścianka', n, 'pasów', len(li), 'najmniejsza przerwa', round(najm_przerwa(li), 2))
        d.text((lew + szer / 2, y1 + wys + 6 * SS), WIE, font=f(18 * SS), fill=(150, 40, 30), anchor='mt')
        y0 += wys + prz
    im = im.resize((im.width // SS, im.height // SS), Image.LANCZOS); im.save(os.path.join(S.TU, 'podglad', 'scianka_pasy_plan.png')); print(im.size)
