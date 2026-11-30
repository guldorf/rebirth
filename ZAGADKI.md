# REBIRTH — zagadki i ustalenia (stan na 2026-11-29)

Dokument projektowy: co jest zatwierdzone, a co jeszcze otwarte. Kod gry jest w `docs/`, opis techniczny w `README.md`.

## Fabuła (ustalona 2026-11-29)

**Co się wydarzyło** (imię naukowca = jeden z graczy, w rodzinnej wersji syn; w repo bez prawdziwych imion):
- W przyszłości **[NAUKOWIEC]** zostaje naukowcem. Wybucha **straszna zaraza** — zanim znaleziono odtrutkę, zginęło **90% ludzi**.
- [NAUKOWIEC] buduje **maszynę czasu**, żeby zapobiec tylu śmierciom. Coś idzie nie tak: od tej chwili żyje w **dniu świstaka** — każdy dzień zaczyna się od nowa.
- Wpada na pomysł: **nie może cofnąć czasu, ale może cofnąć w czasie wieżę**, która naprawi jego czas.
- Chciał wysłać ją do wybuchu zarazy z odtrutką, ale przez **niestabilność reaktora łukowego** paczka **RSC — Regulator Strun Czasu + fiolka z antidotum** — trafia **10 lat za daleko**: do graczy, dziś.
- Gracze muszą poznać, co się stało i dlaczego, otworzyć most i dostroić RSC (czas, dzień i noc, układ planet), a reaktor łukowy ustabilizować 4 fragmentami rdzenia.
- **Dlaczego wszystko jest zakodowane:** [NAUKOWIEC] musiał ukryć fiolkę za zagadkami, żeby nie przepadła ani nie wpadła w obce ręce. Wiedział, że jego rodzina sobie poradzi — każdy ma swój dar (stąd ukryte talenty).
- **Antidotum odkryła [ODKRYWCZYNI]** — inny członek rodziny (w rodzinnej wersji córka). Fiolka w paczce to jej odtrutka. **Decyzja: ujawnienie dopiero w finale** (etykieta fiolki z jej imieniem + wiadomość z 2059); wcześniej tylko ślady („moja siostra”, inicjał na zdjęciu).
- **Dyplom „Złoty Medal Ocalenia”** (Rada Ocalenia Ludzkości, Genewa, 13 czerwca 2041 — w piątą rocznicę wybuchu zarazy) za antidotum ANT-36; urwany **zaraz za „dr hab. O”**. Leży w segmencie wieży po tabliczkach (krok 12). **W finale** Odtwórca patrzy na niego przez soczewkę: róg się odbudowuje i pojawia się pełne imię i nazwisko (wpisane w panelu: Fabuła → na dyplomie; w plikach repo go nie ma). Pliki: `docs/ar/dyplom*.png`, `dyplom.json`, `dyplom.mind`; generator `rekwizyty/generuj_dyplom.ps1`.
- **Transmisje z przyszłości**: krótkie nagrania/wiadomości na telefonach na wstępie i po każdej zagadce — nic wprost, fabuła składa się po kawałku. Teraz tekst z efektem zakłóceń; każdą można podmienić na filmik (`docs/filmy/<krok>.mp4`).
- **Przyszłość jest zapętlona.** W 2059 roku gracze — ci sami ludzie, tylko starsi (podpisują się jako *Zegarmistrz*) — utknęli w pętli: te same wydarzenia wracają w kółko.
- **Dlaczego maszyna trafia do przeszłości:** żeby zmienić bieg wydarzeń, trzeba **otworzyć most** między czasami i **dostroić maszynę do przyszłości**. Ze swojej strony pętli nie mogą tego zrobić — więc wysłali maszynę do samych siebie z przeszłości.
- **Od czego zależy bieg wydarzeń:** od **czasu**, **dnia i nocy** oraz **układu planet**. To są „pokrętła” strojenia maszyny.
- **Jak gracze to robią:** poznają, **co się wydarzyło i dlaczego** — ze śladów przeszłości (list, zdjęcie, dziennik) — i ustawiają maszynę.

