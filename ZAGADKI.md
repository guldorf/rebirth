# REBIRTH — zagadki i ustalenia (stan na 2026-11-30, wersja 2: pierwiastki zamiast kół, logowanie na starcie)

Dokument projektowy: co jest zatwierdzone, a co jeszcze otwarte. Kod gry jest w `docs/`, opis techniczny w `README.md`.

## Fabuła (ustalona 2026-11-29)

**Co się wydarzyło** (imię naukowca = jeden z graczy, w rodzinnej wersji syn; w repo bez prawdziwych imion):
- W przyszłości **[NAUKOWIEC]** zostaje naukowcem. Wybucha **straszna zaraza** — zanim znaleziono odtrutkę, zginęło **90% ludzi**.
- **Wirusa stworzył doktor Ikcelug** (z zemsty na ludziach) i zniknął. Jego nazwisko pada kilka razy w transmisjach (po zegarach, po tabliczkach, w ostatniej: „byle fiolka nie wpadła w ręce Ikceluga”). Puenta w żarcie na końcu: Ikcelug to nazwisko przyjaciela rodziny czytane wspak.
- [NAUKOWIEC] buduje **maszynę czasu**, żeby zapobiec tylu śmierciom. Coś idzie nie tak: od tej chwili żyje w **dniu świstaka** — każdy dzień zaczyna się od nowa.
- Wpada na pomysł: **nie może cofnąć czasu, ale może cofnąć w czasie wieżę**, która naprawi jego czas.
- Chciał wysłać ją do wybuchu zarazy z odtrutką, ale przez **niestabilność reaktora łukowego** paczka **RSC — Regulator Strun Czasu + fiolka z antidotum** — trafia **10 lat za daleko**: do graczy, dziś.
- Gracze muszą poznać, co się stało i dlaczego, otworzyć most i dostroić RSC (czas, dzień i noc, układ planet), a reaktor łukowy ustabilizować 4 fragmentami rdzenia.
- **Dlaczego wszystko jest zakodowane:** [NAUKOWIEC] musiał ukryć fiolkę za zagadkami, żeby nie przepadła ani nie wpadła w obce ręce. Wiedział, że jego rodzina sobie poradzi — każdy ma swój dar (stąd ukryte talenty).
- **Antidotum odkryła [ODKRYWCZYNI]** — inny członek rodziny (w rodzinnej wersji córka). Fiolka w paczce to jej odtrutka. **Decyzja: ujawnienie dopiero w finale** (etykieta fiolki z jej imieniem + wiadomość z 2059); wcześniej tylko ślady („moja siostra”, inicjał na zdjęciu).
- **Dyplom „Złoty Medal Ocalenia”** (Rada Ocalenia Ludzkości, Genewa, 13 czerwca 2041 — w piątą rocznicę wybuchu zarazy) za antidotum ANT-36; urwany **zaraz za „dr hab. O”**. Leży w segmencie wieży po tabliczkach (krok 11). **W finale** Odtwórca patrzy na niego przez soczewkę: róg się odbudowuje i pojawia się pełne imię i nazwisko (wpisane w panelu: Fabuła → na dyplomie; w plikach repo go nie ma). Pliki: `docs/ar/dyplom*.png`, `dyplom.json`, `dyplom.mind`; generator `rekwizyty/generuj_dyplom.ps1`.
- **Transmisje z przyszłości**: krótkie nagrania/wiadomości na telefonach na wstępie i po każdej zagadce — nic wprost, fabuła składa się po kawałku. Teraz tekst z efektem zakłóceń; każdą można podmienić na filmik (`docs/filmy/<krok>.mp4`).
- **Zegarmistrz = [NAUKOWIEC]** (decyzja 2026-11-30: wersja „sam naukowiec”). Tak się podpisuje w dzienniku i transmisjach; prawdziwe imię zdradza dopiero w ostatniej transmisji. Siedzi sam w pętli dnia świstaka w 2059.
- **Czego chce Zegarmistrz:** pomóc nam z antidotum — dostarczyć je, zanim wybuchnie zaraza. **Gracze pomagają jemu wydostać się z pętli**: dopiero gdy RSC jest dostrojony i rdzeń złożony, pętla pęka. Ze swojej strony nie da rady — dlatego wszystko trafiło do nas.
- **Od czego zależy bieg wydarzeń:** od **czasu**, **dnia i nocy** oraz **układu planet**. To są „pokrętła” strojenia maszyny.
- **Jak gracze to robią:** poznają, **co się wydarzyło i dlaczego** — ze śladów przeszłości (list, zdjęcie, dziennik) — i ustawiają maszynę.

Jak zagadki niosą fabułę:
| Część fabuły | Zagadki |
|---|---|
| Maszyna się budzi i poznaje graczy | logowanie, pierścienie, rozłożenie, labirynt i wieża |
| Poznać, co się wydarzyło i dlaczego | spalony list, wyblakłe zdjęcie, dziennik Zegarmistrza (kryptex), sejf |
| Otworzyć most | most w czasie, pierwiastki w schowku (serce maszyny) |
| Dostroić: **czas** | zegary, które kłamią (fizyczna korba + wskazówki w AR) |
| Dostroić: **dzień i noc** | totemy Kogut i Sowa |
| Dostroić: **układ planet** | pierścień 5 planet |
| Uruchomić | 4 fragmenty rdzenia, finał |

**Początek gry (decyzja 2026-11-30):** wszyscy siadają przy stole. **Kurierka dzwoni** z firmy **Chronos Ekspres** (= nazwa sieci maszyny; mistrz gry odtwarza nagranie: panel → PRZED STARTEM → „Kurierka”). To energiczna, młoda, trochę rozkojarzona dziewczyna: jest dzisiaj „taka zakręcona”, opowiada zupełnie niepotrzebne historie (kawa wylana na ławę, kluczyki w ręce, kot Pan Ciasteczko zjadł sznurówkę, wesele przyjaciółki w sobotę, „wiecie, że wam winda nie działa?”) — bez wpływu na grę, zmyłka i klimat (2026-12-01). **Przeprasza, że paczka parę razy jej upadła i obiła ją o drzwi** (tłumaczy jej wygląd); paczka jest „zawinięta w taką czarną płachtę”. Nawet nie wiedziała, że będzie musiała dostarczyć taką paczkę; zostawiła ją pod drzwiami. Jak będą pytania „albo, nie daj Bóg, uwagi”, dzwońcie — „ten numer pomaga otwierać różne drzwi”. **Numeru nie wypowiada** (tekst 2026-12-02): jest tylko na **wizytówce** w paczce (**205 920 360**), gracze muszą skojarzyć „ten numer” z wizytówką. W grze służy **tylko raz: jako hasło Wi-Fi** (reszta to zmyłka). **Na początku mistrz gry wysyła to nagranie przez WhatsApp do jednego z graczy** (plik `docs/audio/kurier.m4a`, link „nagranie do WhatsAppa” w panelu) — gracze odsłuchują je razem i mogą do niego wracać. Awaryjnie można je też puścić z panelu („▶ Kurierka”). Jeden z domowników idzie po nią — paczka **zawinięta w dużą czarną płachtę** (decyzja 2026-12-01: zamiast przypalonego papieru). Na zewnątrz jest **czarny spód** tkaniny, glify są w środku — **niespodzianka po rozpakowaniu**. W środku **przypalona kartka z kodem** (koło z 2 glifami, trzeci spalony — do zamka) i **spalony list**: na ocalałej części jest **login do gry** (adres strony i sieć Chronos Ekspres). **Gracze logują się od razu na początku** (hasło Wi-Fi z nagrania kurierki), więc transmisje i talenty działają od pierwszej minuty. Spaloną część listu odbuduje później Odtwórca (krok 5).

**Finał (decyzja, uzupełniona 2026-11-30; 2026-12-01: gracze NIE są „strażnikami antidotum”, bo oddają fiolkę):** reaktor łukowy stabilny, most otwarty, **rdzeń uwalnia Zegarmistrza z pętli** i się otwiera — w środku prawdziwa **fiolka** (rekwizyt). Na fiolce tylko **nazwa leku (ANT-36) i inicjały O.O.** (odkrywczyni; pełne imię i nazwisko tylko w panelu, nie w repo) Ostatnia transmisja: Zegarmistrz zdradza imię, **dziękuje** za wyciągnięcie z pętli, radzi **jeszcze raz odczytać dyplom** (soczewką — wtedy widać pełne imię odkrywczyni) i prosi, żeby po wszystkim **oddać fiolkę zaufanemu przyjacielowi rodziny** — ta osoba będzie wiedziała, co z nią zrobić. Koniec: „Resztę zostawiam wam. Do zobaczenia — za dziesięć lat.”
- **Epilog — żart na koniec (decyzja autora 2026-12-01):** **3 minuty po zamknięciu ostatniej transmisji** Gracz 1 dostaje jeszcze jedną, zakłóconą (nagranie `20_epilog.wav`, ostatnie w numeracji): Zegarmistrz **jeszcze raz gratuluje**, mówi, że **cieszy się, że oddali fiolkę [POWIERNIK]** (przyjaciel rodziny, celownik), i że ma tylko nadzieję, że **[PRZYJACIEL] nigdy jej nie dostanie — w końcu Ikcelug to jego nazwisko czytane wspak**. Oba imiona wpisuje mistrz gry w panelu (Fabuła: „komu gracze oddadzą fiolkę” i „kto nie może jej dostać”); w repo ich nie ma, a w nagraniu w ich miejscu sygnał się urywa (szum) — imiona są tylko na ekranie.

## Pudełko
- Sześciokąt leżący na boku (wierzchołek u góry i u dołu), z przodu sześciokąt z **zamkiem szyfrowym** (3 pierścienie), z tyłu sześciokąt z **wieżą**.
- Blat = pas 4 ścianek na zawiasach (w nim czujniki, m.in. Halla), z lewej **jeden schowek** (trójkąt z 2 ścianek).
- Oba sześciokąty na zawiasach przy blacie. Wieża **pięciokątna**, podnoszona ręcznie (bez serwa i silnika); po podniesieniu się rozświetla (czujnik Halla „wieża podniesiona”).
- Na wieży **10 tabliczek** = cyfry 0–9 (4 wąskie boki po 2: 1–8, szeroki bok: 9 i 0). Kod z sejfu ma 6 różnych cyfr.
  - **Czujnik tabliczki (propozycja autora 2026-12-04): mini mikroprzełącznik z dźwignią i rolką** (ok. 12,8 × 5,8 × 6,5 mm, 3 nóżki: COM / NO / NC, 2 otwory Ø2 co 6,5 mm) — **nadaje się**, 10 szt. (+1 zapas). Rolka jest właśnie do elementów przesuwanych bokiem: na tylnej stronie tabliczki **mały klin**, który przy podniesieniu najeżdża na rolkę; w górnej pozycji rolka stoi na **płaskim** fragmencie, więc sprężyna przełącznika naciska prostopadle i **nie zsuwa tabliczki w dół** (tabliczka i tak potrzebuje lekkiego zatrzasku / tarcia, żeby nie opadała). Słychać ciche kliknięcie — dobra informacja dla gracza. Podłączenie: COM do GND, NO do wejścia z podciągnięciem (lepiej zewnętrzny rezystor 4,7–10 kΩ niż sam wewnętrzny), odbicia styków odfiltrować w programie (np. 30 ms). 10 wejść to dużo przy reszcie wieży — na **ekspander I²C MCP23017** (już w spisie części: 2 szt., 16 wejść każdy, 2 przewody). Uchwyt przełącznika w wieży: 2 kołki Ø1,9 z wydruku w jego otwory (albo śrubki M2).
- **Pasek LED na całą wysokość wieży (decyzja 2026-12-01)**: z góry wieży odkręca się tylko **1–2 panele** (nad kryptexem), a **bok z paskiem LED zostaje w całości** — pasek biegnie od dołu do samego szczytu wieży.
- **Kryptex odsłania serwo (decyzja autora 2026-12-02)**: zamiast odkręcanej góry wieży (śruby) jest **serwo**: po zamontowaniu anteny (Zasięg) **serwo się obraca i otwiera panel wieży**, za którym jest **kryptex** i **strona z dziennika** (jedno serwo, jeden panel — osobna skrytka na stronę odpada). Nie ma już śrub ani śrubokręta do kryptexu. (Wcześniej: górna pięciokątna bryła ok. 10 cm na 2 śruby, potem 1–2 panele.)

## Kolejność początku (wersja 3, decyzje 2026-11-30 wieczór)
> Tabela „Kolejność gry” niżej jest już w wersji 3 (16 kroków).

