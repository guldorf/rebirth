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
- **Zegarmistrz = [NAUKOWIEC]** (decyzja 2026-11-30: wersja „sam naukowiec”). Tak się podpisuje w dzienniku i transmisjach; prawdziwe imię zdradza dopiero w ostatniej transmisji. Siedzi sam w pętli dnia świstaka w 2059.
- **Czego chce Zegarmistrz:** pomóc nam z antidotum — dostarczyć je, zanim wybuchnie zaraza. **Gracze pomagają jemu wydostać się z pętli**: dopiero gdy RSC jest dostrojony i rdzeń złożony, pętla pęka. Ze swojej strony nie da rady — dlatego wszystko trafiło do nas.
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

**Początek gry (decyzja 2026-11-30):** wszyscy siadają przy stole. **Kurierka dzwoni** z firmy **Chronos Ekspres** (= nazwa sieci maszyny; mistrz gry odtwarza nagranie: panel → PRZED STARTEM → „Kurierka”). Jest dzisiaj jakaś zakręcona — nawet nie wiedziała, że będzie musiała dostarczyć taką paczkę; zostawiła ją pod drzwiami. Jak będą pytania, dzwońcie pod **205 920 360** — „ten numer pomaga otwierać różne drzwi”. W grze służy **tylko raz: jako hasło Wi-Fi** (reszta to zmyłka). **Na początku mistrz gry wysyła to nagranie przez WhatsApp do jednego z graczy** (plik `docs/audio/kurier.m4a`, link „nagranie do WhatsAppa” w panelu) — gracze odsłuchują je razem i mogą do niego wracać. Awaryjnie można je też puścić z panelu („▶ Kurierka”). Jeden z domowników idzie po nią — paczka **do połowy rozpakowana, papier przypalony**. W środku **przypalona kartka z kodem** (koło z 2 glifami, trzeci spalony — krok 1) i **kartka z nazwą sieci i hasłem do Wi-Fi**.

**Finał — „Strażnicy antidotum” (decyzja, uzupełniona 2026-11-30):** reaktor łukowy stabilny, most otwarty, **rdzeń uwalnia Zegarmistrza z pętli** i się otwiera — w środku prawdziwa **fiolka** (rekwizyt). Na fiolce tylko **nazwa leku (ANT-36) i inicjały O.D.** Ostatnia transmisja: Zegarmistrz zdradza imię, **dziękuje** za wyciągnięcie z pętli, radzi **jeszcze raz odczytać dyplom** (soczewką — wtedy widać pełne imię odkrywczyni) i prosi, żeby po wszystkim **oddać fiolkę zaufanemu przyjacielowi rodziny** — on będzie wiedział, co z nią zrobić.
- **Żart na koniec:** **3 minuty po zamknięciu ostatniej transmisji** Gracz 1 dostaje jeszcze jedną, zakłóconą: „Tylko nie dawajcie jej **[PRZYJACIEL]**. To on stworzył wirusa — chciał się zemścić na ludziach.” Nazwisko (w celowniku) wpisuje mistrz gry w panelu (Fabuła → przyjaciel rodziny); w repo go nie ma.

## Pudełko
- Sześciokąt leżący na boku (wierzchołek u góry i u dołu), z przodu sześciokąt z **zamkiem szyfrowym** (3 pierścienie), z tyłu sześciokąt z **wieżą**.
- Blat = pas 4 ścianek na zawiasach (w nim czujniki, m.in. Halla), z lewej **jeden schowek** (trójkąt z 2 ścianek).
- Oba sześciokąty na zawiasach przy blacie. Wieża **pięciokątna**, podnoszona ręcznie (bez serwa i silnika); po podniesieniu się rozświetla (czujnik Halla „wieża podniesiona”).
- Na wieży **10 tabliczek** = cyfry 0–9 (4 wąskie boki po 2: 1–8, szeroki bok: 9 i 0). Kod z sejfu ma 6 różnych cyfr.

