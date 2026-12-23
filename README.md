# REBIRTH

Pudełko-łamigłówka (stołowy escape room) dla 4 graczy; imiona wpisuje mistrz gry w panelu.

- `docs/index.html` — strona gracza na telefonie: wybór osoby, logowanie (układanka, lobby z 4 kołami), Sejf czasu, Atlas nieba
- `docs/panel.html` — panel prowadzącego (zdalny podgląd: gracze, pudełko, etapy, sejf, dziennik, podpowiedzi)
- `docs/make.html` — **Make Rebirth** (guzik w panelu): plan gry w obrazkach + „Do dogrania”; opisy kroków i otwarte sprawy czyta na żywo z `ZAGADKI.md` na GitHubie (tabela „Kolejność gry” i sekcja „Otwarte”)
- `docs/common.js` — konfiguracja Firebase, synchronizacja, logika sejfu, dźwięki
- `database.rules.json` — reguły Realtime Database

Strona: https://guldorf.github.io/rebirth/ · panel: https://guldorf.github.io/rebirth/panel.html

Baza: Firebase projekt `rebirth-dd1de` (Realtime Database, Belgia). Tryb demo bez bazy: `?demo=1` w adresie
(tylko karty jednej przeglądarki). Panel testowy (4 telefony + panel): `test.html`. Panel i test wymagają logowania.

## Baza (Firebase Realtime Database) — `games/{gra}/`

| Ścieżka | Kto pisze | Co |
|---|---|---|
| `players/{osoba}` `{online, seen}` | telefony | obecność |
| `meta/startedAt`, `meta/allJoined` | telefony | start gry, wszyscy zalogowani |
| `meta/names`, `meta/count` | panel | imiona, liczba graczy (3 lub 4; przy 3 grają Gracz 1–3) |
| `meta/talentMain`, `meta/talentOwner` | panel | talent wybrany dla gracza; pełny przydział talent → gracz (przy 3 graczach czwarty talent losowo); mechanizm sejfu widzi Logik |
| `meta/awakened/{rola}/{talent}` | telefony | kiedy talent gracza się obudził |
| `safe/off[6]`, `safe/dials/{0..5}` | telefony | ustawienie startowe kół i pozycje tarcz |
| `zegary` `{t, x, y}` | telefon | krok 8: prawdziwa godzina (minuty 0–719), zegary spieszą się o x, 2x, x+y |
| `puzzles/{krok}` `{status, t}` | pudełko / telefony / panel | `solved`; 17 kroków (`STEPS` w common.js), krok odblokowuje się po poprzednim; pierwszy krok, logowanie, zalicza zalogowanie wszystkich |
| `events/{id}` `{t, who, text}` | wszyscy | dziennik |
| `hints/{osoba lub all}` `{text, t}` | panel | podpowiedź na telefon |
| `box` `{seen, battery, towerUp}` | pudełko (ESP32) | stan pudełka; `towerUp` = kiedy postawiono wieżę (pasek LED: szybko w górę i gaśnie z góry, potem czeka na logowanie) |
| `cmd/drawer` | telefony | znacznik czasu: ESP32 otwiera schowek |

## AR — spalony list (prototyp)