1. **Kurierka** dzwoni (nagranie przez WhatsApp; autor nagra je **naturalnym głosem**, tekst `lektor/kurier.txt`; **numer nie pada w nagraniu**, jest na wizytówce) → paczka pod drzwiami. W paczce:
   - **tkanina 100 × 100 cm (blackback) z rozsypanymi glifami** (decyzja 2026-12-01, zamiast papieru do pakowania z tabelką): paczka jest w nią zawinięta **czarnym spodem na zewnątrz** (blackback = nadruk z jednej strony, druga strona czarna), więc **na początku wszystko jest czarne**, a glify widać dopiero po rozpakowaniu. Tkanina się nie gniecie (można ją zwinąć) i przy tym rozmiarze łatwo ją schować. Każdy z 52 glifów pierścieni ma **liczbę dwucyfrową** — te same numery co w dawnej tabelce, ale **rozsypane bez kolejności**, każda para glif + numer w okrągłej „pieczątce” (Ø 8 cm), obrócone w różne strony (kreska pod numerem pokazuje, gdzie dół: 16 ≠ 91). Gracze **rozkładają tkaninę na podłodze** i szukają numerów z sejfu. Plik do druku 1:1: `rekwizyty/tkanina_100x100.pdf`, generator `rekwizyty/generuj_tkanine.js` (stara tabelka `generuj_tabelke_glifow.js` zostaje jako zapas — ten sam SEED, te same numery). **Rozwiązanie:** właściwe glify (`SOL = [4, 9, 2]` w `cad/zamek.py`) mają numery **14 · 58 · 72** → **stały kod sejfu 145872** (`SAFE.KOD` w `docs/common.js`; 6 różnych cyfr, więc na wieży podnosi się tabliczki 1, 4, 5, 8, 7, 2). Zmiana rozwiązania zamka albo SEED = nowy kod w `SAFE.KOD`.
   - **Tkanina jako duży znacznik AR (próba, 2026-12-01)**: 4 ćwiartki 50 × 50 cm to 4 znaczniki, na tkaninie 4 przerywane pola z **symbolami: klepsydra, oko, atom, planeta** (robocze — każde pole inne, żeby było wiadomo, co gdzie położyć; co dokładnie, do ustalenia) na **karty-znaczniki 18 × 18 cm** (mniejsze telefon z wysokości oczu słabo widzi; minimum ok. 15 cm, wtedy trzeba kucnąć). Karta ma w środku symbol swojego pola. Strona `docs/tkanina.html`: zanim karty leżą dobrze, AR pokazuje uśpioną, szarą siatkę wieży; telefon liczy, gdzie leży każda karta względem tkaniny (±9 cm). Gdy wszystkie 4 leżą dobrze i **wszyscy 4 gracze** naraz patrzą przez telefon (każdy telefon zgłasza to w bazie co sekundę), na wszystkich telefonach z tkaniny wyrasta złota wieża z kołami zębatymi i słupem światła. **Do ustalenia**: w którym momencie gry (propozycja: finał po awarii — tkanina z początku wraca, z niej wyrasta reaktor i otwiera się most; karty = 4 talenty), co kładzie się na pola i co daje ta scena.
   - **wizytówka Chronos Ekspres**: logo (złote koło zębate z tarczą zegara), numer **205 920 360**, kod QR „śledź przesyłkę” = adres gry. Plik: `rekwizyty/wizytowka.pdf` (85 × 55 mm, przód + tył), generator `rekwizyty/generuj_wizytowke.js`.
2. **Sieć Chronos_Ekspres** (decyzja): **hotspot z telefonu mistrza gry** (hasło = numer z wizytówki), bo gra (GitHub Pages, Firebase, AR) potrzebuje internetu; ESP32 w wieży łączy się z tym samym hotspotem jako zwykły uczestnik sieci. Bez mistrza gry: sieć dla gości w routerze o tej samej nazwie.
3. **Logowanie**: QR z wizytówki, każdy układa swoją układankę.
4. **Sejf czasu** (na telefonach, Logik budzi się) — pierwsza zagadka. Daje **6 cyfr = 3 liczby dwucyfrowe** (po jednej na pierścień).
5. Liczby odszukane na tkaninie → **3 glify** → **pierścienie z konstelacjami** na przodzie pudełka → pudełko się otwiera.
6. Po rozłożeniu widać **przypalony list** — od razu zajęcie dla następnego talentu (Odtwórca): zagadka + akcja AR, treść do ustalenia.
7. **Śrubokręt z segmentów** → wykręcona śruba → wieża staje → **słaby zasięg**: segmenty jako antena na szczycie wieży, czujnik Halla → serwo się obraca i otwiera panel wieży (za nim kryptex i strona z dziennika) → **kryptex** (decyzje 2026-11-30 – 2026-12-02).

Skutki (rozwiązane w wersji 3): dawna nagroda za sejf (fragment 1 + 3 płytki + wyblakłe zdjęcie) leży teraz **w kryptexie**; przypalona kartka z 2 glifami wypada (zastępuje ją tabelka); kod sejfu nadal służy tabliczkom na wieży (6 różnych cyfr); strona z dziennika leży **za panelem wieży razem z kryptexem** — panel otwiera serwo po zamontowaniu anteny (decyzja 2026-12-02; wcześniej osobna skrytka, a jeszcze wcześniej pod wieżą).

## Kolejność gry (wersja 3, 17 kroków, decyzja 2026-11-30 wieczór; finał z mostem 2026-12-01)
| Akt | # | Zagadka | Kto | Co daje |
|---|---|---|---|---|
| I Przebudzenie | 1 | **Logowanie**: sieć Chronos_Ekspres (hasło = numer z wizytówki, kurierka mówi tylko „dzwońcie, ten numer pomaga otwierać różne drzwi”), QR z wizytówki, układanka na telefonie | wszyscy | maszyna zna graczy, transmisje |
| | 2 | **Sejf czasu** (na telefonach) | Logik budzi się | kod 6 cyfr = 3 liczby dwucyfrowe |
| | 3 | **Pierścienie z konstelacjami**: liczby z sejfu → glify z tkaniny (rozłożonej na podłodze) | wszyscy | pudełko się otwiera i rozkłada |
| | 4 | **Przypalony list** (AR), widoczny po rozłożeniu; odblokowuje rysunek techniczny wieży bez końcówek („wieża sama jest anteną”, przypatrzcie się wieży) | Odtwórca budzi się | podpowiedź: końcówki da się zdjąć |
| | 5 | **Śrubokręt z anteny** (decyzja autora 2026-12-02): zdjąć magnetyczne złote końcówki z narożników wieży (przekrój **kwadratowy**), złożyć w **śrubokręt** i wsunąć w otwór ze złotym kołnierzem → **wykręcić śrubę** blokującą wieżę | wszyscy | wieża staje i świeci, ale transmisja się rwie |
| | 6 | **Zasięg** (decyzja autora 2026-12-01): po postawieniu wieży transmisja się rwie — „SŁABY ZASIĘG, wymyślcie coś”; antenę z 5 końcówek trzeba **zamontować na szczycie wieży** (gniazdo z magnesem), **czujnik Halla** ją wykrywa | wszyscy | sygnał wraca (długa transmisja), **serwo się obraca i otwiera panel wieży** → dostęp do **kryptexu** i **strony z dziennika** (decyzja 2026-12-02) |
| | 7 | **Kryptex**: za panelem otwartym przez serwo (po antenie) — kryptex (5 pierścieni 1–20), strona z dziennika, pudełko Atlas; kod z błędów w dzienniku | wszyscy | fragment 1 + 3 płytki + wyblakłe zdjęcie; pudełko Atlas |
| II Echo przeszłości | 8 | Most w czasie (4 pionki + latarnia) | wszyscy | szufladka: 2 baterie z pierwiastków |
| | 9 | Wyblakłe zdjęcie (AR): pokój, w którym gracie; w AR odtwarza się jako rysunek z zaznaczoną **figurką Dr Dooma** na półce | Odtwórca | figurka ze schowkiem od spodu → w środku **korba w 2 częściach** (ramię + rączka) |
| | 10 | **Zegary, które kłamią** (wersja z korbką): **fizyczna korba** (z figurki: jednoczęściowa, kwadratowy czop wkłada się w gniazdo w boku wieży) obraca wskazówki widoczne w AR u 4. gracza; ustawić godzinę z logo, drugi zegar na planszy zdradza przesunięcie x; trzej gracze wpisują prawdziwą godzinę | wszyscy | szufladka: 3 baterie |
| III Serce maszyny | 11 | **Baterie z pierwiastków** (decyzja 2026-12-03): 7 z 10 baterii (które — z **karty AR Fizyka**), przewody przykręcone śrubokrętem w starych kostkach elektrycznych **od największej liczby atomowej** | Fizyk budzi się | serce maszyny bije; skrytka: fragment 2 |
| | 12 | Tabliczki na wieży (kod z sejfu) | Astronom budzi się | segment wieży: fragment 3 + dyplom |
| IV Niebo i światło | 13 | Totemy (wiersz, pasek LED) | wszyscy | dzień i noc dostrojone |
| | 14 | Pierścień 5 planet na **skośnej ściance schowka** (Atlas nieba 2036: skan **pudełka Atlas**, tylko Astronom) | Astronom | fragment 4 |
| | 15 | Ułożenie 4 fragmentów (zagadka matematyczna z pierwiastkami) | Logik | fragmenty świecą… i nagle **awaria** |
| | 16 | **Awaria reaktora**: wszystko mruga i gaśnie, transmisja awaryjna — ostatni pierwiastek ma liczbę atomową **64** → bateria Gadolin na swoje miejsce w szeregu (między DY 66 a PR 59) | Fizyk | reaktor znów buczy, **otwiera się płaska szuflada: 4 karty talentów** |
| | 17 | **Brama czasu**: tkanina z paczki na podłodze, każdy kładzie swoją kartę talentu na pole z tym samym znakiem, **wszyscy naraz** patrzą przez telefony (AR) | wszyscy | z tkaniny składa się maszyna (AR, ok. 30 s), w świetle rdzenia cień Zegarmistrza macha na pożegnanie; rdzeń z fiolką się otwiera |
| | 18 | Finał: dyplom (AR) + fiolka | wszyscy | fiolka trafia do zaufanego przyjaciela rodziny |

Płytki pierwiastków (10) trafiają do graczy przed krokiem 10: 3 (kryptex) + 2 (most) + 3 (zegary) + 2 (cylinder z Sową — miejsce i moment do ustalenia).
Transmisje po krokach mają jeszcze zapowiedzi z wersji 2 — do przepisania pod nową kolejność.

## Elektronika
- **Zasilanie na 2 h gry (wyliczenie 2026-12-03)**: średnio ok. **0,9 A przy 5 V** (ESP32-S3 wieży z Wi-Fi ok. 0,1 A, ESP32-S3 schowka 0,1 A, diody w bateriach do 0,08 A, ok. 150 diod WS2812B przy ograniczonej jasności ok. 0,5 A, DFPlayer z głośnikiem 0,1–0,2 A, serwa krótko) → ok. 4,5 W, **ok. 9 Wh na 2 h**, z przetwornicą (ok. 85 %) **ok. 11 Wh z ogniw**. Jedno 18650 3500 mAh daje realnie ok. 10 Wh — za mało. **2 ogniwa równolegle (już w planie) wystarczą z dwukrotnym zapasem (ok. 4 h)**; 3 ogniwa tylko, gdyby LED świeciły pełną jasnością. Warunki: w programie limit prądu LED (np. FastLED `setMaxPowerInVoltsAndMilliamps(5, 1500)`), moduł 5 V **min. 3 A** (IP5328P raczej niż IP5306 — szczyty z serwami i LED do 2–3 A), ogniwa markowe (np. MJ1), naładowane przed grą.
- **Główne ESP32-S3 + 2× 18650 z ładowarką na dole wieży** (stabilność, krótkie kable do LED, zegara, kryptexu, tabliczek, serw); USB-C do ładowania z tyłu wieży.
- **Jedno zasilanie w wieży** (decyzja): schowek bez własnej baterii. W schowku ESP32-S3 (od 2026-12-03, schowany za zasłoną; wcześniej mały C3) zasilany przewodem z wieży (5 V + GND), łączy się z wieżą przez ESP-NOW (albo trzecią żyłą UART); sprawdza połączenia obwodu pierwiastków (7 slotów × 10 zacisków) i otwiera zatrzask skrytki. Przez zawiasy idą więc tylko 2–3 cienkie żyły.
- **Trasa przewodu**: schowek → wzdłuż jego zawiasu do tylnego końca → rowkiem pod spodem pasa blatu do tylnego narożnika przy środkowym zawiasie → ten sam narożnik jest początkiem zawiasu tylnego sześciokąta → rowkiem w sześciokącie do podstawy wieży. Każdy zawias przecinany **w osi, na jego końcu** (ostatni knykieć z wycięciem, przewód biegnie wzdłuż osi), więc przy otwieraniu przewód się skręca, a nie łamie. Przewód: silikonowy 2–3 × 0,25 mm², z małym zapasem w kieszonce przy każdym zawiasie.
- **Blat**: czujniki totemów, mostu i rdzenia — taśmą do wieży przy zawiasie tylnego sześciokąta (w razie kłopotu osobne małe ESP).