## Kolejność początku
1. **Pierścienie** z przodu: gdzieś odręcznie narysowane koło z 2 cyframi, trzecia zdarta → gracze sprawdzają 10 możliwości jednego pierścienia.
2. Otwarcie pudełka i podniesienie wieży → **nazwa sieci maszyny na wewnętrznej stronie tylnego sześciokąta**, w trójkącie obok podstawy wieży: widać ją dopiero, gdy wieża stoi.
3. Logowanie 4 telefonów: każdy rozwiązuje krótką układankę (4 koła zębate w lobby) → dopiero potem AR.
4. **Spalony list** (AR, cząsteczki odbudowują spaloną część) — treść listu: do ustalenia przez autora, nie podaje sieci i nie odsyła do kół.

## Kolejność gry (zatwierdzona, 18 kroków)
| Akt | # | Zagadka | Kto | Co daje |
|---|---|---|---|---|
| I Przebudzenie | 1 | Pierścienie z glifami (koło z 2 glifami, trzeci wypróbować) | wszyscy | otwarcie pudełka |
| | 2 | Rozłożenie blatu i schowka | wszyscy | spalony list, koło 2; wieża jeszcze zablokowana |
| | 3 | **Labirynt i klucz**: **Sową** (totem z magnesem w stopie) wyprowadzić kulkę ze środka; Sowa + kulka = klucz | wszyscy | Sowa z kulką zwalnia zatrzask, wieżę podnosi się ręcznie → wieża staje i świeci; **pod wieżą leży list albo zagadka** |
| | 4 | Logowanie: każdy na swoim telefonie układa krótką układankę (ok. 4 ruchy, rozgrzewka) | wszyscy | maszyna zna graczy; pasek na wieży zapala się ćwiartkami |
| II Echo przeszłości | 5 | Spalony list (AR) | Odtwórca budzi się | treść listu (do ustalenia) |
| | 6 | Most w czasie: 4 fizyczne pionki podróżników przenoszone przez most (gniazda z czujnikami), maszyna liczy minuty | wszyscy | szufladka: koło 3 |
| | 7 | Sejf czasu | Logik budzi się | kod 6 cyfr; górny segment: fragment 1 + koło 4 + wyblakłe zdjęcie |
| | 8 | Zegary, które kłamią → godzina na zegarze wieży | wszyscy | koło 5 |
| III Serce maszyny | 9 | Wyblakłe zdjęcie (AR) | Odtwórca | kryjówka totemu **Płomień** |
| | 10 | Koła w schowku (ścianka odskakuje, koło 1 na silniku) | Fizyk budzi się | skrytka: fragment 2 + strona z dziennika |
| | 11 | Kryptex: 5 pierścieni 1–20, kod z błędów w dzienniku | wszyscy | korba |
| | 12 | Przekładnia → korba: tyle obrotów, ile wyliczą | wszyscy | maszyna nakręcona |
| | 13 | Tabliczki na wieży (kod z sejfu) | Astronom budzi się | segment wieży: fragment 3 + dyplom |
| IV Niebo i światło | 14 | Totemy (wiersz, pasek LED) | wszyscy | szufladka z 7 kabelkami |
| | 15 | Pierścień 5 planet (Atlas nieba 2036 na telefonie Astronoma) | Astronom | fragment 4 |
| | 16 | Pierwiastki i obwód: 7 płytek w ponumerowanych slotach, kabelki do liczb atomowych | Fizyk | zasilenie rdzenia |
| | 17 | Ułożenie 4 fragmentów: zagadka matematyczna z emblematami | Logik | fragmenty świecą |
| | 18 | Finał: dyplom (AR) + fiolka | wszyscy | strażnicy antidotum |

## Elektronika
- **Główne ESP32-S3 + 2× 18650 z ładowarką na dole wieży** (stabilność, krótkie kable do LED, zegara, kryptexu, tabliczek, serw); USB-C do ładowania z tyłu wieży.
- **Jedno zasilanie w wieży** (decyzja): schowek bez własnej baterii. W schowku mały ESP32-C3 zasilany przewodem z wieży (5 V + GND), łączy się z wieżą przez ESP-NOW (albo trzecią żyłą UART); obsługuje silnik N20 koła 1, 6 czujników Halla i zatrzask odskakującej ścianki. Przez zawiasy idą więc tylko 2–3 cienkie żyły.
- **Trasa przewodu**: schowek → wzdłuż jego zawiasu do tylnego końca → rowkiem pod spodem pasa blatu do tylnego narożnika przy środkowym zawiasie → ten sam narożnik jest początkiem zawiasu tylnego sześciokąta → rowkiem w sześciokącie do podstawy wieży. Każdy zawias przecinany **w osi, na jego końcu** (ostatni knykieć z wycięciem, przewód biegnie wzdłuż osi), więc przy otwieraniu przewód się skręca, a nie łamie. Przewód: silikonowy 2–3 × 0,25 mm², z małym zapasem w kieszonce przy każdym zawiasie.
- **Blat**: czujniki totemów, gniazda obwodu pierwiastków i rdzenia — taśmą do wieży przy zawiasie tylnego sześciokąta (w razie kłopotu osobne małe ESP).

