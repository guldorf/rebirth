# CAD — części do druku (OpenSCAD)

Pliki STL są w `stl/` w katalogach (2026-12-02):
- `stl/zamek/` — zamek z glifami (14 plików), `stl/korba/` — korba zegara (jednoczęściowa) i klocek gniazda w wieży,
- `stl/pudelko/` — ścianka pudełka, `stl/testy/` — wydruki testowe (zawias, magnesy, stopa totemu), `stl/testy/antena/` — segmenty anteny, klucz trójkątny, śruba, `stl/baterie/` — baterie z pierwiastków (walce, starsze), `stl/baterie_kostka/` — baterie-kostki.
- Figurka Dr Dooma jest poza repo (model cudzy): `_MEGA/Bambu/39 figurki/` (tam też `Doom_i_korba_do_druku.3mf`).

## Ścianka z zawiasem — `scianka.scad`

- 6 jednakowych ścianek 300 × 100 mm (rozstaw osi zawiasów), grubość 6 mm → mata 60 × 30 cm.
- Knykcie na obu długich krawędziach na przemian, więc dowolne dwie ścianki pasują do siebie.
- Oś zawiasu w połowie grubości, knykieć Ø 6 mm = grubość → po rozłożeniu blat jest równy.
- Oś: filament 1,75 mm (luźno) albo pręt mosiężny 2 mm (ciaśniej). Otwór `PIN = 2.2`.
- **Zaślepka (2026-12-05, pomysł autora)**: ostatnie **5 mm** otworu w ostatnim knykciu (koniec y = 300, prawa krawędź) jest pełne (`ZASL = 5`, 0 = na wylot) — filament wsuwa się od przodu i opiera o zaślepkę, z tyłu nie wypadnie. **Zaślepiony koniec = tył pudełka** (strona bez zamka); na czole ścianki przy tym końcu jest płytkie nacięcie 8 × 1 mm. Oś szóstego szwu jest przez to krótsza: **ok. 30,6 cm** (295 mm w knykciach + 11 mm w zawleczce).
- Szósty szew (między ścianką 6 i 1, **u góry**, w górnym narożniku sześciokątów) ma te same knykcie — jego oś to **filament przyklejony do zawleczki zamka** (od 2026-12-03, opis w „Zamek z glifami”): wyciągnięta zawleczka wyciąga oś, szew się rozpina i pudełko się rozkłada.

### Pliki
- `stl/testy/test_zawiasu_60x40.stl` — **wydrukuj najpierw 2 sztuki** i sprawdź luz osi i obrót. **Wydrukowany 2026-12-03: dobrze** — filament 1,75 wchodzi z delikatnym luzem, `PIN = 2.2` zostaje.
- `stl/pudelko/scianka_300x100.stl` — ścianka docelowa, 6 sztuk.

### Druk (Bambu Studio)
- Na płasko, tak jak w pliku (wierzch = blat maty).
- PETG albo PLA, 3 obwody, wypełnienie 15–20 %.

### Gdy luz jest zły
Zmień parametry na górze `scianka.scad` i wyeksportuj ponownie:
`PIN` (otwór osi), `GAP` (luz między knykciami wzdłuż osi), `CLR` (luz knykcia do krawędzi sąsiada).

```
openscad -o stl/pudelko/scianka_300x100.stl scianka.scad
openscad -o stl/testy/test_zawiasu_60x40.stl -D L=60 -D W=40 -D N=4 scianka.scad
```

## Ścianki we wzorze baterii-kostki — `scianka_wzor.py` (2026-12-11)
Wygląd zewnętrznej obudowy jak bateria-kostka: **ścieżki jak na płytce drukowanej** (wzdłuż toru i skoki pod 45°) jako **wkładki w drugim kolorze** w rowkach 0,6 mm (3 warstwy) — ścianka zostaje gładka i płaska. Bazą jest `stl/pudelko/scianka_300x100.stl` (zawiasy bez zmian).
- Filamenty (zmiana autora 2026-12-12): **na zewnątrz ścianka PLA Silk Dual srebrno-złoty + ścieżki biały silk**; **od środka (blat maty) odwrotnie — wierzchnia warstwa 0,6 mm biały silk, ścieżki srebrno-złote** (ścianka prześwituje przez wycięcia w białej warstwie), wokół srebrno-złota ramka 1,5 mm. Wcześniej ścieżki zewn. były zielono-czarne.
- Pliki `stl/pudelko_wzor/scianka_<n>_baza.stl` (srebrno-złoty), `…_sciezki_zewn.stl` (biały), `…_bialy_wewn.stl` (biały) (n = 1…6, każda ścianka inne ścieżki, na zewnątrz i w środku też inne). **W Bambu Studio wczytać 3 pliki jednej ścianki naraz → „jeden obiekt z wieloma częściami” → przypisać filamenty częściom** (AMS). Druk jak dotąd na płasko: spód (na stole) = zewnątrz pudełka, wierzch = blat.
- Zmiana koloru tylko w pierwszych i ostatnich 3 warstwach (ok. 12 zmian na ściankę). Ścieżka 2 mm, tory co 4,6 mm, 4 mm od zawiasów i 6 mm od końców. Parametry na górze skryptu; podgląd `podglad/scianka_wzor.png`.
- **Sześciokąty** — `szesciokaty_wzor.py` (podgląd `podglad/szesciokaty_wzor.png`), pliki `stl/pudelko_wzor/szesciokat_*.stl`:
  - **przód (zamek)**: `szesciokat_przod_korpus_baza.stl` + `…_sciezki_zewn.stl` + `…_znacznik.stl` **zamiast** `zamek_korpus.stl` (ścieżki wzdłuż 6 boków w pasie wokół pierścieni, omijają zawleczkę i znacznik); `szesciokat_przod_pokrywa_baza.stl` + `…_bialy_wewn.stl` **zamiast** `zamek_pokrywa_tylna.stl` (od środka pudełka biała warstwa ze srebrno-złotymi ścieżkami, ścieżki omijają otwory). Pozostałe części zamka bez zmian. Po zmianie `zamek.py` uruchomić najpierw `zamek.py`, potem `szesciokaty_wzor.py` (korpus odtworzony w skrypcie, objętość sprawdzana z `zamek_korpus.stl`).
  - **tył**: `szesciokat_tyl_plyta_*.stl` — **płyta robocza** bok 106 × 6 mm (zewnątrz białe ścieżki na spodzie, od środka biała warstwa ze srebrno-złotymi ścieżkami na wierzchu: `…_baza`, `…_sciezki_zewn`, `…_bialy_wewn`), dopóki nie ma właściwego modelu tylnego sześciokąta (zawias przy blacie, wieża).