### Program wieży — pasek LED (sekwencja dla ESP32-S3, decyzja 2026-11-30)
Kod ESP32 jeszcze nie istnieje — to jest specyfikacja, którą program ma realizować:
1. **Start gry**: pasek zgaszony (gracze logują się na telefonach, zanim pudełko jest otwarte — wieża jeszcze schowana).
2. **Wieża postawiona** (czujnik Halla „wieża podniesiona”): pasek **szybko rośnie od dołu do góry** (dioda za diodą, ok. 25–30 ms na diodę, ciepła biel/złoto), na chwilę cały świeci, potem **gaśnie odwrotnie — od góry do dołu**, tym samym tempem. Jednorazowo. Wieża zgłasza w bazie `box/towerUp` = czas.
3. Potem zostaje **jeden piksel jeżdżący powoli góra–dół** (maszyna oddycha) — aż do kroku 12 (totemy), gdzie pasek przechodzi w cykl dnia i nocy.
(Zielone ćwiartki przy logowaniu odpadły: logowanie jest teraz przed otwarciem pudełka.)
Jasność ograniczona (ok. 20–30 %), żadnego migania ani stroboskopu.

### Zegar gry na telefonach (decyzja autora 2026-12-03)
- U góry ekranu gry każdy telefon pokazuje **⏱ czas gry** (wspólny, liczony z czasu w bazie). Rusza **po odsłuchaniu kurierki**: koniec nagrania „▶ Kurierka” w panelu, a gdy kurierka idzie przez WhatsApp — przycisk **„⏱ Zegar od teraz”** w panelu (`meta/zegarOd`). Bez tego zegar liczy od pierwszego logowania. Staje po ostatnim kroku (finał, na zielono).
- Na razie **stoper** (gra testowa: zobaczymy, ile zajmie). Docelowo **odliczanie od godziny**: `ZEGAR.odliczanieMin = 60` w `common.js` (po czasie „+mm:ss” na czerwono).

### Dźwięk z wieży (decyzja 2026-11-30)
- W wieży **głośnik** (DFPlayer Mini + głośnik 3 W, pliki na karcie microSD).
- **Zasada dla całego pudełka**: każdy element położony na czujniku (pionki mostu, latarnia, totemy, fragmenty rdzenia) i każdy wpięty kabelek obwodu pierwiastków daje od razu **krótki gong** — jasne potwierdzenie, że maszyna zauważyła ruch. Osobne dźwięki: błąd, otwarcie skrytki/szufladki, zaliczony krok (uderzenie zegara jak na telefonach).
- Dźwięki krótkie i miękkie, głośność ograniczona.

## Ukryte talenty (przydziela mistrz gry w panelu)
| Talent | Zagadka 1 | Zagadka 2 |
|---|---|---|
| Logik | sejf czasu (widzi mechanizm) | ułożenie 4 fragmentów na finał wg zagadki logicznej (czujniki w blacie) |
| Odtwórca przeszłości | spalony list (AR) | wyblakłe zdjęcie z 2059 odbudowane w AR → kryjówka Koguta |
| Fizyk (dawniej Konstruktor) | pierwiastki w schowku: karta AR → kolejność i liczby atomowe | awaria reaktora: ostatni pierwiastek (liczba atomowa 64 → Gadolin) |
| Astronom | tabliczki na wieży (AR: cyfry przy symbolach) | pierścień 5 planet na skośnej ściance schowka (Atlas nieba) |

Talent jest ukryty i „budzi się” przy zagadce (na telefonie napis, w panelu znaczek „obudzony”).

**Gra na 3 osoby** (minimum): mistrz gry wybiera w panelu 3 graczy i daje każdemu talent; czwarty talent dostaje losowo jedna z tych osób (ma wtedy dwa talenty). Tarcze sejfu dzielą się po 3 na dwie osoby bez mechanizmu.

## Schowek — pierwiastki
### Wersja 3: baterie z pierwiastków (decyzja autora 2026-12-03)
- **Pierwiastki to baterie** (zamiast płytek): wielkość **baterii AA** (ok. 14,5 × 50,5 mm), ale w przekroju **zaokrąglony kwadrat**, nie walec. **Na każdej napis: nazwa pierwiastka**, **każda w innym kolorze**. Z obu końców (tam, gdzie w baterii są + i −) **wystają przewody, po 10 cm**. W środku rezystor rozpoznawania (kształt ułatwia montaż).
- **Fabuła**: pierwiastki to **źródło zasilania** maszyny — każdą baterię Zegarmistrz zrobił z innego pierwiastka, żeby **precyzyjnie trącić strunę czasu** (transmisja po zegarach, nagranie 11 nowe).
- **Zagadka**: w schowku **stare kostki elektryczne ze śrubkami** (albo **złączki Wago** — do decyzji, z Wago nie trzeba śrubokręta); gracze wpinają przewody baterii **w odpowiedniej kolejności**. **Śrubokręt: ?** (skąd — do ustalenia; z Wago odpada). Na telefonach informacja: **od największej liczby atomowej do najmniejszej** — BI 83 → HF 72 → YB 70 → DY 66 → PR 59 → TE 52 → RU 44. Które 7 z 10 baterii — z karty AR Fizyka (liczby atomowe pokazuje telefon Fizyka). **Numerków i okienek z liczbami na planszy już nie ma**, kabelków do okienek też nie.
- **Awaria (krok 16)**: Gadolin 64 musi wejść **na swoje miejsce w szeregu**, między DY 66 a PR 59 — PR, TE i RU trzeba przepiąć o jedną kostkę dalej (8 kostek od początku; `OSTATNI.miejsce = 5`). Prostsza wersja do decyzji: GD na końcu szeregu (wbrew zasadzie).
- **Schowek (decyzja autora 2026-12-03)**: otwiera się **prawie cały** i daje baterie (i kostki / Wago), a w nim jest jeszcze miejsce na **ESP32-S3** — schowany za stałą zasłoną, gracze go nie widzą.
- **Złącza baterii — decyzja autora 2026-12-04: magnetyczne złącza pogo 2-pin** (z uszami, wariant „2.80 mm”; zamówione — model baterii i gniazd **dopiero po przyjściu złączy i pomiarze**). Zastępują kostki / Wago, przewody i śrubokręt: baterię się **przykłada**, magnesy same ją dociągają. Złącze na **długim boku baterii zamiast jednego z dwóch napisów** (symbol zostaje na drugim boku). Bateria ma dać się wpiąć **tylko w jeden sposób** — same znaki + i − to za mało; położenie wyznacza **wypustka „+”** (gniazdo na planszy z wnęką tylko z jednej strony), dodatkowo magnesy w złączu zwykle mają przeciwne bieguny, więc odwrócone złącze się odpycha (sprawdzić po przyjściu). Propozycja: sprężynujące piny w planszy, płaskie pola w baterii (piny nie wystają z rekwizytu, który gracze trzymają w ręku). **Rysunek ze sklepu (część z pinami)**: korpus 12,5 × 4,0 × 4,0 mm z zaokrąglonymi końcami, kołnierz 14,5 mm w połowie wysokości, 2 magnesy w rozstawie 8,0 mm — **jeden N, drugi S** (odwrócone złącze się odpycha, więc samo pilnuje kierunku), 2 piny Ø0,9 w rozstawie 2,5, wystają 1,0 mm (wys. pracy 5,0 ±0,15), od spodu nóżki Ø0,7 do lutowania. 14,5 mm wzdłuż baterii, 4 mm w poprzek — mieści się na płaskiej części boku (7,5 mm); gniazdo 4 mm sięga ok. 2,8 mm w komorę. **Wersja z uszami (zamówiona, rysunek 2)**: płytka uszu na całą długość **18,3 mm**, otwory **Ø1,5 w rozstawie 15,4 mm**, płytka w połowie wysokości (2 mm od góry), nóżki pinów 1,5 mm — mocowanie w wydruku na 2 kołki Ø1,4 w otwory uszu (albo wkręty M1,4). Na boku baterii 18,3 mm wzdłuż — mieści się. Część z polami (żeńską) zmierzyć po przyjściu.
- **Elektronika**: każde miejsce = para zacisków (+ i −) w kostce, z tyłu na stałe przewody do ESP32-S3 w schowku. Rozpoznawanie jak dotąd: rezystor w baterii, ESP mierzy napięcie na dzielniku z 10 kΩ (wartości niżej, „Rozpoznawanie płytek”).
  - **Multiplekser**: potrzebny tylko z ESP32-C3 (5 wejść ADC1). Z **ESP32-S3 w schowku** (10 wejść ADC1) 8 miejsc mierzy się bez multipleksera — a dioda w baterii i tak wymaga ESP32-S3 (2 nóżki na miejsce).
  - **Dioda w baterii (propozycja 2026-12-03, do próby na płytce stykowej)**: w baterii równolegle do rezystora rozpoznawania gałąź **LED + rezystor ok. 150 Ω**, odwrotnie niż prąd pomiaru. Każde miejsce na 2 nóżkach ESP: przewód + (nóżka A) i − (nóżka B, wejście ADC z 10 kΩ do 3,3 V). **Pomiar**: A = 0 V, czyta się B — prąd płynie przez rezystor od − do +, LED zgaszona. **Świecenie**: A = 3,3 V, B = 0 V — LED świeci (ok. 10 mA), ESP może nią mrugać, zapalać po kolei, gasić przy awarii. Dobrze wpięta bateria **zapala się** — od razu widać, że jest dobrze. **Zasada „jeden przewód wchodzi, jeden wychodzi” zostaje** (pytanie autora 2026-12-03): z diodą w środku bateria nadal ma tylko 2 przewody (+ i −), cała elektronika (rezystor, 1N4148, LED + 150 Ω) siedzi w środku między nimi.
  - Żeby ESP rozpoznało też **odwrotnie wpiętą** baterię: dioda 1N4148 szeregowo z rezystorem rozpoznawania (przewodzi od − do +). Wtedy odwrócona bateria pokazuje tylko napięcie LED (biała ok. 2,5 V) — to pasmo zostaje zarezerwowane na „odwrócona”, a rezystory dobiera się tak, żeby odczyty były w 0,5–2,2 V. Najprościej: **wszędzie ta sama biała LED**, a kolor daje półprzezroczysty filament baterii.
- **Druk baterii — wydruk testowy, wersja 2 (2026-12-03)** (`cad/bateria.py` → `cad/stl/baterie/`, podgląd `cad/podglad/bateria_test.jpg`): **korpus** 14,5 × 14,5 × 48,9 mm (zaokrąglony kwadrat r 3,5) z wypustką „+” Ø5,5 i **zakrętka** „−” (płytka 1,6 + okrągły wtyk 4 mm, luz 0,15); razem **50,5 mm jak AA**. **Komora okrągła Ø11,4** (ok. 42 mm) — dzięki temu korpus **drukuje się leżąc, napisem do góry** (ładniejsze litery, bez podpór). Na górnej ściance **tylko symbol, dwie litery** (RU, TE, PR, DY, YB, HF, BI, SM, GD, TM; Copperplate Gothic Bold 7 mm) oraz − i + przy końcach. **Dwa warianty**: `bateria_<sym>.stl` — napis wklęsły 0,6 mm (jeden kolor); `bateria_<sym>_korpus.stl` + `bateria_<sym>_napis.stl` — **napis płaski w drugim kolorze** (druga dysza): wczytać oba pliki naraz → jeden obiekt z częściami → część „napis” drugi filament. Przewody wychodzą otworami **Ø2,6** na środku obu czół, w środku węzeł. Końce przewodów w **tulejkach zaciskowych**. **Wersja 1 (druk pionowo, kwadratowa komora) zostaje** w `cad/stl/baterie/v1/` (`cad/bateria_v1.py`), z symbolem zamiast nazwy **po obu stronach**, na każdej też − i +; jej zakrętka pasuje tylko do v1.

### Wersja 2: płytki (zastąpiona 2026-12-03 bateriami)
- Na ściance schowka **rząd 10 pustych, nieopisanych miejsc** na płytki (decyzja 2026-12-01: bez numerów), a pod nimi **okienka z liczbami atomowymi w losowej kolejności** (44, 52, 59, 62, 64, 66, 69, 70, 72, 83). **Kolejność podaje Fizyk**: po zeskanowaniu **specjalnej karty** telefon pokazuje mu w AR symbole pierwiastków w kolejności i ich liczby atomowe. W kroku 10 zapełnia się pierwsze **7 miejsc**, w finale **ósme**; 2 płytki zostają zmyłkami. Przy schowku 8 kabelków.
- **Płytki (decyzja 2026-12-01)**: kształt nieforemny (każda inna), ale **podstawa u wszystkich taka sama** i nieforemna (np. ścięty róg), więc w miejscu leży tylko w jednej pozycji. Wieża rozpoznaje płytki **po rezystorze** (opis niżej: „Rozpoznawanie płytek”).
- Fizyk skanuje **związek chemiczny** (albo słucha nagrania) → wie, który pierwiastek stoi w którym slocie; liczby atomowe pokazuje jego telefon nad płytką.
- Gracze kładą płytki i łączą kabelkiem **miejsce ↔ okienko z liczbą atomową płytki**. Każde wpięcie = gong. Wszystkie 7 dobrze → serce maszyny bije (światło, buczenie reaktora) i otwiera się skrytka: fragment 2 + strona z dziennika.
- 3 płytki to zmyłki (Samar, Gadolin, Tul) — zostają poza obwodem.
- Koła zębate (`cad/kola*.scad`, `cad/krzywe/`) wycofane z gry — skrypty zostają w repo na wszelki wypadek, STL kół usunięte 2026-12-02 (porządki w `cad/stl`).

