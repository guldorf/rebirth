# Wieża — pliki do druku (`cad/wieza.py`, 2026-12-13)

> **2026-12-23: zatwierdzony wzór to `cad/stl/wieza_v2/`** — pierścienie 1 i 3, klapkę kryptexu i klucz zasilania (baza + ścieżki) drukować stamtąd. `*_baza` / `*_bialy` z tego folderu są nieużywane.

> **2026-12-24: wieża odbita** (autor: LED po stronie nieba, korba i klapka kryptexu po stronie trybów). Pliki sprzed tej daty nieaktualne; ślizgi zamieniły się liczbą sztuk. Kartka: `cad/podglad/zmiany_wydruk.pdf`.

Najpierw **test prowadnicy**, potem pierścienie.

| Plik | Ile | Filament | Jak drukować |
|---|---|---|---|
| `test_prowadnicy.stl` + `segment.stl` + `slizg_L.stl` | 1 | dowolny | wycinek stojąco; segment licem do stołu; ślizg płasko |
| `test_profilu_led.stl` (2026-12-19) | 1 | dowolny | stojąco (podłogą do stołu): 30 mm ściany 1 z kanałem, wargami i grzbietem — wcisnąć kawałek profilu 14,4 × 8,2 od zewnątrz |
| `test_klucza_usb.stl` (2026-12-19) | 1 | dowolny | stojąco: dół ściany 4 z uchwytem (płytka USB, kanał trzpienia, gniazdo złącza wkładanego od środka wieży — v2 2026-12-19) — do niego `klucz_zasilania_*` i `klucz_zasilania_wklad` |
| `wieza_1_dol_baza.stl` + `wieza_1_dol_bialy.stl` | 1 | srebrno-złoty + biały silk (1 obiekt) | stojąco, dołem do stołu |
| `wieza_2_srodek.stl` | 1 | srebrno-złoty | stojąco |
| `wieza_3_gora_baza.stl` + `wieza_3_gora_bialy.stl` | 1 | srebrno-złoty + biały silk (1 obiekt) | dachem do stołu (plik już obrócony) |
| `../segmenty_gwiazdy/komplet_czarny.stl` + `komplet_zloty.stl` (albo po jednym `segment_<n>_czarny` + `_zloty`) | 1 | czarny dysza 0,4 + złoty dysza 0,2 (1 obiekt) | licem do stołu; `segment.stl` (gładki) tylko do testu prowadnicy |
| `slizg_L.stl` | 7 | dowolny | płasko (garbem do góry) |
| `slizg_P.stl` | 2 | dowolny | płasko — na ściany 3 i 5 |
| `kielich_anteny.stl` | 1 | złoty | kołnierzem do stołu (plik obrócony) |
| `klucz_zasilania_baza.stl` + `klucz_zasilania_bialy.stl` | 1 | srebrno-złoty + biały silk (1 obiekt) | licem do stołu (v3 2026-12-19: węższy o 0,35 na stronę, razem ok. 0,5 luzu — trzyma tylko na magnesach; rowek na paznokieć) |
| `klucz_zasilania_wklad.stl` | 1 | dowolny | czołem do stołu (plik obrócony) |

Montaż:
1. Segmenty: szyjka segmentu przez szczelinę, ślizg od środka na szyjkę (klej). Mikroprzełącznik na podkładkę obok toru — przyłożyć tak, żeby garb podniesionego segmentu wciskał rolkę, i przykleić (klej na gorąco).
2. Pierścień 3 na pierścień 2: 3 × wkręt M3 × 12 od spodu (w pierścieniu 2 przelot, w 3 otwór pod wkręt).
3. Półka kryptexu (`../kryptex/polka_kryptexu.stl`) na półeczki w pierścieniu 2, zanim pierścień 3 się przykręci.
4. Pierścienie 2 + 3 na pierścień 1: 4 × M3 × 12 od spodu. Pierścień 1 do podstawy: 4 × M3 od góry (podstawa jeszcze do zrobienia z tylnym sześciokątem).
5. Klapka kryptexu: oś z filamentu 1,75 przez otwór w dachu (przy narożniku 6|7), koniec zalać klejem.
6. Kielich w dach (klej), pod jego dnem od środka czujnik SS49E.
7. Profil aluminiowy LED 14,4 × 8,2 (243 mm) z paskiem WS2812B wkleić od zewnątrz w kanał grzbietu ściany 1 (tył profilu opiera się o wargi od środka), dyfuzorem równo z policzkami; przewody paska przełożyć przez otwór pod profilem do środka wieży.
8. Klucz zasilania + zaślepka USB (ściana 4): gniazdo USB-C wkleić od środka do płytki z otworem (we wnęce na dole uchwytu). złącze pogo z pinami wsunąć od zewnątrz przez otwór do gniazda w uchwycie (czoło równo z dnem kanału, klej), przewody przelotem do środka. Złącze z polami od tyłu we wkładkę, mostek z drutu między polami, wkładkę wkleić w klucz. Przed klejeniem sprawdzić, w którą stronę klucz wchodzi (magnesy N/S).

Do zrobienia: nowy bęben Ø88 z 4 kieszeniami (`beben.py`), podstawa wieży, miejsce głośnika, półka elektroniki.