## Złożenie — `zlozenie.scad`
`MODE = "zamkniete" | "mata" | "kolizja"`. Tryb `kolizja` liczy część wspólną dwóch sąsiednich ścianek
w pozycji zamkniętej — pusty wynik („top level object is empty”) znaczy, że nic się nie zderza.

## Koła zębate do schowka — `kola.scad` — WYCOFANE (pierwiastki zamiast kół; STL usunięte 2026-12-02, skrypt zostaje)
- 6 kół, zęby ewolwentowe, **moduł 2**, kąt przyporu 20°, grubość 6 mm. Zęby: 24, 36, 20, 40, 28, 32.
- Odległość osi sąsiednich trzpieni = suma promieni podziałowych (z = 2r/m) — rozstaw w `TRZPIENIE` (mm na ukośnej ściance schowka).
- Każde koło ma inne ożebrowanie: 3 szprychy, 4 szprychy, 5 łukowych, 6 cienkich, 5 otworów, 3 okna.
- **Otwór D** (trzpień Ø 5 mm ze ścięciem 0,5 mm, jak wałek silnika): koło wchodzi tylko w jednej pozycji, a znaczek ▲ na piaście pokazuje ścięcie.
- Od spodu gniazdo na **magnes 4×2 mm** 6,2 mm od osi, po stronie ścięcia — przy trzpieniu w pozycji startowej leży nad czujnikiem Halla.
- Koło 6 ma bolec-krzywkę (Ø 6, 7 mm), który zwalnia zatrzask skrytki.
- Trzpienie obracają się w ściance (np. łożyska 5×10×4 albo tulejki); trzpień 1 napędza silnik N20. Trzpienie powinny mieć lekki zatrzask w pozycji startowej.
- Druk: na płasko, PLA/PETG, 0,2 mm, bez podpór.

```
openscad -o stl/kolo_1.stl -D NR=1 kola.scad      # ... NR=6
openscad -o podglad/kola_uklad.png -D NR=0 kola.scad
```

### Koła w krzywych (do własnego modelowania środka) — `kola_krzywe.py`
- `krzywe/kolo_1…6.svg` i `.dxf` (mm, 1:1): warstwa **KONTUR** = zarys zębów (ten sam co w STL) + **otwór D Ø 5,2** ze ścięciem 2,1 mm od osi (po stronie +X); warstwa **POMOCNICZE** = koło podziałowe i krzyżyk osi.
- `krzywe/kola_uklad.svg/.dxf` — wszystkie 6 kół na ściance 300 × 173,2 mm, obrócone tak, żeby zęby siedziały we wrębach (sprawdzone: bez kolizji, luz ok. 0,12 mm).
- Piasta, ożebrowanie i gniazdo magnesu — do domodelowania. Zmiana otworu: `BORE`, `FLAT` na górze skryptu, potem `python cad/kola_krzywe.py`.

## Zamek z glifami (krok 1) — `zamek.py`
Przedni sześciokąt (**bok 106 mm** — osie zawiasów pudełka leżą na sześciokącie o boku 100, a ścianki 6 mm i knykcie Ø6 sięgają 103,5; wierzchołek u góry) z 3 obrotowymi pierścieniami glifów z pliku autora
(`glyphs.pdf` → `glify_z_pdf.py` → `glify.json`): **23 / 17 / 12 glifów**. Bez prądu.

- **Działanie**: od spodu każdy pierścień ma rowek z jedną bramką pod właściwym glifem. Pod pierścieniami w kanale
  leży zasuwka z 3 bolcami; sprężyna Ø4 dociska ją do rowka w zawleczce (Ø5, w górnym narożniku, na osi górnego szwu). Gdy 3 właściwe
  glify stoją pod czerwonym znacznikiem, pociągnięcie zawleczki (skos w rowku) wpycha zasuwkę do środka i zawleczka wychodzi.
  Każdy inny glif blokuje (sprawdza `zamek_test.py`: brak kolizji części + blokada dla wszystkich błędnych glifów).
- **Zawleczka otwiera pudełko (przeróbka 2026-12-03)**: zawleczka **Ø5** leży **dokładnie na osi górnego (szóstego) szwu** pudełka — w górnym narożniku zamka, 100 mm od środka. Oś tego szwu to **jeden kawałek filamentu 1,75, ok. 31 cm** (300 mm przez wszystkie 10 knykci + 11 mm w zawleczce): od tyłu zawleczka ma otwór **Ø1,85 × 11 mm**, filament wkleić klejem CA. Właściwe glify → zasuwka puszcza → gracz ciągnie zawleczkę do siebie, a za nią **filament wysuwa się z knykci** (ok. 31 cm przed pudełkiem) → górny szew się rozpina → ścianki się rozkładają. Ta sama oś trzyma przedni sześciokąt w pionie.
  - Filament na oś **wyprostować** (zawiesić z ciężarkiem i ogrzać suszarką) albo dać **pręt mosiężny Ø2** (gładszy; wtedy otwór w zawleczce powiększyć do 2,1 — `FIL_D` w `zamek.py`).
  - Do sprawdzenia: przeciągnięcie filamentu przez 2 testowe zawiasy ustawione w linii (opór); czy ścianki same opadają (inaczej lekka gumka / magnesy).
- **Zatrzask co glif**: 3 sprężyste języczki z wypustką w podłodze korpusu, dołki od spodu pierścieni.
- Pierścienie trzymają się nawzajem stożkowymi zakładkami 45°, całość trzyma środek (2× M3 od tyłu).
- **Luzy: szczelina 0,3 mm wszędzie, gdzie coś się rusza** (2026-12-03; `GAP` w `zamek.py`): między pierścieniami, pierścieniem a kieszenią i środkiem, zawleczka Ø5 w otworze Ø5,6, zasuwka w kanale (bokiem, z tyłu i z przodu), bolce zasuwki w rowkach pierścieni. Jeśli chodzi za ciasno albo za luźno — zmienić `GAP` i przedrukować.
- **Rozwiązanie**: `SOL = [4, 9, 2]` na górze `zamek.py` (numery glifów od góry, zgodnie z zegarem, od 0).
  Zmiana rozwiązania = przedrukować 3 pierścienie (bramki).

