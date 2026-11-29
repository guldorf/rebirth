# REBIRTH

Pudełko-łamigłówka (stołowy escape room) dla 4 graczy; imiona wpisuje mistrz gry w panelu.

- `docs/index.html` — strona gracza na telefonie: wybór osoby, logowanie (4 koła zębate), Sejf czasu
- `docs/panel.html` — panel prowadzącego (zdalny podgląd: gracze, pudełko, etapy, sejf, dziennik, podpowiedzi)
- `docs/common.js` — konfiguracja Firebase, synchronizacja, logika sejfu, dźwięki
- `database.rules.json` — reguły Realtime Database

Strona: https://guldorf.github.io/rebirth/ · panel: https://guldorf.github.io/rebirth/panel.html

Baza: Firebase projekt `rebirth-dd1de` (Realtime Database, Belgia). Tryb demo bez bazy: `?demo=1` w adresie
(tylko karty jednej przeglądarki). Panel testowy (4 telefony + panel): `test.html`. Panel i test wymagają logowania.

## Baza (Firebase Realtime Database) — `games/{gra}/`

| Ścieżka | Kto pisze | Co |
|---|---|---|
| `players/{osoba}` `{online, seen}` | telefony | obecność |
| `meta/startedAt`, `meta/allJoined` | telefony | start gry, wszyscy zalogowani |
| `safe/off[6]`, `safe/dials/{0..5}` | telefony | ustawienie startowe kół i pozycje tarcz |
| `puzzles/{etap}` `{status, t}` | pudełko / telefony / panel | `solved` itd. |
| `events/{id}` `{t, who, text}` | wszyscy | dziennik |
| `hints/{osoba lub all}` `{text, t}` | panel | podpowiedź na telefon |
| `box` `{seen, battery}` | pudełko (ESP32) | stan pudełka |
| `cmd/drawer` | telefony | znacznik czasu: ESP32 otwiera schowek |
