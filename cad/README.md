# CAD — części do druku (OpenSCAD)

Pliki STL są w `stl/` w katalogach (2026-12-02):
- `stl/zamek/` — zamek z glifami (14 plików), `stl/korba/` — korba zegara (ramię + rączka),
- `stl/pudelko/` — ścianka pudełka, `stl/testy/` — wydruki testowe (zawias, magnesy, stopa totemu), `stl/testy/antena/` — segmenty anteny, klucz trójkątny, śruba, `stl/baterie/` — baterie z pierwiastków.
- Figurka Dr Dooma jest poza repo (model cudzy): `_MEGA/Bambu/39 figurki/` (tam też `Doom_i_korba_do_druku.3mf`).

## Ścianka z zawiasem — `scianka.scad`

- 6 jednakowych ścianek 300 × 100 mm (rozstaw osi zawiasów), grubość 6 mm → mata 60 × 30 cm.
- Knykcie na obu długich krawędziach na przemian, więc dowolne dwie ścianki pasują do siebie.
- Oś zawiasu w połowie grubości, knykieć Ø 6 mm = grubość → po rozłożeniu blat jest równy.
- Oś: filament 1,75 mm (luźno) albo pręt mosiężny 2 mm (ciaśniej). Otwór `PIN = 2.2`.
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
Podglądy: `podglad/zamek_przod.png`, `zamek_3d.png`, `zamek_rozlozony.png`, `zamek_mechanizm.png`, `zamek_pierscien_spod.png`
(`python cad/zamek_podglad.py`). Do dopracowania: zawias sześciokąta przy blacie (sam zamek jest już na osi szwu).

## Totemy Kogut i Sowa (krok 12) — `totemy.py` (2026-12-03)
- Figurki z modeli autora z MakerWorld (licencje tylko do własnego użytku): **siatki i STL nie są w repozytorium**. `python cad/totemy.py` czyta `_MEGA/Bambu/68_Rebirth/gallo_tribal.3mf` i `sowa.3mf`, zapisuje tam `totem_kogut.stl`, `totem_sowa.stl` i `totem_dekielek.stl` (×2) (inne pliki: `python cad/totemy.py kogut.3mf sowa.3mf folder`).
- **Wysokość 50 mm razem z podstawą**, obie figurki w tej samej wysokości (45 mm, 0,4 mm wtopione w podstawę), siatki uproszczone do 0,015 mm.
- **Podstawa Ø30 × 5 mm** (2026-12-03, było Ø44 — łatwiej schować), fazki 0,5 (dół) i 1 mm (góra); figurka wyśrodkowana na swojej stopie (ogon koguta wystaje ok. 1,5 mm). Pola na blacie (Słońce, Księżyc): płytkie wgłębienie **Ø 32 mm, 1 mm** — totem sam „wskakuje” na środek, nad czujnik.
- **Gniazdo na magnes od spodu, na środku: Ø7,2 × 2,4 mm** — magnes jak w antenie **Ø6,9 × 2,2**. Pod gniazdem wgłębienie Ø12,2 × 0,8 na **dekielek Ø12 × 0,8** (`totem_dekielek.stl`, płasko, wcisnąć z kroplą kleju równo ze spodem) — magnesu nie widać, spód bez oznaczeń. Biegun **na dole**: **Kogut N, Sowa S** (czujnik Halla liniowy pod polem rozpoznaje totem po biegunie) — sprawdzić przed zamknięciem dekielkiem.
- Druk: Kogut czerwony, Sowa biała; Kogut ma cienkie nogi (ok. 2 mm) — podpory drzewiaste, ostrożnie zdejmować.

## Korba zegara — `korba.py` (2026-12-02)
- Dwie części do schowka w figurce Dr Dooma: **ramię** (`stl/korba/korba_ramie.stl`, 30 × 12 × 15,5 mm, 20 mm między osiami) i **rączka** (`stl/korba/korba_raczka.stl`, Ø9 × 14 mm + kołek). `python cad/korba.py`.
- Ramię wchodzi **czopem D** w gniazdo w wieży (zmiana 2026-12-02 — z wieży nic nie wystaje): czop **Ø6, ścięcie na 5,0 mm**, minus 0,15 luzu, długość 8 mm, fazka, magnes 3×2 w czole; w wieży gniazdo D Ø6 / 5,0, głęb. min. 8,5 mm, magnes 3×2 na dnie. Piasta-dystans 3 mm (miejsce na zadzior rączki). `python cad/korba.py --schowek` sprawdza, czy obie części mieszczą się w figurce Dooma. Rączka: rozcięty kołek Ø3,8 z zadziorem Ø4,6 w otwór Ø4,0 — klik, obraca się swobodnie.
- Druk: ramię płaską stroną do stołu, czop do góry; rączka pionowo, kołek do góry (PETG sprężynuje lepiej niż PLA).