Jak zagadki niosą fabułę:
| Część fabuły | Zagadki |
|---|---|
| Maszyna się budzi i poznaje graczy | pierścienie, rozłożenie, logowanie |
| Poznać, co się wydarzyło i dlaczego | spalony list, wyblakłe zdjęcie, dziennik Zegarmistrza (kryptex), sejf |
| Otworzyć most | most w czasie, koła w schowku (serce maszyny), korba (nakręcenie) |
| Dostroić: **czas** | zegary, które kłamią → zegar wieży; przekładnia |
| Dostroić: **dzień i noc** | totemy Płomień i Sowa |
| Dostroić: **układ planet** | pierścień 5 planet |
| Zamknąć obwód i uruchomić | obwód, 4 fragmenty rdzenia, finał |

**Finał — „Strażnicy antidotum” (decyzja):** reaktor łukowy stabilny, most otwarty, rdzeń się otwiera — w środku prawdziwa **fiolka** (rekwizyt). Na telefonach wiadomość od dorosłego [NAUKOWCA] z 2059: dzień świstaka się skończył, do wybuchu zarazy zostało dokładnie 10 lat, rodzina jest od dziś **strażnikami antidotum**, a on — dziś jeszcze dziecko przy stole — kiedyś zbuduje tę maszynę. Podpis: imiona graczy.

## Pudełko
- Sześciokąt leżący na boku (wierzchołek u góry i u dołu), z przodu sześciokąt z **zamkiem szyfrowym** (3 pierścienie), z tyłu sześciokąt z **wieżą**.
- Blat = pas 4 ścianek na zawiasach (w nim czujniki, m.in. Halla), z lewej **jeden schowek** (trójkąt z 2 ścianek).
- Oba sześciokąty na zawiasach przy blacie. Wieża **pięciokątna**, podnoszona ręcznie; po podniesieniu się rozświetla.
- Na wieży **10 tabliczek** = cyfry 0–9 (4 wąskie boki po 2: 1–8, szeroki bok: 9 i 0). Kod z sejfu ma 6 różnych cyfr.

## Kolejność początku
1. **Pierścienie** z przodu: gdzieś odręcznie narysowane koło z 2 cyframi, trzecia zdarta → gracze sprawdzają 10 możliwości jednego pierścienia.
2. Otwarcie pudełka i podniesienie wieży → **nazwa sieci maszyny na wewnętrznej stronie tylnego sześciokąta**, w trójkącie obok podstawy wieży: widać ją dopiero, gdy wieża stoi.
3. Logowanie 4 telefonów (4 koła zębate) → dopiero potem AR.
4. **Spalony list** (AR, cząsteczki odbudowują spaloną część) — treść listu: do ustalenia przez autora, nie podaje sieci i nie odsyła do kół.

