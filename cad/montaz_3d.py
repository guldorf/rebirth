# REBIRTH — złożenia 3D grup wydruków do podglądu w przeglądarce (autor 2026-12-21: „przy każdej grupie cała grupa w 3D,
# z rozstrzeleniem, żebym wiedział, jak to jest złożone, z obracaniem widoku”).
# Każda grupa: części w położeniu po złożeniu (z modeli CAD) + kierunek rozstrzelenia + kolor; części kupione (serwo, fiolka…)
# też, oznaczone jako „kupione”. Wynik: docs/montaz/<grupa>.glb (siatki, nazwy = id części) + docs/montaz/<grupa>.json (opis)
# + docs/montaz/index.js (lista grup dla Make). Oglądanie: docs/montaz.html?g=<grupa> (link przy grupie w Make → Wydruki).
# Grupy bez opisanego złożenia strona pokazuje jako części obok siebie (z plików STL w pozycji do druku).
# Uruchom: python cad/montaz_3d.py [grupa …]   (bez argumentów — wszystkie opisane grupy)
import os, sys, json, math
import numpy as np, manifold3d as m3, trimesh

TU = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, TU)
OUT = os.path.join(TU, '..', 'docs', 'montaz'); os.makedirs(OUT, exist_ok=True)


def czesc(id_, m, nazwa, kolor, wybuch=(0, 0, 0), plik=None, kupione=False, przezr=1.0, opis=''):
    return dict(id=id_, m=m, nazwa=nazwa, kolor=kolor, wybuch=list(map(float, wybuch)), plik=plik, kupione=kupione, przezr=przezr, opis=opis)


# ---------------- szkatułka rdzenia (cad/rdzen_szkatulka.py) ----------------
def rdzen():
    import rdzen_szkatulka as R
    K = R.korpus()
    return dict(tytul='Szkatułka rdzenia (schowek pod zamkiem)', skrypt='cad/rdzen_szkatulka.py',
                opis='Na wierzchu przedniego sześciokąta (zamek pod spodem). W każdym boku taki sam otwór; fiolka z magnesem leży w rynnie za jednym z nich, przyczepiona do popychacza. Serwo SG90 z dźwignią przesuwa popychacz o 15 mm — fiolka wychodzi z otworu. Na górze przegroda (płyta LED) i klosz z PETG, przykręcone 6 wkrętami M2 w narożnikach.',
                czesci=[
        czesc('korpus', K, 'korpus (klejony do sześciokąta)', '#c9b48a', (0, 0, 0), 'rdzen_korpus.stl'),
        czesc('serwo', R.serwo(), 'serwo SG90 (na boku)', '#3b5a8a', (0, -18, 20), kupione=True),
        czesc('dzwignia', R.dzwignia(-R.KAT), 'dźwignia na orczyku (sworzeń w rowku popychacza)', '#e0c06a', (0, -12, 34), 'rdzen_dzwignia.stl'),
        czesc('popychacz', R.popychacz(), 'popychacz z magnesem 6×3', '#d08a4a', (0, 0, 30), 'rdzen_popychacz.stl'),
        czesc('fiolka', R.fiolka(), 'fiolka 41 × Ø7,5 + magnes', '#7fd3c8', (30, 0, 26), kupione=True, przezr=0.75),
        *[czesc(f'zaslepka_{a}', R.zaslepka_w(a), 'zaślepka na fiolce' if a == 0 else 'zaślepka otworu', '#c0392b', (45 * math.cos(math.radians(a)), 45 * math.sin(math.radians(a)), 26 if a == 0 else 0), 'rdzen_zaslepka.stl') for a in R.BOKI],
        czesc('plyta', R.plyta(), 'przegroda — płyta LED (diody na wierzchu)', '#f2efe6', (0, 0, 52), 'rdzen_plyta_led.stl'),
        czesc('klosz', R.klosz(), 'klosz PETG (mleczny), wkręty M2 przez klosz', '#fff3c4', (0, 0, 75), 'rdzen_klosz.stl', przezr=0.55),
    ])


def _rad(m, c, dl):
    """kierunek rozstrzelenia promieniowo od punktu c (x, y) o dl mm"""
    b = m.bounding_box(); x, y = (b[0] + b[3]) / 2 - c[0], (b[1] + b[4]) / 2 - c[1]; d = math.hypot(x, y) or 1
    return (x / d * dl, y / d * dl, 0)


# ---------------- bęben teleportu (cad/beben.py) ----------------
def beben():
    import beben as B
    return dict(tytul='Bęben teleportu', skrypt='cad/beben.py',
                opis='W pierścieniu 1 wieży. Płyta dolna leży na podstawie wieży (oś Ø6, słupki); bęben Ø90 z 4 kieszeniami kręci się na osi; serwo 270° wisi na płycie górnej wałkiem w dół i kręci bęben przez 2 koła zębate (z20 → z16).',
                czesci=[
        czesc('dol', B.W.odbij(B.dol()), 'płyta dolna (oś, słupki, gniazdo SS49E)', '#a55a2e', (0, 0, 0), 'beben_dol.stl'),
        czesc('beben', B.beben(), 'bęben z kołem z16 (4 kieszenie)', '#8a6b45', (0, 0, 45), 'beben_korpus.stl'),
        *[czesc('drzwi' + s, m, o, k, (0, 45, 45), p) for s, m, o, k, p in zip(('', '_paski'), B.drzwi('0'), ('dokładane drzwi (panel 0, pozycja 0°)', 'paski na drzwiach'), ('#c9a24a', '#f4f2ea'), ('drzwi_4szt_baza.stl', 'drzwi_4szt_sciezki.stl'))],
        czesc('kolo_serwa', B.kolo_serwa().translate([-B.SER_XY[0], B.SER_XY[1], B.KOLO_Z0]), 'koło z20 na orczyku serwa', '#e0c06a', (-30, 0, 95), 'beben_kolo_serwa.stl'),
        czesc('gora', B.W.odbij(B.gora()), 'płyta górna (serwo, trzpień, LED)', '#8c6a3a', (0, 0, 125), 'beben_gora.stl'),
        czesc('serwo', B.W.odbij(B.serwo_obrys()), 'serwo 270° (MG90S)', '#3b5a8a', (0, 0, 165), kupione=True),
    ])


