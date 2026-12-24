# REBIRTH — kartka „co się zmieniło i co wydrukować ponownie” (autor 2026-12-24: „zrób mi plik na którym pokażesz pliki które się zmienią
# lub ponowny wydruk”). Miniatury z docs/wydruki (najpierw cad/wydruki_podglady.py). Wynik: cad/podglad/zmiany_wydruk.pdf (2 × A4) i .png
import os
from PIL import Image, ImageDraw, ImageFont
TU = os.path.dirname(os.path.abspath(__file__)); MIN = os.path.join(TU, '..', 'docs', 'wydruki')
W, H, M, KOL = 1240, 1754, 50, 4
F = lambda n, b='': ImageFont.truetype(rf'C:\Windows\Fonts\arial{b}.ttf', n)
V2, PW = 'wieza_v2__', 'pudelko_wzor__'
STRONY = [
 ('REBIRTH — co wydrukować po zmianach z 24 grudnia', 'Wieża jest odbita (LED po stronie nieba, korba po stronie trybów) i ma ścięty jeden róg pod pleksę 3 mm.', [
  ('1. DRUKUJ PONOWNIE — masz je wydrukowane, ale nie pasują do odbitej wieży', '#b3261e', [
   ('kryptex__polka_kryptexu', 'Półka kryptexu', 'kryptex / polka_kryptexu'),
   ('beben__beben_dol', 'Płyta dolna bębna', 'beben / beben_dol'),
   ('beben__beben_gora', 'Płyta górna bębna', 'beben / beben_gora')]),
  ('2. ZMIENIONE PLIKI WIEŻY — usuń stare, drukuj z nowych', '#b26a00', [
   (V2 + 'wieza_1_dol_baza', 'Pierścień dolny', 'wieza_v2 / wieza_1_dol_baza + _sciezki'),
   ('wieza__wieza_2_srodek', 'Pierścień środkowy', 'wieza / wieza_2_srodek'),
   (V2 + 'wieza_3_gora_baza', 'Pierścień górny z dachem', 'wieza_v2 / wieza_3_gora_baza + _sciezki'),
   (V2 + 'klapka_kryptexu_baza', 'Klapka kryptexu', 'wieza_v2 / klapka_kryptexu_baza + _sciezki'),
   (V2 + 'klucz_zasilania_baza', 'Klucz zasilania', 'wieza_v2 / klucz_zasilania_baza + _sciezki'),
   (V2 + 'wneka_imitacja_sciana_2_baza', 'Fałszywe wnęki, 3 sztuki', 'wieza_v2 / wneka_imitacja_sciana_2, _6 i _8'),
   (PW + 'szesciokat_tyl_baza', 'Tylny sześciokąt', 'pudelko_wzor / szesciokat_tyl_baza + _sciezki_zewn + _bialy_wewn'),
   ('wieza__test_prowadnicy', 'Test prowadnicy segmentu', 'wieza / test_prowadnicy (teraz ze slizg_L)'),
   ('wieza__test_klucza_usb', 'Test klucza zasilania', 'wieza / test_klucza_usb (stara próbka nie pasuje do nowego klucza)'),
   ('wieza__slizg_L', 'Ślizgi: zmiana liczby', 'slizg_L × 7, slizg_P × 2 (było odwrotnie), pliki bez zmian')]),
 ]),
 ('Zmienione wcześniej tego samego dnia', 'Paski jak na wieży, przewody przez zawias, tabliczki fal na segmencie 3, wkręty klapki od spodu.', [
  ('3. ZMIENIONE PLIKI PUDEŁKA — usuń stare, drukuj z nowych', '#b26a00', [
   ('schowek_niebo__listwa', 'Listwa zawiasu klapy nieba', 'schowek_niebo / listwa (krótsza stopka, mija pleksę)'),
   ('sloty__klapka_obudowa', 'Klapka slotów, obudowa', 'sloty / klapka_obudowa'),
   ('sloty__klapka_wierzch', 'Klapka slotów, wierzch', 'sloty / klapka_wierzch + _znaki'),
   ('sloty__segment1_wewn_baza', 'Segment 1, wierzch', 'sloty / segment1_wewn_baza + _sciezki (po próbie klapki slotów)'),
   ('sloty__segment1_zewn_baza', 'Segment 1, tacka', 'sloty / segment1_zewn_baza + _sciezki (po próbie klapki slotów)'),
   (PW + 'segment_2_wewn_baza', 'Segment 2, wierzch i tacka', 'pudelko_wzor / segment_2_wewn_*, segment_2_zewn_*'),
   (PW + 'segment_3_wewn_baza', 'Segment 3, wierzch i tacka', 'pudelko_wzor / segment_3_wewn_*, segment_3_zewn_*'),
   (PW + 'segment_4_wewn_baza', 'Segment 4, wierzch i tacka', 'pudelko_wzor / segment_4_wewn_*, segment_4_zewn_*'),
   (PW + 'segment_5_baza', 'Segment 5 i pokrywka kanału', 'pudelko_wzor / segment_5_*, segment_5_pokrywka_*'),
   (PW + 'scianka_6_baza', 'Ścianka 6', 'pudelko_wzor / scianka_6_baza + _sciezki_zewn + _bialy_wewn'),
   (PW + 'szesciokat_przod_korpus_baza', 'Przedni sześciokąt, korpus', 'pudelko_wzor / szesciokat_przod_korpus_* (3 otwory na szkatułkę rdzenia)'),
   (PW + 'szesciokat_przod_pokrywa_baza', 'Przedni sześciokąt, pokrywa', 'pudelko_wzor / szesciokat_przod_pokrywa_* (zagłębienie na szkatułkę rdzenia)')]),
 ])]