## Wieża — dodatkowe zagadki (decyzja 2026-11-29)
- **Zegar na wieży** (szeroki bok): przy nowej wersji zagadki z zegarami (2026-12-01) zastępuje go **drugi zegar na planszy**, który porusza się razem z korbą — do ustalenia, czy to ten sam zegar.
- **Korba (decyzja 2026-12-01)**: fizyczna, w boku wieży; gracze znajdują ją **w figurce Dr Dooma** (krok 9, wyblakłe zdjęcie; zmiana 2026-12-02 — wcześniej w kryptexie), w dwóch częściach. **Nie nakręca maszyny i nie ma przekładni** — obraca tylko **wskazówki w AR** na zegarze na planszy (krok 8).
  - **Mechanika**: na osi **krzywka z 12 garbami** — każdy garb dociska i puszcza **mikrostyk** (1 klik = 5 min, 1 obrót = 1 h). **Zapadka** na osi pozwala kręcić **tylko do przodu** (mikrostyk nie rozróżnia kierunku). Wieża liczy kliki i zapisuje `zegary/korbka`.
  - **Dźwięk z głośnika wieży** (DFPlayer): stuk zegara przy każdym kliku i szum mechanizmu, dopóki korba się kręci. Telefon w grze tylko lekko wibruje (terkot z telefonu jest tylko w symulacji).
  - Przekręcenie = pełne koło (12 obrotów, ok. pół minuty) — „czas płynie tylko do przodu”. Od 12:00 do 3:35 to 43 kliki (niecałe 4 obroty).
- **Kryptex** (krok 6, zaraz po podniesieniu wieży — wersja 3): **cylindryczna** część w wieży, schowana za **panelem, który po zamontowaniu anteny otwiera serwo** (decyzja 2026-12-02; wcześniej odkręcana góra na 2 śruby), **5 obrotowych pierścieni z liczbami 1–20**. Obok kryptexu luzem leży pudełko Atlas. Kod daje **strona z dziennika Zegarmistrza** z 5 błędami-pułapkami (słowa prawdziwe, ale w złym znaczeniu). Liczba = **numer błędnego słowa w zdaniu** (liczą się wszystkie słowa, przecinki nie). Kod: **11 · 10 · 8 · 3 · 15** → blokada puszcza, w środku **fragment 1 + 3 płytki + wyblakłe zdjęcie** (korba jest w figurce Dooma). Strona z dziennika leży **za tym samym panelem co kryptex**.

  > Kiedy pierwszy raz uruchomiłem maszynę, wszystkie zegary na tej starej **wierzy** zatrzymały się naraz. *(wieży → 11)*
  > Wskazówki drżały, a z mosiężnego cylindra dobiegał głos, który **karze** mi czekać na was. *(każe → 10)*
  > Zapisałem wtedy wszystko w dzienniku i musiałem **warzyć** każde słowo. *(ważyć → 8)*
  > Maszyna nie **morze** naprawić przeszłości, ale potrafi ją pokazać tym, którzy patrzą razem. *(może → 3)*
  > Jeśli czytacie te słowa, to znaczy, że pętla znowu się zamyka i tylko wasz **chart** ducha może ją przerwać. *(hart → 15)*
  > — Zegarmistrz, 2059

## Pierścień 5 planet (Astronom)
- **Miejsce (decyzja 2026-11-30): skośna ścianka schowka** (zwolniona po kołach zębatych), zamiast szczytu wieży. 5 obrotowych pierścieni: Merkury, Wenus, Mars, Jowisz, Saturn; na obrzeżu 12 znaków zodiaku.
- **Pudełko Atlas (decyzja 2026-11-30)**: leży luzem pod zdejmowaną górą wieży (krok 6). Wzorki na pudełku są **znacznikiem AR**: gdy **Astronom** najedzie na nie telefonem, AR pokazuje obsługę **Atlasu nieba**, w którym znajduje układ planet. U innych skan pokazuje zaszyfrowane niebo. (Wcześniej znacznikiem miała być grafika na skośnej ściance.)
- **Atlas nieba 2036** (`docs/atlas.html`, decyzja 2026-11-30): aplikacja tylko dla Astronoma, otwierana skanem pudełka Atlas. Katalog nieba (5 planet, 12 znaków zodiaku) i atlas: dowolny dzień 2036 → w jakim znaku stoi każda planeta (widok z Ziemi, długość ekliptyczna). Gracze muszą znać **datę**: **noc 2/3 listopada 2036** (decyzja 2026-11-30) — wtedy zadziałała pierwsza próbka ANT-36; podaje ją nagranie radia z archiwum po kroku 10, a transmisja po planetach mówi „tamtej nocy, gdy pierwsza próbka zadziałała”. Znaleźć ją w atlasie i ustawić pierścienie. **Rozwiązanie** (Atlas nieba, przez całą noc bez zmian): **Merkury — Skorpion, Wenus — Waga, Mars — Waga, Jowisz — Bliźnięta, Saturn — Panna**. Gdy planety stoją dobrze, wycięcia pod pierścieniami są w jednej linii i blokada puszcza → fragment 4.

## Zagadki logiczne (wspólne)
- **Zegary, które kłamią** — **wersja z korbką (decyzja 2026-12-01)**, opis niżej w „Zegary, które kłamią — wersja z korbką”. (Wcześniej: 3 zegary spieszące się o x, 2x i x+y z podpowiedziami rozdzielonymi między graczy.)
- **Most w czasie** — 4 osoby (1, 2, 5, 10 min), portal 17 min, najwyżej dwoje naraz, jedna latarnia. **Decyzja 2026-11-30: fizycznie, pionkami** (szczegóły niżej, „Most w czasie — wersja fizyczna”).
- **Totemy** (zamiast klepsydr): totem **Kogut** (czerwony) i **Sowa** (biała), pola na blacie **Słońce** i **Księżyc** (magnesy + czujniki Halla).
  - Pasek LED na jednym boku wieży (proponowany: szeroki bok między tabliczkami 9 i 0), **na całą wysokość wieży** (2026-12-01; bok z paskiem nie jest odkręcany), cykl ok. 30 s:
    czerwony (świt) → pomarańczowy (ranek) → **żółty, najjaśniej = Kogut na Słońce** → ciemność → **zimny biały = Sowa na Księżyc** → ciemność.
  - **Pierścienie światła w blacie (autor, 2026-12-03)**: gdy totem stanie na swoim polu we właściwej chwili, **wokół pola zapala się pierścień światła** — **Słońce: biały ciepły**, **Księżyc: biały zimny**. Gdy oba są na miejscu, świecą oba (krok zaliczony). Światło: **LED COB autora**, schowane w blacie pod pierścieniem z półprzezroczystego filamentu (rozprasza punkty); każdy kolor przez MOSFET z PWM ESP32 (płynne rozjaśnienie ok. 1 s, bez migania). Do sprawdzenia: napięcie taśm COB (5 V — prosto z modułu; 12 V — mała przetwornica podwyższająca, np. MT3608).
  - **KOGUT zamiast Płomienia (decyzja autora 2026-12-03)**: Sowa = noc, Kogut = poranek (pieje o świcie, czerwony — kolor totemu zostaje; kusi, żeby postawić go już przy czerwonym świcie, a wiersz mówi „to jeszcze nie czas”). Wszędzie zmieniona nazwa (wiersz, gra, panel, transmisja „tabliczki” nagrana od nowa).
  - **Figurki (2026-12-03, `cad/totemy.py`)**: z modeli autora z MakerWorld (kogut „Gallo ornamental”, sowa „Owl — Japandi”; licencje tylko do własnego użytku — siatki i STL **nie idą do repozytorium**, leżą w `_MEGA/Bambu/68_Rebirth`: `totem_kogut.stl`, `totem_sowa.stl`). Obie **50 mm wysokości razem z podstawą**: podstawa **Ø30 × 5 mm** (zmniejszona z Ø44 — łatwiej schować; pole na blacie: wgłębienie **Ø32 × 1**), figurka wyśrodkowana na swojej stopie, figurka 45 mm; od spodu na środku **gniazdo na magnes Ø6,9 × 2,2** (sprawdzone w druku — OK, 2026-12-04), zakryte **dekielkiem Ø12 × 0,8 mm** (osobny wydruk `totem_dekielek.stl`, wciskany z kroplą kleju równo ze spodem) — **magnesu nie widać**, na spodzie bez oznaczeń. Biegun na dole: **Kogut N, Sowa S** (sprawdzić przed wklejeniem). Kogut ma przy tej skali cienkie nogi (ok. 2 mm) — drukować z podporami, ostrożnie zdejmować.
  - **Do sprawdzenia**: Sowa jest też pionkiem labiryntu (ciągnie stalową kulkę przez ok. 2 mm pokrywy, a kulka zwalnia zatrzask wieży). Magnes Ø6,9 × 2,2 jest słabszy niż planowany 10 × 3 — próba z kulką; gdyby za słaby, gniazdo Sowy można pogłębić na **2 magnesy jeden na drugim**.
  - Błąd = wieża mrugnie na czerwono, cykl od nowa.
  - Wiersz (zatwierdzony):

    > Czerwony świt wstaje — to jeszcze nie czas,
    > pomarańczowy ranek niech nie zwiedzie was.
    > Gdy złoto w zenicie rozbłyśnie najjaśniej,
    > kogut niech spocznie, gdzie dzień nie gaśnie.
    >
    > Gdy zmrok zgasi wieżę i noc się rozleje,
    > sowa wciąż czeka, choć nic się nie dzieje.
    > Gdy chłodnym srebrem zabłyśnie nad wami,
    > niech siądzie tam, gdzie noc śpi z gwiazdami.
    >
    > Kto ruszy za wcześnie lub chwilę przeoczy,
    > ten znowu od świtu przez cały dzień kroczy.

## Nowe pomysły (2026-11-30)
- **Glify na pierścieniach zamka**: konstelacje z pliku autora (3 koncentryczne pierścienie glifów) — symbole na 3 pierścieniach przedniego sześciokąta; odręczne koło z 2 glifami i trzecim zdartym. **Model 3D gotowy (2026-11-30)**: `cad/zamek.py` — 23/17/12 glifów, mechanizm bez prądu (rowki z bramkami + zasuwka + zawleczka), zatrzask co glif; opis w `cad/README.md`. **Przeróbka 2026-12-03**: zawleczka leży na osi górnego szwu pudełka i ma przyklejony **filament 1,75 (ok. 31 cm) = oś tego szwu** — wyciągnięta rozpina szew i pudełko się rozkłada (sześciokąt zamka bok 106). Rozwiązanie `SOL` w pliku (zmienia tylko bramki w pierścieniach). Gracze sprawdzają do 12 glifów wewnętrznego pierścienia.
- **Zagadka matematyczna (autor; decyzja 2026-11-30: zamiast symboli pierwiastki)**: 4 pierwiastki = 4 różne cyfry (to **nie** są liczby atomowe — zmyłka dla nieuważnych). Warunki: wszystkie różne, **Ir > 3**, **Os − Ir > 3**, **Ir < 5**, **Nb : Re = 2**, **Os ≠ 8**, **8 > Nb > 3**. **Jedno rozwiązanie: Os 9, Re 3, Nb 6, Ir 4** (sprawdzone wszystkie kombinacje). Kod z wzoru na dole kartki: Os Nb / Re Ir → **96 / 34**. Pierwiastki: **Osm, Ren, Niob, Iryd** — spoza 10 płytek ze schowka, żeby się nie myliły. (Wcześniej symbole ◎ ⊠ ▣ ⦶.)
- **4 klocki w kolejności (autor)**: **to są 4 fragmenty rdzenia** (krok 14, Logik). Na każdym fragmencie **symbol pierwiastka z zagadki matematycznej** (decyzja 2026-11-30, zamiast emblematów talentów): **Re = 3**, **Ir = 4**, **Nb = 6**, **Os = 9** — kolejność gniazd I–IV = od najmniejszej wartości (Re, Ir, Nb, Os). Kodowanie: **podstawa fragmentu nieforemna** (taka sama u wszystkich), więc w gnieździe leży tylko w jednej pozycji; każdy fragment ma magnes w innym miejscu podstawy, a **jeden cyfrowy czujnik Halla** w gnieździe I–IV leży pod magnesem fragmentu, który tam pasuje. Wszystkie 4 włączone = kolejność dobra.