# ---------------- antena = śrubokręt (cad/antena.py) ----------------
def antena():
    import antena as A
    seg = A.segment()
    cz = [czesc('sruba', A.sruba().rotate([0, 0, 240]).translate([0, 0, A.GW_DOL]), 'śruba blokująca wieżę', '#8a8f96', (0, 0, -40), 'sruba.stl'),
          czesc('nakretka', A.nakretka().translate([0, 0, A.NAKR_Z]), 'nakrętka (w ścianie 0)', '#a55a2e', (0, 0, -15), 'nakretka.stl'),
          czesc('rura', A.rura().translate([0, 0, A.LEJEK_H]), 'rura-prowadnica', '#8c6a3a', (45, 0, 0), 'rura.stl'),
          czesc('kolnierz', A.kolnierz().translate([0, 0, A.SZER - A.GR]), 'złoty kołnierz (ściana 5)', '#e0c06a', (-45, 0, 0), 'kolnierz.stl')]
    for k in range(5):
        cz.append(czesc(f'segment_{k + 1}', seg.translate([0, 0, A.KLUCZ_DOL + A.L * k]), f'segment {k + 1} (2 połówki na magnesach)', ['#c9a24a', '#b8693a'][k % 2], (0, 0, 30 + 22 * k), 'segment_polowka_1.stl + _2'))
    return dict(tytul='Antena = śrubokręt', skrypt='cad/antena.py',
                opis='Złożony śrubokręt w leżącej wieży: 5 segmentów z dachu na trzpieniu śruby, przez złoty kołnierz w ścianie 5 i rurę-prowadnicę; śruba w nakrętce w ścianie 0 trzyma wieżę w blacie.', czesci=cz)


# ---------------- korba i sprzęgło z enkoderem (cad/korba.py, korba_enkoder.py) ----------------
def korba():
    import korba_enkoder as E
    _, korb = E.kontrola()
    return dict(tytul='Korba i sprzęgło z enkoderem', skrypt='cad/korba_enkoder.py',
                opis='Uchwyt z enkoderem KY-040 od środka ściany; sprzęgło na osi enkodera wystaje kołnierzem; korba z figurki wchodzi czopem w sprzęgło.',
                czesci=[czesc('uchwyt', E.uchwyt(), 'uchwyt enkodera', '#8c6a3a', (0, 0, 0), 'korba_uchwyt.stl'),
                        czesc('sprzeglo', E.sprzeglo().translate([0, 0, E.Z_KOLN]), 'sprzęgło na osi enkodera', '#e0c06a', (0, 0, 25), 'korba_sprzeglo.stl'),
                        czesc('korba', korb, 'korba (w figurce)', '#b8693a', (0, 0, 60), 'korba.stl')])


# ---------------- kryptex (cad/kryptex.py) ----------------
def kryptex():
    import kryptex as K
    cz = [czesc('obudowa', K.obudowa(), 'obudowa (rura z kołnierzem)', '#8c6a3a', (0, 0, 0), 'kryptex_obudowa.stl'),
          czesc('tarcza_dol', K.tarcza_dol(), 'tarcza dolna (magnes)', '#a55a2e', (0, 0, -35), 'kryptex_tarcza_dol.stl'),
          czesc('szuflada', K.szuflada(), 'szuflada', '#e0c06a', (0, 0, 70), 'kryptex_szuflada.stl'),
          czesc('tarcza_gora', K.tarcza_gora(), 'tarcza górna (przyklejona do szuflady)', '#c9a24a', (0, 0, 95), 'kryptex_tarcza_gora.stl')]
    for k in range(1, 6):
        b, l = K.pierscien(k)
        sx = 75 if k % 2 else -75
        cz.append(czesc(f'pierscien_{k}', b, f'pierścień {k} (1–20)', '#c9a24a', (sx, 0, 0), f'kryptex_pierscien_{k}_baza.stl'))
        cz.append(czesc(f'pierscien_{k}_liczby', l, f'pierścień {k} — liczby', '#2a1d10', (sx, 0, 0), f'kryptex_pierscien_{k}_liczby.stl'))
    return dict(tytul='Kryptex', skrypt='cad/kryptex.py', opis='Cylindryczny kryptex w wieży: 5 pierścieni z liczbami 1–20 na obudowie; po ustawieniu kodu szuflada z tarczą górną wysuwa się do góry.', czesci=cz)


# ---------------- zamek z glifami (cad/zamek.py) ----------------
def zamek():
    import zamek as Z
    ring = [Z.ring_part(k) for k in range(3)]
    cap, capin = Z.cap_part(); body, mark = Z.body_part()
    cz = [czesc('korpus', body, 'korpus zamka (sześciokąt)', '#efe5cc', (0, 0, 0), '1_korpus_przod.3mf'),
          czesc('znacznik', mark, 'znacznik na korpusie', '#2a1d10', (0, 0, 0), '1_korpus_przod.3mf'),
          czesc('pokrywa', Z.back_part(), 'pokrywa tylna', '#d9d0b8', (0, 0, -95), '2_pokrywa_tylna.3mf'),
          czesc('zasuwka', Z.slider_part(), 'zasuwka', '#c9a24a', (125, -40, -40), '7_zasuwka.3mf'),
          czesc('zawleczka', Z.pin_part(), 'zawleczka', '#3b3a38', (150, -40, -40), '8_zawleczka.3mf')]
    PL = ('3_pierscien_zewnetrzny.3mf', '4_pierscien_srodkowy.3mf', '5_pierscien_wewnetrzny.3mf')
    for k, nm in enumerate(['zew', 'srod', 'wewn']):
        cz.append(czesc(f'pierscien_{nm}', ring[k][0], f'pierścień {["zewnętrzny", "środkowy", "wewnętrzny"][k]}', ['#c9a24a', '#b8693a', '#e0c06a'][k], (0, 0, 30 + 24 * k), PL[k]))
        cz.append(czesc(f'glify_{nm}', ring[k][1], f'glify — pierścień {nm}', '#2a1d10', (0, 0, 30 + 24 * k), PL[k]))
    cz += [czesc('srodek', cap, 'środek', '#2a1d10', (0, 0, 110), '6_srodek.3mf'), czesc('srodek_wpust', capin, 'wpust środka', '#c9a24a', (0, 0, 110), '6_srodek.3mf')]
    return dict(tytul='Zamek z glifami (przedni sześciokąt)', skrypt='cad/zamek.py',
                opis='3 pierścienie z glifami na korpusie; ustawione glify otwierają bramki, zasuwka cofa się i zawleczka wychodzi — pudełko się rozkłada.', czesci=cz)