| Plik STL (w `stl/zamek/`) | Ile | Druk |
|---|---|---|
| `zamek_korpus.stl` (+ `zamek_korpus_znacznik.stl` — czerwony trójkąt) | 1 | tyłem do stołu; **podpory tylko pod 3 języczkami** (dostępne od tyłu) |
| `zamek_pierscien_zew/srod/wewn.stl` + `…_glify.stl` | po 1 | przodem do góry; glify drugim kolorem (wczytać oba pliki naraz → „jeden obiekt z wieloma częściami”) |
| `zamek_srodek.stl` + `zamek_srodek_wpust.stl` | 1 | przodem do góry, wpust złotym |
| `zamek_zasuwka.stl` | 1 | na płasko, bolcami do góry |
| `zamek_pokrywa_tylna.stl` | 1 | na płasko |
| `zamek_zawleczka.stl` | 1 | pionowo, tyłem (otwór na filament) do stołu, z podporą pod uchwytem; PETG mocniejszy (ścianka wokół filamentu ok. 1 mm w rowku) |

Drobne: 7× wkładka M3 (5 w narożnikach korpusu od tyłu, 2 w środku), 5× M3×6 + 2× M3×10, sprężyna Ø4 × ok. 14 mm.
**Pliki do druku ze ścieżkami białymi (2026-12-13): `druk/zamek/*.3mf` + `druk/zamek/LISTA.md`** (`python cad/druk_zamek.py`) — jeden 3MF na wydruk, części w kolorach już na miejscach; filamenty F1 srebrno-złoty, F2 biały, F3 czerwony, F4 czarny (lista w LISTA.md).

Podglądy: `podglad/zamek_przod.png`, `zamek_3d.png`, `zamek_rozlozony.png`, `zamek_mechanizm.png`, `zamek_pierscien_spod.png`
(`python cad/zamek_podglad.py`). Do dopracowania: zawias sześciokąta przy blacie (sam zamek jest już na osi szwu).

## Totemy Kogut i Sowa (krok 12) — `totemy.py` (2026-12-03)
- Figurki z modeli autora z MakerWorld (licencje tylko do własnego użytku): **siatki i STL nie są w repozytorium**. `python cad/totemy.py` czyta `_MEGA/Bambu/68_Rebirth/gallo_tribal.3mf` i `sowa.3mf`, zapisuje tam `totem_kogut.stl`, `totem_sowa.stl` i `totem_dekielek.stl` (×2) (inne pliki: `python cad/totemy.py kogut.3mf sowa.3mf folder`).
- **Wysokość 50 mm razem z podstawą**, obie figurki w tej samej wysokości (45 mm, 0,4 mm wtopione w podstawę), siatki uproszczone do 0,015 mm.
- **Podstawa Ø30 × 5 mm** (2026-12-03, było Ø44 — łatwiej schować), płaski spód, fazka 1 mm na górze; figurka wyśrodkowana na swojej stopie (ogon koguta wystaje ok. 1,5 mm). Pola na blacie (Słońce, Księżyc): płytkie wgłębienie **Ø 32 mm, 1 mm** — totem sam „wskakuje” na środek, nad czujnik.
- **Gniazdo na magnes od spodu, na środku: Ø10,33 × 4,48 mm** — magnes **Ø9,9 × 2,9** (2026-12-05; wcześniej Ø7,2 × 3,4 na Ø6,9 × 2,2 — luz przeniesiony proporcjonalnie). **Dekielek na cały spód**: krążek **Ø30 × 1 mm z fazką 1 mm** (`totem_dekielek.stl`, płasko fazką do stołu, przykleić pod podstawę) — zakrywa magnes i cały spód; totem z dekielkiem ma 51 mm. Biegun **na dole**: **Kogut N, Sowa S** (czujnik Halla liniowy pod polem rozpoznaje totem po biegunie) — sprawdzić przed zamknięciem dekielkiem.
- Druk: Kogut czerwony, Sowa biała; Kogut ma cienkie nogi (ok. 2 mm) — podpory drzewiaste, ostrożnie zdejmować.

## Korba zegara — `korba.py` (jednoczęściowa, 2026-12-03)
- Po wydruku próbnym: **jedna część** — ramię (17 mm między osiami, 4 mm grubości), **nieruchomy uchwyt** Ø8 × 10 i od tyłu **kwadratowy czop 6 × 6 × 7 mm** z fazką i magnesem 3×2 w czole. Plik `stl/korba/korba.stl` (26,5 × 22,5 × 8,4 mm).
- **Gniazdo w wieży na enkoderze KY-040 (2026-12-13, `korba_enkoder.py`)** — zamiast klocka `korba_gniazdo` i AS5600: `stl/korba/korba_sprzeglo.stl` (złote, kołnierz Ø18 / trzon Ø12 × 21,6) wciskane od zewnątrz na oś D enkodera, kwadratowe gniazdo 6,6 × 7 na czop korby i magnes 3×2 na dnie; `stl/korba/korba_uchwyt.stl` — mostek 39 × 24 × 27,6 wklejany od środka na ścianę 8, w płytce otwór Ø7,5 na tuleję M7 (enkoder przykręca się nakrętką z kompletu). Otwór w ścianie Ø12,6, oś **85 mm nad dołem korpusu** (nad bębnem; mostek + płytka KY-040 sięgają ok. 38 mm w głąb). Druk: sprzęgło kołnierzem na stole, mostek stopkami na stole (płytka jako most), bez podpór. **Oś za tuleją 13 mm — potwierdzone zdjęciem z linijką 2026-12-13 (oś ok. 20 mm od korpusu, tuleja 7 mm); otwór na oś ma 10 mm głębokości, więc ±2 mm się zmieści.** Przekrój: `podglad/korba_enkoder.png`. Stary klocek `korba_gniazdo.stl` zostaje do testów korby.
- **Gniazdo w wieży** — osobny klocek jak nakrętka śruby wieży: `stl/korba/korba_gniazdo.stl` (16 × 16 × 16), kwadrat 6,6 (luz 0,3 na stronę — po teście 2026-12-03 o 0,1 luźniej) × 7,5 mm, fazka wejścia, magnes 3×2 na dnie. Wkleja się go w ścianę wieży na oś mechanizmu korby (krzywka z mikrostykiem); z wieży nic nie wystaje.
- **Mieści się w figurce Dooma** z nową zakrętką (`python cad/korba.py --schowek`): korba leży na boku, cała w schowku.
- Druk: **na płaskim boku** (ramię i uchwyt mają spłaszczenie 3,4 mm od osi) — czop i uchwyt leżą poziomo, bez podpór.