### Program wieży — pasek LED (sekwencja dla ESP32-S3, decyzja 2026-11-30)
Kod ESP32 jeszcze nie istnieje — to jest specyfikacja, którą program ma realizować:
1. **Start gry**: pasek zgaszony.
2. **Wieża postawiona** (czujnik Halla „wieża podniesiona”): pasek **szybko rośnie od dołu do góry** (dioda za diodą, ok. 25–30 ms na diodę, ciepła biel/złoto), na chwilę cały świeci, potem **gaśnie odwrotnie — od góry do dołu**, tym samym tempem. Jednorazowo (ponowne postawienie wieży w tej samej grze nie powtarza efektu). Wieża zgłasza w bazie `box/towerUp` = czas.
3. **Czeka na logowanie**: pasek ciemny.
4. **Każde zalogowanie** (`players/{osoba}` online po układance) zapala **jedną ćwiartkę na zielono** (od dołu, w kolejności logowania).
5. **Wszyscy zalogowani** (`meta/allJoined`): pas gaśnie, zostaje **jeden piksel jeżdżący powoli góra–dół** — aż do kroku 14 (totemy), gdzie pasek przechodzi w cykl dnia i nocy.
Jasność ograniczona (ok. 20–30 %), żadnego migania ani stroboskopu.

### Dźwięk z wieży (decyzja 2026-11-30)
- W wieży **głośnik** (DFPlayer Mini + głośnik 3 W, pliki na karcie microSD).
- **Zasada dla całego pudełka**: każdy element położony na czujniku (pionki mostu, latarnia, totemy, fragmenty rdzenia, koła na trzpieniach) daje od razu **krótki gong** — jasne potwierdzenie, że maszyna zauważyła ruch. Osobne dźwięki: błąd, otwarcie skrytki/szufladki, zaliczony krok (uderzenie zegara jak na telefonach).
- Dźwięki krótkie i miękkie, głośność ograniczona.

## Ukryte talenty (przydziela mistrz gry w panelu)
| Talent | Zagadka 1 | Zagadka 2 |
|---|---|---|
| Logik | sejf czasu (widzi mechanizm) | ułożenie 4 fragmentów na finał wg zagadki logicznej (czujniki w blacie) |
| Odtwórca przeszłości | spalony list (AR) | wyblakłe zdjęcie z 2059 odbudowane w AR → kryjówka Płomienia |
| Fizyk (dawniej Konstruktor) | koła w schowku (AR: wielkości, ożebrowania, ruch po 1. kole) | pierwiastki i obwód: skan związku → kolejność, liczby atomowe w AR |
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
- **Atlas nieba 2036** (`docs/atlas.html`, decyzja 2026-11-30): aplikacja tylko dla Astronoma (przycisk w grze, gdy talent się obudzi). Katalog nieba (5 planet, 12 znaków zodiaku) i atlas: dowolny dzień 2036 → w jakim znaku stoi każda planeta (widok z Ziemi, długość ekliptyczna). Gracze muszą znać **datę** z innej wskazówki (do ustalenia: „noc, gdy pierwsza próbka zadziałała”), znaleźć ją w atlasie i ustawić pierścienie. Gdy planety stoją dobrze, wycięcia pod pierścieniami są w jednej linii i blokada puszcza → fragment 4.