- **Labirynt z kluczem magnetycznym (autor)**: kwadratowy labirynt (wzór od autora), w środku stalowa kulka w zamkniętych korytarzach; gracze prowadzą ją od góry **Sową** (decyzja 2026-11-30: pionkiem jest totem Sowa, magnes 10×3 w stopie; pokrywa labiryntu cienka, ok. 2 mm, żeby magnes ciągnął kulkę). Kulka wypada przy wyjściu i przyczepia się do stopy Sowy — Sowa z kulką to klucz. Sowa wraca potem do gry jako totem w kroku 12, więc nie może być schowana w wieży ani w doniczce. **Wieża podnoszona ręcznie** (decyzja 2026-11-30, bez serwa); do ustalenia, czy w podstawie zostaje czysto mechaniczny zatrzask, który kulka pod Sową naciska przez otwór, czy labirynt daje inną nagrodę. Propozycja zatrzasku (bez prądu): w podstawie obok wieży płytkie gniazdo Ø 46 z otworem ok. Ø 9 na środku (palec nie wejdzie); pod otworem popychacz z klinem, który przy wciśnięciu odsuwa sprężynową zasuwkę z wycięcia w nodze wieży. Kulka pod stopą Sowy wystaje kilka mm i wciska popychacz; potem wieżę podnosi się ręcznie. **Miejsce (decyzja): wewnętrzna strona przedniego sześciokąta** (leży płasko po otwarciu; zamek i labirynt to dwie strony tej samej ścianki). Kalendarz z zagadki z datą — jeśli wejdzie — trzeba umieścić gdzie indziej. **Na razie usunięty (decyzja autora 2026-12-01): wieżę odblokowuje sama antena z 5 złotych końcówek, bez kulki.**

- **Pasek LED na wieży przy logowaniu (autor)**: od początku gry pasek na wieży **nie świeci**. W kroku 4 (logowanie) **każde zalogowanie telefonu zapala jedną ćwiartkę paska na zielono**, więc 4 graczy = cały pas zielony. Po zalogowaniu wszystkich pas gaśnie i zostaje **jeden piksel LED, który powoli przesuwa się góra–dół** (maszyna „oddycha”, żyje i czeka). Ten ruch trwa aż do totemów (krok 12), gdzie pasek przechodzi w cykl dnia i nocy.
  - Do ustalenia: przy grze na 3 osoby pas dzieli się na 3 części (propozycja) albo ostatnie zalogowanie zapala dwie ćwiartki.
  - Technicznie: ESP32 w wieży czyta z bazy `players/*` i `meta/allJoined`, dioda po diodzie, z ograniczoną jasnością. Ruch piksela ma być spokojny, bez migania.

- **Logowanie przez układankę (autor, 2026-11-30)**: samo kliknięcie nie wystarcza. Po wyborze osoby każdy dostaje na telefonie szybką układankę na rozgrzewkę, wszystkie w tym samym stylu, każda z innym układem: siatka 3 × 3 mosiężnych płytek z torem, który trzeba połączyć od sygnału maszyny (góra) do swojego koła zębatego (dół). Dotknięcie obraca płytkę o 90°, 4 płytki są obrócone, więc najkrócej 4 ruchy. Połączona część toru świeci. Po połączeniu gracz jest „w maszynie” (koło w lobby się kręci, ćwiartka paska na wieży zapala się na zielono).
- **Wyblakłe zdjęcie przeniesione do aktu III (2026-11-30)**: w akcie II zostaje jedno AR (spalony list); zdjęcie (krok 9) otwiera akt III i prowadzi do kryjówki Koguta.

## Most w czasie — wersja fizyczna (decyzja 2026-11-30)
- **Plansza** (na blacie): brzeg **„teraz”**, **most** i brzeg **„2059”**. Brzegi to zwykłe pola bez czujników. Na moście **5 gniazd** (4 podróżników + latarnia), każde w kształcie stopy jednego podróżnika.
- **4 pionki podróżników** różnej wielkości (najwolniejszy największy), każdy z **inną stopą**, która pasuje tylko do swojego gniazda:

  | Podróżnik | Stopa | Wymiar stopy | Gniazdo (luz +0,3 mm na stronę) |
  |---|---|---|---|
  | 1 min | koło | Ø 30 | Ø 30,6 |
  | 2 min | kwadrat | bok 28 | bok 28,6 |
  | 5 min | trójkąt równoboczny | bok 36 | bok 36,6 |
  | 10 min | sześciokąt foremny | bok 16 (27,7 między ściankami) | bok 16,35 |
  | **Latarnia** | prostokąt | 50 × 14 | 50,6 × 14,6 |

  Wymiary dobrane tak, że **żadna stopa nie wejdzie w cudze gniazdo** (koło nie wejdzie w kwadrat ani sześciokąt, bo Ø 30 > 28,6 i > 28,3; narożniki kwadratu i sześciokąta wystają poza koło; trójkąt jest za duży do każdego innego gniazda, a inne stopy za szerokie do trójkąta). Gniazda płytkie, ok. 3 mm.
- **Czujniki**: w każdej stopie **jeden taki sam magnes 6×3** na środku (w trójkącie w środku ciężkości), pod każdym gniazdem **jeden cyfrowy hall (A3144)**. Gniazdo samo mówi, który to pionek — nie trzeba rozróżniać magnesów.
- **Latarnia (decyzja 2026-11-30)**: piąty pionek, fizycznie noszony tam i z powrotem. Przejście liczy się tylko, gdy latarnia leży na moście razem z podróżnikami (1 lub 2). Wąska stopa 50 × 14 nie wejdzie w żadne inne gniazdo, a żaden podróżnik nie zmieści się w gnieździe latarni.
- **Jak liczy maszyna** (program wieży): przejście = pionki położone na moście (z latarnią) i zdjęte z niego. Gdy most się opróżni, maszyna dolicza czas najwolniejszego z nich i zmienia stronę latarni (kierunek przejść na zmianę: tam, z powrotem, tam…). Pamięta, kto jest po której stronie.
  - Więcej niż 2 podróżników na moście naraz, przejście bez latarni, pionek albo latarnia wzięte nie z tego brzegu albo przekroczone 17 min → **portal się zamyka**: wieża mruga na czerwono, wszyscy wracają na brzeg „teraz”, czas od zera.
  - Czas na bieżąco: na telefonach („minęło 12 z 17 minut”) i/lub paskiem na wieży.
  - Wszyscy na brzegu „2059” w ≤ 17 min → serwo otwiera **szufladkę z kołem 3**.
- **Gong (decyzja 2026-11-30)**: gdy pionek albo latarnia dotknie gniazda, wieża od razu daje krótki gong — gracze wiedzą, że ruch jest zarejestrowany. Zdjęcie z mostu (zaliczone przejście) = drugi, niższy dźwięk + nowy czas. Błąd = osobny dźwięk „portal się zamyka”.
- Rozwiązanie: 1+2 tam (2), 1 wraca (1), 5+10 tam (10), 2 wraca (2), 1+2 tam (2) = 17 — za każdym razem z latarnią.
- Kształty i modelowanie pionków: do osobnego omówienia z autorem.

## Ustalenia z 2026-11-30 (wieczór)
- **Sowa otwiera wieżę**: kulka pod stopą Sowy zwalnia mechaniczny zatrzask (propozycja z gniazdem i popychaczem), wieżę podnosi się ręcznie, a **pod wieżą leży zagadka** (list jest już w paczce).
- **Pierwiastki w skrytkach**: w każdej skrytce **po 2–3 płytki** (10 płytek: 7 właściwych + 3 zmyłki). Rozkład na skrytki do ustalenia.
- **Wyblakłe zdjęcie pokazuje ukryty Kogut** (totem do kroku 12), a nie koło 6. Sowa jest pod ręką od początku (labirynt), Koguta trzeba znaleźć.
  - **Potwierdzone 2026-11-30**: rozważana zamiana (Kogut pod cylindrem, Sowa ukryta) odrzucona — gracze mogliby za wcześnie dostać się do wieży. Zostaje: **Sowa pod cylindrem** przed wieżą (labirynt, odblokowanie wieży), **Kogut w doniczce**, a śrubokręt do góry wieży jest **na końcu pręta-zawleczki** (cegiełka na boku wieży, decyzja z tego samego wieczoru).
- **Decyzja: pierwiastki zamiast kół zębatych** w schowku (krok 10). Przekładnia zostaje jako druga zagadka Fizyka (schemat przekładni wieży) — **usunięta 2026-12-01**, korba obraca teraz wskazówki zegara (krok 8). Dawny krok 16 (obwód) połączony ze schowkiem — gra ma 17 kroków.
- **Logowanie na samym początku** (decyzja): login do gry jest na spalonym liście z paczki.

## Ustalenia z 2026-11-30 (popołudnie)
### Sieć maszyny i PIN
- **Nazwa sieci jest potrzebna**: bez połączenia z siecią maszyny nie działają transmisje ani talenty. Kartka z nazwą sieci jest w paczce.
- **Nazwa sieci = nazwa firmy kurierskiej: Chronos Ekspres** (np. sieć `Chronos_Ekspres`).
- **Hasło Wi-Fi (decyzja)**: kurierka (głos kobiecy) dzwoni i mówi, że z pytaniami można dzwonić — numer **205 920 360** jest na jej wizytówce (od 2026-12-02 nie pada w nagraniu) i to hasło do sieci maszyny. Numer jest wymyślony (zaczyna się od 20, takiego numeru kierunkowego w Polsce nie ma). Kurierka mówi, że „ten numer pomaga otwierać różne drzwi”, ale **wykorzystany jest tylko raz — przy Wi-Fi**. Gracze muszą sami wpaść, że numer to hasło.
  - **Technicznie (decyzja 2026-12-01): prawdziwe Wi-Fi z hotspota komórki** mistrza gry (sieć `Chronos_Ekspres`, hasło 205920360). Gracze łączą się w ustawieniach telefonu, potem skanują QR. Udawana lista sieci w stronie gry jest wyłączona (`WIFI.wStronie` w `common.js`, można włączyć z powrotem).
  - Uwaga: telefon z włączonymi danymi komórkowymi otworzy grę i bez tej sieci, więc zagadkę da się ominąć. Warto, żeby spalony list mówił, że „maszyna odpowiada tylko w sieci Chronos Ekspres”.

### Zagadka matematyczna — dwa warianty
- **A**: kartka z zagadką leży w jednej skrytce i służy do otwarcia innej.
- **B** (autor, **wybrany**): **Logik** skanuje telefonem jakiś przedmiot. Po wpisaniu hasła przedmiot udostępnia **każdemu graczowi jedną linijkę** zagadki (7 warunków z pierwiastkami rozdzielonych między telefony). Gracze **spisują je na kartkę i rozwiązują razem**. Końcowy kod (◎ ▣ / ⊠ ⦶ = 96 / 34) **wpisuje się gdzieś** — do ustalenia gdzie.
- Rozwiązanie: Os 9, Re 3, Nb 6, Ir 4 (te same wartości porządkują fragmenty rdzenia w kroku 16).

### Pierwiastki (nowy pomysł autora; od 2026-12-03 baterie — patrz „Schowek — pierwiastki”, wersja 3)
- W trakcie gry gracze **zbierają kwadratowe płytki pierwiastków**, jak z układu okresowego (symbol, np. C, N, O).
- **Decyzje (autor):** talent Konstruktor → **Fizyk**. Pierwiastki **zastępują naprawę obwodu** (krok 16), ale obwód zostaje: **każdy pierwiastek łączy się kabelkiem z jego liczbą atomową**. Gracze znajdują **7 płytek**.
- **Sloty są ponumerowane 1–7.** Kolejność płytek w slotach wyznacza **Fizyk po zeskanowaniu związku chemicznego** (AR na wzorze związku) **albo z nagrania** — do wyboru.
- Liczby atomowe pokazuje telefon Fizyka (AR nad płytką); gracze łączą kabelkiem gniazdo slotu z zaciskiem właściwej liczby (zaciski z liczbami, kilka nadmiarowych).
- **Rozpoznawanie płytek — rezystor w płytce (decyzja 2026-12-01)**: w każdej płytce schowany rezystor o innej wartości, nóżki do **2 metalowych pól na spodzie** (główki mosiężnych gwoździków albo 2 małe magnesy neodymowe — niklowane, przewodzą i same „wciągają” płytkę na miejsce). W każdym miejscu **2 styki** (pogo pin albo magnesy / stalowe śrubki naprzeciw pól).
  - Pomiar: ESP podaje 3,3 V przez stały rezystor **10 kΩ** (w schowku) → styk → rezystor płytki → masa; mierzy napięcie między nimi: **U = 3,3 · Rx / (10 kΩ + Rx)**. Multiplekser **CD74HC4067** przełącza po kolei 10 miejsc na jedno wejście ADC (ESP32-C3 w schowku); pusty slot = 3,3 V.
  - Wartości (różnica sąsiednich ≥ 0,22 V, szum i tolerancja 5 % to kilka setnych): **Ruten 1 kΩ (0,30 V), Tellur 2,2 kΩ (0,60 V), Prazeodym 3,3 kΩ (0,82 V), Dysproz 4,7 kΩ (1,06 V), Iterb 6,8 kΩ (1,34 V), Hafn 10 kΩ (1,65 V), Bizmut 15 kΩ (1,98 V), Samar 22 kΩ (2,27 V), Gadolin 33 kΩ (2,53 V), Tul 68 kΩ (2,88 V)**. Okno rozpoznania ±0,1 V.
  - Kabelki do okienek z liczbami sprawdzane osobno (jak dotąd). Płytka na złym miejscu → wieża może od razu dać niski ton.