## Antena / klucz i śruba wieży — `antena_test.py` (wersja 2 po wydruku próbnym, 2026-12-03)
- **Decyzja autora 2026-12-04: wariant B** (dwa magnesy Ø2,9 × 3,9, segment Ø9,5). Wariant A wyłączony. Kieszeń magnesów **+0,35 mm na wysokości** (luźniej wchodzą), **bez otworów na kołki** — połówki tylko się klei. **Śruba wieży — OK.**
- **Segmenty okrągłe** (delikatniejsze niż kwadrat 12 × 12), **łączenie kwadratowe** (czop w gnieździe przenosi obrót), **czop 3 mm / gniazdo 3,2 mm** (o 1 mm głębiej), luz czopa 0,2 na stronę. Kieszenie magnesów **+0,4 mm na średnicy** (było +0,3), +0,3 na wysokości, ścianka nad magnesem 0,8 mm — magnesów nie widać. Segment drukowany w **dwóch połówkach** (płaszczyzną podziału do stołu), skleić (od 2026-12-04 bez kołków).
- **Wariant A** — magnes **Ø6,9 × 2,2**: segment **Ø11**, czop 6 × 6. Magnes Ø6,9 nie mieści się w czopie, więc oba magnesy siedzą w korpusie (pod czopem i nad gniazdem) — po złożeniu ok. 4,6 mm od siebie, trzymają słabiej.
- **Wariant B** — **dwa magnesy Ø2,9 × 3,9 jeden na drugim** (Ø2,9 × 7,8): segment **Ø9,5**, czop 5 × 5, magnesy w osi (w czopie i nad gniazdem), ok. 1,8 mm od siebie — **trzymają mocniej, polecany**.
- **Klucz**: trójkątne gniazdo bez zmian (bok 8 + 0,25 luzu, głęb. 7 — pasowało), koniec klucza rozszerzony do **Ø12** (trójkąt nie mieści się w Ø9,5).
- **Śruba wieży**: **bez łba i kołnierza** — gwint Ø10,8 / skok 3, krótka szyjka Ø9,8 i od razu **trójkątny trzpień** (bok 8, Ø opisany 9,2 — nie większy niż segment); **kierunek gwintu odwrócony** (śruba i nakrętka). Nakrętka-klocek 24 × 24 × 10 bez zmian.
- Pliki `stl/testy/antena/`: `segment_B_polowka_1/2`, `klucz_B_polowka_1/2`, `antena_B_plyta` (2 segmenty + klucz), oraz `sruba` (gwintem do stołu) i `nakretka`. `python cad/antena_test.py` sprawdza kolizje po złożeniu (wszystkie 0).
- **Układ na wieży (decyzja autora 2026-12-05, wieża dziesięciokątna)**: 4 jednakowe `segment_B` i `klucz_B` (koniec Ø12) stoją **na co drugiej ściance** (środek górnej krawędzi), klucz na przedniej; **gniazdo na środku dachu jest puste** — wchodzi w nie cała antena. Kształty części bez zmian.
- **Polaryzacja**: przed klejeniem przyłóż magnesy — w każdym segmencie oba magnesy tym samym biegunem w stronę czopa, wtedy każdy segment łączy się z każdym.

## Antena = śrubokręt w poprzek wieży — `antena.py` (2026-12-11, wcześniej 2026-12-06 przez całą wysokość)
- Wieża leży na ścianie 0. Śrubokręt wchodzi przez złoty kołnierz w ścianie 5 (na wierzchu), oś **92 mm od dołu korpusu** — najwyżej, jak się da: nad oknem bębna, pod torami segmentów (111–183); wyżej na ścianie 0 jest panel kryptexu.
- **5 jednakowych segmentów** (2026-12-12; wcześniej klucz + 3 segmenty Ø9,5 + rączka): `segment_polowka_1/2` × 5 — **Ø12 × 25,5**, na górze **trójkątny czop** 8 mm × 6,6, w spodzie **trójkątne gniazdo** 7 mm (luz 0,25, fazka wejścia) — to samo gniazdo wchodzi na trzpień śruby, więc **każdy segment jest kluczem**. Magnesy Ø2,9 × 3,9 po 2: w czopie (ścianka ok. 0,7 mm) i nad gniazdem, po złożeniu 2,0 mm od siebie; połówki płasko, sklejone. Długość **liczona z grubości wieży**: 4 segmenty z czopem kończą się 1,4 mm pod górą kołnierza, piąty wystaje 24 mm — **potrzebne wszystkie**. Antena na dachu ok. 134 mm. Dawne `klucz_*` i `raczka_*` skrypt usuwa.
- `sruba` (gwint 18 mm, trójkątny trzpień), `nakretka` (z lejkiem: kołnierz Ø32 przyklejony od środka do ściany 0, gwint v 3…13, kanał Ø13 prowadzi klucz na trzpień, gniazdo rury), `kolnierz` (złoty, w ścianie 5), `rura` (prowadnica Ø16/13 × 85,2 — albo kupna rurka 16 × 1,5). Zablokowana: koniec śruby 5 mm w otworze w blacie (Ø11,6, blat 6 mm). 4 obroty → śruba 12 mm wyżej, wychodzi z blatu, w nakrętce zostaje 6 mm (nie wypadnie).
- Skrypt sprawdza złożenie (dolny segment na trzpieniu, segment w segmencie, segmenty w rurze, nakrętce i kołnierzu, śruba w ścianie i blacie — kolizje 0) i odkręcenie. Podgląd `podglad/antena.png`.

## Test pełnego zawiasu wieży — `zawias_wiezy.py` (2026-12-13)
Autor: zawiasy trzymające wieżę muszą być **pełne, na całej długości boku** (wieża jest ciężka). Test: cały zawias 100 mm (bok tylnego sześciokąta) + kawałek sześciokąta (trapez 40 mm w głąb, boki pod 120°) + kawałek segmentu stołu (40 × 116 × 6).
- Pliki `stl/testy/zawias_wiezy/`: `zawias_szesciokat.stl`, `zawias_segment.stl` (płasko, spodem do stołu, bez podpór — otwór osi w kształcie kropli), `zawias_rura.stl` (oś Ø8 / Ø5,6 × 84, pionowo; albo kupna rurka 8 × 1), `zawias_zatyczka.stl` (Ø8,5 × 2).
- 8 knykci Ø14 naprzemiennie (skrajne 18 mm, 6 wewnętrznych po ok. 10,3), luz 0,4, krawędź płyty 7,4 od osi; oś 7 mm nad spodem (knykcie stoją na stole, nad blat wystają 8 mm).
- Przewody: od wieży kanałem w skrajnym knykciu sześciokąta do komory przed rurką, rurką na drugą stronę, kanałem w skrajnym knykciu segmentu i rowkiem w płycie. Montaż: rurkę wsunąć od strony segmentu do oporu, przewody, zatyczka.
- Skrypt sprawdza: obrót sześciokąta 0…95° bez kolizji z segmentem, rurka bez kolizji, wszystkie STL szczelne. Podgląd `podglad/zawias_wiezy.png`.