## Zagadki logiczne (wspólne)
- **Zegary, które kłamią** — 3 zegary spieszą się o x, 2x i x+y minut; każdy z 3 graczy widzi na telefonie tylko swój zegar, podpowiedzi są rozdzielone (klucz „B spieszy się dwa razy bardziej niż A” ma 4. gracz, przy 3 graczach gracz A); prawdziwą godzinę wpisuje się na telefonie. Zbudowane (wersja na telefonach).
- **Most w czasie** — 4 osoby (1, 2, 5, 10 min), portal 17 min, najwyżej dwoje naraz, jedna latarnia. **Decyzja 2026-11-30: fizycznie, pionkami** (szczegóły niżej, „Most w czasie — wersja fizyczna”).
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
- **Glify na pierścieniach zamka**: konstelacje z pliku autora (3 koncentryczne pierścienie glifów) — symbole na 3 pierścieniach przedniego sześciokąta; odręczne koło z 2 glifami i trzecim zdartym. **Model 3D gotowy (2026-11-30)**: `cad/zamek.py` — 23/17/12 glifów, mechanizm bez prądu (rowki z bramkami + zasuwka + zawleczka), zatrzask co glif; opis w `cad/README.md`. Rozwiązanie `SOL` w pliku (zmienia tylko bramki w pierścieniach). Gracze sprawdzają do 12 glifów wewnętrznego pierścienia.
- **Zagadka matematyczna (autor)**: 4 symbole = 4 różne cyfry; warunki: wszystkie różne, ⦶ > 3, ◎ − ⦶ > 3, ⦶ < 5, ▣ : ⊠ = 2, ◎ ≠ 8, 8 > ▣ > 3. **Jedno rozwiązanie: ◎ 9, ⊠ 3, ▣ 6, ⦶ 4** (sprawdzone wszystkie kombinacje). Kod z wzoru na dole kartki: ◎ ▣ / ⊠ ⦶ → **96 / 34**.
- **4 klocki w kolejności (autor)**: 4 klocki/symbole z magnesem w różnym miejscu; czujniki Halla sprawdzają kolejność. **Decyzja: to są 4 fragmenty rdzenia** (krok 17, Logik) z **emblematami talentów** zamiast abstrakcyjnych symboli: **klucz = 3** (⊠), **koło zębate = 4** (⦶), **gwiazda = 6** (▣), **oko = 9** (◎) — na każdym fragmencie emblemat, kolejność gniazd I–IV = od najmniejszej wartości (⊠ 3, ⦶ 4, ▣ 6, ◎ 9). Kodowanie (decyzja 2026-11-30, autor): **podstawa fragmentu nieforemna** (taka sama u wszystkich, np. z jednym ściętym rogiem), więc w gnieździe da się go położyć tylko w jednej pozycji. Wtedy wystarczy **jeden cyfrowy czujnik Halla na gniazdo**: każdy fragment ma magnes w innym miejscu podstawy (4 pozycje), a czujnik w gnieździe I–IV leży dokładnie pod magnesem fragmentu, który tam pasuje. Zły fragment nie trafia magnesem w czujnik, więc gniazdo „milczy”; wszystkie 4 włączone = kolejność dobra. (Wcześniej: magnes lewy/prawy × N/S i 2 liniowe czujniki na gniazdo.)

- **Labirynt z kluczem magnetycznym (autor)**: kwadratowy labirynt (wzór od autora), w środku stalowa kulka w zamkniętych korytarzach; gracze prowadzą ją od góry **Sową** (decyzja 2026-11-30: pionkiem jest totem Sowa, magnes 10×3 w stopie; pokrywa labiryntu cienka, ok. 2 mm, żeby magnes ciągnął kulkę). Kulka wypada przy wyjściu i przyczepia się do stopy Sowy — Sowa z kulką to klucz. Sowa wraca potem do gry jako totem w kroku 14, więc nie może być schowana w wieży ani w doniczce. **Wieża podnoszona ręcznie** (decyzja 2026-11-30, bez serwa); do ustalenia, czy w podstawie zostaje czysto mechaniczny zatrzask, który kulka pod Sową naciska przez otwór, czy labirynt daje inną nagrodę. Propozycja zatrzasku (bez prądu): w podstawie obok wieży płytkie gniazdo Ø 46 z otworem ok. Ø 9 na środku (palec nie wejdzie); pod otworem popychacz z klinem, który przy wciśnięciu odsuwa sprężynową zasuwkę z wycięcia w nodze wieży. Kulka pod stopą Sowy wystaje kilka mm i wciska popychacz; potem wieżę podnosi się ręcznie. **Miejsce (decyzja): wewnętrzna strona przedniego sześciokąta** (leży płasko po otwarciu; zamek i labirynt to dwie strony tej samej ścianki). Kalendarz z zagadki z datą — jeśli wejdzie — trzeba umieścić gdzie indziej.

