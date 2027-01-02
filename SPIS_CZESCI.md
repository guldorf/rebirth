# REBIRTH — spis części i filamentu (wstępny, 2026-11-29)

Wszystko zasilane z wieży (jedna bateria). Ilości z zapasem na pomyłki.

## Sterowanie i zasilanie
| Część | Ilość | Gdzie / po co |
|---|---|---|
| ESP32-S3 DevKit | 1 | główny sterownik, dół wieży (masz) |
| ↳ płytka autora (2026-12-13) | — | **ESP32-S3 N16R8** (16 MB flash, 8 MB PSRAM octal), układ nóżek DevKitC-1, 2 × USB-C, antena na płytce + złącze u.FL, dioda RGB na GPIO48. **Nie używać: GPIO 35, 36, 37 (PSRAM)**; ostrożnie: 0, 3, 45, 46 (start), 19/20 (USB), 43/44 (TX/RX); ADC tylko GPIO 1–10 (ADC1) |
| ESP32-S3 DevKit (drugi) — **autor ma** | 1 | **schowek** (decyzja 2026-12-03): rozpoznawanie baterii z pierwiastków (7 miejsc), diody w bateriach (2 nóżki na miejsce, 10 wejść ADC1 — bez multipleksera), zatrzask; schowany w schowku za zasłoną |
| ESP32-C3 DevKit | 0 (zapas) | dawniej schowek — zastąpiony przez ESP32-S3 (masz) |
| Ogniwo 18650 (np. MJ1 3500 mAh) | 2 | równolegle (1S2P), dół wieży — **na 2 h gry wystarczą z zapasem ok. ×2** (zużycie ok. 0,9 A przy 5 V, ok. 11 Wh; wyliczenie w ZAGADKI.md, „Elektronika”) |
| Koszyk 2× 18650 równolegle | 1 | najwyżej 40 × 21 × 77 mm (miejsce za ścianą 5 wieży) |
| Moduł „powerbank” z USB-C, 5 V **min. 3 A** (np. IP5328P; IP5306 ma tylko 2,1 A) | 1 | ładowanie + 5 V dla całości (szczyty LED + serwa 2–3 A) |
| Gniazdo USB-C panelowe (przedłużka) | 1 | ładowanie z tyłu wieży |
| Opaski zaciskowe 2,5 mm (ok. 10–15 cm) + 3 wkręty M3 × 10 + taśma piankowa | 9 + 3 | moduły na tacy elektroniki w wieży i sterownik silnika w schowku (2026-12-26) |
| **Klucz zasilania = magnetyczne złącze pogo 2-pin** (para, to samo co w bateriach) — zamiast włącznika (autor 2026-12-16) | 1 | klucz-zaślepka (autor 2026-12-16): ściana 4, lico 16 × 37,5 mm równo ze ścianą (białe ścieżki przechodzą przez nie), dołem zasłania gniazdo USB-C, górą trzpień z połówką złącza (z polami); połówka z pinami w uchwycie od środka. Klucz zwiera 2 piny = włącza linię 5 V z IP5328P (sprawdzić prąd złącza: szczyty 2–3 A; jeśli pin znosi mniej, klucz steruje tranzystorem). Po wyjęciu: wnęka 3 mm, w jej dnie USB-C do ładowania; w kluczu mostek z drutu między dwoma polami |
| Ekspander I/O MCP23017 (I²C) | 1 (+1 zapas) | **wieża** (2026-12-07): 9 segmentów i inne wejścia cyfrowe (od 2026-12-09 bez czujników Halla — SS49E są analogowe; korba na KY-040 prosto do ESP32-S3; od 2026-12-14 ta sama szyna I²C idzie przez zawias do modułów w blacie) — 16 wejść na 2 przewodach I²C (wieża potrzebuje ok. 40 nóżek, ESP32-S3 DevKit ma wolnych ok. 30–33). Schowek ekspandera nie potrzebuje: 7 miejsc baterii = 14 nóżek ESP32-S3 (7 ADC1 + 7 PWM) |
| ~~Mikrostyk (mikroprzełącznik z dźwignią i rolką)~~ | 0 | ~~korba: krzywka z 12 garbami + zapadka~~ — **wycofany (2026-12-08)**: korbę czyta enkoder (od 2026-12-13 KY-040) (w obie strony, tryby w schowku idą za korbą) |
| **Enkoder KY-040** (EC11 na płytce, oś Ø6 D, tuleja M7) — **autor ma** | 1 | **oś korby w wieży (od 2026-12-13, zamiast AS5600)**: kliki wbudowane (ok. 20 na obrót), kierunek, przycisk w osi (nieużywany); CLK i DT do ESP32-S3 (przerwania), zasilanie 3,3 V. Przykręcony nakrętką do mostka od środka ściany 8, na osi złote sprzęgło z gniazdem na czop korby (`cad/korba_enkoder.py`) |
| ~~Enkoder magnetyczny AS5600 (I²C) + magnes średnicowy 6×2,5~~ | 0 | ~~**oś korby w wieży** (od 2026-12-08): kąt i kierunek obrotu → `zegary/korbka` i tryby w schowku (ESP-NOW); kliki z zapadki na kulce. Dawniej 2 szt. na wskazówki zegara wieży — zegar jest teraz w AR na pleksie~~ — wycofany 2026-12-13 (KY-040) |
| Serwa: SG90 / MG90S × 4 + serwo 270° × 1 | 5 | bęben teleportu (270°), klapka kryptexu, klapa schowka pod niebem, dźwignia fiolki w rdzeniu, szufladka z kołem-kluczem (stan z programu gry, 2026-12-26; wcześniejsze skrytki po sejfie, tabliczkach, „most”, „zegary” i szuflada z kartami odpadły) |
| Karty talentów 18 × 18 cm, sztywne, matowe (spienione PCV 2–3 mm albo laminowany karton) | 4 | finał „Brama czasu”: klepsydra, oko, atom, planeta (`rekwizyty/karty_AR.pdf`) |
| Moduł MP3 DFPlayer Mini + karta microSD + głośnik 3 W, 28–40 mm | 1 + 1 | **obowiązkowo** (decyzja 2026-11-30): gong potwierdzający każdy zarejestrowany ruch (pionek / latarnia / totem / bateria w slocie), błąd, otwarcie skrytek; plus tykanie i reaktor |

