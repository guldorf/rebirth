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