## Kolejność gry (zatwierdzona, 18 kroków)
| Akt | # | Zagadka | Kto | Co daje |
|---|---|---|---|---|
| I Przebudzenie | 1 | Pierścienie z glifami (koło z 2 glifami, trzeci wypróbować) | wszyscy | otwarcie pudełka |
| | 2 | Rozłożenie blatu i schowka | wszyscy | spalony list, koło 2; wieża jeszcze zablokowana |
| | 3 | **Labirynt i klucz**: pionkiem z magnesem wyprowadzić kulkę ze środka; pionek + kulka = klucz | wszyscy | klucz zwalnia wieżę → wieża staje, światło, nazwa sieci obok podstawy |
| | 4 | Logowanie | wszyscy | maszyna zna graczy |
| II Echo przeszłości | 5 | Spalony list (AR) | Odtwórca budzi się | treść listu (do ustalenia) |
| | 6 | Most w czasie | wszyscy | szufladka: koło 3 |
| | 7 | Sejf czasu | Logik budzi się | kod 6 cyfr; górny segment: fragment 1 + koło 4 + wyblakłe zdjęcie |
| | 8 | Zegary, które kłamią → godzina na zegarze wieży | wszyscy | koło 5 |
| | 9 | Wyblakłe zdjęcie (AR) | Odtwórca | kryjówka koła 6 |
| III Serce maszyny | 10 | Koła w schowku (ścianka odskakuje, koło 1 na silniku) | Konstruktor budzi się | skrytka: fragment 2 + strona z dziennika |
| | 11 | Kryptex: 5 pierścieni 1–20, kod z błędów w dzienniku | wszyscy | korba |
| | 12 | Przekładnia → korba: tyle obrotów, ile wyliczą | wszyscy | maszyna nakręcona |
| | 13 | Tabliczki na wieży (kod z sejfu) | Astronom budzi się | segment wieży: fragment 3 + dyplom |
| IV Niebo i światło | 14 | Totemy (wiersz, pasek LED) | wszyscy | szufladka z mosiężnymi mostkami |
| | 15 | Pierścień 5 planet | Astronom | fragment 4 |
| | 16 | Naprawa obwodu | Konstruktor | zasilenie styków rdzenia |
| | 17 | Ułożenie 4 fragmentów: zagadka matematyczna z emblematami | Logik | fragmenty świecą |
| | 18 | Finał: dyplom (AR) + fiolka | wszyscy | strażnicy antidotum |

## Elektronika
- **Główne ESP32-S3 + 2× 18650 z ładowarką na dole wieży** (stabilność, krótkie kable do LED, zegara, kryptexu, tabliczek, serw); USB-C do ładowania z tyłu wieży.
- **Jedno zasilanie w wieży** (decyzja): schowek bez własnej baterii. W schowku mały ESP32-C3 zasilany przewodem z wieży (5 V + GND), łączy się z wieżą przez ESP-NOW (albo trzecią żyłą UART); obsługuje silnik N20 koła 1, 6 czujników Halla i zatrzask odskakującej ścianki. Przez zawiasy idą więc tylko 2–3 cienkie żyły.
- **Trasa przewodu**: schowek → wzdłuż jego zawiasu do tylnego końca → rowkiem pod spodem pasa blatu do tylnego narożnika przy środkowym zawiasie → ten sam narożnik jest początkiem zawiasu tylnego sześciokąta → rowkiem w sześciokącie do podstawy wieży. Każdy zawias przecinany **w osi, na jego końcu** (ostatni knykieć z wycięciem, przewód biegnie wzdłuż osi), więc przy otwieraniu przewód się skręca, a nie łamie. Przewód: silikonowy 2–3 × 0,25 mm², z małym zapasem w kieszonce przy każdym zawiasie.
- **Blat**: czujniki totemów, styki obwodu i rdzenia — taśmą do wieży przy zawiasie tylnego sześciokąta (w razie kłopotu osobne małe ESP).

## Ukryte talenty (przydziela mistrz gry w panelu)
| Talent | Zagadka 1 | Zagadka 2 |
|---|---|---|
| Logik | sejf czasu (widzi mechanizm) | ułożenie 4 fragmentów na finał wg zagadki logicznej (czujniki w blacie) |
| Odtwórca przeszłości | spalony list (AR) | wyblakłe zdjęcie z 2059 odbudowane w AR → kryjówka koła |
| Konstruktor | koła w schowku (AR: wielkości, ożebrowania, ruch po 1. kole) | naprawa obwodu mosiężnymi mostkami na stykach blatu |
| Astronom | tabliczki na wieży (AR: cyfry przy symbolach) | pierścień 5 planet na szczycie wieży |

Talent jest ukryty i „budzi się” przy zagadce (na telefonie napis, w panelu znaczek „obudzony”).