# ---------------- klapka slotów (cad/klapka_slotow.py) ----------------
def sloty():
    import klapka_slotow as S
    W_, Z_ = S.pokrywa(); n, s = S.rygle(0, 0); ws = S.w_segmencie
    tb, ts = S.segment1_zewn(); wa, wc, wr = S.segment1_czesci()
    cz = [czesc('segment1', wa, 'segment 1 — dno ze slotami', '#8a6f48', (0, 0, 0), 'segment1_dno_baza.stl'),
          czesc('segment1_ramka', wr, 'segment 1 — ramka', '#8c6a3a', (0, 0, 12), 'segment1_ramka.stl'),
          czesc('segment1_kreski', wc, 'segment 1 — białe kreski (zarysy baterii)', '#efe5cc', (0, 0, 0), 'segment1_dno_sciezki.stl'),
          czesc('segment1_zewn', tb, 'segment 1 — spód z zawiasami', '#6b5236', (0, 0, -25), 'segment1_zewn_baza.stl'),
          czesc('segment1_sciezki', ts, 'segment 1 — białe ścieżki od spodu', '#efe5cc', (0, 0, -25), 'segment1_zewn_sciezki.stl'),
          czesc('obudowa', ws(S.obudowa()), 'obudowa zamka', '#8c6a3a', (0, 0, 20), 'klapka_obudowa.stl'),
          czesc('rygiel_n', ws(n), 'rygiel N', '#c9a24a', (0, 35, 35), 'klapka_rygiel_n.stl'),
          czesc('rygiel_s', ws(s), 'rygiel S', '#c9a24a', (0, -35, 35), 'klapka_rygiel_s.stl'),
          czesc('znacznik', ws(S.znacznik()[0]), 'znacznik z kłódką (na rygiel N)', '#2a2622', (0, 35, 45), 'klapka_znacznik.stl'), czesc('znacznik_zloty', ws(S.znacznik()[1]), 'znacznik — złota wkładka', '#e6b93c', (0, 35, 45), 'klapka_znacznik_zloty.stl'),
          czesc('uchwyt_1', ws(S.uchwyt(1)), 'uchwyt (doklejany)', '#c9a24a', (0, 0, 115), 'klapka_uchwyt.stl'), czesc('uchwyt_2', ws(S.uchwyt(-1)), 'uchwyt (doklejany)', '#c9a24a', (0, 0, 115), 'klapka_uchwyt.stl'),
          czesc('sprezyny', ws(S.sprezyny()), '4 kawałki sprężyny z długopisu (kupne)', '#c0392b', (0, 0, -25), None),
          czesc('tarcza', ws(S.tarcza(S.KAT)), 'tarcza', '#b8693a', (0, 0, 50), 'klapka_tarcza.stl'),
          czesc('pokretlo', ws(S.pokretlo()), 'pokrętło', '#e0c06a', (0, 0, 65), 'klapka_pokretlo.stl'), czesc('pokretlo_strzalka', ws(S.pokretlo_znak()), 'strzałka na pokrętle', '#2a1d10', (0, 0, 65), 'klapka_pokretlo_strzalka.stl')]
    for i, k in enumerate(S.KSIEZYC):
        cz.append(czesc(f'suwak_{i + 1}', ws(S.suwak(*S.poz(i, k))), f'koszyczek {i + 1} (magnes)', '#a55a2e', (0, 0, 80), 'klapka_koszyczek_prostokatny.stl'))
    cz += [czesc('wierzch', ws(W_), 'klapka — wierzch', '#d9c48a', (0, 0, 100), 'klapka_wierzch.stl'), czesc('znaki', ws(Z_), 'klapka — znaki faz', '#2a1d10', (0, 0, 100), 'klapka_wierzch_znaki.stl')]
    return dict(tytul='Klapka slotów (segment 1)', skrypt='cad/klapka_slotow.py',
                opis='Klapka nad 7 slotami baterii: 3 suwaki z magnesami przesuwa się kółkami z wieczka szkatułki na fazy Księżyca, potem pokrętło chowa rygle.', czesci=cz)


# ---------------- szkatułka z bateriami (cad/szkatulka.py) ----------------
def szkatulka():
    import szkatulka as S
    sb, sw = S.spod()
    cz = [czesc('korpus', S.korpus(), 'korpus', '#8c6a3a', (0, 0, 0), 'szkatulka_korpus.stl'),
          czesc('okucia', S.okucia_na_miejscu(), 'okucia (przód i boki)', '#c9a24a', (0, -25, 0), 'szkatulka_okucia_przod.stl + okucie_boku'),
          czesc('kolka_przodu', S.kolka_przodu(), 'kółka ozdobne z przodu', '#b8693a', (0, -45, 0), 'szkatulka_kola_ozdobne.stl'),
          czesc('podpowiedz', S.podpowiedz_na_miejscu(), 'płytka z podpowiedzią (na dnie)', '#efe5cc', (0, 0, 35), 'szkatulka_podpowiedz.stl'),
          czesc('baterie', S.kostki(), 'baterie-kostki (luzem)', '#7f8fa6', (0, 0, 65), kupione=False),
          czesc('mostek', S.mostek(), 'mostek mechanizmu', '#a55a2e', (0, 0, 20), 'szkatulka_mostek.stl'),
          czesc('kolo', S.kolo(), 'koło z gwintem', '#e0c06a', (0, 0, 45), 'szkatulka_kolo.stl'),
          czesc('nakretka', S.nakretka(), 'pływająca nakrętka', '#8a8f96', (0, 0, 55), 'szkatulka_nakretka.stl'),
          czesc('zaczep', S.zaczep(), 'zaczep wieczka', '#c9a24a', (0, 0, 85), 'szkatulka_zaczep.stl'),
          czesc('wieko', S.wieko(), 'wieczko', '#8c6a3a', (0, 0, 110), 'szkatulka_wieko.stl'),
          czesc('wieko_okucia', S.wieko_okucia(), 'okucia wieczka', '#c9a24a', (0, 0, 115), 'szkatulka_wieko_okucia.stl'),
          czesc('kolka_wieka', S.kolka_wieka(), 'kółka na wieczku (3 z magnesem)', '#b8693a', (0, 0, 135), 'szkatulka_kolka_magnes.stl'),
          czesc('klucz', S.klucz(), 'koło-klucz z logo', '#e0c06a', (0, 0, 160), 'kolo_klucz.stl'),
          czesc('spod', sb + sw, 'zaślepka spodu (tryby i gwiazdozbiory)', '#5a4a2a', (0, 0, -30), 'szkatulka_spod_baza.stl + _wzor')]
    return dict(tytul='Szkatułka z bateriami', skrypt='cad/szkatulka.py',
                opis='Koło-klucz w szczelinie wieczka kręci kołem z gwintem — pływająca nakrętka zwalnia zaczep i wieczko się unosi. W środku baterie-kostki na płytce z podpowiedzią.', czesci=cz)


