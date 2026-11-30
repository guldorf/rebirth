# REBIRTH — spis części i filamentu (wstępny, 2026-11-29)

Wszystko zasilane z wieży (jedna bateria). Ilości z zapasem na pomyłki.

## Sterowanie i zasilanie
| Część | Ilość | Gdzie / po co |
|---|---|---|
| ESP32-S3 DevKit | 1 | główny sterownik, dół wieży (masz) |
| ESP32-C3 DevKit | 1 | schowek: silnik, 6 czujników kół, zatrzask ścianki (masz) |
| Ogniwo 18650 (np. MJ1 3500 mAh) | 2 | równolegle (1S2P), dół wieży |
| Koszyk 2× 18650 równolegle | 1 | |
| Moduł „powerbank” z USB-C, 5 V 2–3 A (np. IP5306 / IP5328) | 1 | ładowanie + 5 V dla całości |
| Gniazdo USB-C panelowe (przedłużka) | 1 | ładowanie z tyłu wieży |
| Włącznik ukryty (kołyskowy / suwak) | 1 | |
| Ekspander I/O MCP23017 (I²C) | 2 | 10 tabliczek + obwód pierwiastków (7 slotów × 10 zacisków) + reszta sygnałów |
| Enkoder magnetyczny AS5600 (I²C) | 2 | wskazówki zegara wieży (godz., min.) — każdy na osobnej magistrali I²C |
| Sterownik silnika DRV8833 | 1 | silnik koła 1 (schowek) |
| Silnik N20 z przekładnią, 6 V, 30–60 obr./min, wałek D 3 mm | 1 | koło 1 w schowku |
| Mikroserwo SG90 / MG90S | 6 | zatrzaski: segment po sejfie, segment po tabliczkach, szufladka „most”, szufladka „zegary”, szufladka „totemy”, odskakująca ścianka schowka |
| Moduł MP3 DFPlayer Mini + karta microSD + głośnik 3 W, 28–40 mm | 1 + 1 | **obowiązkowo** (decyzja 2026-11-30): gong potwierdzający każdy zarejestrowany ruch (pionek / latarnia / totem / fragment w gnieździe), błąd, otwarcie skrytek; plus tykanie i reaktor |

## Czujniki
| Część | Ilość | Gdzie |
|---|---|---|
| Czujnik Halla cyfrowy (np. A3144 / SS441) | 23 | 5 gniazd mostu (4 podróżników + latarnia), 4 gniazda fragmentów rdzenia (jeden na gniazdo, pod magnesem właściwego fragmentu), 6 trzpieni kół, wieża podniesiona, kryptex otwarty, planety ustawione, korba (licznik obrotów), zawleczka / pudełko otwarte, 3 zapas |
| Czujnik Halla liniowy (SS49E / DRV5053) | 2 | pola Słońce i Księżyc — rozpoznaje totem po biegunie |
| Mikrowyłącznik / kontaktron | 10 | 10 tabliczek (która podniesiona) — alternatywnie Hall + magnes w tabliczce |
| Magnes 6×3 mm w stopach pionków mostu i latarni | 5 | po jednym na środku stopy, wszystkie tym samym biegunem w dół |
| Magnes 6×3 mm w fragmentach | 4 | po jednym, w innym miejscu nieforemnej podstawy każdego fragmentu (biegun obojętny dla A3144 — wszystkie tym samym biegunem w dół) |
| Gniazda bananowe 2 mm (albo zaciski) | 7 + 10 | obwód pierwiastków: 7 slotów + 10 zacisków liczb atomowych (7 właściwych + 3 zmyłki) |
| Kabelki z wtykami bananowymi 2 mm | 7 | szufladka po totemach |

