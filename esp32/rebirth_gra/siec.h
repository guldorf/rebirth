// REBIRTH — program gry: rozmowa z bazą gry (Firebase RTDB, REST przez HTTPS).
// Osobne zadanie na drugim rdzeniu: pobieranie trwa 0,1–6 s i nie może zatrzymać świateł, silnika ani serw.
// Pętla gry dostaje gotowy stan (sieciStan), a swoje zapisy wrzuca do kolejki — czekają, aż wróci internet.
#pragma once
#include <HTTPClient.h>
#include <WiFiClientSecure.h>
#include "gra.h"
#include "odczyt.h"

const char* const DB_ADRES = "https://rebirth-dd1de-default-rtdb.europe-west1.firebasedatabase.app/games/";
struct Zapis { char sciezka[48]; char json[720]; char met; };      // met: 'P' = PUT, 'O' = POST (dziennik)
const int KOL_N = 12;
Zapis* kolejka = nullptr; int kolPocz = 0, kolIle = 0;
SemaphoreHandle_t sieMx; Baza sieBaza; volatile bool sieNowa = false, sieStop = false, sieStoi = false; volatile uint32_t sieOk = 0; volatile int sieKod = 0;
char sieGra[32] = "rebirth", sieRola[12] = "";
volatile bool sieReaktor = false, sieZegary = false;                // co warto teraz czytać

void doKolejki(const char* sc, const char* js, char met) {
  xSemaphoreTake(sieMx, portMAX_DELAY);
  Zapis* z = nullptr;
  if (met == 'P') for (int i = 1; i < kolIle; i++) { Zapis& q = kolejka[(kolPocz + i) % KOL_N]; if (q.met == 'P' && !strcmp(q.sciezka, sc)) { z = &q; break; } }   // ta sama ścieżka: liczy się ostatnia wartość (pierwszy w kolejce może być właśnie wysyłany)
  if (!z && kolIle < KOL_N) z = &kolejka[(kolPocz + kolIle++) % KOL_N];
  if (z) { strlcpy(z->sciezka, sc, sizeof z->sciezka); strlcpy(z->json, js, sizeof z->json); z->met = met; }
  xSemaphoreGive(sieMx);
}
String dbUrl(const char* sc) { return String(DB_ADRES) + (sc[0] == '_' ? "" : String(sieGra) + "/") + sc + ".json"; }

void sieZadanie(void*) {
  WiFiClientSecure* tls = new WiFiClientSecure; tls->setInsecure();
  HTTPClient http; http.setReuse(true); http.setConnectTimeout(6000); http.setTimeout(6000);
  auto pobierz = [&](const char* sc, String& s) { if (!http.begin(*tls, dbUrl(sc))) return false; int k = http.GET(); sieKod = k; if (k == 200) s = http.getString(); http.end(); return k == 200; };
  Baza b; bool logowanie = false; uint32_t puzzle = 0; int obrot = 0; bool pelny = false; static Zapis z; String s;
  for (;;) {
    if (sieStop || WiFi.status() != WL_CONNECTED) { sieStoi = true; pelny = false; obrot = 0; vTaskDelay(pdMS_TO_TICKS(300)); continue; }
    sieStoi = false;
    // 1) zapisy
    for (int i = 0; i < 4; i++) {
      xSemaphoreTake(sieMx, portMAX_DELAY); bool jest = kolIle > 0; if (jest) z = kolejka[kolPocz]; xSemaphoreGive(sieMx);
      if (!jest) break;
      if (!http.begin(*tls, dbUrl(z.sciezka))) break;
      http.addHeader("Content-Type", "application/json");
      int k = z.met == 'O' ? http.POST((uint8_t*)z.json, strlen(z.json)) : http.PUT((uint8_t*)z.json, strlen(z.json)); http.getString(); http.end(); sieKod = k;
      if (k < 0 || k >= 500 || k == 429) break;                      // spróbuje w następnym obiegu; 4xx = zły zapis, nie blokuje reszty
      xSemaphoreTake(sieMx, portMAX_DELAY); kolPocz = (kolPocz + 1) % KOL_N; kolIle--; xSemaphoreGive(sieMx);
    }
    // 2) odczyty: kroki za każdym razem, reszta po kolei; pierwszy raz wszystko, zanim cokolwiek się ruszy
    bool ok = pobierz("puzzles", s); if (ok) puzzle = jKroki(s);
    for (int i = 0; i < (pelny ? 1 : 5) && ok; i++, obrot = (obrot + 1) % 5) {
      if (obrot == 0) { if ((ok = pobierz("meta/allJoined", s))) logowanie = s != "null" && s != "false" && s != "0"; }
      else if (obrot == 1) { if ((ok = pobierz("cmd/szufladka", s))) b.szufladka = s == "null" ? 0 : strtoll(s.c_str(), nullptr, 10); }
      else if (obrot == 2) { if ((ok = pobierz("_skrzynka/cmd", s))) { b.cmdT = jLiczba(s, "t"); jTekst(s, "co", b.cmd, sizeof b.cmd); } }
      else if (obrot == 3) { if (!pelny || sieReaktor) { if ((ok = pobierz("final/fiolka", s))) b.fiolka = s != "null" && s != "false"; } else b.fiolka = false; }
      else if (!pelny || sieZegary) { if ((ok = pobierz("zegary", s))) { b.zegarGotowy = s.indexOf("\"logo\":") >= 0; b.korbka = (int)jLiczba(s, "korbka"); } } else b.zegarGotowy = false;
    }
    if (ok) {
      pelny = true; b.kroki = puzzle | (logowanie ? B_(LOGOWANIE) : 0);
      xSemaphoreTake(sieMx, portMAX_DELAY); sieBaza = b; sieNowa = true; xSemaphoreGive(sieMx); sieOk = millis();
    } else { tls->stop(); vTaskDelay(pdMS_TO_TICKS(1200)); }
    vTaskDelay(pdMS_TO_TICKS(300));
  }
}
void sieStart() { sieMx = xSemaphoreCreateMutex(); kolejka = new Zapis[KOL_N]; xTaskCreatePinnedToCore(sieZadanie, "siec", 12288, nullptr, 1, nullptr, 0); }
bool sieciStan(Baza& b) { if (!sieNowa) return false; xSemaphoreTake(sieMx, portMAX_DELAY); b = sieBaza; sieNowa = false; xSemaphoreGive(sieMx); return true; }