## Antena / klucz — `antena_test.py` (wydruk testowy 2026-12-03)
- Magnesy autora **Ø6,9 × 2,2** schowane w środku: segment (12 × 12 mm, 20 mm + czop 2 mm) drukowany w **dwóch połówkach** płaszczyzną podziału do stołu; magnes do kieszeni, kołki z filamentu 1,75 (dł. ok. 7,5 mm) w otwory Ø2,0, skleić (CA / klej do PLA).
- Złącze: **kwadratowy czop 9 × 9 × 2** w gnieździe 9,4 × 9,4 × 2,2 (luz 0,2 na stronę) przenosi obrót; magnes w czopie i pod dnem gniazda, ścianka 0,8 mm (2 linie) → magnesy 1,8 mm od siebie.
- **Polaryzacja**: przed klejeniem przyłóż magnesy — w każdym segmencie oba magnesy tym samym biegunem w stronę czopa, wtedy każdy segment łączy się z każdym.
- **Klucz**: końcówka z gniazdem na segment od dołu i **trójkątnym gniazdem** (bok 8 + 0,25 luzu, głęb. 7) — jak klucz trójkątny do szafek. **Śruba**: łeb Ø18 z **trójkątnym trzpieniem** (bok 8, wys. 6), zaokrąglony gwint Ø10,8 / skok 3 (koło skręcone — drukuje się bez podpór, stożek pod łbem), **nakrętka-klocek** 24 × 24 × 10 (luz gwintu 0,35).
- Pliki `stl/testy/antena/`: `segment_polowka_A/B` (po 2 szt. = 2 segmenty), `klucz_polowka_A/B`, `sruba` (gwintem do stołu), `nakretka`, albo wszystko naraz: `antena_test_plyta.stl`. `python cad/antena_test.py` sprawdza też kolizje po złożeniu (wszystkie 0).

## Bateria z pierwiastka — `bateria.py` (wydruk testowy, wersja 2, 2026-12-03)
- Wielkość AA (50,5 mm), przekrój zaokrąglony kwadrat 14,5 × 14,5 (r 3,5). **Komora okrągła Ø11,4** → korpus **drukuje się leżąc, napisem do góry** (pliki są już tak obrócone). Zakrętka „−” (`bateria_zakretka.stl`, okrągły wtyk 4 mm, luz 0,15) — płytką do stołu.
- Na górnej ściance **symbol (2 litery)** + znaki − i + przy końcach. Warianty:
  - `bateria_<sym>.stl` — napis wklęsły 0,6 mm, jeden kolor;
  - `bateria_<sym>_korpus.stl` + `bateria_<sym>_napis.stl` — **napis płaski w drugim kolorze**: w Bambu Studio wczytać oba naraz → „jeden obiekt z wieloma częściami” → części napisu drugi filament (wkładka 0,6 mm, równo z powierzchnią).
- Symbole: RU, TE, PR, DY, YB, HF, BI, SM, GD, TM. Przewody: otwory Ø2,6 na środku czół, w środku węzeł. W środku rezystor + 1N4148 + biała LED 5 mm + 150 Ω.
- **Wersja 1 (druk pionowy) zostaje** — `bateria_v1.py` → `stl/baterie/v1/`: kwadratowa komora ze skośnym dachem, korpus drukowany otwartym końcem do stołu, **po obu stronach** (dwie przeciwległe ścianki) symbol (2 litery) wklęsły oraz − przy zakrętce i + przy wypustce (podgląd `podglad/bateria_v1.jpg`); zakrętka z kwadratowym wtykiem (`v1/bateria_zakretka.stl` — pasuje tylko do v1).

## Wydruki testowe — `testy.scad` (najpierw te!)
| Plik | Co sprawdza |
|---|---|
| `stl/testy/test_zawiasu_60x40.stl` ×2 | luz i obrót zawiasu ścianek (oś: filament 1,75 albo pręt 2 mm) — **sprawdzony 2026-12-03: filament wchodzi z delikatnym luzem** |
| `stl/testy/test_magnesy.stl` | gniazda na magnesy 4×2, 6×3, 10×3 z luzem +0,1 / +0,2 / +0,3 mm — który luz trzyma, a da się wcisnąć |
| `stl/testy/test_stopa_totemu.stl` | podstawa totemu Ø30 × 5 z gniazdem na magnes Ø6,9 × 2,2 i wgłębieniem na dekielek + kawałek blatu z polem Ø32 × 1 — czy totem „wskakuje” na miejsce (2026-12-03, z `totemy.py`) |