# ---------------- szufladka z kołem-kluczem (cad/szufladka.py) ----------------
def szufladka():
    import szufladka as S
    obr = lambda m: m.rotate([180, 0, 0])                                  # (u, t, d w głąb) → z w górę
    return dict(tytul='Szufladka z kołem-kluczem', skrypt='cad/szufladka.py',
                opis='W bocznym trójkącie schowka z trybami, za płytą z osiami: kaseta (rura-prowadnica), w niej szufladka; serwo SG90 wypycha ją orczykiem przez otwór w ściance bocznej.',
                czesci=[czesc('kaseta', obr(S.kaseta()), 'kaseta (prowadnica + uchwyt serwa)', '#8c6a3a', (0, 0, 0), 'kaseta.stl'),
                        czesc('szufladka', obr(S.szufladka()), 'szufladka (kieszeń na koło-klucz)', '#c9a24a', (60, 0, 0), 'szufladka.stl'),
                        czesc('serwo', obr(S.sg_korpus()), 'serwo SG90', '#3b5a8a', (-30, 0, 25), kupione=True)])


# ---------------- schowek pod niebem (cad/schowek_niebo.py) ----------------
def schowek_niebo():
    import schowek_niebo as N
    from shapely.geometry import Polygon as SP
    b = N.bryly()
    def ext2(poly, z0, z1): return m3.CrossSection([list(poly.exterior.coords)[:-1]], m3.FillRule.EvenOdd).extrude(z1 - z0).translate([0, 0, z0])
    rot = lambda m: m.rotate([90, 0, 0])                                   # (x, y w górę, z wzdłuż) → z w górę
    kn = (N.KL_N[0], 0, N.KL_N[1]); n4 = (N.N4[0], 0, N.N4[1])
    v = lambda w, d: tuple(x * d for x in w)
    serwo = ext2(N.SERWO, N.SV_Y0, N.SV_Y0 + N.SV_H)
    return dict(tytul='Schowek pod niebem (segmenty 3 + 4)', skrypt='cad/schowek_niebo.py',
                opis='Segment 4 podniesiony o 60°; klapa z obrazem nieba na zawiasie przy górze segmentu 4, opiera się na zaślepkach. Serwo SG90 krótkim orczykiem trzyma hak klapy; sprężynki w zaślepkach ją uchylają.',
                czesci=[czesc('seg3', rot(ext2(N.SEG3, 0, 300)), 'segment 3 (blat)', '#6b5236', (0, 0, 0)),
                        czesc('seg4', rot(ext2(N.SEG4, 0, 300)), 'segment 4 (pod 60°)', '#6b5236', (0, 0, 0)),
                        czesc('zaslepki', rot(b['zaslepki']), '2 zaślepki końców (sprężynki)', '#8c6a3a', v(kn, 25), 'zaslepki.stl'),
                        czesc('uchwyt', rot(b['uchwyt']), 'uchwyt serwa', '#a55a2e', v(n4, 20), 'uchwyt_serwa.stl'),
                        czesc('serwo', rot(serwo), 'serwo SG90', '#3b5a8a', v(n4, 45), kupione=True),
                        czesc('listwa', rot(b['listwa']), 'listwa zawiasu klapy', '#c9a24a', v(kn, 50), 'listwa.stl'),
                        czesc('klapa', rot(b['klapa']), 'klapa z obrazem nieba', '#1d2a4a', v(kn, 85), 'klapa.stl')])


# ---------------- tabliczki fal (cad/fale.py) ----------------
def fale():
    import fale as F
    cz = []
    for i, (n, (nazwa, w, kol)) in enumerate(F.FALE.items()):
        tlo, fala, _ = F.tabliczka(n); dx = i * 40.0
        cz.append(czesc(f'tlo_{n}', tlo.rotate([180, 0, 0]).translate([dx, 0, F.T]), f'tabliczka {n} — tło', '#1e170f', (0, 0, 0), f'fala_{n}_{nazwa}_tlo.stl'))
        cz.append(czesc(f'fala_{n}', fala.rotate([180, 0, 0]).translate([dx, 0, F.T]), f'tabliczka {n} — fala ({nazwa})', kol, (0, 0, 12), f'fala_{n}_{nazwa}_fala.stl'))
    cz.append(czesc('soczewka', F.soczewka().translate([160, 0, 0]), 'soczewka 38 × 22 (PETG)', '#cfe6ff', (0, 0, 0), 'soczewka.stl', przezr=0.6))
    return dict(tytul='Tabliczki fal i soczewka', skrypt='cad/fale.py', opis='4 tabliczki 30 × 30: ciemne tło + fala w kolorze wtopiona w lico (rozstrzelenie wyjmuje falę). Obok soczewka.', czesci=cz)