## Kryptex — `kryptex.py` + klapka — `kryptex_klapka.py` (2026-12-13, wersja 2)
Krok 7. Decyzje autora 2026-12-13: liczby 1–20 zostają, kryptex większy, **klapka na 4 ścianach wieży (7, 8, 9, 0)**, **serwo pod kryptexem**, **wszystkie zawiasy jak zawiasy stołu (oś = filament 1,75)**. Kryptex **Ø80 × 62 mm, biały, 2 tarcze i liczby złote**, kod od góry **11 · 10 · 8 · 3 · 15** na linii odczytu (trójkątne wcięcia w tarczach). W środku szuflada **Ø51 × ok. 55 mm** (fragment 1 + zwinięte zdjęcie, krótszy bok 45 mm).
- Pliki kryptexu `stl/kryptex/`: `kryptex_obudowa.stl` (biały, **kołnierzem do stołu** — plik obrócony), `kryptex_szuflada.stl` (biały, 5 zębów), `kryptex_tarcza_dol.stl` / `kryptex_tarcza_gora.stl` (złote), `kryptex_pierscien_<k>_baza.stl` (biały) + `kryptex_pierscien_<k>_liczby.stl` (złote wkładki 0,6 mm) dla k = 1 (góra) … 5 (dół) — **bazę i liczby jednego pierścienia wczytać razem jako jeden obiekt z 2 częściami** (AMS). Każdy pierścień jest inny (bramka pod inną liczbą) — numer na pliku.
- Mechanizm: obudowa (rura Ø59,6 z kołnierzem Ø65 u góry) ma podłużną szczelinę; szuflada w niej ma 5 zębów, każdy w rowku swojego pierścienia. Pierścień ma w otworze rowek (nad nim faza 45° — bez podpór) i jedną osiową bramkę pod liczbą z kodu; szuflada z tarczą górną wysuwa się do góry tylko wtedy, gdy wszystkie bramki stoją przy szczelinie.
- Montaż: szuflada w obudowę (zęby w szczelinie) → pierścienie nasuwane od dołu w kolejności 1…5, bramką do szczeliny → tarcza dolna na klej (gniazdo 1,2 mm na rurę). Tarcza górna na klej na szufladę (gniazdo 1 mm). Od spodu tarczy dolnej: 3 dołki na czopy słupków i magnes 6×3 nad słupkiem z czujnikiem Halla.
- `kryptex.py` sprawdza: wszystkie STL szczelne; zamknięty — kolizje 0; ustawiony na kod — szuflada wysuwa się do końca bez kolizji; jeden pierścień o 1 dalej albo losowo — blokuje się po 1 mm. Podgląd `podglad/kryptex.png`. Luzy: pierścień na rurze 0,2, szuflada w rurze 0,3, ząb w rowku 0,4 promieniowo i 0,5 osiowo. Pierścienie obracają się bez zatrzasków (gdyby za luźno — kulka + sprężynka, zob. SPIS).
- **Klapka i napęd (`kryptex_klapka.py`)**: klapka = ściany 7, 8, 9, 0 od **186 mm** (było 196; tory segmentów kończą się na 183) do góry korpusu; ściana 1 z paskiem LED zostaje cała. Zawias przy narożniku **6|7**: oś w połowie grubości ściany, knykcie Ø6,4 na przemian (ściana 6 — parzyste, klapka — nieparzyste, 6 segmentów, luz 0,4), otwór 2,2 na **filament 1,75**, w ścianie 6 na dole zaślepka 5 mm — filament wkłada się od góry przed dachem. **Serwo SG90 pod kryptexem** (oś wałka 15 mm w stronę ściany 7/8 i 12 mm w stronę ściany 0 od osi wieży), uszami na półce jak w bębnie; na orczyku **dźwignia 24 mm**, z niej **popychacz 67,7 mm** do ucha na wewnętrznej stronie ściany 8 (przy zawiasie). Serwo 0° → 165° = klapka 0° → 75°; kryptex przechodzi już przy 50° (przy 75° ma 13 mm luzu z każdej strony, wyjmuje się w stronę ściany 9). **Zamknięta klapka: dźwignia i popychacz w jednej linii (martwy punkt)** — nie da się jej podważyć; najmniejszy kąt przenoszenia 48°. Przeguby dźwignia–popychacz i popychacz–ucho: kawałki filamentu (w dźwigni i uchu otwór 1,9 na wcisk, w popychaczu 2,2 luźno).
- Półka (Ø116 między ścianami, wierzch 174,3) ze słupkami Ø10: 3 z czopami (dołki w tarczy dolnej — kryptex stoi zawsze tak samo, linią odczytu w otwór), 4. słupek z kieszenią na **A3144** (płasko, nóżki zagięte w dół przez otwór) pod magnesem — czujnik wykrywa wyjęcie kryptexu. Kryptex stoi 190,5…252,5; wyjęcie: unieść o 2 mm i wysunąć.
- Pliki: `klapka_kryptexu.stl` (+ `klapka_kryptexu_linie.stl` — złote linie 0,6 mm, razem jako 1 obiekt; **druk górną krawędzią do stołu**, wtedy żebro podpiera ucho), `polka_kryptexu.stl` (słupki do góry), `dzwignia_kryptexu.stl` (zagłębienie na orczyk jednoramienny u góry; orczyk 2 wkrętami M2 od spodu), `popychacz_kryptexu.stl`, **`test_zawiasu_sciana6.stl` + `test_zawiasu_klapka.stl` — najpierw** (30 mm wycinek zawiasu: luz filamentu i obrót). Ściana 6 z knykciami powstanie z modelem wieży (`sciana6_test` w skrypcie pokazuje kształt). Skrypt sprawdza ruch (kolizje klapki, dźwigni, popychacza ze ścianami, słupkami i kryptexem = 0), wyjęcie i szczelność; podglądy `podglad/kryptex_w_wiezy_gora.png` (od góry: zamknięta / w połowie / otwarta) i `podglad/kryptex_klapka.png`.
## Wieża w 3 pierścieniach — `wieza.py` (2026-12-13)
- Decyzje autora: ogniwa 18650 **pionowo** (koszyki w narożnikach 4|5 i 5|6), wieża w **3 pierścieniach**: dolny **0–109** (bęben — mieści się do Ø90, oś 12 mm od środka; okno ściana 0, śruba 92, korba 85, USB-C), środkowy **109–186** (9 segmentów), górny **186–255 + dach 4** (ściany 1–6, zawias klapki kryptexu na ścianie 6, złoty kielich anteny w dachu, czujnik Halla pod jego dnem). Łączenia na 105/184 z rysunku przesunięte na **109** (nakrętka śruby sięga 108) i **186** (krawędź klapki).
- Segment 37 × 40 × 1,5 w torze 1,5 mm; szyjka przez szczelinę ±2 do **ślizgu** za ścianą (klej); ślizg ma **garb** — w górnej pozycji wciska rolkę **mikroprzełącznika** (na podkładce, klej na gorąco, ustawić na wydruku) i trzyma segment w górze (rolka na dolnym zboczu). Ściany 3 i 5 mają mikroprzełącznik po lewej (`slizg_L`), reszta po prawej (`slizg_P`), bo w narożnikach 3|4 i 5|6 są uszy łączenia.
- **Półka kryptexu** (`kryptex_klapka.py`) ma teraz wycięcia przy ścianach (ślizgi, mikroprzełączniki) i leży na półeczkach po drugiej stronie każdej ściany.
- Białe (autor: „srebrno-złota z dodatkiem białego jak zewnętrzna strona stołu”): ścieżki w pasie 66–74 mm pierścienia 1, 2 linie w pierścieniu 3 na wysokości linii klapki, ścieżki na dachu. Tylko pasy — przy ścieżkach na całej wysokości drukarka zmieniałaby filament w każdej warstwie.
- Kontrole w skrypcie = 0: klapka zamknięta i otwarta 25/50/75°, półka, segmenty i ślizgi (dół i góra), mikroprzełączniki, kryptex Ø80, kielich, śrubokręt (nakrętka, rura, kołnierz), korba z mostkiem (stopki mostka skrócone do 5 mm), wkładki LED. Pliki i kolejność druku: `stl/wieza/LISTA.md`; podgląd `podglad/wieza.png`.

