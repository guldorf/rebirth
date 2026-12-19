// REBIRTH — rozpiska do odhaczania w Make Rebirth (prośba autora 2026-12-03): rekwizyty, wydruki 3D, testy,
// elementy elektryczne, testy elektryczne. „teraz” = można robić już (pliki / decyzje gotowe); „czeka” = na co.
// Zaznaczenia zapisują się w tej przeglądarce (localStorage), osobno na każdym urządzeniu.
// Uzupełniając: nowy punkt = nowe, niepowtarzalne id (stare id zostają, żeby nie zgubić zaznaczeń).
const ROZPISKA = [
  { id: 'rek', nazwa: 'Rekwizyty', opis: 'papier, druk, zakupy (bez druku 3D)', lista: [
    { id: 'rek-tkanina-a4', co: 'Tkanina — próba na A4 (skala 0,38)', plik: 'rekwizyty/tkanina_test_A4.pdf', info: '4 kartki w kwadrat 2 × 2 + małe karty; do testu AR na telefonie' },
    { id: 'rek-tkanina', co: 'Tkanina 100 × 100 cm (druk na tkaninie, blackback)', plik: 'rekwizyty/tkanina_100x100.pdf', info: 'najpierw próba A4 i test AR' },
    { id: 'rek-karty', co: 'Karty talentów 18 × 18 cm × 4 (PCV 2–3 mm albo laminat, mat)', plik: 'rekwizyty/karty_AR.pdf', info: 'matowe — połysk oślepia aparat' },
    { id: 'rek-wizytowka', co: 'Wizytówka kurierki z QR', plik: 'rekwizyty/wizytowka.pdf' },
    { id: 'rek-list2', co: 'Przypalony list A4 — wieża dziesięciokątna, 9 segmentów + pasek LED (wersja 2026-12-06)', plik: 'rekwizyty/list_A4.pdf', info: 'znacznik AR (nowy list.mind) — wydruki z 2026-12-05 i starsze już nie zadziałają; przypalać tylko brzegi poza rysunkiem' },
    { id: 'rek-zdjecie', co: 'Wyblakłe zdjęcie 15 × 10,5 cm', plik: 'rekwizyty/zdjecie_do_druku.pdf' },
    { id: 'rek-dyplom', co: 'Dyplom A5 (urwany za „dr hab.”, bez inicjału)', plik: 'rekwizyty/dyplom_caly_A5_do_druku.pdf' },
    { id: 'rek-ksiazki', co: 'List z 30 książkami A4 (nowa wersja 2026-12-05: bez P.S., na dole szkic mechanizmu)', plik: 'rekwizyty/list_ksiazki_A4.pdf', info: 'znacznik AR (ksiazki.mind) — starej wersji soczewka nie rozpozna; matowy papier' },
    { id: 'rek-fiolka', co: 'Fiolka szklana z korkiem (antidotum)', info: 'zakup' },
    { id: 'rek-dziennik', domyslnie: true, co: 'Strona z dziennika Zegarmistrza (kryptex)', czeka: 'plik do przygotowania (błędne słowa → kod 11 10 8 …)' },
    { id: 'rek-matma', co: 'Kartka i ołówek do zagadki matematycznej (krok Zapłon reaktora; warunki są na telefonach)', czeka: 'nic — położyć przy grze' },
    { id: 'rek-atlas', co: 'Karteczka Atlas z ukrytą naklejką NFC (NTAG213/215), zapisany adres https://guldorf.github.io/rebirth/atlas.html?nfc=1', czeka: 'naklejka NFC + grafika karteczki; adres zapisać np. aplikacją NFC Tools' },
    { id: 'rek-wiersz', co: 'Wiersz totemów (dzień i noc)', info: 'na stronie dziennika Zegarmistrza z kryptexu (autor 2026-12-16) — dopisać na tę stronę' },
  ] },
  { id: 'druk', nazwa: 'Wydruki 3D', opis: 'najpierw testy, potem komplety', lista: [
    { id: 'druk-zawias', co: 'Test zawiasu 60 × 40 × 2', plik: 'cad/stl/testy/test_zawiasu_60x40.stl', domyslnie: true, info: 'zrobione 2026-12-03: filament wchodzi z delikatnym luzem' },
    { id: 'druk-zawias-zamka', co: 'Test zawiasu zamka (przedni sześciokąt przy blacie): kawałek zamka 12 mm + kawałek segmentu blatu, oś 4,5 mm nad stołem', plik: 'cad/stl/testy/zawias_zamka/', info: '2026-12-14 (cad/zawias_zamka.py): zamek twarzą do stołu, segment spodem — bez podpór; oś filament 1,75 wsuwany od strony bez zaślepki; sprawdzić, czy zamek po rozłożeniu leży płasko i po złożeniu staje na końcu blatu' },
    { id: 'druk-zawias-wiezy', co: 'Test pełnego zawiasu wieży: kawałek sześciokąta + kawałek segmentu stołu, zawias na całe 100 mm, rurka Ø8 z przewodami w osi', plik: 'cad/stl/testy/zawias_wiezy/', info: 'części płasko spodem do stołu, bez podpór; oś: wydrukowana rurka Ø8/Ø5,6 × 84 (pionowo) albo kupna rurka 8 × 1 (alu / mosiądz); rurkę wsunąć od strony segmentu do oporu, przełożyć przewody, wcisnąć zatyczkę; sprawdzić: obrót 0–90°, luz, czy przewody przechodzą' },
    { id: 'druk-magnesy', domyslnie: true, co: 'Test gniazd na magnesy (4×2, 6×3, 10×3; luz +0,1/+0,2/+0,3)', plik: 'cad/stl/testy/test_magnesy.stl' },
    { id: 'druk-stopa', co: 'Test podstawy totemu Ø30 + pole Ø32 (z dekielkiem)', plik: 'cad/stl/testy/test_stopa_totemu.stl', domyslnie: true, info: 'gniazdo magnesu w Sowie i Kogucie OK (2026-12-04)' },
    { id: 'druk-antena', co: 'Antena — test: 2 połówki segmentu, klucz, śruba, nakrętka, płyta', info: 'pliki testu usunięte 2026-12-13 (wynik w antenie-śrubokręcie); od 2026-12-04 tylko wariant B: magnesy Ø2,9 × 3,9 (po 2 w kieszeni), kieszeń +0,35 mm, bez kołków — połówki skleić' },
    { id: 'druk-bat-kostka', co: 'Bateria-kostka 30 mm: obudowa (np. Gd) + wkład (zamknięty od góry) + dekielek ze złączem i łukiem pod diodę 5 mm (2026-12-06: niżej, cieńszy, szczelina na druciki) + test gniazda', plik: 'cad/stl/baterie_kostka/', info: '2026-12-12: złącze zmierzone (gniazdo 19 mm, korpus 13,1 mm), bez kołków w uszach — gniazdo i wkład na wtyki magnetyczne sprawdzone na wydruku; obudowa i wkład górą do stołu (pliki już obrócone), dekielek płytą do stołu, wkład z półprzezroczystego, ścianki 1,2 — bez podpór' },
    { id: 'test-bat-zlacze', co: 'Bateria-kostka: gniazdo i wkład na magnetyczne wtyki — wymiary po poprawkach', domyslnie: true, info: 'OK (2026-12-12): 19 mm na długość, korpus złącza 13,1 mm, kołki usunięte (łamały się)' },
    { id: 'druk-bat2', domyslnie: true, co: 'Bateria v2 (na leżąco): wklęsła + dwukolorowa', info: 'wycofane — od 2026-12-05 bateria-kostka; pliki usunięte 2026-12-13' },
    { id: 'druk-bat1', domyslnie: true, co: 'Bateria v1 (pionowo, napisy z obu stron, + i −)', info: 'wycofane — od 2026-12-05 bateria-kostka; pliki usunięte 2026-12-13' },
    { id: 'druk-bat3', domyslnie: true, co: 'Bateria v3 (pionowo, 3 żyły) — dwa kolory z części', info: 'wycofane — od 2026-12-05 bateria-kostka; pliki usunięte 2026-12-13' },
    { id: 'druk-korba', co: 'Korba: ramię + rączka', plik: 'cad/stl/korba/' },
    { id: 'druk-zamek', co: 'Zamek z glifami (korpus, 3 pierścienie, środek, zasuwka, zawleczka, pokrywa)', plik: 'cad/stl/zamek/', domyslnie: true, info: 'wydrukowany 2026-12-05; zawleczka Ø5 na osi górnego szwu: od tyłu wkleić filament 1,75 (ok. 31 cm) = oś szwu; wyciągnięta rozpina pudełko' },
    { id: 'druk-zamek-3mf', co: 'Zamek we wzorze baterii-kostki: 8 plików 3MF (części w kolorach w jednym obiekcie, ścieżki białe)', plik: 'cad/druk/zamek/', info: 'filamenty F1 srebrno-złoty, F2 biały, F3 czerwony, F4 czarny — lista w cad/druk/zamek/LISTA.md (2026-12-13)' },
    { id: 'druk-doom', domyslnie: true, co: 'Figurka Dr Dooma ze schowkiem od spodu', plik: 'cad/doom_schowek.py', info: 'z Twojego modelu (lokalnie, nie w repo)' },
    { id: 'druk-scianka', co: 'Ścianki pudełka 300 × 100 × 6 (×6 + ukośna schowka)', plik: 'cad/stl/pudelko/scianka_300x100.stl', info: 'od 2026-12-16 blat (ścianki 2, 3, 4) z dwóch części — cad/segment_2cz.py → pudelko_wzor/segment_k_zewn_* (tacka z zawiasami) + segment_k_wewn_* (wierzch), wnęka 2,8 mm na elektronikę, 4 wkręty M2 × 8 stożkowe w krótkich końcach; ścianka 1 = sloty, 5 i 6 = schowek — pojedyncze. Wzór baterii-kostki (2026-12-12): cad/stl/pudelko_wzor/scianka_k_baza + _sciezki_zewn + _bialy_wewn — zewn. srebrno-złoty z białymi ścieżkami, wewn. biała warstwa ze srebrno-złotymi ścieżkami; wczytać razem jako 1 obiekt', czeka: 'test magnesów i zawiasu w ściance' },
    { id: 'druk-bat-komplet', co: 'Baterie — komplet 7 (RU PR SM GD DY HF BI) w kolorach', czeka: 'próba kostki + złącza pogo (zamówione): zmierzyć część z polami' },
    { id: 'druk-antena-komplet', co: 'Antena = śrubokręt w poprzek wieży: 5 jednakowych segmentów Ø12 × 25,5 (trójkątny czop i gniazdo — każdy jest kluczem), śruba, nakrętka z lejkiem, kołnierz, rura', plik: 'cad/stl/antena/', info: 'najpierw 2 segmenty + śruba na próbę (czop w gnieździe, gniazdo na trzpieniu, magnesy); połówki segmentów płasko i sklejone (magnesy Ø2,9 × 3,9 po 2 w kieszeni); rurę można kupić: aluminium / PVC 16 × 1,5, 85 mm; w blacie otwór Ø11,6 na 5 mm', czeka: 'wynik testu anteny' },
    { id: 'druk-beben', co: 'Bęben teleportu Ø90 z 4 kieszeniami (bateria, Kogut, Sowa, kapsuła; od 2026-12-14 koło-klucz jest w szufladce schowka z trybami), koło serwa z20, płyta dolna ze słupkami, płyta górna pod serwo', plik: 'cad/stl/beben/', info: 'koło serwa z20: SUKCES (autor 2026-12-19, gniazdo orczyka z luzem 0,20). wersja 2 (2026-12-13, cad/beben.py): bęben dnem do stołu, koło z20 i płyty płasko — bez podpór; serwo 270° (MG90S 270°) z boku przez koła z20 → z16, LED 5 mm, SS49E; kąty serwa w skrypcie' },
    { id: 'druk-totemy', domyslnie: true, co: 'Totemy Kogut (czerwony) i Sowa (biała), 50 mm', plik: 'cad/totemy.py', info: 'STL lokalnie: Mega Cloud/Bambu/68_Rebirth/totem_kogut.stl, totem_sowa.stl + totem_dekielek.stl ×2 (Ø30 × 1 mm, zakrywa magnes Ø9,9 × 2,9); Kogut od 2026-12-05 z pogrubionymi nogami i filarem' },
    { id: 'druk-schowek-niebo', co: 'Schowek pod niebem (segmenty 3+4): klapa 104 × 296, listwa zawiasu, 2 zaślepki, uchwyt serwa', plik: 'cad/stl/schowek_niebo/', info: 'autor 2026-12-18: segment 4 pod 60°, klapa z obrazem nieba (matowy wydruk do naklejenia), zawias = filament 1,75; zamek: SG90 + krótkie ramię orczyka ok. 10 mm, 2 sprężynki z długopisu; wszystko doklejane do segmentów 3 i 4; przewód serwa wnęką segmentu 3 (otwór Ø5 wywiercić)', czeka: 'obraz nieba na klapę' },
    { id: 'druk-tryby', co: 'Tryby pod pleksą schowka: 8 kół z planetami + Pluton (z11) + NOWA płyta z osiami (2 części + łącznik)', plik: 'cad/stl/tryby/', info: 'autor 2026-12-18: mniejszy schowek (ścianka 6 pod 60°, pleksa 148 × 300 × 3) — 4 koła z fazami Księżyca odpadają, dochodzi koło Pluton ♇ (z11, kolo_08_z11.stl); osie przestawione → do druku nowa płyta (plyta_lewa/prawa/lacznik) i jedno koło z11; numery plików kół się zmieniły (koła rozpoznawać po liczbie zębów); szufladka przesunięta o 4 mm (nowa kaseta i szufladka); 2026-12-12: moduł 3 (11–22 zęby), fazy 0,8 mm, w środkach symbole planet i fazy Księżyca (Jowisz, Saturn, Uran, Neptun pogrubione, z żebrami); koła można drukować już teraz — czeka tylko płyta; koła przodem (wzorem) na stół, piastą do góry, przeważnie miedziany filament (kilka mosiądz/brąz); płyta osiami do góry, na czarno; łącznik od tyłu 4 × M3; koło nr 0 wciskane na wałek 28BYJ-48, silnik 2 × M3', czeka: 'mocowanie płyty w pudle schowka' },
    { id: 'druk-tryby-proba', co: 'Tryby: próbne koła 7 i 9', domyslnie: true, info: 'wydrukowane 2026-12-12 — OK (przed zmianą środków na symbole planet)' },
    { id: 'druk-szufladka', co: 'Szufladka z kołem-kluczem w bocznej ściance schowka z trybami + kaseta z mocowaniem serwa SG90', plik: 'cad/stl/szufladka/', info: '2026-12-14 (cad/szufladka.py): szufladka do góry nogami (brzeg na stole), kaseta górą do stołu — bez podpór; 2 magnesy 6×3; otwór w ściance bocznej 34 × 9,8 mm; orczyk skrócić do 11 mm' },
    { id: 'druk-tryby-boki', co: 'Boczne trójkąty schowka z trybami: bok u0 (klejony), bok u300 (zdejmowany na 2 magnesy, otwór na szufladkę) + kostka z magnesami', plik: 'cad/stl/schowek_tryby/', czeka: 'druk', info: '2026-12-19 (cad/schowek_tryby_boki.py): rowek na pleksę 3,5 × 2 z wargą 0,8; pleksa 296,5 × 148 × 3 wysuwa się po zdjęciu boku u300; 4 magnesy 6×3; druk zewnętrzną stroną do stołu' },
    { id: 'druk-szkatulka', co: 'Szkatułka na 6 baterii (brązowa, „zagubiona w czasie”: deski ze słojami, żelazne okucia z nitami, logo z wizytówki, ruchome kółka zębate, fałszywa dziurka; baterie luzem, 2,5 mm luzu; 3 zdejmowane kółka z magnesem do suwaków klapki) + koło-klucz (od 2026-12-14 w szufladce schowka z trybami)', plik: 'cad/stl/szkatulka/', info: '2026-12-14 (cad/szkatulka.py): 137 × 78 × 44 mm; brązowe: korpus (dnem do stołu) i wieczko (wierzchem do góry); „żelazne” okucia osobno, płasko, nity do góry — przód, bok ×2, wieczko — wkleić w gniazda 0,6 mm; osie-nity kółek (żelazo, łbem do stołu); kółka ozdobne (mosiądz) na osie; 3 zdejmowane kółka z magnesem (od 2026-12-14 jak w totemach: kółko 4,0 + cienkie kółko 1,8 od spodu, oba wierzchem do stołu; magnes 9,9 × 2,9 od spodu, bez księżyca), drugi magnes pod każdym w wieczku od spodu, zakryty zaślepką Ø20 × 1,0 w gnieździe 1,1 — nie wystaje (6 magnesów, 3 zaślepki; bez wgłębienia na kartę); logo na wieczko: złote koło + podziałka i wskazówki w drugim kolorze (bez tła; od 2026-12-15 pogrubione, linie min. 1–1,8 mm) jako 1 obiekt, wkleić; płytka z podpowiedzią księżycową 90 × 60 (rysunkiem do stołu, 2 kolory jako 1 obiekt) — leży luzem na dnie pod bateriami, rysunkiem do dna; mechanizm: koło z piastą płasko, mostek, zaczep płytką do stołu (płytka i 4 × M2 jak dotąd) + szkatulka_nakretka (od 2026-12-19: pełna nakrętka 360° z luzem 0,25 zamiast wycinka gwintu — wycinek się odpychał; wisi na 2 sworzniach z filamentu 1,75 × 4,3 w szczelinach policzków zaczepu po bokach piasty, sworznie wklejone tylko w uszy nakrętki); klucz (od 2026-12-14): kolo_klucz 4,8 + kolo_klucz_logo (podziałka i wskazówki w drugim kolorze, bez tła; 1 obiekt, wierzchem do stołu), magnes 9,9 × 2,9 od spodu, pod spodem przyklejone cienkie koło kolo_klucz_dekiel 1,8 (zakrywa magnes), 2 kołki z filamentu 1,75 × 3; gniazda magnesów 3,2 (+0,1 po wydruku); zawias z luzem 0,5; fałszywa dziurka na wylot; drugi magnes 9,9 × 2,9 pod osią w dnie (przyciąga klucz logo do góry); oś zawiasu z filamentu 1,75; wkręty 2 × M3 × 8, 4 × M2 × 8' },
    { id: 'druk-klapka', co: 'Kaseta kapsuły z klapką (schowek z trybami)', info: 'wycofane 2026-12-13 — kapsuła przychodzi teleportem (bęben w wieży); pliki usunięte' },
    { id: 'druk-kapsula', co: 'Kapsuła z próbką + czytnik (analizator Fizyka)', plik: 'cad/stl/kapsula/', info: 'wersja 3 (2026-12-08): kapsuła Ø25,2 × 48,2, próbka z podstawą o 30% węższą (12 × 13 × 24) i nowy czytnik — drukować od nowa; znak na 3 polach, próbka luźno w środku; korpus i czytnik wczytać razem ze znakiem (drugi filament); próbka-stożek (magnes w podstawie zakryty dekielkiem 1 mm — probka_dekielek.stl, przykleić jak w Kogucie i Sowie) staje w czytniku tylko w jednym ułożeniu, magnes Ø6,9 × 2,2' },
    { id: 'druk-test-profil', co: 'Test profilu LED: 30 mm ściany 1 wieży z kanałem, wargami i grzbietem + kawałek profilu 14,4 × 8,2', plik: 'cad/stl/wieza/test_profilu_led.stl', domyslnie: true, info: 'SUKCES (autor 2026-12-19): szerokość kanału dobra. 2026-12-19: stojąco; profil wciskany od zewnątrz, dyfuzor równo z policzkami, tył opiera się o wargi' },
    { id: 'druk-test-usb', co: 'Test klucza zasilania (zaślepka USB z wtykiem pogo): dół ściany 4 z uchwytem + klucz', plik: 'cad/stl/wieza/test_klucza_usb.stl + klucz_zasilania_*', czeka: 'druk klucza v3', info: 'v3 2026-12-19: klucz dalej ciasny → węższy o 0,35 na stronę (ok. 0,5 luzu), trzyma tylko na magnesach. v1 (autor 2026-12-19): klucz wchodził bardzo ciasno, a złącze pogo wkładało się od zewnątrz → v2: klucz węższy o 0,1 na stronę + skośny rowek na paznokieć, złącze wkładane OD ŚRODKA wieży (uszy na półce 2 mm za czołem, klej); przedruk test_klucza_usb + klucz_zasilania_*' },
    { id: 'druk-wieza', co: 'Wieża w 3 pierścieniach: dolny 0–109, środkowy 109–186, górny 186–255 + dach; 9 segmentów, 9 ślizgów, złoty kielich anteny; pasek LED w profilu aluminiowym 14,4 × 8,2 (kupny) w listwie ściany 1', plik: 'cad/stl/wieza/', info: 'model 2026-12-13 (cad/wieza.py, cad/stl/wieza/LISTA.md): pierścienie stojąco, górny dachem do stołu; baza srebrno-złota + białe części razem jako 1 obiekt; łączenia M3 × 12 od spodu; najpierw test prowadnicy segmentu', czeka: 'wynik testu prowadnicy segmentu' },
    { id: 'druk-szesciokaty', co: '2 sześciokąty (zamek, podstawa wieży)', plik: 'cad/stl/pudelko_wzor/', info: 'przedni (zamek): korpus i pokrywa we wzorze baterii-kostki gotowe; tylny (pod wieżą) na razie tylko płyta robocza', czeka: 'model tylnego sześciokąta (zawias przy blacie, mocowanie wieży)' },
        { id: 'druk-kryptex', co: 'Kryptex Ø80 × 62 mm (5 pierścieni 1–20, kod 11 · 10 · 8 · 3 · 15) + klapka na 4 ścianach wieży, półka, dźwignia, popychacz', plik: 'cad/stl/kryptex/', info: 'wersja 2 (2026-12-13): biały: obudowa (kołnierzem do stołu), szuflada, 5 pierścieni; złote: 2 tarcze i liczby (pierścień_k_baza + pierścień_k_liczby razem jako 1 obiekt z 2 częściami, AMS); tarcze na klej. Klapka (ściany 7, 8, 9, 0; górną krawędzią do stołu, złote linie w drugim kolorze), półka ze słupkami (serwo SG90 pod kryptexem), dźwignia na orczyk, popychacz; przeguby i zawias na filamencie 1,75. Najpierw test_zawiasu_sciana6 + test_zawiasu_klapka. Magnes 6×3 od spodu tarczy dolnej nad słupkiem z czujnikiem Halla' },
    { id: 'druk-planety', co: 'Pierścień 5 planet + zodiak', czeka: 'model', info: 'propozycja 2026-12-13: na wierzchu przedniego sześciokąta (zamek z glifami jest pod spodem) — w modelu 3D' },
    { id: 'druk-sloty', co: 'Segment 1 ze slotami (12,6 mm, wgłębienie 84 × 280 × 8,6) + klapka z zamkiem: 3 suwaki z magnesami, pokrętło na środku, 2 rygle na długich bokach', plik: 'cad/stl/sloty/', czeka: 'otwory na wtyki pogo i diody w segmencie (z mapą pinów); podpowiedzi Fibonacciego na spodzie klapki; 3 małe kółka zębate z magnesami na zewnątrz szkatułki, zdejmowane (autor 2026-12-13) — do zaprojektowania', info: '2026-12-13 (cad/klapka_slotow.py): segment1_sloty (ścianka z nadstawką 6,6 mm); klapka: obudowa (dnem do stołu), rygiel_n (płyta z bramkami pod kombinację sierp · garbaty przed pełnią · pierwsza kwadra, rygiel w lewym boku) i rygiel_s (rygiel w prawym; płasko), tarcza i pokrętło (wierzchem do stołu, wałek D wkleić w tarczę), suwak ×3 (wierzchem do stołu, magnes Ø9,9 × 2,9 wkleić), wierzch + wierzch_znaki (wierzchem do stołu, 2 kolory jako 1 obiekt; fazy i strzałka obrotu). Składanie: płyty rygli w obudowę (rygle w okienka), tarcza czopami w jarzma, suwaki kołkami w kanały, wierzch na 4 wkręty M2 × 8, pokrętło przez otwór w tarczę. Zamknięcie: suwaki na dobrych fazach, pokrętło 60° w lewo, suwaki rozsunąć.' },
    { id: 'druk-rdzen', co: 'Szkatułka rdzenia na przednim sześciokącie: korpus, bębenek z kołem, koło serwa, płyta LED, klosz PETG', plik: 'cad/stl/rdzen/', czeka: 'druk', info: 'model 2026-12-19 (cad/rdzen_szkatulka.py): sześciokąt bok 62, wys. 25 mm (w zamkniętym pudełku nad nim leży wieża; większy zahaczyłby o oba schowki), środek 29 mm od środka zamka w stronę wierzchołka naprzeciw zawleczki; korpus 17,3 + klosz ok. 8 mm (narożniki ścięte 3 mm); fiolka Ø10 × 36 w bębenku, SG90 na boku obok bębenka, 2 koła 1 : 1; schowana rynna patrzy do środka, obrót 180° → fiolka w oknie' },
    { id: 'druk-fale', co: 'Most w czasie (krok 8, zamiast fuzji): 4 tabliczki fal światła 30 × 30 × 4 mm (narożniki ścięte 3 mm — autor 2026-12-18) z nitkami (czerwona 1, żółta 2, zielona 5, fioletowa 10 grzbietów) + przezroczysta soczewka 38 × 22; wzór dwustronny (autor 2026-12-19: fala i nitki na licu i na spodzie)', czeka: 'druk', info: 'gotowe (2026-12-18, dwustronne 2026-12-19): cad/fale.py → cad/stl/fale/fala_<n>_<kolor>_tlo + _fala, dwa kolory (tło + fala wtopiona 0,6), licem do stołu; soczewka.stl — przezroczysty PETG, płaską stroną do stołu, 100 % wypełnienia; od 2026-12-13: wszystkie w jednym kształcie, różnią się tylko ikoną fali; bez mostu i gniazd na stole — gracze przekładają je obok stołu, przejście na telefonach; leżą w slotach w blacie pod przykręconą wieżą (autor 2026-12-13) — sloty do modelu tylnego sześciokąta / blatu' },
    { id: 'druk-tabliczki', co: '9 segmentów wieży 1–9 (gwiazdozbiory; w AR Astronoma znaki planet od Słońca)', plik: 'docs/ar/gwiazdozbiory/', info: 'segment-1…9.svg = 37 × 40 mm (naklejka albo druk); arkusz.svg dla mistrza gry; AR: wieza.html', czeka: 'model wieży' },
    { id: 'druk-labirynt', co: 'Labirynt (bez cylindra — anulowany 2026-12-05)', czeka: 'wzór labiryntu' },
  ] },
  { id: 'test', nazwa: 'Testy', opis: 'gra, AR i dopasowanie części', lista: [
    { id: 'test-ar-wieza', co: 'AR Astronoma: wydrukować segment 37 × 40 mm i sprawdzić wieza.html?pokaz=1 na telefonie (z jakiej odległości łapie, czy znak trzyma się segmentu)', czeka: 'wydruk segmentów' },
    { id: 'test-ar-tkanina', co: 'AR tkaniny na próbie A4: każda karta zapala kryształ', plik: 'tkanina.html?pokaz=1&diag', info: 'telefon ok. 70 cm nad kartą (na próbie A4 ok. 27 cm); w rogu widać, co rozpoznał' },
    { id: 'test-ar-list', co: 'AR listu, zdjęcia, dyplomu i listu z książkami na wydrukach', plik: 'ar.html', info: 'z monitora rozpoznaje słabo — sprawdzać na papierze' },
    { id: 'test-analiza', domyslnie: true, co: 'Analizator materii na telefonie Fizyka (pionowo, wynik z atomami)', plik: 'analiza.html?pokaz=1' },
    { id: 'test-demo', co: 'Przejście całej gry w trybie demo (telefony)', plik: 'index.html?demo=1' },
    { id: 'test-zegar', co: 'Zegar gry: start po kurierce, stop po finale', info: 'panel → ▶ Kurierka albo ⏱ Zegar od teraz' },
    { id: 'test-dzwieki', co: 'Transmisje i nagrania na telefonach (głośność, kolejność)' },
    { id: 'test-magnesy', co: 'Który luz gniazda trzyma magnes', czeka: 'wydruk testu magnesów' },
    { id: 'test-stopa', co: 'Totem „wskakuje” na pole', czeka: 'wydruk testu stopy' },
    { id: 'test-sowa-kulka', co: 'Sowa z magnesem Ø9,9 × 2,9 ciągnie kulkę labiryntu przez ok. 2 mm', czeka: 'wydruk Sowy + próbka pokrywy' },
    { id: 'test-os-szwu', co: 'Oś szwu: filament 31 cm wysuwa się z knykci (2 testy zawiasu w linii) i ścianki opadają', czeka: 'drugi wydruk testu zawiasu', info: 'filament wyprostowany albo pręt mosiężny Ø2' },
    { id: 'test-sruba', co: 'Śruba wieży wykręca się kluczem trójkątnym', domyslnie: true, info: 'OK (2026-12-03/04)' },
    { id: 'test-antena', co: 'Antena B: magnesy Ø2,9 wchodzą w kieszenie i trzymają, klucz wchodzi', czeka: 'wydruk anteny B' },
    { id: 'test-tabliczka', co: 'Segment z garbem: mikroprzełącznik z rolką klika przy podniesieniu, segment nie opada (rolka na dolnym zboczu garbu trzyma go w górze)', plik: 'cad/stl/wieza/test_prowadnicy.stl', info: 'wycinek ściany 4 + segment.stl + slizg_P.stl (szyjka w kieszeń ślizgu na klej); mikroprzełącznik na podkładce na klej na gorąco — przesunąć tak, żeby garb go wciskał' },
    { id: 'test-bateria', co: 'Bateria: zakrętka trzyma, przewody z węzłem, LED prześwieca', czeka: 'wydruk baterii + LED' },
    { id: 'test-korba', co: 'Korba wchodzi w gniazdo D i trzyma na magnesie', czeka: 'gniazdo w wieży' },
    { id: 'test-gra', co: 'Gra testowa z ludźmi (stoper)', czeka: 'komplet rekwizytów' },
  ] },
  { id: 'el', nazwa: 'Elementy elektryczne', opis: 'zaznacz, co już masz', lista: [
    { id: 'el-esp-wieza', co: 'ESP32-S3 DevKit — wieża', domyslnie: true },
    { id: 'el-esp-schowek', co: 'ESP32-S3 DevKit — schowek z trybami (sloty baterii na segmencie 1, diody, silnik trybów)' },
    { id: 'el-plytka-slotow', co: 'Płytka slotów pod dnem segmentu 1 (ok. 70 × 272 mm, elementy SMD) + taśma 17 żył ze złączem IDC przez zawias 1|5', czeka: 'decyzja: płytka zamawiana czy uniwersalna', info: 'propozycja 2026-12-13: gniazda pogo i diody WS2812B wlutowane w płytkę, rezystory 10 kΩ i kondensator na niej; pod dnem są tylko 4 mm — w modelu 3D tryb RTG' },
    { id: 'el-18650', co: 'Ogniwa 18650 × 2 (np. MJ1) + koszyk równoległy' },
    { id: 'el-ip5328', co: 'Moduł powerbank 5 V min. 3 A z USB-C (IP5328P)' },
    { id: 'el-usbc', co: 'Gniazdo USB-C (wklejane za płytką w ścianie 4) + klucz zasilania-zaślepka USB (złącze pogo 2-pin)', plik: 'cad/stl/wieza/klucz_zasilania_*.stl', info: 'od 2026-12-16 zamiast włącznika: klucz zlicowany ze ścianą (białe ścieżki przechodzą przez lico) zwiera 2 piny = włącza 5 V; pogo znosi szczyty 2–3 A? jeśli nie — klucz steruje tranzystorem' },
    { id: 'el-mcp', co: 'Ekspander MCP23017 × 1 (+1 zapas) — wieża', info: 'segmenty i inne wejścia cyfrowe (korba na KY-040 prosto do ESP32-S3); ta sama szyna I²C idzie przez zawias wieży do modułów w blacie (2 × ADS1115, PCA9685); schowek bez ekspandera; np. KAmod I2C-IOexp16, zasilać 3,3 V, adres 0x20' },
    { id: 'el-ads', co: 'Przetwornik ADS1115 (moduł I²C, 4 wejścia analogowe) × 1 (+1 zapas) — blat', info: 'od 2026-12-14 zamiast multipleksera CD74HC4067; od 2026-12-15 (bez 4 fragmentów rdzenia) jeden: 3 czujniki SS49E w blacie (Słońce, Księżyc, czytnik) przez I²C — przez zawias wieży tylko 6 żył (5 V, 3,3 V z ESP, GND, SDA, SCL, dane); adres 0x49 (ADDR do VDD); 3 SS49E wieży prosto do ADC1 ESP32-S3' },
    { id: 'el-ky040', co: 'Enkoder KY-040 (EC11 na płytce) × 1 — oś korby w wieży (autor ma)', info: 'od 2026-12-13 zamiast AS5600: kliki wbudowane, kierunek obrotu, tryby w schowku idą za korbą; CLK/DT do ESP32-S3, zasilanie 3,3 V; sprzęgło i mostek: cad/korba_enkoder.py' },
    { id: 'el-serwa', co: 'Mikroserwa SG90 / MG90S × 8 (w tym 1 × 270° do bębna teleportu)' },
    { id: 'el-28byj', co: 'Silnik krokowy 28BYJ-48 + sterownik ULN2003 — schowek z trybami', info: 'tryby za pleksą kręcą się za korbą (KY-040 w wieży → ESP-NOW → ESP schowka); po zagadce „Zegary, które kłamią” kręcą się same: wolno i skokowo — co 1 s skok o mały kąt, jak wskazówka sekundowa (autor 2026-12-14; tempo do dobrania na żywo)' },
    { id: 'el-dfplayer', co: 'DFPlayer Mini + microSD + głośnik 3 W' },
    { id: 'el-hall', co: 'Czujniki Halla SS49E × ok. 15 (9 + zapas) — jeden rodzaj wszędzie', info: 'decyzja 2026-12-09: bęben, antena, wieża podniesiona, kryptex, planety, zawleczka, Słońce, Księżyc, czytnik kapsuły; A3144 tylko do prób' },
    { id: 'el-kontaktron', co: 'Mini mikroprzełączniki z rolką × 9 (+1) — segmenty wieży', info: 'ten jak na Twoim zdjęciu (12,8 × 5,8 mm)' },
    { id: 'el-ws-tasma', co: 'Taśma WS2812B 60 LED/m, 5 V — 2 m' },
    { id: 'el-ws-ring', co: 'Pierścień WS2812B 16 LED (rdzeń)' },
    { id: 'el-ws-slot', co: 'Diody WS2812B przy slotach baterii — 7 (+2) + kondensator 470–1000 µF + rezystor 330 Ω', info: 'schowek: jeden łańcuch na jednej nóżce ESP' },
    { id: 'el-cob', co: 'Pierścień LED WS2812B 12 diod × 2 — wokół pól totemów (Słońce, Księżyc), w blacie', domyslnie: true, info: 'autor 2026-12-16 kupił (zamiast COB): w łańcuchu danych blatu za rdzeniem (16–27 Słońce, 28–39 Księżyc); 5 V, do ok. 0,7 A na pierścień przy pełnej bieli — w grze jasność ograniczona; zmierzyć średnice' },
    { id: 'el-bat-led', co: 'Do baterii: LED biała 5 mm + rezystor 22 Ω (autor ma 22 i 47; 33 Ω niepotrzebny) + 1N4148 — po 7', info: '2026-12-11: białe LED kupione (zamiast RGB), 1N4148 są; kolor daje półprzezroczysty wkład' },
    { id: 'el-rezystory', co: 'Rezystory do rozpoznawania baterii: RU 1 k, PR 3,3 k, DY 4,7 k, HF 10 k, BI 20 k, SM 6,8 k, GD 2,2 k + 7 × 10 k do 3V3 (po jednym na miejsce)', domyslnie: true, info: '2026-12-19: autor ma zestaw 600 szt. 1/4 W 1 % (10 Ω–1 MΩ) — nie ma 15 k, 22 k ani 33 k, więc BI 20 k, SM 6,8 k, GD 2,2 k (każda bateria jednym rezystorem; najbliższe napięcia różnią się o 0,19 V przy oknie ±0,09 V)' },
    { id: 'el-kostki', co: 'Magnetyczne złącza pogo 2-pin z uszami — 7 do baterii + 7 do planszy', info: 'decyzja 2026-12-04 zamiast kostek / Wago; zamówione — po przyjściu zmierzyć' },
    { id: 'el-przewody', co: 'Przewód 0,5 mm² czerwony / czarny + tulejki 0,5 mm²' },
    { id: 'el-silikon', co: 'Przewód silikonowy 0,25 mm², taśma płaska, JST, termokurczki' },
  ] },
  { id: 'tel', nazwa: 'Testy elektryczne', opis: 'na stole, przed montażem', lista: [
    { id: 'tel-bat-led', co: 'Test baterii na przewodach (ESP32-S3): LED biała + 22 Ω, rozpoznawanie po Rx + 1N4148, płomień, kolejność BI HF DY PR RU, awaria → GD', plik: 'esp32/test_baterie/test_baterie.ino', info: 'schemat, rezystory i program: karta „TEST BATERII” na tej stronie; jeden przewód wchodzi, jeden wychodzi' },
    { id: 'tel-adc', co: 'ESP32-S3: odczyt 10 rezystorów przez dzielnik 10 k (ADC1) — czy wartości się nie mylą', czeka: 'drugie ESP32-S3' },
    { id: 'tel-hall', co: 'SS49E + magnes 6×3 przez 2 mm PLA: o ile napięcie odchodzi od 1,65 V (oba bieguny) — ustalić próg' },
    { id: 'tel-hall-lin', co: 'SS49E: rozpoznaje N / S magnesu Ø9,9 × 2,9 (spód totemu) przez 1 mm blatu' },
    { id: 'tel-kaps', co: 'SS49E pod gniazdem czytnika: próbka z magnesem Ø6,9 × 2,2 w podstawie, zawsze ten sam biegun (wyliczone ok. 57 mT); sprawdzić znak odczytu i próg', czeka: 'wydruk kapsuły' },
    { id: 'tel-cob', co: 'Pierścienie totemów WS2812B: ciepły i zimny kolor, płynne rozjaśnianie (łańcuch rdzeń → Słońce → Księżyc)', info: 'test „Totemy” w testerze zagadek' },
    { id: 'tel-df', co: 'DFPlayer: gong i głośność w zamkniętym pudełku', czeka: 'DFPlayer + głośnik' },
    { id: 'tel-ws', co: 'WS2812B z limitem prądu (np. 1,5 A) — kolory paska dzień / noc' },
    { id: 'tel-ws-slot', co: 'Diody slotów: przyłożona bateria zapala swoją diodę, reaktor = wszystkie mrugają', info: 'sekwencje i kolory do dogrania; sprawdzić sygnał 3,3 V na pierwszej diodzie' },
    { id: 'tel-serwo', co: 'Serwo otwiera panel wieży (siła, ruch)', czeka: 'panel wieży' },
    { id: 'tel-kaps-klapka', co: 'Klapka kapsuły w schowku z trybami', info: 'wycofane 2026-12-13 — kapsuła w 4. kieszeni bębna teleportu' },
    { id: 'tel-ky040', co: 'KY-040 na osi korby: kliki i kierunek, obroty w prawo i w lewo → zegary/korbka', czeka: 'druk sprzęgła i mostka (cad/korba_enkoder.py)' },
    { id: 'tel-i2c', co: 'MCP23017 (I²C) + KY-040 (przerwania) razem w programie wieży', czeka: 'części' },
    { id: 'tel-mux', co: 'ADS1115 na I²C przez ok. 0,5 m przewodu (przez zawias wieży, 100 kHz, podciąganie 4,7 kΩ przy ESP): odczyt 3 SS49E razem z MCP23017', czeka: 'części' },
    { id: 'tel-zasilanie', co: 'Zasilanie: 5 V pod obciążeniem 2–3 A (LED + serwa) i 2 h pracy na 18650', czeka: 'IP5328P + ogniwa' },
  ] },
];

