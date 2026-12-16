# Wieża — pliki do druku (`cad/wieza.py`, 2026-12-13)

Najpierw **test prowadnicy**, potem pierścienie.

| Plik | Ile | Filament | Jak drukować |
|---|---|---|---|
| `test_prowadnicy.stl` + `segment.stl` + `slizg_P.stl` | 1 | dowolny | wycinek stojąco; segment licem do stołu; ślizg płasko |
| `wieza_1_dol_baza.stl` + `wieza_1_dol_bialy.stl` | 1 | srebrno-złoty + biały silk (1 obiekt) | stojąco, dołem do stołu |
| `wieza_2_srodek.stl` | 1 | srebrno-złoty | stojąco |
| `wieza_3_gora_baza.stl` + `wieza_3_gora_bialy.stl` | 1 | srebrno-złoty + biały silk (1 obiekt) | dachem do stołu (plik już obrócony) |
| `segment_<n>_baza.stl` + `segment_<n>_gwiazdy.stl` (n = 1–9, `cad/segment_cyfry.py`) | po 1 | ciemny + jasny (cyfra-gwiazdozbiór, wkładka 0,6) | licem do stołu, obie części jako 1 obiekt; `segment.stl` = gładki, do prób |
| `slizg_P.stl` | 7 | dowolny | płasko (garbem do góry) |
| `slizg_L.stl` | 2 | dowolny | płasko — na ściany 3 i 5 |
| `wkladka_led_1/2/3.stl` | po 1 | mleczny / naturalny PETG | licem do stołu |
| `kielich_anteny.stl` | 1 | złoty | kołnierzem do stołu (plik obrócony) |
| `klucz_zasilania_baza.stl` + `klucz_zasilania_bialy.stl` | 1 | srebrno-złoty + biały silk (1 obiekt) | licem do stołu |
| `klucz_zasilania_wklad.stl` | 1 | dowolny | czołem do stołu (plik obrócony) |

Montaż:
1. Segmenty: szyjka segmentu przez szczelinę, ślizg od środka na szyjkę (klej). Mikroprzełącznik na podkładkę obok toru — przyłożyć tak, żeby garb podniesionego segmentu wciskał rolkę, i przykleić (klej na gorąco).
2. Pierścień 3 na pierścień 2: 3 × wkręt M3 × 12 od spodu (w pierścieniu 2 przelot, w 3 otwór pod wkręt).
3. Półka kryptexu (`../kryptex/polka_kryptexu.stl`) na półeczki w pierścieniu 2, zanim pierścień 3 się przykręci.
4. Pierścienie 2 + 3 na pierścień 1: 4 × M3 × 12 od spodu. Pierścień 1 do podstawy: 4 × M3 od góry (podstawa jeszcze do zrobienia z tylnym sześciokątem).
5. Klapka kryptexu: oś z filamentu 1,75 przez otwór w dachu (przy narożniku 6|7), koniec zalać klejem.
6. Kielich w dach (klej), pod jego dnem od środka czujnik SS49E.
7. Wkładki LED od środka w szczeliny ściany 1, pasek WS2812B na ich tył.
8. Klucz zasilania + zaślepka USB (ściana 4): gniazdo USB-C wkleić od środka do płytki z otworem (we wnęce na dole uchwytu). złącze pogo z pinami wsunąć od zewnątrz przez otwór do gniazda w uchwycie (czoło równo z dnem kanału, klej), przewody przelotem do środka. Złącze z polami od tyłu we wkładkę, mostek z drutu między polami, wkładkę wkleić w klucz. Przed klejeniem sprawdzić, w którą stronę klucz wchodzi (magnesy N/S).

Do zrobienia: nowy bęben Ø88 z 4 kieszeniami (`beben.py`), podstawa wieży, miejsce głośnika, półka elektroniki.