## Czujniki
| Część | Ilość | Gdzie |
|---|---|---|
| **Czujnik Halla liniowy SS49E** (TO-92, 2,7–6,5 V) — **jeden rodzaj wszędzie (decyzja autora 2026-12-09)** | 9 (+6 zapas, kupić ok. 15; od 2026-12-15 bez 4 gniazd fragmentów rdzenia) | bęben Kogut / Sowa (N albo S), antena na szczycie wieży, wieża podniesiona, kryptex otwarty, planety ustawione, zawleczka / pudełko otwarte, pola Słońce i Księżyc (totem po biegunie), czytnik kapsuły z próbką. Zasilanie 3,3 V z ESP32, wyjście na wejście analogowe (bez magnesu ok. 1,65 V, biegun S w górę, N w dół — „jest magnes” = wyraźnie inne niż 1,65 V, każdy biegun działa). Nóżki od strony napisu: +, GND, wyjście. A3144 (masz 10) — tylko do prób |
| Magnes Ø6,9 × 2,2 mm | 2 | próbka w kapsule (oba w gnieździe pręta, jeden na drugim) |
| Dźwięki na kartę DFPlayera (13 plików) | 1 | gotowe w `rekwizyty/karta_sd/mp3` (2026-12-24), skopiować cały folder `mp3` na kartę FAT32. „Pianie koguta” `0008.mp3` to synteza, można podmienić na własne nagranie albo CC0 — gra, gdy Kogut zniknie z wnęki w wieży |
| Mini mikroprzełącznik z dźwignią i rolką (ok. 12,8 × 5,8 × 6,5, jak autora) | 9 + 1 zapas | 9 segmentów wieży (od 2026-12-06; wcześniej 10 tabliczek) (która podniesiona): klin z tyłu tabliczki najeżdża na rolkę; COM–GND, NO na wejście (decyzja 2026-12-04) |
| Magnes 3×2 mm | 2 | korba zegara: w czole czopa D i na dnie gniazda w wieży |
| ~~Gniazda bananowe 2 mm (albo zaciski)~~ | 0 | wycofane (2026-12-04): baterie na złączach pogo |
| Rezystory 1/4 W (autor ma zestaw 600 szt. 1 %, 10 Ω–1 MΩ): w bateriach RU 1 k, PR 3,3 k, DY 4,7 k, HF 10 k, BI 20 k, SM 6,8 k, GD 2,2 k (2026-12-19; wcześniej 15 k / 22 k / 33 k — ich w zestawie nie ma) + 10 k do 3V3 | po 1 (+ zapas) | w bateriach z pierwiastków (każda inna wartość; od 2026-12-07 7 baterii — 7 wartości, reszta zapas) |
| Rezystor 10 kΩ | 7 | dzielnik w schowku przy ESP32-S3 (autor 2026-12-22) — po jednym na każde miejsce baterii (B do 3V3), nie w segmencie 1 |
| ~~Multiplekser analogowy CD74HC4067~~ | 0 | ~~wieża~~ — od 2026-12-14 niepotrzebny: 3 SS49E wieży prosto do ADC1, 7 w blacie przez ADS1115 |
| Przetwornik ADS1115 (moduł I²C, 4 wejścia analogowe) | 1 (+1 zapas) | **blat** (autor 2026-12-14: przez rurkę zawiasu wieży szło 13 żył): 3 czujniki SS49E (Słońce, Księżyc, czytnik; od 2026-12-15 bez 4 fragmentów rdzenia); adres 0x49 — przez zawias tylko 6 żył: 5 V, 3,3 V (z ESP32 wieży, ok. 50 mA), GND, SDA, SCL, dane WS2812B |
| **Magnetyczne złącze pogo 2-pin z uszami** (wariant „2.80 mm”, para męskie + żeńskie) | 7 baterii + 7 miejsc (+ zapas) | **decyzja 2026-12-04**, zamiast kostek / Wago i przewodów z tulejkami: złącze na długim boku baterii, druga połowa w planszy schowka; zamówione, wymiary do zmierzenia |
| Diody LED białe 5 mm + rezystory 22 Ω (autor 2026-12-19: ma 22 i 47 Ω, 33 nie) + diody 1N4148 | po 7 (+ zapas) | w bateriach — mruga jak płomień; kolor daje półprzezroczysty wkład (od 2026-12-11 białe, kupione; wcześniej RGB). LED i 1N4148 są |
| ~~Kabelki z wtykami bananowymi 2 mm~~ | 0 | wycofane (2026-12-04): baterie na złączach pogo |