**Gra na 3 osoby** (minimum): mistrz gry wybiera w panelu 3 graczy i daje każdemu talent; czwarty talent dostaje losowo jedna z tych osób (ma wtedy dwa talenty). Tarcze sejfu dzielą się po 3 na dwie osoby bez mechanizmu.

## Schowek z kołami
- **Odskakująca ścianka** zasłania trzpienie do kroku 9 (ESP zwalnia zatrzask) — gracze nie wiedzą wcześniej, gdzie pójdą koła; znalezione odkładają na półkę na blacie.
- **Koło 1 jest na stałe** za ścianką na wałku silnika (to ono napędza resztę). Gracze szukają 5 kół: 2–6.
- Na ściance 6 pustych trzpieni i zarysy średnic, za ścianką czujniki Halla. Dokładnie 6 kół, bez fałszywych.
- Koła mają różne wewnętrzne ożebrowania. 5 s po nałożeniu ostatniego koła silnik je obraca; krzywka na kole 6 zwalnia panel → skrytka.

## Wieża — dodatkowe zagadki (decyzja 2026-11-29)
- **Zegar na wieży** (szeroki bok): prawdziwe wskazówki z czujnikami; w kroku 7 prawdziwą godzinę ustawia się na zegarze wieży (telefony dają zegary i podpowiedzi).
- **Korba nakręcająca maszynę**: przekładnia (krok 10) daje liczbę obrotów, gracze kręcą korbą w boku wieży dokładnie tyle razy (licznik z zapadką, mechanicznie).
- **Kryptex** (krok 10): w środkowej części wieży **5 obrotowych pierścieni z liczbami 1–20**. Kod daje **strona z dziennika Zegarmistrza** z 5 błędami-pułapkami (słowa prawdziwe, ale w złym znaczeniu). Liczba = **numer błędnego słowa w zdaniu** (liczą się wszystkie słowa, przecinki nie). Kod: **11 · 10 · 8 · 3 · 15** → blokada puszcza, w środku korba. Strona z dziennika leży w skrytce schowka (krok 9), razem z fragmentem 2.

  > Kiedy pierwszy raz uruchomiłem maszynę, wszystkie zegary na tej starej **wierzy** zatrzymały się naraz. *(wieży → 11)*
  > Wskazówki drżały, a z mosiężnego cylindra dobiegał głos, który **karze** mi czekać na was. *(każe → 10)*
  > Zapisałem wtedy wszystko w dzienniku i musiałem **warzyć** każde słowo. *(ważyć → 8)*
  > Maszyna nie **morze** naprawić przeszłości, ale potrafi ją pokazać tym, którzy patrzą razem. *(może → 3)*
  > Jeśli czytacie te słowa, to znaczy, że pętla znowu się zamyka i tylko wasz **chart** ducha może ją przerwać. *(hart → 15)*
  > — Zegarmistrz, 2059

## Pierścień 5 planet (Astronom)
- Na pięciokątnym szczycie wieży 5 obrotowych pierścieni: Merkury, Wenus, Mars, Jowisz, Saturn; na obrzeżu 12 znaków zodiaku.
- Astronom widzi na telefonie niebo z dnia uruchomienia maszyny. Gdy planety stoją dobrze, wycięcia pod pierścieniami są w jednej linii i blokada puszcza → fragment 4.