# ---------------- wieża (cad/wieza.py) ----------------
def wieza():
    import wieza_pionowa; W = wieza_pionowa.W              # wzór: wariant 2 (zatwierdzony przez autora 2026-12-23)
    P1, P2, P3 = W.pierscien1(), W.pierscien2(), W.pierscien3()
    BS = W.sciezki_scian()[0]; BD, _ = W.sciezki_dachu()
    (P1b, B1), (P3b, B3), (DAb, BDA) = W.zloz(P1, BS[1], True), W.zloz(P3, BS[3], True), W.zloz(W.dach(), BD, True)
    KZ, KWK = W.klucz_zasilania(), W.klucz_wklad()
    kl = W.na_scianie(W.SC_USB, KZ + KWK)
    cz = [czesc('p1', P1b, 'pierścień 1 (dół) — baza', '#c9a24a', (0, 0, 0), 'wieza_v2/wieza_1_dol_baza.stl'),
          czesc('p1b', B1, 'pierścień 1 — białe ścieżki', '#f4f1ea', (0, 0, 0), 'wieza_v2/wieza_1_dol_sciezki.stl'),
          czesc('p2', P2, 'pierścień 2 (środek, segmenty)', '#b8a06a', (0, 0, 70), 'wieza_2_srodek.stl'),
          czesc('p3', P3b, 'pierścień 3 (góra) — baza', '#c9a24a', (0, 0, 140), 'wieza_v2/wieza_3_pierscien_baza.stl'),
          czesc('p3b', B3, 'pierścień 3 — białe ścieżki', '#f4f1ea', (0, 0, 140), 'wieza_v2/wieza_3_pierscien_sciezki.stl'),
          czesc('dach', DAb, 'dach — baza (3 × M3 × 6 od środka)', '#c9a24a', (0, 0, 170), 'wieza_v2/wieza_4_dach_baza.stl'),
          czesc('dachb', BDA, 'dach — białe ścieżki', '#f4f1ea', (0, 0, 170), 'wieza_v2/wieza_4_dach_sciezki.stl'),
          czesc('kielich', W.kielich(), 'kielich anteny', '#e0c06a', (0, 0, 190), 'kielich_anteny.stl'),
          czesc('klucz', kl, 'klucz zasilania (zaślepka USB)', '#d9b45a', _rad(kl, (0, 0), 60), 'wieza_v2/klucz_zasilania_*')]
    import wneki_imitacje as WI
    for n in WI.GRUPY:
        wk, bz, sc = WI.para(n); r = _rad(wk, (0, 0), -30); rd = _rad(wk, (0, 0), 30); op = 'fałszywa wnęka bębna (' + n.replace('_', ' ') + ')'
        cz.append(czesc('wneka_' + n, wk, op, '#8a6b45', r, f'wieza_v2/wneka_imitacja_{n}.stl')); cz.append(czesc('wneka_drzwi_' + n, bz, op + ' — drzwi', '#c9a24a', rd, 'beben/drzwi_4szt_baza.stl')); cz.append(czesc('wneka_paski_' + n, sc, op + ' — paski', '#f4f2ea', rd, 'beben/drzwi_4szt_sciezki.stl'))
    import segmenty_gwiazdy as SGW; KOLEJ = [7, 3, 9, 1, 6, 2, 8, 4, 5]   # przykładowa kolejność na ścianach (jak w piaskownicy)
    for i in W.SCIANY_SEG:
        sg, sl = W.segment_w_wiezy(i, True)
        s = SGW.DANE['segmenty'][KOLEJ[W.SCIANY_SEG.index(i)] - 1]; r = _rad(sg, (0, 0), 45); czr, zl = (W.na_scianie(i, W.odbij(q).translate([0, W.SEG_V_DOL + W.SKOK, 0])) for q in SGW.para(s)[:2])
        cz.append(czesc(f'segment_{i}', czr, f"segment {s['n']} — {s['nazwa']}", '#1c1c1c', r, f"segmenty_gwiazdy/segment_{s['n']}_czarny.stl"))
        cz.append(czesc(f'segment_zl_{i}', zl, f"segment {s['n']} — {s['nazwa']}, złoty wzór", '#d8a63a', r, f"segmenty_gwiazdy/segment_{s['n']}_zloty.stl"))
        cz.append(czesc(f'slizg_{i}', sl, f'ślizg ściany {i}', '#8a8f96', _rad(sl, (0, 0), 30), 'slizg_L.stl' if W.KK.STRONA_MIKRO[i] > 0 else 'slizg_P.stl'))
    for c in cz: c['m'] = W.odbij(c['m']); c['wybuch'][0] *= -1          # wieża odbita w druku (autor 2026-12-24)
    return dict(tytul='Wieża', skrypt='cad/wieza.py + wieza_pionowa.py', opis='Dziesięciokątna wieża z 3 pierścieni ze ścieżkami; w środkowym 9 przesuwanych segmentów (tu w górze), na dachu kielich anteny, w ścianie 4 klucz zasilania.', czesci=cz)


# ---------------- bateria-kostka (cad/bateria_kostka.py) ----------------
def baterie_kostka():
    import bateria_kostka as B
    return dict(tytul='Bateria-kostka (na przykładzie Bi)', skrypt='cad/bateria_kostka.py',
                opis='Obudowa z symbolem pierwiastka (7 wersji, ta sama budowa); w środku wkład z mostkiem i diodą LED (płomień), od spodu dekielek ze złączem pogo.',
                czesci=[czesc('dekielek', B.dekielek(), 'dekielek ze złączem pogo', '#8c6a3a', (0, 0, -30), 'kostka_dekielek.stl'),
                        czesc('wklad', B.wklad(), 'wkład', '#efe5cc', (0, 0, 15), 'kostka_wklad.stl'),
                        czesc('dioda', B.dioda(), 'dioda LED 5 mm', '#fff3c4', (0, 0, 30), kupione=True, przezr=0.8),
                        czesc('obudowa', B.obudowa('Bi'), 'obudowa Bi (symbol pierwiastka)', '#c9a24a', (0, 0, 60), 'kostka_bi_obudowa.stl', przezr=0.85)])


def _stl(sciezka, M=None):
    """część z gotowego pliku STL (cad/stl/…), opcjonalnie przekształcona macierzą 4 × 4 do położenia po złożeniu"""
    t = trimesh.load(os.path.join(TU, 'stl', sciezka), process=False)
    if M is not None: t.apply_transform(M)
    return t


def _M(R, T=(0, 0, 0)):
    M = np.eye(4); M[:3, :3] = np.asarray(R, float); M[:3, 3] = T; return M