## Bęben Kogut / Sowa — `beben.py` (2026-12-06)
- `beben` Ø70 × 58: 2 kieszenie 38 × 30,5 otwarte od góry (figurki 50 mm, podstawa Ø30, ogon Koguta w bok), piasta z gniazdem orczyka SG90 od góry i osi od spodu; oś bębna 22,1 mm od osi wieży w stronę ściany 0.
- `beben_dol`: płyta na dnie wieży z osią Ø6, gniazdem SS49E pod kieszenią w oknie i 2 słupkami Ø9 (M3 od góry); `beben_gora`: okno na korpus SG90 (wisi na uszach, wałkiem w dół), otwór na LED 5 mm nad kieszenią w oknie.
- Pozycje serwa: 90° pełny bok (start), 0° Kogut, 180° Sowa. Kolizje (bęben, płyty, ściana 0, figurki, obrót) = 0. Podgląd `podglad/beben.png`.

## Tryby pod pleksą schowka — `tryby.py` (2026-12-09)
Układ z `tryby_uklad.json` (robi go `rekwizyty/generuj_tryby.js`, rysunek `docs/szkic-tryby.svg`), podgląd `podglad/tryby.png` i `podglad/tryby_kola_3d.png`.
- **12 kół** `stl/tryby/kolo_NN_zZZ.stl`: **moduł 3 (2026-12-12, autor: większe zęby kosztem ich liczby; było 1,5, potem 2,5)**, 11–22 zębów, zęby ewolwentowe 20°, Ø 39–72 mm (nowy układ z generatora; wieniec pod zębami ≥ 3 mm, w małym kole mniej łukowych szprych i promieni gwiazdy), grubość 4 mm + piasta Ø9 z tyłu (razem 8,6 mm). Każde z innym wzorem — **od 2026-12-11 bez wnęk (autor: trudno się drukują), wszystko na przelot, krawędzie otworów zaokrąglone r 1 mm**: okna, łukowe/proste szprychy, korona z kwiatem, gwiazda (smukłe promienie-otwory), wieniec (szczeliny wokół piasty); obręcze i nity usunięte; ścianki między otworami ≥ 2,4 mm. Z przodu fazy 45° 0,8 mm na zębach i otworach (2026-12-12; wcześniej 1 i 2 mm). **Wydruk próbny kół 7 (z11) i 9 (z13) w module 3: OK (autor 2026-12-12).** **Od 2026-12-12 (zaakceptowane przez autora, STL przebudowane): środki kół z symbolami** — 8 większych kół ma symbole planet z pełnych kresek w otwartym oknie (Jowisz z22, Saturn z21, Uran z20, Neptun z19 — koło silnika, Ziemia z18, Wenus z17, Mars z16, Merkury z15), 4 małe fazy Księżyca wycięte jak szablon (sierp przybywający z14, pierwsza kwadra z13, garb przybywający z12, sierp ubywający z11); przełącznik `SYMBOLE_KOL`. Jowisz, Saturn, Uran i Neptun (autor: mogą się wyłamać) mają grubsze kreski (≥ 3,2 mm, 15% R1) i żebra łączące wolne końce symbolu z wieńcem — każdy ≥ 4 połączenia z wieńcem. Podgląd płasko: `python cad/tryby.py --2d` → `docs/tryby-2d.svg`. STL przebudowane 2026-12-11 po akceptacji autora. Wzory na `docs/szkic-tryby.svg` są tylko poglądowe (stare, z wnękami) — prawdziwe kształty: `docs/tryby-2d.svg` i `podglad/tryby.png`. **Fazy 45° na przodzie (2026-12-11, prośba autora): obrys z zębami 1 mm, krawędzie otworów 2 mm** (`FAZA_ZEBY`, `FAZA_OTW`; zbliżenie `podglad/tryby_faza.png`) — na małych kołach (np. nr 9 z gwiazdą) z otworów zostają lejki, a szprychy węższe niż 4 mm mają z przodu ostrą grań. Fazę liczy `fazuj()` (suma Minkowskiego ze stożkiem); STL zapisywane po oczyszczeniu siatki i sprawdzane, czy szczelne. **Drukować przodem (wzorem) na stół, piastą do góry**, bez podpór (faza 45° na stole drukuje się sama); PLA/PETG miedziany (kilka mosiądz/brąz jak na rysunku).
- Otwór koła Ø4,4 na **oś Ø4 wydrukowaną w płycie**. Koło silnika `kolo_00_z19_silnik.stl` ma gniazdo na wałek 28BYJ-48 (Ø5, ścięte na 3,2) — wcisnąć na wałek.
- **Płyta** `plyta_lewa.stl` + `plyta_prawa.stl` (od 2026-12-12 miejsce podziału skrypt dobiera sam, najbliżej środka: szew ≥ 6 mm od osi, śruby łącznika ≥ 8 mm od osi, łącznik nie trafia w silnik; 103 × 3 mm + osie 8,5 mm, osiami do góry) łączone na styk **łącznikiem** `plyta_lacznik.stl` od tyłu (4 × M3). Płyta 11–14 mm pod pleksą; przez ażur kół ją widać — **drukować na czarno**. 6 otworów M3 do przykręcenia w pudle (mocowanie w pudle jeszcze do zrobienia).
- **Silnik** za płytą: wypust wałka w otworze Ø9,6, uszy na 2 × M3 (łeb od przodu, nakrętka z tyłu; łeb mieści się pod kołem silnika). Korpus Ø28 × 19 akurat się mieści (33,2 mm głębokości przy potrzebnych 33).
- Skrypt sprawdza: każde koło jedna bryła, zazębienia bez kolizji (koło obrócone, ząb we wrębie), koła niezazębione min. 1,7 mm od siebie, osie w płycie, korpus silnika pod pleksą.
- Luz: 0,15 mm na rozstawie osi + ząb pocieniony 0,05 na stronę (`LUZ_ZEBA`); gdy koła chodzą ciężko — zwiększ `LUZ_ZEBA` albo `OTW_D` i wyeksportuj ponownie: `python cad/tryby.py`.