## Światło
| Część | Ilość | Gdzie |
|---|---|---|
| Taśma WS2812B 60 LED/m, 5 V | 2 m | pasek na boku wieży (dzień i noc, ok. 15 LED), krawędzie wieży (rozświetlenie), podświetlenia segmentów |
| **Profil aluminiowy LED 14,4 × 8,2 mm z mlecznym dyfuzorem** (autor ma, 2026-12-17) | 1 × 243 mm | pasek LED wieży na ścianie 1, wklejany w kanał z listwą (zamiast drukowanych wkładek) |
| Pierścień WS2812B 16 LED | 1 | rdzeń finału (reaktor fuzyjny) |
| **Pierścień LED WS2812B 12 diod** (czarny, autor kupił 2026-12-16 — zamiast COB; zmierzony 2027-01-02: Ø50 / Ø35 × 2,6, z pinami 4 mm) | 3 | **pierścienie światła wokół pól Słońce (ciepły) i Księżyc (zimny) oraz pola próbki** w blacie, pod pierścieniem z półprzezroczystego filamentu; w łańcuchu danych blatu za rdzeniem (diody 16–27, 28–39); PCA9685 i MOSFET-y odpadają |
| Pojedyncze diody WS2812B (moduły) | 6 | oczy / okienka / akcenty |
| ~~Diody WS2812B przy slotach baterii~~ — **od 2026-12-21 niepotrzebne** (autor: wystarczy, że zaświeci się bateria) | 0 | **schowek** (2026-12-07): przy każdym gnieździe baterii, zapala się po przyłożeniu baterii, mruga przy działającym reaktorze; wszystkie 7 w jednym łańcuchu na jednej nóżce ESP32-S3 |
| Kondensator elektrolityczny 470 µF / 16 V, Ø8 × 11,6 (autor 2026-12-25: ma 9) | 5 | przy początku 2 łańcuchów WS2812B (pasek wieży, blat — oba w wieży), 2 równolegle przy serwach w wieży, 1 przy serwie w schowku |
| Rezystor 330 Ω (220–470 Ω też) | 2 | dane WS2812B: pasek wieży i blat, przy ESP |
| Rezystor 1 kΩ | 1 | linia RX modułu DFPlayer |
| Rezystor 4,7 kΩ (autor ma 4,6 k — pasuje) | 2 | I²C: SDA i SCL do 3,3 V przy ESP wieży |
| Konwerter poziomów 74AHCT125 (opcjonalnie) | 1–2 | tylko gdy pierwsza dioda WS2812B nie łapie sygnału 3,3 V z ESP |