- 7 kabelków leży w szufladce po totemach (zamiast mosiężnych mostków).
- Pasuje do fabuły: antidotum ANT-36 to związek chemiczny, a 7 płytek to jego „przepis”.
- **Zestaw (decyzja: mniej znane, dziwne nazwy):**

  | Pierwiastek | Symbol | Liczba atomowa |
  |---|---|---|
  | Ruten | RU | 44 |
  | Tellur | TE | 52 |
  | Prazeodym | PR | 59 |
  | Dysproz | DY | 66 |
  | Iterb | YB | 70 |
  | Hafn | HF | 72 |
  | Bizmut | BI | 83 |

  **Symbole na płytkach WIELKIMI literami (decyzja autora 2026-12-02)**: RU, TE, PR, DY, YB, HF, BI (i SM, GD, TM) — gracze mogą pomyśleć, że to litery do ułożenia słowa, więc zagadka jest trudniejsza. Rozwiązanie się nie zmienia.

  **+ 3 pozostałe płytki**: **Samar** SM 62, **Gadolin** GD 64, **Tul** TM 69 — razem **10 płytek** i **10 okienek** z liczbami atomowymi (44, 52, 59, 62, 64, 66, 69, 70, 72, 83). **Gadolin to ukryty ósmy pierwiastek** — w kroku 10 wygląda na zmyłkę, w finale okazuje się potrzebny (awaria reaktora). Prawdziwe zmyłki: Samar i Tul.
  Do ustalenia: gdzie gracze znajdują każdą płytkę.

## Transmisje i archiwum (2026-11-30, pełne teksty w docs/transmisje.js)
- **Po podniesieniu wieży (krok 5)** dłuższa transmisja (ok. 1,5 min): Zegarmistrz zagadkowo zapowiada, co czeka graczy (most, zegary, zdjęcie, serce z materii, korba, znaki na wieży, dzień i noc, niebo, cztery fragmenty), na końcu: wieża otworzyła panel, za nim strona z dziennika i pięć pierścieni.
- **Artykuły z archiwum między zagadkami** (po 10 zdań; wycinki bez dźwięku, nagrania radia czyta spikerka): Kronika Dnia / Radio Kronika (nazwy wymyślone), firma **Aurelis Biomedica** (wymyślona), wirus **CH-36** z projektu **„Chimera”**.
  | po kroku | co | o czym |
  |---|---|---|
  | 6 kryptex | 📰 12.03.2029 | Ikcelug odchodzi z Aurelis Biomedica, przerwany projekt „Chimera” |
  | 7 most | 📻 27.09.2033 | laboratorium w górach, „przestał widzieć w ludziach ludzi” |
  | 8 zegary | 📰 14.06.2036 | wybuch zarazy w piątek 13., CH-36, Ikcelug zniknął |
  | 10 pierwiastki | 📻 3.11.2036 | młoda badaczka, 7 rzadkich pierwiastków, pierwsza próbka ANT-36 (data dla planet) |
  | 12 tabliczki | 📰 15.06.2041 | Złoty Medal Ocalenia, wycinek urwany na „dr hab. O” |
  | 13 totemy | 📻 9.10.2058 | Zegarmistrz i Regulator Strun Czasu, reaktor łukowy |
- **Epilog** (3 min po końcu, Gracz 1) ma nagranie: w miejscu imienia przyjaciela sygnał się urywa (szum), imię jest tylko na ekranie — żeby nie było go w publicznym pliku.
- Make Rebirth: tabela „Dźwięki i wycinki po kolei” z odsłuchem nagrań i podglądem wycinków.

## Zegary, które kłamią — wersja z korbką (decyzja autora, 2026-12-01)
Zagadka daje **zmienną x** (przesunięcie w minutach, np. **15**), a z niej prawdziwą godzinę.
- **Trzech graczy** widzi na telefonie po **jednej tarczy**: zegar A „**spieszy się o 2x**”, zegar B „**o 5x**”, zegar C „**o 4x**”. Każdy pokazuje prawdziwą godzinę przesuniętą o swoje 2x / 5x / 4x minut. Bez x nie da się jej policzyć.
- **Czwarty gracz** najeżdża aparatem na **tarczę zegara bez wskazówek** wydrukowaną na planszy (znacznik AR) i widzi na niej **wskazówki w AR**. **Wskazówki obraca fizyczna korba w boku wieży** (decyzja 2026-12-01, zamiast wirtualnej korbki): ktoś kręci, wieża liczy obroty i wysyła je do telefonu, wskazówki w AR idą za korbą; **stukot zegara i szum mechanizmu daje głośnik wieży**.
- Gdy kręci, **na planszy drugi zegar** (cyfrowy albo wskazówkowy, sterowany przez wieżę) **przesuwa się razem z nim**.
- Cel: ustawić w AR **godzinę z logo Chronos Ekspres** (wizytówka). Wtedy drugi zegar pokazuje godzinę **przesuniętą o x** — gracze widzą różnicę i znają x.
- **Rozwiązanie**: każdy z trzech graczy wpisuje na swoim telefonie **prawdziwą godzinę** (jego zegar − 2x / 5x / 4x). Krok zalicza się, gdy **wszyscy trzej** wpiszą dobrze → szufladka z 3 płytkami.
- Przykład: x = 15, prawdziwa 7:20 → zegary pokazują 7:50 (2x), 8:35 (5x), 8:20 (4x).
- **Zbudowane w grze (2026-12-01)**: telefony A–C (tarcza + pole na godzinę, krok zaliczony po 3 dobrych odpowiedziach), zegar w AR `docs/zegar.html` (wskazówki idą za `zegary/korbka`, które zapisuje wieża; 1 obrót korby = 1 godzina, 1 klik mikrostyku = 5 min, dźwięk z głośnika wieży; korbka na ekranie tylko jako symulacja: piaskownica, gra `test`, `?sym=1`), na razie z **testową tarczą** `docs/ar/zegar-test.png`/`.pdf`. Test: panel → **PIASKOWNICA** → „Zegar z korbką (AR)”.
- Przyjęte na teraz (do zmiany): godzina z logo **3:35** (`ZEGARY.logo` w `common.js`; zmiana 2026-12-01 — 10:10 jest zbyt powszechna, wizytówka poprawiona), **x losowane** z 10 / 15 / 20 min, prawdziwa godzina losowana co 5 min, **przy 3 graczach korbką kręci gracz A** (ma też swój zegar).
- Do zrobienia: docelowa tarcza do druku (+ znacznik `ar/zegar.mind`), drugi zegar na planszy sterowany przez wieżę (czyta `zegary/korbka`, pokazuje korbka + x).
- Technicznie: tarcza na planszy → znacznik `.mind` (z gotowej grafiki), obroty fizycznej korby (enkoder w wieży) → baza (`zegary/korbka`) → wskazówki w AR, wieża przesuwa drugi zegar (silnik krokowy albo wyświetlacz); telefony graczy A–C pokazują tarcze i pole na godzinę.

## Finał z awarią reaktora (decyzja autora, 2026-12-01)
- Po ułożeniu 4 fragmentów rdzeń zaczyna się rozświetlać… i **nagle wszystko mruga i gaśnie**. Słychać **opadający ton wyłączanej maszyny** (telefony: `Snd.powerDown`, ekran mruga kilka razy — wolno, bez stroboskopu — i gaśnie; wieża: pasek LED i światła mrugają i gasną, z głośnika ten sam opadający ton).
- Przychodzi **transmisja awaryjna** (z lektorem, `audio/18_awaria.wav`): „Motyla noga, zapomniałem, zapomniałem! Na końcu był jeszcze jeden pierwiastek. Nie pamiętam jego nazwy, ale pamiętam liczbę atomową: 64. Szybko, szybko, nie mamy czasu! Bez niego reaktor nie utrzyma mostu… Działajcie! Działajcie!” (dwa razy, coraz wyżej i szybciej)
- Gracze szukają baterii o liczbie 64 (**Gadolin**, telefon Fizyka pokazuje liczby atomowe) i wpinają ją **na jej miejsce w szeregu malejących liczb atomowych** — między DY 66 a PR 59, więc PR, TE i RU przesuwają o jedną kostkę (od 2026-12-03; wcześniej płytka na ósme miejsce i przewód do okienka 64).
- Wtedy **maszyna znowu się włącza**: słychać **buczenie reaktora** (telefony: `Snd.reactorHum`, ciepła poświata; wieża: światła wracają, buczenie z głośnika), otwiera się **płaska szuflada z 4 kartami talentów** i przychodzi transmisja „Słyszycie? Reaktor znowu buczy! Ale most w czasie wciąż jest zamknięty…” (z lektorem, `audio/20_most.wav`). Dalej: „Most w czasie” niżej.
- W grze: krok `awaria` (po `fragmenty`, przed `reaktor`), `OSTATNI` w `common.js`. Wieża zalicza krok, gdy w kostkach jest BI HF YB DY GD PR TE RU (albo mistrz gry w panelu).

## Brama czasu — finał na tkaninie (propozycja 2026-12-01, „zobaczymy, co wyjdzie”)
Tkanina, w którą była zawinięta paczka, wraca na końcu jako **mapa mostu**. Gracze mają ją od pierwszej minuty i nie wiedzą, że to najważniejszy rekwizyt.
1. **Awaria** (jak wyżej): bateria Gadolin na swoje miejsce w szeregu → reaktor znów buczy.
2. Wieża otwiera **nowy schowek: płaską szufladę w podstawie planszy** (ok. 20 × 20 × 1,5 cm, cztery karty jedna na drugiej). Szuflada jest od początku w krawędzi planszy, ale wygląda jak listwa i nie ma uchwytu; zatrzask (mikroserwo albo elektromagnes) puszcza dopiero po awarii, a sprężynka ją lekko wysuwa. Karty: **18 × 18 cm, sztywne** (druk na PCV / spienionym PCV 2–3 mm albo gruby karton laminowany matowo — muszą leżeć płasko, matowe, bez odblasków).
3. **Transmisja** (`awaria`, z lektorem): reaktor buczy, ale most jest zamknięty, Zegarmistrz potrzebuje wszystkich naraz; cztery karty, „każda jest jednym z was”; „rozłóżcie płachtę, w którą zawinąłem paczkę — ona od początku była mapą”; „jeśli choć jedno z was odwróci wzrok, most się nie utrzyma”.
4. **Karty = talenty**: klepsydra — Logik, oko — Odtwórca przeszłości, atom — Fizyk, planeta — Astronom (`TALENT_ZNAK` w `common.js`). Telefon każdego gracza mówi mu, która karta jest jego („Twoja karta: oko”). Przy 3 graczach ktoś ma 2 talenty i kładzie 2 karty. Pola na tkaninie mają te same znaki, więc samo kładzenie jest proste — trudność to **zgranie czterech osób**.
5. **Wszyscy naraz patrzą przez telefony** (`tkanina.html`, przycisk w grze „Soczewka czasu: tkanina”): każdy telefon widzi tkaninę i karty, sprawdza, czy leżą na swoich polach (±12 cm), i co sekundę zgłasza to w bazie. **Kryształ ze słupem światła wyrasta nad kartą, gdy tylko telefon ją rozpozna** (z krótkim mechanicznym szczękiem i sykiem). Gdy zgłaszają się **wszyscy gracze naraz** (ostatnie 5 s), na każdym telefonie rusza ta sama **sekwencja ok. 30 s** (2026-12-01): **0–4 s** promienie z kryształów zbiegają się do środka; **4–16 s** maszyna **wysuwa się z tkaniny i jedna część z drugiej** (jak transformer, nic nie pojawia się nagle): płyty podstawy wyjeżdżają spod tkaniny jedna po drugiej, z podstawy wysuwają się kolumny i tłoki, ze środka wyjeżdża obracająca się platforma, trzy bębny wysuwają się jeden z drugiego jak teleskop, płyty pancerza wyjeżdżają spod bębna i podnoszą się do pionu, z bębna wyjeżdżają koła zębate, na końcu z wieży wysuwa się korona i iglica (wieża ok. 1 m; w AR część pod tkaniną zasłania niewidoczna „zasłona”); **14,5–18 s** zapala się rdzeń w komorze między kolumnami; **18–29 s** na tle rdzenia **ledwo widoczny, rozmyty cień człowieka (Zegarmistrz) macha na pożegnanie** i znika (`?cien=0.7` = mocniejszy, do strojenia). Na końcu krok `reaktor` się zalicza i pojawia się „Wróćcie do gry”. **Dźwięk: metal i mechanika, prawie bez muzyki** (telefony grają razem, liczą czas od tego samego zapisu w bazie): pomruk maszyny, seria szczęków na początku przemiany, przy każdej części wycie serwa, grzechotka zębatek, syk hydrauliki i na końcu ruchu metaliczne uderzenie (nieharmoniczne); rdzeń: narastający szum i trzaski; przy cieniu głuchy, głęboki huk. Każdy telefon losuje trochę inne wysokości, więc razem brzmi pełniej. Czekanie: telefon, który widzi dobry układ, cicho buczy i tyka (każdy gracz w innym tempie).
   - **Bardziej jak przemiana z filmów (autor, 2026-12-01; dźwięki z filmu wzorem, nie kopią — wszystko generowane w telefonie)**: na początku **fala 20 klapek** wyskakuje z tkaniny wokół podstawy jak domino; każda część najpierw się **wysuwa, potem obraca z lekkim przestrzeleniem i podskakuje przy zablokowaniu** (kolumny wykręcają się w górę); **kaskady szybkich metalicznych kliknięć** (najpierw coraz szybsze, potem zwalniają, ton rośnie) na starcie, przy klapkach, kolumnach, platformie, pancerzu i koronie; zablokowanie = **trzask zapadki + ciężkie basowe „chunk”** (bas z przesterem, żeby był słyszalny też w małym głośniku telefonu); **16,0 / 16,35 / 16,7 s trzy zatrzaśnięcia całej wieży** (wieża drga), mocniejszy bas przy huku 18 s.
