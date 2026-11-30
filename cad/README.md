# CAD — części do druku (OpenSCAD)

## Ścianka z zawiasem — `scianka.scad`

- 6 jednakowych ścianek 300 × 100 mm (rozstaw osi zawiasów), grubość 6 mm → mata 60 × 30 cm.
- Knykcie na obu długich krawędziach na przemian, więc dowolne dwie ścianki pasują do siebie.
- Oś zawiasu w połowie grubości, knykieć Ø 6 mm = grubość → po rozłożeniu blat jest równy.
- Oś: filament 1,75 mm (luźno) albo pręt mosiężny 2 mm (ciaśniej). Otwór `PIN = 2.2`.
- Szósty szew (między ścianką 6 i 1) ma te same knykcie — jego oś może być zawleczką, którą się wyciąga.

### Pliki
- `stl/test_zawiasu_60x40.stl` — **wydrukuj najpierw 2 sztuki** i sprawdź luz osi i obrót.
- `stl/scianka_300x100.stl` — ścianka docelowa, 6 sztuk.

### Druk (Bambu Studio)
- Na płasko, tak jak w pliku (wierzch = blat maty).
- PETG albo PLA, 3 obwody, wypełnienie 15–20 %.

### Gdy luz jest zły
Zmień parametry na górze `scianka.scad` i wyeksportuj ponownie:
`PIN` (otwór osi), `GAP` (luz między knykciami wzdłuż osi), `CLR` (luz knykcia do krawędzi sąsiada).

```
openscad -o stl/scianka_300x100.stl scianka.scad
openscad -o stl/test_zawiasu_60x40.stl -D L=60 -D W=40 -D N=4 scianka.scad
```

## Złożenie — `zlozenie.scad`
`MODE = "zamkniete" | "mata" | "kolizja"`. Tryb `kolizja` liczy część wspólną dwóch sąsiednich ścianek
w pozycji zamkniętej — pusty wynik („top level object is empty”) znaczy, że nic się nie zderza.

## Koła zębate do schowka — `kola.scad` (krok 9)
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

## Totemy (krok 12) — modeluje autor, tu tylko wymiary stopy
- **Stopa: Ø 44 mm** (okrągła), wysokość 7 mm, spód płaski. Totem może być węższy, ale stopa zostaje Ø 44, żeby stabilnie stał i trafiał w pole.
- **Gniazdo na magnes od spodu, dokładnie na środku: Ø 10,3 mm, głębokość 3,2 mm** (magnes 10×3 mm, wklejony na równo ze spodem).
- Płomień: magnes biegunem **N** w dół. Sowa: biegunem **S** w dół. Czujnik Halla pod polem rozpoznaje totem po biegunie.
- Pola na blacie (Słońce, Księżyc): płytkie wgłębienie **Ø 46 mm, 1 mm** — totem sam „wskakuje” na środek, nad czujnik.
- Wysokość totemu dowolna (proponowane ok. 90–100 mm); środek ciężkości nisko, żeby się nie przewracał.

## Wydruki testowe — `testy.scad` (najpierw te!)
| Plik | Co sprawdza |
|---|---|
| `stl/test_zawiasu_60x40.stl` ×2 | luz i obrót zawiasu ścianek (oś: filament 1,75 albo pręt 2 mm) |
| `stl/test_magnesy.stl` | gniazda na magnesy 4×2, 6×3, 10×3 z luzem +0,1 / +0,2 / +0,3 mm — który luz trzyma, a da się wcisnąć |
| `stl/test_trzpien_D.stl` | drukowane trzpienie D Ø5 + 3 piasty z otworem D 5,2 / 5,3 / 5,4 — który pasuje bez luzu |
| `stl/test_kola_para.stl` + `stl/kolo_1.stl` + `stl/kolo_2.stl` | czy koła się zazębiają przy rozstawie 60 mm i kręcą bez zacięć |
| `stl/test_stopa_totemu.stl` | stopa totemu Ø44 z gniazdem 10×3 + pole z wgłębieniem Ø46 — czy totem „wskakuje” na miejsce |
