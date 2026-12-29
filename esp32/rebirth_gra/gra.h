// REBIRTH — program gry: rzeczy wspólne dla wieży i schowka (kroki gry, stan z bazy, deklaracje sprzętu).
// Logika (wieza.h, schowek.h) nie dotyka nóżek ani Wi-Fi — woła funkcje h…/db… niżej. Dzięki temu ten sam kod
// sprawdza na komputerze symulacja całej gry: esp32/symulacja (prawdziwy ESP: rebirth_gra.ino + siec.h).
#pragma once
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <math.h>
#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif

// ---------- kroki — kolejność i klucze jak STEPS w docs/common.js ----------
enum Krok { LOGOWANIE, SEJF, PIERSCIENIE, LIST, LABIRYNT, ANTENA, RYTM, KRYPTEX, MOST, ZDJECIE, ZEGARY, TOTEMY, TABLICZKI, PLANETY, KOLA, ZAPLON, AWARIA, REAKTOR, FINAL, N_KROKOW };
const char* const KLUCZ[N_KROKOW] = { "logowanie", "sejf", "pierscienie", "list", "labirynt", "antena", "rytm", "kryptex", "most", "zdjecie", "zegary", "totemy", "tabliczki", "planety", "kola", "zaplon", "awaria", "reaktor", "final" };
inline uint32_t B_(int i) { return 1UL << i; }

// ---------- stan gry czytany z bazy ----------
struct Baza {
  uint32_t kroki = 0;            // bity rozwiązanych kroków (LOGOWANIE także z meta/allJoined)
  bool fiolka = false;           // final/fiolka
  bool zegarGotowy = false;      // telefony przygotowały zegary (zegary/t) — dopiero wtedy wolno pisać korbkę
  int korbka = 0;                // zegary/korbka (minuty) — do wznowienia po restarcie
  int64_t szufladka = 0;         // cmd/szufladka (przycisk w panelu)
  int64_t cmdT = 0;              // games/_skrzynka/cmd/t — polecenie ze strony „Skrzynka”
  char cmd[40] = "";             // games/_skrzynka/cmd/co, np. "wieza beben 2"
};
inline bool ma(uint32_t k, int krok) { return k & B_(krok); }
inline bool otwarty(uint32_t k, int krok) { return !ma(k, krok) && (krok == 0 || ma(k, krok - 1)); }   // jak stepStatus() === 'active'

// ---------- sprzęt i sieć (rebirth_gra.ino / symulacja) ----------
uint32_t hMs();
int  hLos(int od, int dozywotnio);                    // losowa [od, do)
void hSerwo(int nr, int us);                          // us = 0 → puść serwo (cisza, bez grzania)
void hLed(int tasma, int i, float r, float g, float b);   // 0–1
void hLedPokaz(int tasma);
void hLampka(float j);                                // 0–1
void hDzwiek(int nr);                                 // plik mp3/000n na karcie DFPlayera
void hGlosnosc(int v);                                // 0–30
int  hHall(int nr);                                   // mV albo BRAK, gdy moduł nie odpowiada
long hSegmenty();                                     // bity MCP23017 (0 = wciśnięty) albo -1
long hKorba();                                        // kliki korby od włączenia
void hNow(char typ, int32_t v);                       // ESP-NOW: krótka wiadomość do drugiej płytki
void hSlotMv(int* mv);                                // 7 napięć slotów (ostatni pomiar)
bool hSlotNowy();                                     // true raz po każdym nowym pomiarze
void hSlotSwiec(int i, float j);                      // 0–1 (0 = zgaszona)
void hKroki(long polkroki, int ms);                   // silnik: dodaj ruch (32767 = stój i wyłącz)
bool hSilnikStoi();
long pamInt(const char* k, long domyslnie);           // pamięć nieulotna (Preferences)
void pamZapisz(const char* k, long v);
void dbPut(const char* sciezka, const char* json);    // ścieżka w grze; zaczyna się od „_” → games/_…
void dbZdarzenie(const char* tekst);                  // dziennik w panelu (events)
void raport(const char* tekst);                       // linijka JSON na USB
const int BRAK = -99999;

const char TERAZ[] = "{\".sv\":\"timestamp\"}";       // czas serwera — ESP nie musi znać godziny
inline void dbRozwiaz(int krok) { char p[40], j[64]; snprintf(p, sizeof p, "puzzles/%s", KLUCZ[krok]); snprintf(j, sizeof j, "{\"status\":\"solved\",\"t\":%s}", TERAZ); dbPut(p, j); }

// Zaliczanie kroku przez ESP: wysyła raz i powtarza co 8 s, dopóki baza nie pokaże kroku jako rozwiązanego.
struct Zaliczanie {
  uint32_t od[N_KROKOW] = {}; bool bylo[N_KROKOW] = {};
  void zalicz(int k, const char* opis) {
    if (bylo[k] && hMs() - od[k] < 8000) return;
    if (!bylo[k]) dbZdarzenie(opis);
    bylo[k] = true; od[k] = hMs(); dbRozwiaz(k);
  }
  void baza(uint32_t kroki) { for (int i = 0; i < N_KROKOW; i++) if (ma(kroki, i)) bylo[i] = false; }
};

// Serwo: łagodny ruch ze stałą prędkością, po dojściu chwila trzymania i puszczenie. Ostatnia pozycja w pamięci,
// żeby po wyłączeniu prądu ruch zaczynał się tam, gdzie serwo naprawdę stoi (bez szarpnięcia).
struct Serwo {
  int nr; const char* klucz; float us = 0, cel = 0, v = 0; bool jedzie = false, trzyma = false; uint32_t ost = 0, od = 0;
  Serwo(int n, const char* k) : nr(n), klucz(k) {}
  void jedz(float c, float usNaS) {
    if (!us) { long z = pamInt(klucz, 0); us = z ? z : c; }
    cel = c; v = usNaS; jedzie = true; trzyma = false; ost = hMs();
    if (fabsf(us - c) > 1) pamZapisz(klucz, 0);        // w ruchu pozycja nieznana (prąd może zniknąć)
    hSerwo(nr, (int)us);
  }
  bool wolne() const { return !jedzie && !trzyma; }
  void petla() {
    uint32_t t = hMs();
    if (jedzie && t - ost >= 20) {
      float d = v * (t - ost) / 1000; ost = t;
      if (fabsf(cel - us) <= d) { us = cel; jedzie = false; trzyma = true; od = t; } else us += us < cel ? d : -d;
      hSerwo(nr, (int)us);
    }
    if (trzyma && t - od >= 900) { trzyma = false; hSerwo(nr, 0); pamZapisz(klucz, (long)us); }
  }
};
inline float us180(float a) { return 500 + a / 180 * 2000; }
inline float us270(float a) { return 500 + a / 270 * 2000; }

// ---------- dźwięki na karcie microSD (folder mp3, pliki 0001.mp3 …) — robi je rekwizyty/generuj_dzwieki.py ----------
enum Dzwiek { D_GONG = 1, D_BLAD, D_MECHANIZM, D_KROK, D_ODBIOR, D_PRZESYL, D_DOTARLA, D_KOGUT, D_KLIK, D_ROZRUCH, D_AWARIA, D_REAKTOR, D_SERCE };