## Światło
| Część | Ilość | Gdzie |
|---|---|---|
| Taśma WS2812B 60 LED/m, 5 V | 2 m | pasek na boku wieży (dzień i noc, ok. 15 LED), krawędzie wieży (rozświetlenie), podświetlenia segmentów |
| Pierścień WS2812B 16 LED | 1 | rdzeń finału (reaktor łukowy) |
| Pierścień WS2812B 8 LED | 2 | pola Słońce i Księżyc (opcjonalnie) |
| Pojedyncze diody WS2812B (moduły) | 6 | oczy / okienka / akcenty |

> Uwaga: 150 diod na pełnej bieli to ponad 7 A — w programie ograniczymy jasność (zasilacz 5 V 2–3 A wystarczy przy ~20–30 %).

## Mechanika i drobne
| Część | Ilość | Gdzie |
|---|---|---|
| Magnes neodymowy 4×2 mm | 10 | 6 kół + zapas |
| Magnes neodymowy 10×3 mm | 4 | 2 totemy + zapas |
| Magnes neodymowy 6×3 mm | 30 | zatrzaski, czujniki, przytrzymanie wieży, fragmenty |
| Wałek D Ø 5 mm (stal) albo drukowane trzpienie | 6 | trzpienie kół |
| Łożysko 5×10×4 (MR105) | 6–12 | trzpienie w ściance schowka |
| Pręt mosiężny Ø 2 mm albo filament 1,75 | ok. 3 m | osie zawiasów |
| Sprężynki, kulki stalowe Ø 3–4 mm | kilkanaście | zatrzaski (wieża, trzpienie), kryptex |
| Przewód silikonowy 0,25 mm², 2–3 żyły + taśma płaska | 5 m + 1 m | przez zawiasy do schowka i blatu |
| Złącza JST-PH / XH, termokurczki, śrubki M2/M3, wkładki gwintowane M3 | zestaw | w tym zamek z glifami: 7 wkładek M3, 5× M3×6, 2× M3×10 |
| Sprężyna Ø4 × ok. 14 mm | 1 | zasuwka zamka z glifami |
| Fiolka szklana z korkiem (rekwizyt antidotum) | 1 | rdzeń finału |

## Filament (szacunek, PLA/PETG, z zapasem ok. 25 %)
| Element | Masa |
|---|---|
| 6 ścianek pudełka (300×100×6) + ukośna ścianka schowka | ok. 570 g |
| 2 sześciokąty (zamek, podstawa wieży) | ok. 140 g |
| Wieża pięciokątna (segmenty, wnętrze, szufladki) | ok. 450 g |
| Pierścienie zamka, planety, kryptex, zegar, korba, 10 tabliczek | ok. 150 g |
| 6 kół zębatych | ok. 70 g |
| Totemy (Płomień, Sowa) | ok. 120 g |
| Rdzeń + 4 fragmenty | ok. 80 g |
| Mocowania elektroniki, kanały na przewody, drobne | ok. 150 g |
| **Razem** (z zapasem) | **ok. 2,2 kg** |

### Kolory (decyzja: biały z dodatkiem czarnego i złotego)
| Kolor | Na co | Ile |
|---|---|---|
| **Biały** (główny) | ścianki pudełka, sześciokąty, płaszcz wieży, blat, wnętrze schowka i wieży, Sowa | ok. 1,6 kg → **2 kg** |
| **Złoty** (akcenty) | pierścienie zamka, planety, kryptex, ramki tabliczek, zegar, korba, koła zębate, zawiasy, ozdoby | ok. 0,4–0,5 kg → **0,5–1 kg** |
| **Czarny** (kontrast) | krawędzie i listwy, napisy i symbole, tła tabliczek, wnętrza mechanizmów, uchwyty elektroniki | ok. 0,25 kg → **0,5 kg** |
| Czerwony | Płomień | ok. 0,07 kg |

Biel z czarnymi liniami i złotymi mechanizmami wygląda jak czysta, „laboratoryjna” maszyna z przyszłości — pasuje do fabuły (naukowiec, 2059). Na H2D czarne napisy i symbole można drukować w tej samej części (zmiana koloru na warstwie albo druga dysza).