# ---------------- schowek z trybami (cad/tryby.py, schowek_tryby_boki.py, szufladka.py) ----------------
SYMBOL_Z = {22: 'Jowisz ♃', 21: 'Saturn ♄', 20: 'Uran ♅', 19: 'Neptun ♆ (silnik)', 18: 'Ziemia ⊕', 17: 'Wenus ♀', 16: 'Mars ♂', 15: 'Merkury ☿', 11: 'Pluton ♇'}
def schowek_tryby():
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        import schowek_tryby_boki as S, szufladka as SZ
    UKL = json.load(open(os.path.join(TU, 'tryby_uklad.json'), encoding='utf-8'))
    obr = lambda m: m.rotate([180, 0, 0])                                  # (u, t w dół pleksy, d w głąb) → widok przez pleksę z góry
    R180 = [[1, 0, 0], [0, -1, 0], [0, 0, -1]]
    def sciana(p, q, gr=3.0):                                              # ścianka 5 / 6 (jak w schowek_tryby_montaz.py)
        dx, dy = q[0] - p[0], q[1] - p[1]; ln = math.hypot(dx, dy); nx, ny = dy / ln, -dx / ln
        c = ((S.V[0] + S.L / 2) / 2, S.V[1] / 3)
        if (c[0] - p[0]) * nx + (c[1] - p[1]) * ny > 0: nx, ny = -nx, -ny
        pts = [p, q, (q[0] + nx * gr, q[1] + ny * gr), (p[0] + nx * gr, p[1] + ny * gr)]
        return S.wyciagnij(m3.CrossSection([pts], m3.FillRule.EvenOdd), 0.0, 300.0)
    DY = m3.Manifold()
    for u, t, sl in S.dystanse(): DY += sl
    cz = [czesc('scianki', obr(sciana((-2.0, -1.0), S.V) + sciana(S.V, (S.L + 12, -8.0))), 'ścianki 5 i 6 pudełka (trójkąt)', '#6b5236', (0, 0, -60)),
          czesc('bok_u0', obr(S.bok(0)), 'bok przy u = 0 (klejony)', '#8c6a3a', (-60, 0, 0), 'bok_u0.stl'),
          czesc('bok_u300', obr(S.bok(300)), 'bok przy u = 300 (zdejmowany, otwór szufladki)', '#8c6a3a', (60, 0, 0), 'bok_u300.stl'),
          czesc('kostka', obr(S.kostka()), 'kostka z magnesami', '#a55a2e', (90, 0, 0), 'kostka_magnesy.stl'),
          czesc('dystanse', obr(DY), 'dystanse pod płytę z osiami', '#d9c48a', (0, 0, -30), 'dystanse.stl'),
          czesc('kaseta', obr(SZ.kaseta()), 'kaseta szufladki', '#8c6a3a', (40, 0, -20), 'cad/stl/szufladka/kaseta.stl'),
          czesc('szufladka', obr(SZ.szufladka()), 'szufladka z kołem-kluczem', '#c9a24a', (110, 0, -20), 'cad/stl/szufladka/szufladka.stl'),
          czesc('serwo', obr(SZ.sg_korpus()), 'serwo SG90 szufladki', '#3b5a8a', (40, 0, -45), kupione=True),
          czesc('plyta', _stl('tryby/plyta.stl', _M([[1, 0, 0], [0, 1, 0], [0, 0, 1]], (0, 0, -14))), 'płyta z osiami (czarna)', '#1a140e', (0, 0, 15), 'plyta.stl'),
          czesc('silnik', obr(m3.Manifold.cylinder(19, 14, 14, 48).translate([79.6, 82.9, 14.0])), 'silnik 28BYJ-48', '#8a8f96', (0, 0, -20), kupione=True)]
    for k in UKL['kola']:
        z = k['z1']; plik = f"kolo_{k['nr']:02d}_z{z}" + ('_silnik' if k['ojciec'] == -1 else '') + '.stl'
        cz.append(czesc(f'kolo_{k["nr"]}', _stl('tryby/' + plik, _M(R180, (k['u'], -k['t'], -2.0))), f'koło z{z} — {SYMBOL_Z.get(z, "")}',
                        ['#b8693a', '#a55a2e', '#c9a24a', '#8c6a3a'][k['nr'] % 4], (0, 0, 40), plik))
    cz.append(czesc('pleksa', obr(S.pudlo(S.PL_U0, S.PL_U1, 0.0, S.L - 0.3, -3.0, 0.0)), f'pleksa 3 mm (zegar AR na niej)', '#cfe6ff', (0, 0, 75), przezr=0.25))
    return dict(tytul='Schowek z trybami', skrypt='cad/tryby.py + schowek_tryby_boki.py + szufladka.py',
                opis='Widok przez pleksę: pod nią 8 kół z planetami + Pluton na osiach płyty, za płytą silnik i dystanse; z boku (u = 300) zdejmowany bok z otworem, przez który serwo wypycha szufladkę z kołem-kluczem.',
                czesci=cz)


# ---------------- kapsuła z próbką (cad/kapsula.py — skrypt liczy wszystko przy imporcie, zapisuje te same STL) ----------------
def kapsula():
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        import kapsula as K
    return dict(tytul='Kapsuła z próbką i czytnik', skrypt='cad/kapsula.py',
                opis='Pigułka zakręcana: korpus z 3 polami ze znakiem promieniowania, w luźnej komorze próbka (krzywy stożek z magnesem w podstawie pod dekielkiem). Obok czytnik z gniazdem w kształcie podstawy próbki i SS49E pod spodem.',
                czesci=[czesc('korpus', K.korpus, 'korpus kapsuły', '#c9a24a', (0, 0, 0), 'kapsula_korpus.stl', przezr=0.55),
                        czesc('znaki', K.znaki_w, 'znaki promieniowania (wkładki)', '#2a1d10', (0, 0, 0), 'kapsula_korpus_znak.stl'),
                        czesc('probka', K.w_komorze(K.probka_baza + (K.pret ^ K.plaster)), 'próbka (w komorze)', '#7fd3c8', (0, 0, 75), 'probka.stl + probka_dekielek.stl'),
                        czesc('probka_kreski', K.w_komorze(K.kreski), 'kreski na próbce', '#f4f4f0', (0, 0, 75), 'probka_kreski.stl'),
                        czesc('zakretka', K.zakr.translate([0, 0, K.Z2]), 'zakrętka', '#b8693a', (0, 0, 40), 'kapsula_zakretka.stl'),
                        czesc('czytnik', K.plyta.translate([70, 0, 0]), 'czytnik (klocek na stole)', '#8c6a3a', (20, 0, 0), 'czytnik.stl'),
                        czesc('czytnik_znak', K.zn_cz_w.translate([70, 0, 0]), 'czytnik — znak', '#2a1d10', (20, 0, 0), 'czytnik_znak.stl')])