// widok: zakładki działów, filtr „można teraz / czeka / zrobione”, pasek postępu działu
(function () {
  const KLUCZ = 'rebirth-rozpiska', el = document.getElementById('rozpiska');
  if (!el) return;
  let stan = {}; try { stan = JSON.parse(localStorage.getItem(KLUCZ) || '{}'); } catch (e) {}
  const zrobione = p => p.id in stan ? !!stan[p.id] : !!p.domyslnie;
  const e = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  let dzial = ROZPISKA[0].id, filtr = 'wszystko';
  const link = p => !p.plik ? '' : /\.(html)(\?|$)/.test(p.plik) ? '<a href="' + e(p.plik) + '" target="_blank">' + e(p.plik) + '</a>'
    : '<a href="https://github.com/guldorf/rebirth/' + (p.plik.endsWith('/') ? 'tree' : 'blob') + '/main/' + e(p.plik) + '" target="_blank">' + e(p.plik) + '</a>';
  function rysuj() {
    const d = ROZPISKA.find(x => x.id === dzial);
    const tabs = ROZPISKA.map(x => { const n = x.lista.filter(zrobione).length;
      return '<button class="rz-tab' + (x.id === dzial ? ' on' : '') + '" data-d="' + x.id + '">' + e(x.nazwa) + ' <span>' + n + '/' + x.lista.length + '</span></button>'; }).join('');
    const ile = f => d.lista.filter(f).length;
    const F = { wszystko: () => true, teraz: p => !p.czeka && !zrobione(p), czeka: p => p.czeka && !zrobione(p), zrobione };
    const filtry = [['wszystko', 'wszystko'], ['teraz', 'można teraz'], ['czeka', 'czeka'], ['zrobione', d.id === 'el' ? 'mam' : 'zrobione']]
      .map(([k, n]) => '<button class="rz-f' + (k === filtr ? ' on' : '') + '" data-f="' + k + '">' + n + ' (' + ile(F[k]) + ')</button>').join('');
    const proc = Math.round(100 * ile(zrobione) / d.lista.length);
    const lista = d.lista.filter(F[filtr]).map(p => '<label class="rz-i' + (zrobione(p) ? ' ok' : '') + '"><input type="checkbox" data-id="' + p.id + '"' + (zrobione(p) ? ' checked' : '') + '>'
      + '<span class="rz-t"><span class="rz-co">' + e(p.co) + '</span>'
      + (zrobione(p) ? '' : p.czeka ? '<span class="rz-st cz">czeka: ' + e(p.czeka) + '</span>' : '<span class="rz-st tr">można teraz</span>')
      + (p.info ? '<span class="rz-in">' + e(p.info) + '</span>' : '') + (p.plik ? '<span class="rz-in">' + link(p) + '</span>' : '') + '</span></label>').join('')
      || '<p class="muted" style="font-size:13px">Nic w tym widoku.</p>';
    el.innerHTML = '<div class="rz-tabs">' + tabs + '</div><div class="muted" style="font-size:12px;margin:6px 2px">' + e(d.opis) + '</div>'
      + '<div class="rz-bar"><i style="width:' + proc + '%"></i></div><div class="rz-fs">' + filtry + '</div><div class="rz-l">' + lista + '</div>';
  }
  el.addEventListener('click', ev => {
    const t = ev.target.closest('button'); if (!t) return;
    if (t.dataset.d) { dzial = t.dataset.d; filtr = 'wszystko'; } else if (t.dataset.f) filtr = t.dataset.f;
    rysuj();
  });
  el.addEventListener('change', ev => {
    const id = ev.target.dataset.id; if (!id) return;
    stan[id] = ev.target.checked; try { localStorage.setItem(KLUCZ, JSON.stringify(stan)); } catch (x) {}
    rysuj();
  });
  rysuj();
})();