> Uwaga: 150 diod na pełnej bieli to ponad 7 A — w programie ograniczymy jasność (zasilacz 5 V 2–3 A wystarczy przy ~20–30 %).

## Mechanika i drobne
| Część | Ilość | Gdzie |
|---|---|---|
| Magnes Ø9,9 × 2,9 mm | 13 + zapas | totemy Kogut (N w dół) i Sowa (S w dół) — 2, gniazdo Ø10,33 × 4,48 od spodu podstawy; szkatułka — 8 (klucz 1 + pod osią w dnie 1, 3 kółka wieczka + 3 pod nimi w wieczku); klapka slotów — 3 suwaki (stan 2026-12-17) |
| Magnes neodymowy 6×3 mm | 33 | **popychacz fiolki rdzenia: 1 (fiolka ma swój cienki magnes ok. 1 mm z tyłu; 2026-12-21)**, zatrzaski, czujniki, przytrzymanie wieży, korba na osi (1 w ramieniu + 1 w czole osi), **szufladka z kołem-kluczem: 2 (trzymają ją zamkniętą, 2026-12-14)**, zdejmowany bok schowka z trybami — **od 2026-12-20 magnesy autora Ø6,9 × 2,3 (4 szt.), nie 6×3** |
| Pręt mosiężny Ø 2 mm albo filament 1,75 | ok. 3 m | osie zawiasów |
| Sprężynki, kulki stalowe Ø 3–4 mm | kilkanaście | zatrzaski (wieża, trzpienie), kryptex |
| Magnes neodymowy **Ø2,9 × 3,9 mm** (antena, wariant B — decyzja 2026-12-04) | 4 na segment + 2 na klucz (np. 4 segmenty + klucz = 18) + zapas | w każdej kieszeni 2 jeden na drugim; w segmencie oba stosy tym samym biegunem w stronę czopa |
| Magnesy w gniazdach końcówek na dachu wieży (co druga ścianka dziesięciokąta) | 5 | rozmiar do ustalenia przy modelu wieży |
| Przewód silikonowy, miękki: 28 AWG (0,08 mm², Ø ok. 1,2) na sygnały + 24 AWG (0,2–0,25 mm², Ø do 1,6) na 5 V i GND | ok. 10 m + 3 m | przez zawiasy; zawias 1\|5 (14 żył) najwyżej Ø1,4, zawias zamka najwyżej Ø1,6, przez rurkę wieży 8 żył: 5 V i GND 24 AWG (najwyżej 0,5 mm², do Ø2,1) + 6 × 28 AWG — zmierzyć izolację suwmiarką |
| Złącza JST-PH / XH, termokurczki, śrubki M2/M3, wkładki gwintowane M3 | zestaw | w tym segment 1: 11× M2×8 stożkowe (7 dno–ramka, 4 tacka), klapka slotów 8× M2×5 z okrągłym łbem (7 w bokach, 1 pod tarczą; 2027-01-02); zamek z glifami: 7 wkładek M3, 5× M3×6, 2× M3×10 z łbem stożkowym (pod szkatułką rdzenia, 2026-12-24); szkatułka rdzenia: 6× M2×12 (z góry przez klosz i przegrodę), 3× M2×5 (do sześciokąta), 2× M2 w uszy serwa; segment 1: 4× M2×8 stożkowe |
| Sprężyna naciskowa z długopisu: Ø zewn. ok. 4 (najwyżej 4,3), długość 20–27 mm, metalowa | 3 | zasuwka zamka z glifami (1 cała); klapka slotów (2 pocięte na 4 kawałki po 9 mm, 2027-01-02) |
| Zatrzask push-push — **click** (korpus 7,8 × 15 mm, całość 19,8 mm, płytka zaczepu 21 mm) | 0 (na razie) | od 2026-12-02 bez zastosowania: wieżę blokuje śruba, a kryptex odsłania serwo |
| Śruba blokująca wieżę (np. M5 × 30) z łbem pod kwadratowy śrubokręt z segmentów + wkładka gwintowana | 1 | wykręcona złożonym śrubokrętem z anteny zwalnia wieżę (krok 5) |
| Fiolka szklana z korkiem (rekwizyt antidotum) | 1 | rdzeń finału — **fiolka autora 41 × Ø7,5** + cienki magnes (ok. 1 mm) przyklejony z tyłu |