## Zagadki logiczne (wspólne)
- **Zegary, które kłamią** — 3 zegary spieszą się o x, 2x i x+y minut; każdy z 3 graczy widzi na telefonie tylko swój zegar, podpowiedzi są rozdzielone (klucz „B spieszy się dwa razy bardziej niż A” ma 4. gracz, przy 3 graczach gracz A); prawdziwą godzinę wpisuje się na telefonie. Zbudowane (wersja na telefonach).
- **Most w czasie** — 4 osoby (1, 2, 5, 10 min), portal 17 min, najwyżej dwoje naraz, jedna latarnia; na telefonach.
- **Przekładnia** — liczba zębów na kołach → ile obrotów zrobi koło 6 → cyfra.
- **Totemy** (zamiast klepsydr): totem **Płomień** (czerwony) i **Sowa** (biała), pola na blacie **Słońce** i **Księżyc** (magnesy + czujniki Halla).
  - Pasek LED na jednym boku wieży (proponowany: szeroki bok między tabliczkami 9 i 0), cykl ok. 30 s:
    czerwony (świt) → pomarańczowy (ranek) → **żółty, najjaśniej = Płomień na Słońce** → ciemność → **zimny biały = Sowa na Księżyc** → ciemność.
  - Błąd = wieża mrugnie na czerwono, cykl od nowa.
  - Wiersz (zatwierdzony):

    > Czerwony świt wstaje — to jeszcze nie czas,
    > pomarańczowy ranek niech nie zwiedzie was.
    > Gdy złoto w zenicie rozbłyśnie najjaśniej,
    > płomień niech spocznie, gdzie dzień nie gaśnie.
    >
    > Gdy zmrok zgasi wieżę i noc się rozleje,
    > sowa wciąż czeka, choć nic się nie dzieje.
    > Gdy chłodnym srebrem zabłyśnie nad wami,
    > niech siądzie tam, gdzie noc śpi z gwiazdami.
    >
    > Kto ruszy za wcześnie lub chwilę przeoczy,
    > ten znowu od świtu przez cały dzień kroczy.

## Nowe pomysły (2026-11-30)
- **Glify na pierścieniach zamka**: konstelacje z pliku autora (3 koncentryczne pierścienie glifów) — symbole na 3 pierścieniach przedniego sześciokąta; odręczne koło z 2 glifami i trzecim zdartym.
- **Zagadka matematyczna (autor)**: 4 symbole = 4 różne cyfry; warunki: wszystkie różne, ⦶ > 3, ◎ − ⦶ > 3, ⦶ < 5, ▣ : ⊠ = 2, ◎ ≠ 8, 8 > ▣ > 3. **Jedno rozwiązanie: ◎ 9, ⊠ 3, ▣ 6, ⦶ 4** (sprawdzone wszystkie kombinacje). Kod z wzoru na dole kartki: ◎ ▣ / ⊠ ⦶ → **96 / 34**.
- **4 klocki w kolejności (autor)**: 4 klocki/symbole z magnesem w różnym miejscu; czujniki Halla sprawdzają kolejność. **Decyzja: to są 4 fragmenty rdzenia** (krok 17, Logik) z **emblematami talentów** zamiast abstrakcyjnych symboli: **klucz = 3** (⊠), **koło zębate = 4** (⦶), **gwiazda = 6** (▣), **oko = 9** (◎) — na każdym fragmencie emblemat, kolejność gniazd I–IV = od najmniejszej wartości (⊠ 3, ⦶ 4, ▣ 6, ◎ 9). Kodowanie: magnes na lewym albo prawym końcu klocka × biegun N/S = 4 różne klocki; w każdym gnieździe 2 liniowe czujniki Halla (lewy, prawy) rozpoznają klocek i jego obrót.

- **Labirynt z kluczem magnetycznym (autor)**: kwadratowy labirynt (wzór od autora), w środku stalowa kulka w zamkniętych korytarzach; gracze prowadzą ją pionkiem z magnesem od góry. Kulka wypada przy wyjściu i przyczepia się do pionka — pionek z kulką to klucz: wsunięty w otwór przy podstawie wieży naciska ukryty zatrzask i zwalnia wieżę (czysta mechanika). **Miejsce (decyzja): wewnętrzna strona przedniego sześciokąta** (leży płasko po otwarciu; zamek i labirynt to dwie strony tej samej ścianki). Kalendarz z zagadki z datą — jeśli wejdzie — trzeba umieścić gdzie indziej.

## Odrzucone
Fałszywe koła, piksele w AR, latarka/konstelacja na suficie, zegar binarny, klepsydry, mata z 6 ścianek.

## Otwarte
Treść listu; szczegóły finału.