- **Pasek LED na wieży przy logowaniu (autor)**: od początku gry pasek na wieży **nie świeci**. W kroku 4 (logowanie) **każde zalogowanie telefonu zapala jedną ćwiartkę paska na zielono**, więc 4 graczy = cały pas zielony. Po zalogowaniu wszystkich pas gaśnie i zostaje **jeden piksel LED, który powoli przesuwa się góra–dół** (maszyna „oddycha”, żyje i czeka). Ten ruch trwa aż do totemów (krok 14), gdzie pasek przechodzi w cykl dnia i nocy.
  - Do ustalenia: przy grze na 3 osoby pas dzieli się na 3 części (propozycja) albo ostatnie zalogowanie zapala dwie ćwiartki.
  - Technicznie: ESP32 w wieży czyta z bazy `players/*` i `meta/allJoined`, dioda po diodzie, z ograniczoną jasnością. Ruch piksela ma być spokojny, bez migania.

- **Logowanie przez układankę (autor, 2026-11-30)**: samo kliknięcie nie wystarcza. Po wyborze osoby każdy dostaje na telefonie szybką układankę na rozgrzewkę, wszystkie w tym samym stylu, każda z innym układem: siatka 3 × 3 mosiężnych płytek z torem, który trzeba połączyć od sygnału maszyny (góra) do swojego koła zębatego (dół). Dotknięcie obraca płytkę o 90°, 4 płytki są obrócone, więc najkrócej 4 ruchy. Połączona część toru świeci. Po połączeniu gracz jest „w maszynie” (koło w lobby się kręci, ćwiartka paska na wieży zapala się na zielono).
- **Wyblakłe zdjęcie przeniesione do aktu III (2026-11-30)**: w akcie II zostaje jedno AR (spalony list). Kolejność kroków bez zmian, zdjęcie (krok 9) otwiera akt III, bo prowadzi do koła 6 potrzebnego zaraz w kole w schowku.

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
- **Sowa otwiera wieżę**: kulka pod stopą Sowy zwalnia mechaniczny zatrzask (propozycja z gniazdem i popychaczem), wieżę podnosi się ręcznie, a **pod wieżą leży list albo zagadka** (do ustalenia co: może to miejsce na spalony list).
- **Pierwiastki w skrytkach**: w każdej skrytce **po 2–3 płytki** (10 płytek: 7 właściwych + 3 zmyłki). Rozkład na skrytki do ustalenia.
- **Wyblakłe zdjęcie pokazuje ukryty Płomień** (totem do kroku 14), a nie koło 6. Sowa jest pod ręką od początku (labirynt), Płomień trzeba znaleźć.
- **Do decyzji: pierwiastki zamiast kół zębatych** w schowku (krok 10) — patrz rozmowa; wpływa na przekładnię i korbę (krok 12) oraz na to, skąd biorą się koła 2–6.

## Ustalenia z 2026-11-30 (popołudnie)
### Sieć maszyny i PIN
- **Nazwa sieci jest potrzebna**: bez połączenia z siecią maszyny nie działają transmisje ani talenty. Kartka z nazwą sieci jest w paczce.
- **Nazwa sieci = nazwa firmy kurierskiej: Chronos Ekspres** (np. sieć `Chronos_Ekspres`).
- **Hasło Wi-Fi (decyzja)**: kurierka (głos kobiecy) dzwoni i mówi, że z pytaniami można dzwonić pod **205 920 360** — to hasło do sieci maszyny. Numer jest wymyślony (zaczyna się od 20, takiego numeru kierunkowego w Polsce nie ma). Kurierka mówi, że „ten numer pomaga otwierać różne drzwi”, ale **wykorzystany jest tylko raz — przy Wi-Fi**. Gracze muszą sami wpaść, że numer to hasło.
  - Do ustalenia technicznie: prawdziwe Wi-Fi (osobny router albo hotspot o tej nazwie, hasło = PIN) czy „sieć” w samej stronie gry (lista sieci, wybór sieci maszyny, wpisanie PIN-u, potem wybór osoby i układanka).