## Kaseta kapsuły z klapką na SG90 — `klapka_kapsuly.py` (2026-12-08, wersja 2; od 2026-12-08 pod kapsułę v3 Ø25,2)
- Do schowka z trybami: kapsuła (Ø25,2 × 48,2) leży osią w poprzek, dno opada 4° ku klapce. Klapka to zwodzony most z osią na dole; **serwo SG90 siedzi na osi klapki** i samo ją otwiera i zamyka.
- Oś: z lewej kawałek filamentu Ø1,75 (ok. 10 mm w klapkę) przez lewą ściankę; z prawej **wał „D”** Ø6 (wydrukowany z klapką) przez prawą ściankę komory, na nim `dzwignia` z zagłębieniem na zwykły orczyk jednoramienny (2 wkręty M2 przez orczyk).
- Ruch: 0° zamknięta → **95° otwarta** (wewnętrzna strona klapki równo z dnem, koniec 2,8 mm niżej — rampa), kapsuła się wytacza, po ok. 4 s powoli z powrotem do 0°. Zamkniętą trzyma serwo.
- `kaseta` 104,9 × 53,5 × 40,4 mm (komora 53,7 × 32), `klapka` 57,9 × 34,8 (z uszami M3 z lewej i 2 otworami M3 w podstawie serwa), serwo wkłada się od góry, wisi uszami na przegrodzie; druk na tylnej ściance. `klapka` druk na zewnętrznej stronie (spłaszczenie wału na stole), `dzwignia` płasko.
- Kolizje = 0 (kapsuła, klapka, dźwignia, serwo; obrót 5…95° bez zahaczeń). Do sprawdzenia na wydruku: pasowanie wału D w dźwigni, orczyk w zagłębieniu (wymiary SG90 jak w `beben.py`). Wysokość 40,4 — sprawdzić z przekrojem schowka. Podgląd `podglad/klapka_kapsuly.png`.

## Figurka Dr Dooma — zakrętka v2 (`doom_schowek.py`, 2026-12-03)
- Gwint wyszedł za ciasno; figurki nie drukujemy drugi raz, zmieniona tylko **zakrętka**: gwint cieńszy o dodatkowe 0,2 mm (luz 0,3 + 0,5), gwintowany pierścień **o połowę niższy (3,8 mm, ok. 2 zwoje)**, **rowek na monetę głębszy o 0,5 mm** (1,7 mm), dno kubeczka 2,4 mm. `python cad/doom_schowek.py figurka.3mf folder --tylko-zakretka` → `Doom_schowek_zakretka.stl` (poza repo, w `_MEGA/Bambu/39 figurki/`).
- **Wersja 3 (2026-12-03)** — figurka pękła przy odkręcaniu poprzedniej zakrętki, więc **nowa figurka + zakrętka v2**: **gwint w drugą stronę** (w obu częściach), szczelina pod spodem zakrętki **11 × 1,2 mm** (o połowę krótsza i węższa) i **na wylot**. Sprawdzone: zakrętka wkręcona w figurkę bez kolizji. Do druku: `_MEGA/Bambu/39 figurki/Doom_i_korba_do_druku.3mf` (figurka, zakrętka, korba). Wskazówka: przy figurce więcej obwodów (4–5) i wypełnienia w cokole, żeby nie pękała przy wykręcaniu.

## Bateria-kostka — `bateria_kostka.py` (2026-12-05, aktualna)
- Sześcian 30 mm, trzy części (od 2026-12-06), ścianki 1,2: `kostka_<sym>_obudowa.stl` (góra + 4 boki, ścieżki pionowe i pod 45°, symbol na górze; **drukować tak, jak jest w pliku — górą do stołu**, bez podpór) `kostka_wklad.stl` (góra + 4 boki, **otwarty od spodu** — zamknięta góra zasłania symbol od środka; półprzezroczysty filament w kolorze baterii; plik już obrócony górą do stołu) i `kostka_dekielek.stl` (dolna pokrywa równo ze spodem obudowy, kołnierz 3 mm wchodzi we wkład na wcisk, po przekątnej gniazdo złącza pogo z polami; nad złączem, na drugiej przekątnej, **łuk pod diodę LED 5 mm** (2026-12-06, po wydruku testowym: o 4 mm niżej niż dawny mostek, szerokość 4 mm zamiast 8, łuk zamiast ramki; dioda **stoi kołnierzem na płaskiej koronie łuku**, nóżki przechodzą w dół szczeliną 1,5 × 6 mm; bańka do góry w środku kostki, wierzch ok. 21 mm); płytą do stołu, bez podpór). Wkład wsuwa się od spodu (luz 0,1), dekielek zamyka kostkę i da się zdjąć (dostęp do LED).
- `kostka_gniazdo_test.stl` — płytka 40 × 40 × 9 z wnęką 30,6 i gniazdem złącza z pinami (ta sama przekątna), rowek na przewód pod spodem.
- Wymiary złącza z polami założone (`ZL_*` na górze pliku) — poprawić po pomiarze i uruchomić ponownie. Ścieżki losowane z ziarnem — za każdym razem te same.

## Bateria z pierwiastka — `bateria.py` (wydruk testowy, wersja 2, 2026-12-03)
- Wielkość AA (50,5 mm), przekrój zaokrąglony kwadrat 14,5 × 14,5 (r 3,5). **Komora okrągła Ø11,4** → korpus **drukuje się leżąc, napisem do góry** (pliki są już tak obrócone). Zakrętka „−” (`bateria_zakretka.stl`, okrągły wtyk 4 mm, luz 0,15) — płytką do stołu.
- Na górnej ściance **symbol (2 litery)** + znaki − i + przy końcach. Warianty:
  - `bateria_<sym>.stl` — napis wklęsły 0,6 mm, jeden kolor;
  - `bateria_<sym>_korpus.stl` + `bateria_<sym>_napis.stl` — **napis płaski w drugim kolorze**: w Bambu Studio wczytać oba naraz → „jeden obiekt z wieloma częściami” → części napisu drugi filament (wkładka 0,6 mm, równo z powierzchnią).