## Filament (szacunek, PLA/PETG, z zapasem ok. 25 %)
| Element | Masa |
|---|---|
| 6 ścianek pudełka (300×100×6) + ukośna ścianka schowka | ok. 570 g |
| 2 sześciokąty (zamek, podstawa wieży) | ok. 140 g |
| Wieża dziesięciokątna 123,2 × 255 mm (segmenty, wnętrze, szufladki) | ok. 450 g |
| Pierścienie zamka, planety, kryptex, korba, 10 tabliczek | ok. 150 g |
| 10 płytek pierwiastków | ok. 40 g |
| Totemy (Kogut, Sowa) | ok. 120 g |
| Rdzeń (kopuła) | ok. 40 g |
| Mocowania elektroniki, kanały na przewody, drobne | ok. 150 g |
| **Razem** (z zapasem) | **ok. 2,2 kg** |

### Kolory (decyzja: biały z dodatkiem czarnego i złotego)
| Kolor | Na co | Ile |
|---|---|---|
| **Biały** (główny) | ścianki pudełka, sześciokąty, płaszcz wieży, blat, wnętrze schowka i wieży, Sowa | ok. 1,6 kg → **2 kg** |
| **Złoty** (akcenty) | pierścienie zamka, planety, kryptex, ramki tabliczek, korba, zawiasy, ozdoby (baterie z pierwiastków: każda w innym kolorze, najlepiej półprzezroczysty PETG) | ok. 0,4–0,5 kg → **0,5–1 kg** |
| **Czarny** (kontrast) | krawędzie i listwy, napisy i symbole, tła tabliczek, wnętrza mechanizmów, uchwyty elektroniki | ok. 0,25 kg → **0,5 kg** |
| Czerwony | Kogut | ok. 0,07 kg |

Biel z czarnymi liniami i złotymi mechanizmami wygląda jak czysta, „laboratoryjna” maszyna z przyszłości — pasuje do fabuły (naukowiec, 2059). Na H2D czarne napisy i symbole można drukować w tej samej części (zmiana koloru na warstwie albo druga dysza).