6. **Wieża** (czyta `tkanina/ozyla` albo zaliczony krok): otwiera **rdzeń z fiolką**, światła i buczenie na pełną moc. Przychodzi **ostatnia transmisja** („Widzę was! Most stoi. Przeszedłem. Udało się!…”, imię naukowca, dyplom, fiolka), 3 minuty później epilog.
- Test: panel → PIASKOWNICA → „Uruchom zagadkę” → „Brama czasu” (4 telefony), albo „Tkanina (AR)” (`?pokaz=1`, jeden telefon, przyciski symulacji).
- **Aparat i rozpoznawanie (poprawki 2026-12-02 po próbie autora: obraz rozciągnięty, mocna perspektywa, AR nie łapie)**:
  - MindAR brał wymiary obrazu z aparatu raz, na starcie (640 × 480); gdy telefon zaraz potem zmieniał rozdzielczość albo orientację, klatki do rozpoznawania były **rozciągnięte**. Do tego zakładał pole widzenia 45° wzdłuż pionu obrazu, a pionowo trzymany telefon ma ok. 66° — przy patrzeniu z ukosa poza się nie zgadzała.
  - Teraz `docs/ar-kamera.js`: **1280 × 720**, start dopiero, gdy wymiary obrazu się ustabilizują, **restart po obrocie telefonu**, **prawdziwe pole widzenia** (66°, `?fov=` zmienia). `?diag` w adresie pokazuje w rogu rozdzielczość, fov, klatki/s i które znaczniki widać — do sprawdzania na telefonie; `?kam=640` wraca do 640 × 480.
  - **Nadal mocna perspektywa (autor, 2026-12-02)** → najpewniej telefon włączał **obiektyw ultraszerokokątny** (Samsung w Chrome, iPhone z kilkoma obiektywami robią tak przy „aparat tylny”). Teraz `ar-kamera.js` sam wybiera **główny** tylny aparat (pomija ultra/tele/podwójne), a gdy tylnych jest kilka, w lewym dolnym rogu jest przycisk **„Zmień aparat (1/3)”** — wybór telefon zapamiętuje. `?diag` pokazuje nazwę włączonego aparatu.
  - **9. znacznik: cała tkanina** (`ar/tkanina-cala.png`) — łapie się z daleka, z wysokości stojącego; z bliska lepsza ćwiartka.
  - **Każdy pilnuje swojej karty**: karta rozpoznana dobrze na którymkolwiek telefonie trafia do bazy (`tkanina/karty/{0..3}`, ważne 10 s), więc nikt nie musi obchodzić aparatem wszystkich czterech. Warunek „wszyscy” zostaje: każdy telefon musi w tej chwili widzieć tkaninę, a wszystkie 4 karty muszą być potwierdzone. Podpowiedź na ekranie: „Kucnij przy swojej karcie i trzymaj telefon nad nią, aparatem w dół (ok. pół metra)”.
  - **Poprawka 2026-12-03 („problem z wystartowaniem czterech elementów”) — sprawdzone sztucznym aparatem (obraz tkaniny z kartami w Chrome)**:
    - **Przyczyna 1**: MindAR szuka znaczników po kolei (najpierw 4 ćwiartki, potem karty, cała tkanina) i śledzi najwyżej 3 naraz. Nad tkaniną **3 miejsca zajmowały ćwiartki, więc kart nie szukał wcale**. Teraz karty są szukane pierwsze, a tkanina tylko wtedy, gdy żaden jej znacznik nie jest śledzony (1 miejsce tkanina + 2 karty).
    - **Przyczyna 2**: ćwiartka z kartą na środku jest rozpoznawana kilka razy na sekundę, ale **tracker MindAR gubi ją w następnej klatce** (karta zasłania jej środek) — tkanina nigdy nie była „widziana” razem z kartą. Teraz położenie tkaniny bierze się prosto z rozpoznania (ważne 0,7 s, telefon trzymany w miejscu).
    - Wynik na obrazie testowym: karta zaliczona, gdy kadr ma **70–100 cm szerokości** (telefon **ok. 55–75 cm nad tkaniną**; na próbie A4 ok. 21–29 cm), błąd 0–2 cm od pola. Z bliższa (kadr 60 cm) widać kartę, ale za mało tkaniny — podpowiedź „Podnieś telefon wyżej (ok. 70 cm nad tkaniną)”. Z wysokości stojącego (kadr 1 m+) karty są za małe.
    - **Karta zaliczona zostaje** (kryształ świeci dalej, `tkanina/karty/{i}` > 0) — nikt nie musi już pilnować karty aparatem. Odlicza się tylko, gdy któryś telefon zobaczy ją wyraźnie w złym miejscu (> 22 cm od pola przez ok. 1 s). Sprawdzone: karta II na polu I → 51–57 cm, nie zaliczona.
    - Gdy wszystkie 4 płoną: „Cztery znaki płoną! Skieruj aparat na tkaninę (z góry, z ok. metra), razem z resztą.” — dalej jak było (wszyscy gracze naraz widzą tkaninę → sekwencja).
    - Tolerancja pola **±12 cm** (było 9; pola są 51 cm od siebie). `tkanina.html?pokaz=1&diag` pokazuje w rogu: skąd tkanina (ćwiartka / „rozpozn.”), które karty widać, odległość od pola i które zaliczone.
- **Do ustalenia**: gdzie dokładnie szuflada (która krawędź planszy, czy zmieści się pod schowkiem), czy karty mają też coś z tyłu (np. imię talentu), co jeśli tkanina zostanie złożona po kroku 3 (transmisja każe ją rozłożyć — wystarczy); próba rozpoznawania na podłodze (`docs/ar/tkanina_test_A4.pdf`).

## Wyblakłe zdjęcie — figurka ze schowkiem (decyzja autora, 2026-12-02)
- Zdjęcie to **prawdziwy pokój, w którym gracie** (z półkami po lewej). Na dolnej półce, obok figurki kota, stoi mała **figurka Dr Dooma** (zielona). Autor wydrukuje ją od nowa **z gwintem i schowkiem w środku**.
- Odbitka do druku: **bardzo wyblakła**, sepia, plamy i rysy (`docs/ar/zdjecie.png`, `rekwizyty/zdjecie_do_druku.pdf` — 15 × 10,5 cm). Po odtworzeniu w AR (Odtwórca) zdjęcie **nie wraca do oryginału**, tylko wygląda jak **przerysowany rysunek** (kontury tuszem, płaskie kolory), a figurka jest **zakreślona czerwonym kółkiem ze strzałką** i wskazana złotym pierścieniem (`zdjecie-pelne.png`, miejsce w `zdjecie.json`).
- Zdjęcia w ramkach na półkach są rozmyte (repo jest publiczne). Oryginał: `rekwizyty/zdjecie_zrodlo_PRYWATNY.jpg` (tylko lokalnie). Generator: `rekwizyty/generuj_zdjecie.py`.
- Znacznik: telefon uczy się odbitki sam przy pierwszym uruchomieniu (kilka sekund, wynik w pamięci telefonu), dopóki nie ma gotowego `docs/ar/zdjecie.mind`.
- **Figurka ze schowkiem (zrobione 2026-12-02)**: chibi Dr Doom (MakerWorld, autor darkovy). Jego okrągła podstawa ma tylko ~5,7 mm, a nad nią są wąskie nogi, więc **schowek jest w nowym cokole**: podstawa przedłużona w dół o 14 mm (ten sam promień, ozdobny pierścień na łączeniu), figurka ma teraz 99 mm wysokości. **Od spodu wkręcana zakrętka** (gwint 2 mm, luz 0,3 mm) z rowkiem na monetę, w środku kubeczek. Miejsce w środku ok. **12–13 cm³** (komora Ø35 mm, wnętrze ok. 16 mm wysokości; przez otwór przejdzie rzecz do Ø32 mm). Pliki do druku: `_MEGA/Bambu/39 figurki/Doom_schowek_figurka.stl` i `Doom_schowek_zakretka.stl` (model jest cudzy, więc nie ma go w repo); generator `cad/doom_schowek.py`.
- **Wszystko do druku w jednym pliku (2026-12-02):** `_MEGA/Bambu/39 figurki/Doom_i_korba_do_druku.3mf` (poza repo — figurka jest cudza): figurka, zakrętka, ramię i rączka korby ułożone na jednym stole, spodami w dół.
- Druk: figurka pionowo jak oryginał; komora ma sufit ze skosem 45° i mostem Ø25 mm, więc **w komorze nie potrzeba podpór** — w Bambu dać blokadę podpór w otworze (otwór stoi na stole, podpory „tylko od stołu” by go zapchały). Zakrętka rowkiem do stołu.
- **W schowku jest korba (decyzja autora 2026-12-02)**, w dwóch częściach — dlatego **zdjęcie jest teraz krokiem 9, a zegary 10** (najpierw trzeba znaleźć korbę). Model: `cad/korba.py` → `cad/stl/korba/korba_ramie.stl`, `korba_raczka.stl`.
  - **Zmiana po wydruku próbnym (2026-12-03): korba JEDNOCZĘŚCIOWA** — ramię 17 mm, nieruchomy uchwyt, od tyłu **kwadratowy czop 6 × 6 × 7** z magnesem 3×2; w wieży **klocek-gniazdo** (jak nakrętka śruby wieży, `cad/stl/korba/korba_gniazdo.stl`). Mieści się w figurce (z nową zakrętką). Opis poniżej (czop D, rączka na kołku) jest nieaktualny.
  - **Ramię (zmiana autora 2026-12-02: czop zamiast gniazda — z wieży nic nie wystaje)**: 20 mm między osiami (korba „jak w pozytywce”), płaskie 4,5 mm, piasta-dystans Ø12 × 3 mm, z niej wystaje **czop D** (**Ø6 ze ścięciem na 5,0 mm**, minus 0,15 mm luzu, długość 8 mm, fazka) z **magnesem 3×2** w czole. W wieży: **gniazdo D Ø6 / 5,0, głęb. min. 8,5 mm** w czole osi mechanizmu (oś równo ze ścianą), na dnie drugi magnes 3×2 — korba trzyma się sama, a da się ją wyjąć. Ramię 30 × 12 × 15,5 mm. **Mieści się w figurce** (sprawdzone: `python cad/korba.py --schowek`): ramię płasko na dnie kubeczka zakrętki czopem do góry, rączka leży wzdłuż ramienia obok czopa — ciasno, ok. 0,3 mm luzu przy czopie.
  - **Rączka**: beczułka Ø9 × 14 mm z **rozciętym kołkiem z zadziorem** — wciska się w otwór Ø4,0 w ramieniu (klik) i obraca swobodnie.
  - **Sprawdzone na bryłach**: ramię leży płasko w kubeczku zakrętki, rączka w poprzek na nim, bez kolizji ze ściankami (nad rączką 0,9 mm zapasu). Druk: ramię przodem (magnes) do stołu, rączka pionowo kołkiem do góry; kołek najlepiej z PETG (sprężynuje).
  - Transmisje: po moście „Wróćcie do zdjęcia z kryptexu”, po zdjęciu „Mój mały strażnik w zielonym płaszczu pilnował korby… Złóżcie ją” i wstęp do zegarów, po zegarach zapowiedź pierwiastków (nagrania 07, 08, 10, 11 nowe).
  - **Kogut** (totem) nie mieści się już w figurce — **nowa kryjówka do ustalenia**.