# ---------------- pudełko (cad/scianka.scad, scianka_wzor.py, segment_2cz.py, szesciokaty_wzor.py) ----------------
def _pudelko(wzor):
    # zamknięte pudełko: sześciokątna rura, osie zawiasów w wierzchołkach sześciokąta o boku W = 110 (wierzchołek u góry i u dołu),
    # oś pudełka wzdłuż X (0…300); ścianka w swoim układzie: x 0…W między osiami, y 0…300, z 0 (zewn.) … 6 (wewn.), osie z = 3
    from wymiary import W as R
    ksz = [math.radians(90 + 60 * k) for k in range(6)]
    V = [(R * math.cos(a), R * math.sin(a)) for a in ksz]
    KOLEJ = [3, 4, 6, 5, 1, 2]                                            # ścianka między wierzchołkami k i k+1 (6|4 = szew zamykający)
    cz = []
    for k, nr in enumerate(KOLEJ):
        A, B = V[k], V[(k + 1) % 6]; u = ((B[0] - A[0]) / R, (B[1] - A[1]) / R); n = (-u[1], -u[0]) if False else (u[1] * -1, u[0])
        if n[0] * (-A[0] - B[0]) + n[1] * (-A[1] - B[1]) < 0: n = (-n[0], -n[1])          # normalna do środka
        # układ ściany → świat: X = y_w, (Y, Z) = A + x_w·u + (z_w − 3)·n
        Mw = _M([[0, 1, 0], [u[0], 0, n[0]], [u[1], 0, n[1]]], (0, A[0] - 3 * n[0], A[1] - 3 * n[1]))
        if np.linalg.det(Mw[:3, :3]) < 0: Mw = _M([[0, -1, 0], [u[0], 0, n[0]], [u[1], 0, n[1]]], (300, A[0] - 3 * n[0], A[1] - 3 * n[1]))   # bez lustra: y ściany od drugiego końca
        if nr == 2: M2 = Mw; WT = 70 if (Mw @ np.array([R / 2, 300, 0, 1.0]))[0] > 150 else -70
        cen = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2); d = math.hypot(*cen); w = (0, cen[0] / d * 55, cen[1] / d * 55)
        if not wzor:
            cz.append(czesc(f's{nr}', _stl('pudelko/scianka_300x110.stl', Mw), f'ścianka {nr}', '#c9a24a', w, 'scianka_300x110.stl'))
        elif nr in (2, 3, 4):
            zl_, bi_ = 'wewn_zlote', 'wewn_biale'      # cały wierzch biały, złote linie
            Mwew = Mw @ _M([[-1, 0, 0], [0, 1, 0], [0, 0, -1]], (R, 0, 6))            # wierzch zapisany blatem do stołu
            cz += [czesc(f's{nr}z', _stl(f'pudelko_wzor/segment_{nr}_zewn_baza.stl', Mw), f'segment {nr} — tacka', '#c9a24a', w, f'segment_{nr}_zewn_baza.stl'),
                   czesc(f's{nr}zb', _stl(f'pudelko_wzor/segment_{nr}_zewn_sciezki.stl', Mw), f'segment {nr} — ścieżki', '#f4f1ea', w, f'segment_{nr}_zewn_sciezki.stl'),
                   czesc(f's{nr}w', _stl(f'pudelko_wzor/segment_{nr}_{zl_}.stl', Mwew), f'segment {nr} — ' + 'złote linie wierzchu', '#b8a06a', tuple(x * 0.55 for x in w), f'segment_{nr}_{zl_}.stl'),
                   czesc(f's{nr}wb', _stl(f'pudelko_wzor/segment_{nr}_{bi_}.stl', Mwew), f'segment {nr} — ' + 'biały wierzch (blat)', '#f4f1ea', tuple(x * 0.55 for x in w), f'segment_{nr}_{bi_}.stl')]
        elif nr == 5:                                                                     # kanał na przewody slotów + pokrywka (segment_5.py)
            Mpk = Mw @ _M([[-1, 0, 0], [0, 1, 0], [0, 0, -1]], (R, 0, 6)); wp = tuple(x * 0.55 for x in w)
            cz += [czesc('s5', _stl('pudelko_wzor/segment_5_baza.stl', Mw), 'segment 5 — z kanałem na przewody slotów', '#c9a24a', w, 'segment_5_baza.stl'),
                   czesc('s5b', _stl('pudelko_wzor/segment_5_sciezki_zewn.stl', Mw), 'segment 5 — ścieżki', '#f4f1ea', w, 'segment_5_sciezki_zewn.stl'),
                   czesc('s5w', _stl('pudelko_wzor/segment_5_bialy_wewn.stl', Mw), 'segment 5 — biała warstwa od środka', '#f4f1ea', w, 'segment_5_bialy_wewn.stl'),
                   czesc('s5p', _stl('pudelko_wzor/segment_5_pokrywka_baza.stl', Mpk), 'segment 5 — pokrywka kanału', '#b8a06a', wp, 'segment_5_pokrywka_baza.stl'),
                   czesc('s5pb', _stl('pudelko_wzor/segment_5_pokrywka_bialy.stl', Mpk), 'segment 5 — biała warstwa pokrywki', '#f4f1ea', wp, 'segment_5_pokrywka_bialy.stl')]
        else:                                                                              # 6 z druku; 1 poglądowo z cad/wejscie (drukuje się sloty/segment1_*)
            kat = 'pudelko_wzor' if nr == 6 else '../wejscie'; ety = (lambda c: f'scianka_6_{c}.stl') if nr == 6 else (lambda c: 'sloty/segment1_*')
            cz += [czesc(f's{nr}', _stl(f'{kat}/scianka_{nr}_baza.stl', Mw), f'ścianka {nr}', '#c9a24a', w, ety('baza')),
                   czesc(f's{nr}b', _stl(f'{kat}/scianka_{nr}_sciezki_zewn.stl', Mw), f'ścianka {nr} — ścieżki', '#f4f1ea', w, ety('sciezki_zewn')),
                   czesc(f's{nr}w', _stl(f'{kat}/scianka_{nr}_bialy_wewn.stl', Mw), f'ścianka {nr} — biała warstwa od środka', '#f4f1ea', w, ety('bialy_wewn'))]
    if wzor:
        Mp = _M([[0, 0, -1], [-1, 0, 0], [0, 1, 0]], (0, 0, 0)) if WT > 0 else _M([[0, 0, 1], [1, 0, 0], [0, 1, 0]], (300, 0, 0))   # przód: naprzeciw tyłu, zamek na zewnątrz
        Mt = M2 @ _M([[1, 0, 0], [0, 0, -1], [0, 1, 0]], (0, 299.2 + 7, 7))           # tył: na zawiasie segmentu 2 (szesciokat_tyl.na_segment, 90°)
        cz += [czesc('pk', _stl('pudelko_wzor/szesciokat_przod_korpus_baza.stl', Mp), 'sześciokąt przedni — korpus zamka', '#c9a24a', (-WT, 0, 0), 'szesciokat_przod_korpus_baza.stl'),
               czesc('pks', _stl('pudelko_wzor/szesciokat_przod_korpus_sciezki_zewn.stl', Mp), 'sześciokąt przedni — ścieżki', '#f4f1ea', (-WT, 0, 0), 'szesciokat_przod_korpus_sciezki_zewn.stl'),
               czesc('pp', _stl('pudelko_wzor/szesciokat_przod_pokrywa_baza.stl', Mp @ _M([[1, 0, 0], [0, -1, 0], [0, 0, -1]], (0, 0, 2))), 'sześciokąt przedni — pokrywa', '#b8a06a', (-WT * 0.64, 0, 0), 'szesciokat_przod_pokrywa_baza.stl'),
               czesc('t', _stl('pudelko_wzor/szesciokat_tyl_baza.stl', Mt), 'sześciokąt tylny — płyta z kołnierzem pod wieżę i zawiasem', '#c9a24a', (WT, 0, 0), 'szesciokat_tyl_baza.stl'),
               czesc('ts', _stl('pudelko_wzor/szesciokat_tyl_sciezki_zewn.stl', Mt), 'sześciokąt tylny — ścieżki', '#f4f1ea', (WT, 0, 0), 'szesciokat_tyl_sciezki_zewn.stl'),
               czesc('tw', _stl('pudelko_wzor/szesciokat_tyl_bialy_wewn.stl', Mt), 'sześciokąt tylny — biała warstwa od środka', '#f4f1ea', (WT, 0, 0), 'szesciokat_tyl_bialy_wewn.stl')]
    return dict(tytul='Pudełko zamknięte' + (' — ze ścieżkami' if wzor else ' (gołe ścianki)'), skrypt='cad/scianka.scad, scianka_wzor.py, segment_2cz.py, szesciokaty_wzor.py',
                opis='Zamknięte pudełko: 6 ścianek na zawiasach tworzy sześciokątną rurę (szew 4|6 u góry), z przodu sześciokąt z zamkiem, z tyłu sześciokąt z wieżą. Rozstrzelenie odsuwa ścianki od środka. W grze ścianki rozkładają się na blat.',
                czesci=cz)
