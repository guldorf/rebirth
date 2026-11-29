# REBIRTH

Pudełko-łamigłówka (stołowy escape room) dla 4 osób: Tata, Mama, Syn, Córka.

- `docs/index.html` — strona gracza na telefonie: wybór osoby, logowanie (4 koła zębate), Sejf czasu
- `docs/panel.html` — panel prowadzącego (zdalny podgląd: gracze, pudełko, etapy, sejf, dziennik, podpowiedzi)
- `docs/common.js` — konfiguracja Firebase, synchronizacja, logika sejfu, dźwięki
- `database.rules.json` — reguły Realtime Database

Strona: https://guldorf.github.io/rebirth/ · panel: https://guldorf.github.io/rebirth/panel.html

Bez konfiguracji Firebase (`FIREBASE_CONFIG = null` w `common.js`) strony działają w trybie demo
(tylko karty jednej przeglądarki). Do testów kilku osób w jednej przeglądarce: `?as=tata`, `?as=syn` itd.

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