## Wydruki próbne — poprawki (2026-12-03)
- **Figurka Dooma**: gwint za ciasny → nowa **zakrętka** (luz +0,2, pierścień gwintu o połowę niższy, rowek na monetę +0,5 mm); figurka bez zmian. Zakrętka v2 pasuje dobrze, ale figurka pękła przy odkręcaniu poprzedniej → **figurka v3**: nowa figurka do zakrętki v2, **gwint w drugą stronę**, szczelina pod spodem 11 × 1,2 mm **na wylot** (`Doom_i_korba_do_druku.3mf`). Zazębienie gwintu tylko ok. 0,3 mm — jeśli zakrętka będzie wypadać, cofnąć część luzu.
- **Korba**: jednoczęściowa z kwadratowym czopem, w wieży klocek-gniazdo (`cad/korba.py`).
- **Śruba wieży**: bez łba i kołnierza (gwint + trójkątny trzpień), gwint w przeciwnym kierunku; trzpień nie większy niż segment (Ø opisany 9,2).
- **Segmenty anteny**: okrągłe, łączenie kwadratowe o 1 mm głębsze, kieszenie magnesów +0,1 mm na średnicy; dwa warianty: **A** magnes Ø6,9 × 2,2 (segment Ø11) i **B** dwa magnesy Ø2,9 × 3,9 (segment Ø9,5, polecany). Trójkąt klucza bez zmian (pasował).
- **Postument totemów**: kieszeń magnesu głębsza o 1 mm, **dekielek na cały spód** Ø30 × 1 z fazką 1 mm.
- **Decyzje autora 2026-12-04**: antena — **wariant B** (magnesy Ø2,9 × 3,9; kieszeń +0,05 mm wyżej, bez otworów na kołki); **śruba wieży OK**; **gniazdo magnesu w Sowie i Kogucie OK**; mikroprzełącznik z rolką do 10 tabliczek (wyżej, „Pudełko”).
- **Testy drugiej serii (2026-12-03)**: dekielek totemów (Ø30 × 1 z fazką) — **OK**; korbka — **OK**, tylko klocek-gniazdo w wieży o 0,1 mm luźniej (luz 0,3 na stronę, otwór 6,6); śruba wieży z trójkątnym trzpieniem — **OK**; segmenty anteny — autor sprawdzi po wklejeniu magnesów.
- **Bateria**: wyszła dobrze — bez zmian. Nowa **wersja 3** do druku pionowego (`cad/bateria_v3.py`): jak v1 + na bokach bez napisów po 5 delikatnie wypukłych nitek jak żyły — przez całą wysokość, bez zakończeń, splatają się (pomysł autora).
  - **2026-12-04**: kolorowanie malowaniem nie wyszło (litery białe, żyły z przerwami) → **3 grubsze żyły** i **napis + żyły jako osobne części** w drugim kolorze; napis przez całą ściankę (z diodą w środku może świecić, jeśli z przezroczystego filamentu).

## Odrzucone
Fałszywe koła, piksele w AR, latarka/konstelacja na suficie, zegar binarny, klepsydry, mata z 6 ścianek.

## Otwarte (stan 2026-11-30)
- **Brama czasu (finał na tkaninie)**: miejsce płaskiej szuflady na karty w planszy, materiał kart; próba druku i rozpoznawania na podłodze (`docs/ar/tkanina_test_A4.pdf`).
- **Specjalna karta AR Fizyka** (symbole pierwiastków w kolejności + liczby atomowe).
- **Spalony list**: treść i co daje w grze (dziś krok 5 nic nie otwiera) — „później”.
- **Pudełko Atlas**: zaprojektować pudełko ze wzorkami (zmieści się obok kryptexu pod górą wieży), z wzorków znacznik AR i podpiąć Atlas nieba pod skan (tylko Astronom). Grafika pierścienia planet na ściance już nie musi być znacznikiem.
- **Zagadka matematyczna** (wariant B, Logik): jaki przedmiot skanuje, jakie hasło odblokowuje linijki, gdzie wpisuje się kod 96 / 34.
- **Baterie z pierwiastków (2026-12-03)**: gdzie leży każda bateria; kolory 10 baterii; **śrubokręt: ?** (może zamiast kostek złączki Wago — wtedy bez śrubokręta); wydruk testowy baterii (`cad/bateria.py`): luz zakrętki, czy światło LED przechodzi przez ściankę i litery; Gadolin w awarii na swoje miejsce czy na koniec; próba LED w baterii na płytce stykowej; ESP32-S3 w schowku zamiast C3.
- **Antena — test 2026-12-03** (`cad/antena_test.py`): czy magnesy Ø6,9 × 2,2 trzymają przez 2 × 0,8 mm ścianki; luz czopa 0,2; trójkątny klucz na trzpień; gwint śruby; potem długości segmentów i polaryzacja magnesów (w każdym segmencie oba magnesy tym samym biegunem w stronę czopa).
- **Tabliczki**: jakie symbole i co pokazuje AR Astronoma.
- **Wyblakłe zdjęcie** (zrobione 2026-12-02, figurka ze schowkiem i korbą też): inicjał siostry; **gdzie teraz Kogut** (w figurce jest korba); gniazdo korby w wieży: D Ø6 (ścięcie 5,0), głęb. min. 8,5 mm, magnes 3×2 na dnie (korba ma czop, z wieży nic nie wystaje).
- **Click (zatrzask push, 2 szt., wymiary autora)**: korpus 7,8 mm szer. × 15 mm, całość 19,8 mm, płytka zaczepu 21 mm. **Decyzja autora 2026-12-02: jeden click otwiera wieżę (antena), drugi wysuwa śrubokręt (żółta cegła).** **Od 2026-12-02 na razie bez zastosowania**: wieżę blokuje śruba wykręcana śrubokrętem z segmentów, a kryptex odsłania serwo.
- **Pod wieżą**: jaka zagadka.
- **Złote końcówki = śrubokręt i antena (decyzja autora 2026-12-02)**: przekrój **kwadratowy** (wielokąt), żeby po złożeniu nie obracały się względem siebie — na złączach **kwadratowy czop w kwadratowym gnieździe** + magnes (sam magnes nie przeniesie obrotu); końcówka ostatniego segmentu pasuje do łba śruby (**od 2026-12-03: trójkątne gniazdo w końcówce na trójkątny trzpień łba, jak klucz trójkątny do szafek**); długość po złożeniu: dłuższa niż otwór, żeby nie wpadła; śruba blokująca wieżę (kilka obrotów, lekko), gniazda końcówek na narożnikach wieży, otwór ze złotym kołnierzem.
  - **Magnesy niewidoczne (decyzja autora 2026-12-03)**: magnesy **Ø6,9 × 2,2 mm**; segment drukowany **w dwóch połówkach** (przecięty wzdłuż), magnes w kieszeni w środku, połówki sklejone (ustawiają je kołki z filamentu 1,75) — z zewnątrz nic nie widać. Segment 12 × 12 mm, na jednym końcu **kwadratowy czop 9 × 9 × 2** (magnes w czopie pod 0,8 mm ścianki), na drugim gniazdo (magnes pod dnem) — czop przenosi obrót, magnesy trzymają; odstęp magnesów po złożeniu 1,8 mm. **Wydruk testowy**: `cad/antena_test.py` → `cad/stl/testy/antena/` (2 segmenty, końcówka-klucz z trójkątnym gniazdem, śruba z trójkątnym trzpieniem, nakrętka; segment 20 mm). Podgląd: `cad/podglad/antena_test.jpg`.
- **Żółta cegła ze śrubokrętem** — **na razie niepotrzebna (2026-12-02)**: kryptex odsłania serwo, więc śrubokręt do kryptexu nie jest potrzebny.
- **Cylinder przed wieżą**: gwint, wysokość (Sowa + 2 płytki w środku), mocowanie do planszy.
  - Pomysł autora (2026-11-30): cylinder jako **labirynt cylindryczny** (tuleja z bolcem na walcu z labiryntem, jak wydruk testowy), a przypalony list podpowiada, jak kręcić. Ryzyko: gracze zaczną kręcić od razu i pomieszają kroki. **Moja propozycja:** cylinder stoi tam, gdzie **przykrywa go leżąca wieża** — dostępny dopiero po podniesieniu wieży; labirynt **ślepy** (ukryty pod tuleją), więc bez listu (AR) praktycznie nie do przejścia.
- **Antena i podniesienie wieży — złote końcówki (decyzje autora 2026-12-01 i 2026-12-02; labirynt i kulka na razie usunięte)**:
  - Na **narożnikach wieży** jest **pięć krótkich złotych końcówek** (po jednej na każdym z 5 narożników, wyróżniają się kolorem), trzymane na **magnesach** — łatwo je zdjąć. Ich końce są magnetyczne, więc **łączą się w jedną antenę**.
  - **Przypalony list (AR, Odtwórca)**: **odręczny rysunek wieży w stylu szkiców Leonarda da Vinci** (piórko, sepia, kreskowanie, notatki lustrzane); **w części odbudowanej przez AR** widać **podświetlone końcówki** i to, że **łączą się w jeden pręt** („5 → 1”) oraz „Przypatrzcie się jej dobrze”. (Zdanie o antenie i przewyższeniu usunięte z rysunku.) Transmisja po pierścieniach uprzedza, że **list odczyta tylko jedna osoba**.
  - **Śrubokręt z segmentów (decyzja autora 2026-12-02)**: końcówki mają **przekrój kwadratowy** i łączą się magnesami tak, że **nie obracają się wokół własnej osi** — złożone tworzą **śrubokręt**. Wsuwa się go w **wyznaczone miejsce w wieży** (otwór ze złotym kołnierzem); **zamiast clicka jest tam śruba**, którą trzeba **wykręcić** — wtedy wieża staje pionowo. (Wcześniej: antena wciskała click, który zwalniał szczękę.)
  - **Potem antena na szczyt wieży (decyzja autora 2026-12-01)**: zaraz po postawieniu wieży przychodzi **rwana transmisja** („…za słaby… zasięg… muszę być… wyżej… wymyślcie coś…”, na końcu „SŁABY ZASIĘG — TRANSMISJA PRZERWANA”), a telefony pokazują „SŁABY ZASIĘG… wymyślcie, jak jej pomóc”. Gracze **montują antenę na górze wieży** (gniazdo na środku wieka, magnes trzyma antenę); **czujnik Halla** pod gniazdem wykrywa magnes w końcu anteny → ESP zalicza krok `antena` (na razie mistrz gry w panelu) → **sygnał wraca** (dopiero teraz długa transmisja z zapowiedzią gry) i **serwo się obraca i otwiera panel wieży** — za nim **kryptex** i **strona z dziennika** (decyzja autora 2026-12-02; wcześniej osobna skrytka ze stroną, a kryptex pod górą na śruby). Panel nie może zahaczać o antenę na szczycie.
  - ~~Śrubokręt — żółta cegła~~ — **na razie niepotrzebna (2026-12-02)**: kryptex odsłania serwo po zagadce Zasięg.
  - **Do ustalenia**: magnesy w końcówkach ułożone N–S tak, żeby łączyły się tylko w jednej kolejności; **jak click zwalnia jedną szczękę** (click jest już wybrany: korpus 7,8 × 15 mm, całość 19,8 mm; np. wysunięty trzpień clicka popycha dźwigienkę szczęki); żeby klik nie dał się nacisnąć palcem ani pojedynczą końcówką — otwór głęboki i wąski, klik dopiero na dnie.
  - Rysunek do AR listu — **zrobiony 2026-12-01** (`ar/generuj_list_leonardo.js` → `docs/ar/list.png`, `list-pelny.png`, `list.json`, `list.mind`; do druku `rekwizyty/list_A4.pdf`): szkic wieży z przodu (zegar, korba, tabliczki; od 2026-12-02 bez śrub góry, segmenty kwadratowe) i **z drugiej strony** (otwór ze złotym kołnierzem na wprost), widok z góry, wymiar 255, notatki lustrzane; w części spalonej (tylko AR) szczyt z 5 złotymi końcówkami i pręt „5 → 1” (pulsuje).
- **Czy duży schowek zostaje** (głośne przemyślenie autora, 2026-11-30): skoro zasilanie jest w wieży, schowek nie jest na nią potrzebny. Od niego zależy obwód pierwiastków (krok 10), skrytka (fragment 2), pierścień planet na skośnej ściance.
- **Zegary z korbką**: x, losowanie, drugi zegar na planszy, AR przy 3 graczach; w wieży: enkoder korby → `zegary/korbka`, sterowanie drugim zegarem.
- **Totemy**: co poza dostrojeniem dnia i nocy (nagroda).
- Drobne: pasek LED przy 3 graczach; kalendarz z datą.