- Strona: `docs/ar-list.html` → https://guldorf.github.io/rebirth/ar-list.html
- Gracz kieruje aparat telefonu na wydrukowany list. Złote cząsteczki zlatują się i odbudowują TYLKO spaloną część (od brzegu na zewnątrz); oryginał na papierze zostaje widoczny. W odbudowanej części: słowo-klucz (CHRONOS) i podpis z 2059 — treść listu do zmiany.
- Podgląd klatki do testów: `ar-list.html?klatka=1.5` (efekt zatrzymany w danej sekundzie).
- Śledzenie obrazu: MindAR 1.2.5 + three.js (z CDN), znacznik `docs/ar/list.mind`.
- Strona działa tylko z ekranu gry (`?r=` = gracz): list odczyta tylko Odtwórca przeszłości i dopiero w kroku 4; u innych „kartka milczy”. Tryb pokazowy bez blokad: `ar-list.html?pokaz=1` (tam też „Podgląd bez aparatu”).
- Druk: `docs/ar/list.png` (1200×840), np. szerokość 18–20 cm, matowy papier. Wyciąć po czarnej linii spalenia (wolno lekko przypalić brzeg, środka nie).
- Zmiana treści: `ar/list_tekst.txt` → `powershell -ExecutionPolicy Bypass -File ar\generuj_list.ps1` → ponownie skompilować `list.mind` (MindAR Compiler, np. https://hiukim.github.io/mind-ar-js-doc/tools/compile z pliku `list.png`).

## AR — wyblakłe zdjęcie (krok 9, akt II; w figurce korba)

- Wspólna strona AR: `docs/ar.html?co=list` (list) i `docs/ar.html?co=zdjecie` (zdjęcie); `ar-list.html` przekierowuje na `ar.html?co=list`.
- Zdjęcie: `docs/ar/zdjecie.png` (pokój, bardzo wyblakłe, do druku), `zdjecie-pelne.png` (po odtworzeniu: przerysowane jak rysunek, figurka Dr Dooma zakreślona), `zdjecie.json` (miejsce figurki). Generator: `rekwizyty/generuj_zdjecie.py` (oryginał `rekwizyty/zdjecie_zrodlo_PRYWATNY.jpg` tylko lokalnie; zdjęcia w ramkach rozmyte). Znacznik: `zdjecie.mind`, a bez niego telefon raz uczy się odbitki (IndexedDB) — tak samo działa każdy `ar.html?co=…`.
- Złote cząsteczki odsłaniają rysunek całego kadru, potem pulsujący pierścień wskazuje figurkę (w środku schowek na gwint).
- Pokaz bez blokad: `ar.html?co=zdjecie&pokaz=1` („Podgląd bez aparatu”). Stary generator ilustracji zastępczej: `ar/generuj_zdjecie.ps1` (nieużywany).

## Transmisje z przyszłości
- `docs/transmisje.js`: krótkie wiadomości z 2059 — po zalogowaniu i po każdym rozwiązanym kroku. Każda trafia na **jeden telefon, po kolei** (Gracz 1, 2, 3…; pomija offline): najpierw ekran „Nowa transmisja”, ktoś naciska „Odtwórz”, cała rodzina ogląda; na końcu „Odtwórz jeszcze raz”. Pozostałe telefony widzą, przy kim się zebrać. Następna czeka, aż poprzednia zostanie zamknięta. Przycisk „Transmisje” = archiwum. Stan: `trans/{krok}` = {by, t, done}.
- Filmik zamiast tekstu: wpisz `video: 'filmy/<krok>.mp4'` przy danej transmisji i wrzuć plik do `docs/filmy/`.
- `{NAUKOWIEC}` i `{ODKRYWCA}` w ostatniej transmisji = osoby wybrane w panelu (PRZED STARTEM → Fabuła, `meta/story`).

## Lektor transmisji
- Nagrania: `docs/audio/<krok>.wav` (8 kHz, „radio”: pasmo, szum, trzaski, świsty, zaniki). Grają razem z pisanym tekstem; tempo tekstu dopasowuje się do nagrania.
- Zmiana tekstu → `node lektor/eksport.js` → `powershell -ExecutionPolicy Bypass -File lektor\tts.ps1` (głos Windows „Adam”, pl-PL) → `node lektor/radio.js`.
- Ostatnia transmisja nie ma nagrania (zawiera imię z panelu).

## Rok gry
- `DRUK.rokZarazy` w `docs/common.js` = rok zarazy na wydrukowanym dyplomie (2036 dla gry w 2026). Panel ostrzega, gdy gracie w innym roku; nowy dyplom: `rekwizyty/generuj_dyplom.ps1 -RokZarazy <rok gry + 10>` + nowy znacznik `dyplom.mind`.

## Start gry, finał, atlas
- **Kurierka** (początek): panel → PRZED STARTEM → „▶ Kurierka” odtwarza `docs/audio/kurier.wav` na urządzeniu mistrza gry. Nagranie: `lektor/kurier.txt` → `powershell -ExecutionPolicy Bypass -File lektor\kurier.ps1` (głos Windows „Paulina”; kurierka dzwoni z Chronos Ekspres, numer 205 920 360 = hasło Wi-Fi) albo własne nagranie pod tą nazwą. Na start mistrz gry wysyła `docs/audio/kurier.m4a` przez WhatsApp do jednego z graczy (link „nagranie do WhatsAppa” w panelu); `kurier.ps1` robi oba pliki (wav i m4a).
- **Epilog-żart**: 3 minuty po zamknięciu ostatniej transmisji Gracz 1 dostaje jeszcze jedną (`epilog` w `transmisje.js`), z nazwiskiem z panelu (Fabuła → przyjaciel rodziny, w celowniku; `meta/story/przyjaciel`, w repo go nie ma). Stan: `trans/reaktor/doneAt`, `trans/epilog`.
- **Finał** (autor 2026-12-23): rdzeń otwarty → przycisk „Mamy fiolkę” zapisuje `final/fiolka` (później może to robić też ESP) → `finalCisza()` w `index.html`: 5 s ciemności i ciszy, 8 uderzeń serca (`Snd.serce`), potem ostatnia transmisja (`reaktor.czeka` w `transmisje.js`).
- **Podziękowania z 2059** (`podz_logik`, `podz_odtworca`, `podz_konstruktor`, `podz_astronom`): po zamknięciu epilogu, jedno po drugim, każde na telefonie osoby z danym talentem. Imię i czas gry są tylko na ekranie, nagranie (`audio/21…24_podz_*.wav`) jest bez nich. W piaskownicy i na teście epilog przychodzi po 8 s zamiast 3 min.
- **Planety na mapie nieba** (`docs/niebo.html`, krok `planety`): AR na `docs/ar/niebo.png` (znacznik `niebo.mind`, druk `niebo_A3.pdf` / `niebo_A4.pdf`). Tylko Astronom i dopiero po `atlas/nfc`; położenia w `niebo/{0…4}`, komplet zalicza `puzzles/planety`. Próba: `niebo.html?pokaz=1` (+ `&podglad=1` bez aparatu). Nowy obraz: `rekwizyty/generuj_niebo.py a 12` → `rekwizyty/niebo_pdf.py` → `node rekwizyty/generuj_znacznik.js`.
- **Atlas nieba 2036** (`docs/atlas.html`): tylko dla Astronoma (przycisk w grze, gdy talent się obudzi); dowolny dzień 2036 → znak zodiaku każdej z 5 planet (widok z Ziemi, ok. 22:00). Pozycje liczone w przeglądarce (algorytm P. Schlytera, dokładność kilku minut kątowych). Podgląd bez blokad: `atlas.html?pokaz=1`.

## Sieć maszyny i dyplom do druku
- **Sieć maszyny = prawdziwe Wi-Fi**: hotspot z komórki mistrza gry, nazwa `Chronos_Ekspres`, hasło = numer z wizytówki kurierki (`WIFI` w `docs/common.js`). Udawana lista sieci w stronie gry (ekran `s-wifi`) jest wyłączona: `WIFI.wStronie: false`; `true` włącza ją z powrotem (wtedy po QR najpierw lista sieci, potem wybór osoby i układanka).
- **Dyplom do druku**: `rekwizyty/dyplom_caly_A5_do_druku.pdf` — **cały** (bez rozdarcia, róg przypala się samemu), A5 poziomo 210 × 148 mm, 339 dpi, miejsca na oba podpisy (Przewodniczący i Sekretarz) puste — podpisy ręcznie. Robi go `generuj_dyplom.ps1 -DoDruku -OutDir rekwizyty`. Drukować w skali 100 %. Po przypaleniu najlepiej zeskanować dyplom i zrobić z niego nowy znacznik `dyplom.mind` (rozdarcie w AR jest z wersji cyfrowej).

## Zegary z korbką i piaskownica
- **Zegary, które kłamią** (`index.html`): gracze A–C (trzej pierwsi) widzą tarcze spieszące się o 2x / 5x / 4x i wpisują prawdziwą godzinę; korbkę (AR) ma czwarty gracz, przy 3 graczach gracz A. Stałe w `ZEGARY` (`common.js`).
- **Zegar w AR** (`docs/zegar.html`): MindAR + wskazówki na tarczy. Korba jest fizyczna (bok wieży): wieża zapisuje jej pozycję w `zegary/korbka` (minuty, 1 obrót = 1 h), a wskazówki w AR płynnie za nią idą. Korba: enkoder KY-040 / EC11 (od 2026-12-13; wcześniej AS5600, a jeszcze wcześniej krzywka z mikrostykiem): kliki i kierunek, tryby w schowku idą za korbą; stuk i szum mechanizmu z głośnika wieży, telefon w grze tylko wibruje. Korbka na ekranie to symulacja korby: `?pokaz=1`, gry `piaskownica`/`test`, `?sym=1`. Znacznik: `ar/zegar.mind`, a jeśli go nie ma — telefon sam uczy się obrazu `ar/zegar.png`. **Docelowa tarcza (2026-12-23)**: `rekwizyty/generuj_tarcze.js` (mechanizm z `zegar.html` bez wskazówek) + `rekwizyty/tarcza_pdf.py` → `docs/ar/zegar.png`, `zegar.mind`, `zegar.pdf` (2 × 120 mm na A4); po zmianie rysunku mechanizmu wygenerować od nowa.
- Baza: `zegary` `{t, x, logo, korbka, logoAt, ok/{rola}}` — wieża ma pokazywać na drugim zegarze `korbka + x`.
- **Piaskownica** — zakładka w Make Rebirth (`docs/make.html#piaskownica`; do 2026-12-23 w panelu mistrza gry): **„Uruchom zagadkę”** — wybierasz zagadkę i otwiera się panel testowy (4 telefony + mistrz gry) na osobnej grze `piaskownica`, od razu na tej zagadce: wszyscy zalogowani, wcześniejsze kroki zaliczone, ich transmisje i wycinki pominięte, sejf ustawiony (`test.html?g=piaskownica&skok=<klucz>`; w panelu testowym to samo daje „Skocz do zagadki”). W grach testowych (`test`, `piaskownica`, telefony w panelu testowym) każdą transmisję można przerwać przyciskiem **„Pomiń ⏭”**. Do tego zegar z korbką, soczewki AR (list, zdjęcie, dyplom) i Atlas w trybie pokazowym.
- **Wizytówka**: wskazówki na logo = godzina z zagadki z zegarami (`LOGO_H`, `LOGO_M` w `generuj_wizytowke.js`, teraz 3:35, jak `ZEGARY.logo`). PDF: Edge `--headless --print-to-pdf` z `wizytowka.html`.
- Dyplom z pełnym imieniem i nazwiskiem do druku: tylko lokalnie (`rekwizyty/*PRYWATNY*` w `.gitignore`), robiony `generuj_dyplom.ps1 -DoDruku -Imie … -Nazwisko …`.

## Finał z awarią
- Krok `zaplon` (Zapłon reaktora, Logik): hasło `IKCELUG`, warunki rozdzielone między telefony, kod 96 / 34 (`ZAPLON` w `common.js`, `zaplonHTML()` w `index.html`). Po nim reaktor rusza (`powerUp(3.4)`) i po 3 s telefony mrugają i gasną (`blackout()`, `Snd.powerDown()`), przychodzi transmisja awaryjna (`zaplon` w `transmisje.js`, `audio/18_zaplon.wav`). Od 2026-12-15 nie ma kroku `fragmenty` (4 fragmentów rdzenia) — „fragmentami” są gracze na tkaninie. Krok `awaria`: Gadolin (64) na miejsce 8 + przewód do okienka 64 (`OSTATNI` w `common.js`). Po zaliczeniu: `powerUp()` + `Snd.reactorHum()` i transmisja `awaria` (most zamknięty, karty talentów); ostatnia transmisja to `reaktor` (bez lektora), epilog 3 min po niej (`audio/19_epilog.wav`).

## Tkanina z glifami (AR)
- `rekwizyty/generuj_tkanine.js` → `rekwizyty/tkanina_100x100.pdf` (druk 1:1, blackback), `karty_AR.pdf` (4 karty 18 × 18 cm, po jednej na stronie A4), `tkanina_test_A4.pdf` (próba na kartkach, skala 0,38) oraz znaczniki `docs/ar/tkanina-q1..q4.png` (ćwiartki), `tkanina-cala.png` i `karta-1..4.png`. Numery glifów jak w tabelce (kod sejfu 145872 bez zmian).
- `docs/tkanina.html`: MindAR, 9 znaczników (4 ćwiartki + 4 karty + cała tkanina), `maxTrack: 3`, aparat przez `docs/ar-kamera.js` (1280 × 720, prawdziwe pole widzenia, restart po obrocie; `?diag` pokazuje parametry, `?kam=640`, `?fov=`). Pola mają symbole (klepsydra, oko, atom, planeta), karta ma symbol swojego pola. Karta „leży dobrze”, gdy promień z aparatu przez jej środek trafia w tkaninę w promieniu 9 cm od jej pola. Karta dobrze na którymkolwiek telefonie → `tkanina/karty/{i}` (wspólne, 10 s); telefon, który widzi tkaninę, gdy wszystkie 4 karty są potwierdzone → `tkanina/widzi/{rola}` co sekundę; gdy świeże u wszystkich graczy → `tkanina/ozyla` i na każdym telefonie wyrasta wieża. Gotowy znacznik: `docs/ar/tkanina.mind` (9 obrazów, 4,6 MB). **Po każdej zmianie tkaniny albo kart trzeba go zrobić od nowa**: usuń plik, otwórz piaskownicę na telefonie lub komputerze, „Włącz aparat” (strona uczy się znaczników, ok. minuty) i „Pobierz tkanina.mind” → `docs/ar/`. Bez pliku telefon uczy się sam (raz, wynik w IndexedDB).
- Test: Make Rebirth → Piaskownica → „Tkanina (AR)” (`?pokaz=1`, jeden telefon, przyciski symulacji, „Podgląd bez aparatu”) albo 4 telefony `tkanina.html?g=piaskownica&r=g1..g4`.
- Kurierka (`lektor/kurier.txt`): energiczna, rozkojarzona, z niepotrzebną opowieścią osobistą (bez wpływu na grę), przeprasza, że paczka jej parę razy upadła; paczka zawinięta w czarną płachtę (blackback czarnym spodem na zewnątrz, glify w środku).
- **Finał „Brama czasu”** (krok `reaktor`, po `awaria`): transmisja `awaria` (z lektorem, `audio/20_most.wav`) każe rozłożyć tkaninę i położyć 4 karty talentów (`TALENT_ZNAK` w `common.js`) na ich znakach; `tkanina.html` przy otwartym moście zapisuje `tkanina/ozyla` i zalicza `puzzles/reaktor`. Ostatnia transmisja to teraz `reaktor`, epilog liczy 3 min od niej. Kryształ nad kartą rośnie, gdy tylko telefon ją rozpozna. Dźwięk w `tkanina.html` (metal i mechanika): czekanie = pomruk i tykanie; finał (ok. 30 s: maszyna wysuwa się z tkaniny i część z części, rdzeń, rozmyty cień machającego Zegarmistrza — `?cien=` krycie; serwa, zębatki, syk, metaliczne uderzenia) zsynchronizowany od `tkanina/ozyla`, krok `reaktor` zalicza się po sekwencji (`?mute=1` wycisza).
