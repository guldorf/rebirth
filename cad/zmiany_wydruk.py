# REBIRTH — kartka „co się zmieniło i co wydrukować ponownie” (autor 2026-12-24: „zrób mi plik na którym pokażesz pliki które się zmienią
# lub ponowny wydruk”). Miniatury z docs/wydruki (najpierw cad/wydruki_podglady.py). Wynik: cad/podglad/zmiany_wydruk.pdf (2 × A4) i .png
import os
from PIL import Image, ImageDraw, ImageFont
TU = os.path.dirname(os.path.abspath(__file__)); MIN = os.path.join(TU, '..', 'docs', 'wydruki')
W, H, M, KOL = 1240, 1754, 50, 4
F = lambda n, b='': ImageFont.truetype(rf'C:\Windows\Fonts\arial{b}.ttf', n)
V2, PW = 'wieza_v2__', 'pudelko_wzor__'
STRONY = [
 ('REBIRTH — co wydrukować po zmianach 24.12 – 2.01', 'Segmenty pudełka mają teraz 110 mm szerokości (było 100), zamek i klapka slotów grubsze zaczepy. Wieża i pleksa bez zmian.', [
  ('1. SZERSZE PUDEŁKO (110 mm) — wydrukowane wcześniej już nie pasują, usuń stare pliki', '#b3261e', [
   ('sloty__segment1_dno_baza', 'Segment 1, dno i ramka', 'sloty / segment1_dno_baza + _sciezki; osobno segment1_ramka'),
   ('sloty__segment1_zewn_baza', 'Segment 1, tacka (stara: wiercić)', 'sloty / segment1_zewn_baza + _sciezki'),
   (PW + 'segment_2_wewn_biale', 'Segment 2, biały wierzch, tacka (2.01)', 'pudelko_wzor / segment_2_wewn_*, segment_2_zewn_*'),
   (PW + 'segment_3_wewn_biale', 'Segment 3, biały wierzch (1.01), tacka', 'pudelko_wzor / segment_3_wewn_*, segment_3_zewn_*'),
   (PW + 'segment_4_wewn_biale', 'Segment 4, biały wierzch (1.01), tacka', 'pudelko_wzor / segment_4_wewn_*, segment_4_zewn_*'),
   (PW + 'segment_5_baza', 'Segment 5 i pokrywka kanału', 'pudelko_wzor / segment_5_*, segment_5_pokrywka_*'),
   (PW + 'scianka_6_baza', 'Ścianka 6', 'pudelko_wzor / scianka_6_baza + _sciezki_zewn + _bialy_wewn'),
   (PW + 'szesciokat_tyl_baza', 'Tylny sześciokąt, nowy (30.12)', 'pudelko_wzor / szesciokat_tyl_baza + _sciezki_zewn + _bialy_wewn'),
   (PW + 'szesciokat_przod_korpus_baza', 'Zamek, korpus — nowy z 27.12 (sprężyna)', 'zamek / 1_korpus_przod.3mf'),
   (PW + 'szesciokat_przod_pokrywa_baza', 'Zamek, pokrywa — nowy zawias z 26.12', 'zamek / 2_pokrywa_tylna.3mf'),
   ('zamek__7_zasuwka', 'Zamek, zasuwka i środek — nowe z 27.12', 'zamek / 7_zasuwka.3mf i 6_srodek.3mf'),
   ('zamek__8_zawleczka', 'Zamek, zawleczka', 'zamek / 8_zawleczka.3mf (29.12: szerszy otwór na filament)')]),
  ('2. KLAPKA SLOTÓW — od nowa (2.01) obudowa, wierzch, znacznik i 2 × klapka_uchwyt', '#b3261e', [
   ('sloty__klapka_obudowa', 'Klapka, obudowa', 'sloty / klapka_obudowa'),
   ('sloty__klapka_rygiel_n', 'Klapka, rygiel N', 'sloty / klapka_rygiel_n'),
   ('sloty__klapka_rygiel_s', 'Klapka, rygiel S', 'sloty / klapka_rygiel_s'),
   ('sloty__klapka_znacznik', 'Klapka, znacznik', 'sloty / klapka_znacznik + _zloty'),
   ('sloty__klapka_koszyczek_prostokatny', 'Klapka, koszyczki (31.12)', 'sloty / klapka_koszyczek_okragly albo _prostokatny'),
   ('sloty__klapka_wierzch', 'Klapka, wierzch', 'sloty / klapka_wierzch + _znaki'),
   ('sloty__klapka_pokretlo', 'Klapka, pokrętło', 'sloty / klapka_pokretlo, _tarcza')]),
 ]),
 ('Pozostałe zmiany z 24 i 25 grudnia', 'Te pliki nie zależą od szerokości segmentów. Punkt 4: jeśli masz je pobrane po poprawce pod pleksę, są aktualne.', [
  ('3. DRUKUJ PONOWNIE — zmienione pod odbitą wieżę, ESP32 i klik zamka', '#b3261e', [
   ('kryptex__polka_kryptexu', 'Półka kryptexu (otwory na ESP i tacę, 26.12)', 'kryptex / polka_kryptexu'),
   ('kryptex__taca_elektroniki', 'Taca elektroniki — nowa część', 'kryptex / taca_elektroniki'),
   ('schowek_tryby__uln_podstawka', 'Płytka na sterownik silnika — nowa', 'schowek_tryby / uln_podstawka'),
   ('zamek__3_pierscien_zewnetrzny', 'Zamek, 3 pierścienie (nowy klik)', 'zamek / 3, 4, 5 (5 z testu kliku zostaje)'),
   ('schowek_tryby__esp_podstawka', 'Podstawka ESP32 × 2', 'schowek_tryby / esp_podstawka (krótsza o 1 mm)'),
   ('beben__beben_dol', 'Płyta dolna bębna', 'beben / beben_dol'),
   ('beben__beben_gora', 'Płyta górna bębna', 'beben / beben_gora'),
   ('beben__beben_korpus', 'Bęben + 4 panele drzwi', 'beben / beben_korpus, drzwi_4szt_baza + _sciezki')]),
  ('4. PLIKI WIEŻY I SCHOWKÓW — usuń wersje sprzed odbicia i ścięcia rogu', '#b26a00', [
   (V2 + 'wieza_1_dol_baza', 'Pierścień dolny', 'wieza_v2 / wieza_1_dol_baza + _sciezki'),
   ('wieza__wieza_2_srodek', 'Pierścień środkowy', 'wieza / wieza_2_srodek'),
   (V2 + 'wieza_3_pierscien_baza', 'Pierścień górny + dach', 'wieza_v2 / wieza_3_pierscien_*, wieza_4_dach_*'),
   (V2 + 'klapka_kryptexu_baza', 'Klapka kryptexu', 'wieza_v2 / klapka_kryptexu_baza + _sciezki'),
   (V2 + 'klucz_zasilania_baza', 'Klucz zasilania', 'wieza_v2 / klucz_zasilania_baza + _sciezki'),
   (V2 + 'wneka_imitacja_sciana_2', 'Fałszywe wnęki, 3 sztuki', 'wieza_v2 / wneka_imitacja_sciana_2, _6 i _8'),
   ('wieza__slizg_L', 'Ślizgi: najpierw próbki', 'slizg_L_proby_2_3_4, slizg_P_proby_2_3_4'),
   ('schowek_niebo__listwa', 'Listwa zawiasu klapy nieba', 'schowek_niebo / listwa')]),
 ])]
TEKST = [('5. ZOSTAJE BEZ ZMIAN — nie drukuj drugi raz', '#2e7d32', [
   'Pleksa 296,5 × 148 × 3 mm, folia chromowa, koła, płyta z trybami, boki schowka i szufladka.',
   'Zamek: wewnętrzny pierścień z testu kliku.',
   'Klapa nieba, zaślepki i uchwyt serwa.',
   'Rurka zawiasu wieży: masz 76 mm — skróć do 70 (30.12). Szkatułka rdzenia, szkatułka z bateriami (od nowa tylko płytka szkatulka_podpowiedz + _rysunek, 1.01), baterie, kapsuła.',
   'Tabliczki fal i soczewka. Segmenty z gwiazdozbiorami. Cały kryptex, dźwignia i popychacz klapki, koło serwa bębna.',
   'Korba, sprzęgło, uchwyt enkodera, śrubokręt / antena.'])]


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