TEKST = [('4. SPRAWDŹ, KTÓRĄ WERSJĘ MASZ (w Make zaznaczone przed zmianą pliku)', '#1f5fa8', [
   'Pierścienie i tarcze kryptexu: nowe mają złote trójkąty między liczbami i klikają (plik z 22 grudnia).',
   'Szuflada kryptexu: nowa ma okno 30 mm w ściance.',
   'Bęben teleportu: nowy (beben_baza + beben_sciezki) ma paski na pełnej ściance.',
   'Szkatułka, logo i koło-klucz: nowe kontury mają 0,85 mm. Okucia przód: nowe mają okrągłą dziurkę.']),
  ('5. ZOSTAJE BEZ ZMIAN — nie drukuj drugi raz', '#2e7d32', [
   'Bęben i koło serwa bębna, cały kryptex, dźwignia i popychacz klapki.',
   'Korba, sprzęgło i uchwyt enkodera, śrubokręt / antena, kielich anteny, wkładka klucza zasilania.',
   'Segmenty z gwiazdozbiorami, baterie, kapsuła, tabliczki fal i soczewka, tryby, szkatułka.'])]


def zawin(d, t, f, szer):
    w, l = [], ''
    for s in t.split(' '):
        if d.textlength((l + ' ' + s).strip(), font=f) <= szer: l = (l + ' ' + s).strip()
        else: w.append(l); l = s
    return w + [l]


ark = []
for nr, (tyt, pod, sekcje) in enumerate(STRONY):
    im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im)
    d.text((M, 40), tyt, font=F(38, 'bd'), fill='#222'); y = 92
    for l in zawin(d, pod, F(23), W - 2 * M): d.text((M, y), l, font=F(23), fill='#444'); y += 30
    y += 14; sz = (W - 2 * M) // KOL
    for nag, kol, cz in sekcje:
        d.rectangle((M, y, W - M, y + 42), fill=kol); d.text((M + 14, y + 8), nag, font=F(23, 'bd'), fill='white'); y += 54
        for i in range(0, len(cz), KOL):
            wys = 0
            for k, (png, naz, plik) in enumerate(cz[i:i + KOL]):
                x = M + k * sz; t = Image.open(os.path.join(MIN, png + '.png')).convert('RGB'); im.paste(t, (x + (sz - t.width) // 2, y))
                d.rectangle((x + 8, y + 172, x + 28, y + 192), outline='#222', width=2)
                yy = y + 170
                for l in zawin(d, naz, F(21, 'bd'), sz - 50): d.text((x + 38, yy), l, font=F(21, 'bd'), fill='#222'); yy += 25
                for l in zawin(d, plik.replace('_', '_\u200b').replace('\u200b', ''), F(17), sz - 24): d.text((x + 8, yy + 4), l, font=F(17), fill='#444'); yy += 21
                assert max(d.textlength(l, font=F(17)) for l in zawin(d, plik, F(17), sz - 24)) <= sz, plik
                wys = max(wys, yy - y)
            y += wys + 22
    if nr == 1:
        for nag, kol, lin in TEKST:
            d.rectangle((M, y, W - M, y + 42), fill=kol); d.text((M + 14, y + 8), nag, font=F(23, 'bd'), fill='white'); y += 54
            for t in lin:
                for j, l in enumerate(zawin(d, t, F(21), W - 2 * M - 30)): d.text((M + (0 if j else 0) + 24, y), l, font=F(21), fill='#222'); (d.ellipse((M + 6, y + 9, M + 13, y + 16), fill=kol) if j == 0 else None); y += 28
            y += 12
    d.text((M, H - 40), f'Pliki są w Claude\\Rebirth\\cad\\stl. „+” oznacza: wczytaj razem jako 1 obiekt. Strona {nr + 1} z 2.', font=F(18), fill='#666')
    print('strona', nr + 1, 'zajęte do y', y, 'z', H - 50); assert y < H - 45; ark.append(im)
OUT = os.path.join(TU, 'podglad', 'zmiany_wydruk'); ark[0].save(OUT + '.pdf', save_all=True, append_images=ark[1:], resolution=150)
o = Image.new('RGB', (W * 2, H)); o.paste(ark[0], (0, 0)); o.paste(ark[1], (W, 0)); o.save(OUT + '.png'); print(OUT + '.pdf')