def pudelko(): return _pudelko(False)
def pudelko_wzor(): return _pudelko(True)


GRUPY = {'rdzen': rdzen, 'baterie_kostka': baterie_kostka, 'tryby': schowek_tryby, 'kapsula': kapsula, 'pudelko': pudelko, 'pudelko_wzor': pudelko_wzor, 'beben': beben, 'antena': antena, 'korba': korba, 'kryptex': kryptex, 'zamek': zamek, 'sloty': sloty,
         'szkatulka': szkatulka, 'szufladka': szufladka, 'schowek_niebo': schowek_niebo, 'fale': fale, 'wieza': wieza}


def do_trimesh(m):
    if isinstance(m, trimesh.Trimesh): return m
    if isinstance(m, (list, tuple)):                                   # trójkąty (zamek.py): [((x, y, z) × 3), …]
        a = np.asarray(m, dtype=np.float64).reshape(-1, 3)
        t = trimesh.Trimesh(a, np.arange(len(a)).reshape(-1, 3), process=True); return t
    me = m.to_mesh()
    return trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False)


def eksport(g):
    d = GRUPY[g]()
    sc = trimesh.Scene()
    opis = dict(grupa=g, tytul=d['tytul'], skrypt=d['skrypt'], opis=d['opis'], czesci=[])
    for c in d['czesci']:
        t = do_trimesh(c['m']); sc.add_geometry(t, node_name=c['id'], geom_name=c['id'])
        bb = t.bounds
        opis['czesci'].append({k: c[k] for k in ('id', 'nazwa', 'kolor', 'wybuch', 'plik', 'kupione', 'przezr')} | {'mm': [round(float(x), 1) for x in bb[1] - bb[0]]})
    sc.export(os.path.join(OUT, g + '.glb'))
    json.dump(opis, open(os.path.join(OUT, g + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'{g}: {len(opis["czesci"])} części → docs/montaz/{g}.glb ({os.path.getsize(os.path.join(OUT, g + ".glb")) // 1024} kB)')
    return opis


if __name__ == '__main__':
    wybrane = sys.argv[1:] or list(GRUPY)
    for g in wybrane: eksport(g)
    if {'sloty', 'pudelko_wzor', 'zamek', 'tryby', 'schowek_niebo', 'wieza'} & set(wybrane):   # te same części pokazuje model 3D gry
        import model_czesci; model_czesci.main()
    if 'tryby' in wybrane:                                  # boki schowka z trybami — to samo złożenie co tryby
        o = json.load(open(os.path.join(OUT, 'tryby.json'), encoding='utf-8')); o['grupa'] = 'schowek_tryby'; o['glb'] = 'tryby'
        json.dump(o, open(os.path.join(OUT, 'schowek_tryby.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if 'wieza' in wybrane:                                  # pliki wzoru wieży leżą w wieza_v2 — to samo złożenie
        o = json.load(open(os.path.join(OUT, 'wieza.json'), encoding='utf-8')); o['grupa'] = 'wieza_v2'; o['glb'] = 'wieza'
        json.dump(o, open(os.path.join(OUT, 'wieza_v2.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    # spis grup ze złożeniem (dla Make): wszystkie pliki .json w docs/montaz
    spis = {}
    for f in sorted(os.listdir(OUT)):
        if f.endswith('.json'):
            o = json.load(open(os.path.join(OUT, f), encoding='utf-8')); spis[o['grupa']] = o['tytul']
    open(os.path.join(OUT, 'index.js'), 'w', encoding='utf-8').write(
        '// REBIRTH — grupy wydruków ze złożeniem 3D (generuje cad/montaz_3d.py; nie edytować ręcznie)\nconst MONTAZ = ' + json.dumps(spis, ensure_ascii=False) + ';\n')
    print('spis: docs/montaz/index.js —', ', '.join(spis))