- Symbole: RU, TE, PR, DY, YB, HF, BI, SM, GD, TM. Przewody: otwory Ø2,6 na środku czół, w środku węzeł. W środku rezystor + 1N4148 + biała LED 5 mm + 150 Ω.
- **Wersja 1 (druk pionowy) zostaje** — `bateria_v1.py` → `stl/baterie/v1/`: kwadratowa komora ze skośnym dachem, korpus drukowany otwartym końcem do stołu, **po obu stronach** (dwie przeciwległe ścianki) symbol (2 litery) wklęsły oraz − przy zakrętce i + przy wypustce (podgląd `podglad/bateria_v1.jpg`); zakrętka z kwadratowym wtykiem (`v1/bateria_zakretka.stl` — pasuje tylko do v1).
- **Wersja 3 (druk pionowy, „liany”, 2026-12-03)** — `bateria_v3.py` → `stl/baterie/v3/`: jak wersja 1, a na dwóch bokach **bez napisów** po **5 delikatnie wypukłych nitek** (garb 0,3 mm, szer. ok. 1 mm), które jak **żyły** biegną przez całą wysokość (wychodzą spod dolnej krawędzi i znikają za górną, bez zakończeń — poprawka autora), łagodnie się wiją i splatają. Druk pionowy bez podpór. Zakrętka taka sama jak w v1 (`v3/bateria_zakretka.stl`). Podgląd: `podglad/bateria_v3.png`.
  - **Zmiana 2026-12-04** (malowanie kolorów w Bambu Studio nie wychodziło: wklęsłe litery zostawały białe, cienkie żyły z przerwami): **3 żyły zamiast 5, grubsze** (szer. ok. 2 mm, garb 0,6 mm) i **drugi kolor jako osobne części, bez malowania**: `bateria_<sym>_korpus.stl` + `_napis.stl` + `_zyly.stl`. **Napis (symbol, + i −) przechodzi przez całą ściankę 1,2 mm** (równo z obu stron) — w każdej warstwie to pasek na ok. 3 ścieżki, więc drukarka go nie pomija; żyły sięgają w ściankę na 1 mm. W Bambu Studio: zaznaczyć 3 pliki jednej baterii, wczytać **naraz** → „jeden obiekt z wieloma częściami” → Tak, potem każdej części przypisać filament. Z diodą w środku napis z **przezroczystego / jasnego** filamentu świeci w jego kolorze. Wersja jednokolorowa dalej jako `bateria_<sym>.stl` (napis wklęsły 0,6, żyły wypukłe).

## Kapsuła z próbką i czytnik — `kapsula.py` (analizator Fizyka, 2026-12-05; wersja 2 — 2026-12-06; wersja 3 — 2026-12-08)
- **Wersja 3 (2026-12-08, decyzja autora: v2 za duża)**: **podstawa próbki o 30% węższa** (ten sam kształt, wysokość 24 bez zmian), kapsuła dopasowana: **Ø25,2 × 48,2** (v2 Ø34 × 56,5). Rzut próbki mieści się w kole Ø15,1, szyjka w gwincie Ø16,3 (ścianka 1,2 do dna gwintu). W węższej podstawie magnes **Ø6,9 × 2,2** (Ø9,9 się nie mieści), czytnik z nowym gniazdem i SS49E bliżej magnesu. **Próbkę i czytnik drukować od nowa.**
- `python cad/kapsula.py` → `cad/stl/kapsula/`, podgląd `cad/podglad/kapsula.jpg`. Wszystko w pozycji do druku.
- **Pigułka** Ø25,2 × 48,2 mm (v2: Ø34 × 56,5): `kapsula_korpus` (otwartym końcem na stole, kopuła u góry; w środku **luźna komora Ø17,2** ze stożkiem 45° na dnie, pod gwintem szyjka Ø16,3 — próbka w komorze grzechocze; przez szyjkę przechodzi z luzem 0,6 mm, stojąca ma 2,4 mm do zakrętki) + `kapsula_korpus_znak` (**3 wkładki** znaku promieniowania Ø10 na 3 płaskich polach co 120° — **wczytać razem z korpusem**, część „znak” czarny filament), `kapsula_zakretka` (24 karby na chwyt). Gwint 2 mm jak w zakrętce Dooma, luz 0,35 + 0,35 (`LUZ`).
- **Próbka**: krzywy, nieregularny stożek 12,2 × 13,1 × 24 mm (kształt z v2, podstawa o 30% węższa; przesunięty czubek, płaska ścianka-klucz). **Jedna część** `probka`: w płaskiej podstawie gniazdo Ø7,25 × 2,3 na **magnes Ø6,9 × 2,2** (wklejany od spodu, zakryty `probka_dekielek` 1 mm; ścianka wokół min. 1,7 mm). Drukować podstawą do stołu.
- **Czytnik**: `czytnik` 64 × 40 × 10,6 mm z płytkim **gniazdem w obrysie podstawy próbki** (luz 0,4, fazka na wejściu, głębokość 6 mm — 18 mm próbki wystaje): próbkę wstawia się **podstawą w dół**, wchodzi **tylko w jednym ułożeniu** (skrypt sprawdza: obrócona już o 10° zostaje na brzegu gniazda). Od spodu gniazdo SS49E (TO-92S) **dokładnie pod osią magnesu**, 4,5 mm pod magnesem (2,4 mm materiału nad czujnikiem; wyliczone ok. **57 mT** — SS49E nie nasycony; odwrócona próbka czubkiem w dół: ok. 1 mT) + kanał na przewody; `czytnik_znak` — wkładka znaku Ø22 (wczytać razem z czytnikiem).

## Wydruki testowe — `testy.scad` (najpierw te!)
| Plik | Co sprawdza |
|---|---|
| `stl/testy/test_zawiasu_60x40.stl` ×2 | luz i obrót zawiasu ścianek (oś: filament 1,75 albo pręt 2 mm) — **sprawdzony 2026-12-03: filament wchodzi z delikatnym luzem** |
| `stl/testy/test_magnesy.stl` | gniazda na magnesy 4×2, 6×3, 10×3 z luzem +0,1 / +0,2 / +0,3 mm — który luz trzyma, a da się wcisnąć |
| `stl/testy/test_stopa_totemu.stl` | podstawa totemu Ø30 × 5 z gniazdem na magnes Ø9,9 × 2,9 i wgłębieniem na dekielek + kawałek blatu z polem Ø32 × 1 — czy totem „wskakuje” na miejsce (2026-12-03, z `totemy.py`) |
