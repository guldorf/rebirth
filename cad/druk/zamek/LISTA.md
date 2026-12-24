# REBIRTH — zamek do druku (ścieżki białe)

Pliki 3MF: każdy to jeden wydruk; części w kolorach są już na swoich miejscach (jeden obiekt z kilkoma częściami).
W Bambu Studio przypisz filamenty częściom według nazw: **F1 PLA Silk Dual srebrno-złoty · F2 biały silk · F3 czerwony · F4 czarny**.
Wygenerowane przez `python cad/druk_zamek.py` z aktualnych STL (po zmianie zamka uruchomić najpierw `zamek.py`, `szesciokaty_wzor.py`).

| plik | części i filamenty | ułożenie | wymiary |
|---|---|---|---|
| `1_korpus_przod.3mf` | F1 srebrno-złoty — korpus, F2 biały — ścieżki, F3 czerwony — znacznik | tyłem do stołu, przód (ścieżki) u góry; podpory tylko pod 9 języczkami (od tyłu, łatwo dostępne) | 201 × 232 × 10.0 mm |
| `2_pokrywa_tylna.3mf` | F1 srebrno-złoty — pokrywa, F2 biały — biała warstwa | na płasko, stroną zamka do stołu; biała warstwa i zagłębienie na szkatułkę rdzenia u góry | 201 × 232 × 2.0 mm |
| `3_pierscien_zewnetrzny.3mf` | F1 srebrno-złoty — pierścień, F4 czarny — glify | przodem do góry | 160 × 160 × 7.0 mm |
| `4_pierscien_srodkowy.3mf` | F1 srebrno-złoty — pierścień, F4 czarny — glify | przodem do góry | 123 × 123 × 7.0 mm |
| `5_pierscien_wewnetrzny.3mf` | F1 srebrno-złoty — pierścień, F4 czarny — glify | przodem do góry | 86 × 86 × 7.0 mm |
| `6_srodek.3mf` | F4 czarny — środek, F1 srebrno-złoty — wpust | przodem do góry | 50 × 50 × 7.0 mm |
| `7_zasuwka.3mf` | F1 srebrno-złoty — zasuwka | na płasko, bolcami do góry, bez podpór; jeden kolor (F1) | 10 × 85 × 6.4 mm |
| `8_zawleczka.3mf` | F1 srebrno-złoty — zawleczka | pionowo, tyłem (otwór na filament) do stołu, podpora tylko pod uchwytem (wycięcie na zasuwkę ma skosy 45°); najlepiej PETG | 9 × 10 × 16.0 mm |

Do złożenia potrzebny też filament (lub pręt mosiężny Ø2) jako oś szwu w zawleczce — opis w `cad/README.md`, „Zamek z glifami”.