### Zagadka matematyczna — dwa warianty
- **A**: kartka z zagadką leży w jednej skrytce i służy do otwarcia innej.
- **B** (autor, **wybrany**): **Logik** skanuje telefonem jakiś przedmiot. Po wpisaniu hasła przedmiot udostępnia **każdemu graczowi jedną linijkę** zagadki (7 warunków rozdzielonych między telefony). Gracze **spisują je na kartkę i rozwiązują razem**. Końcowy kod (◎ ▣ / ⊠ ⦶ = 96 / 34) **wpisuje się gdzieś** — do ustalenia gdzie.
- Rozwiązanie bez zmian: ◎ 9, ⊠ 3, ▣ 6, ⦶ 4 (te same wartości porządkują fragmenty rdzenia w kroku 17).

### Pierwiastki (nowy pomysł autora)
- W trakcie gry gracze **zbierają kwadratowe płytki pierwiastków**, jak z układu okresowego (symbol, np. C, N, O).
- **Decyzje (autor):** talent Konstruktor → **Fizyk**. Pierwiastki **zastępują naprawę obwodu** (krok 16), ale obwód zostaje: **każdy pierwiastek łączy się kabelkiem z jego liczbą atomową**. Gracze znajdują **7 płytek**.
- **Sloty są ponumerowane 1–7.** Kolejność płytek w slotach wyznacza **Fizyk po zeskanowaniu związku chemicznego** (AR na wzorze związku) **albo z nagrania** — do wyboru.
- Liczby atomowe pokazuje telefon Fizyka (AR nad płytką); gracze łączą kabelkiem gniazdo slotu z zaciskiem właściwej liczby (zaciski z liczbami, kilka nadmiarowych).
- **Bez magnesów i halli**: płytek nie trzeba rozpoznawać — wieża sprawdza tylko **połączenia kabelków** (slot k ↔ liczba atomowa pierwiastka k). Każde włożone połączenie = gong.
- 7 kabelków leży w szufladce po totemach (zamiast mosiężnych mostków).
- Pasuje do fabuły: antidotum ANT-36 to związek chemiczny, a 7 płytek to jego „przepis”.
- **Zestaw (decyzja: mniej znane, dziwne nazwy):**

  | Pierwiastek | Symbol | Liczba atomowa |
  |---|---|---|
  | Ruten | Ru | 44 |
  | Tellur | Te | 52 |
  | Prazeodym | Pr | 59 |
  | Dysproz | Dy | 66 |
  | Iterb | Yb | 70 |
  | Hafn | Hf | 72 |
  | Bizmut | Bi | 83 |

  **+ 3 pierwiastki dla zmyłki** (płytki, które nie pasują do żadnego slotu): **Samar** Sm 62, **Gadolin** Gd 64, **Tul** Tm 69 — razem **10 płytek** i **10 zacisków** z liczbami atomowymi (44, 52, 59, 62, 64, 66, 69, 70, 72, 83). Kolejność slotów 1–7 wyznacza skan związku Fizyka; zmyłki zostają poza obwodem.
  Do ustalenia: gdzie gracze znajdują każdą płytkę.

## Odrzucone
Fałszywe koła, piksele w AR, latarka/konstelacja na suficie, zegar binarny, klepsydry, mata z 6 ścianek.

## Otwarte (stan 2026-11-30)
- **Spalony list**: treść i co daje w grze (dziś krok 5 nic nie otwiera) — „później”.
- **Data na niebie** dla pierścienia planet (jedna data w 2036) i skąd gracze ją znają.
- **Sieć maszyny**: prawdziwe Wi-Fi czy sieć w stronie gry (Chronos Ekspres, hasło 205 920 360).
- **Zagadka matematyczna** (wariant B, Logik): jaki przedmiot skanuje, jakie hasło odblokowuje linijki, gdzie wpisuje się kod 96 / 34.
- **Pierwiastki**: gdzie leży każda płytka, kolejność w slotach, skan związku czy nagranie.
- **Przekładnia**: dokładne pytanie i liczba obrotów korby.
- **Tabliczki**: jakie symbole i co pokazuje AR Astronoma.
- **Wyblakłe zdjęcie**: kadr i miejsce, gdzie ukryty jest Płomień (np. doniczka), inicjał siostry.
- **Pod wieżą**: list czy zagadka (i jaka).
- **Zamek z glifami**: które 3 glify są rozwiązaniem, wygląd przypalonej kartki.
- Drobne: pasek LED przy 3 graczach; kalendarz z datą.
