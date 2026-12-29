// REBIRTH — program gry, ESP32-S3 SCHOWKA Z TRYBAMI: 7 slotów baterii, szufladka z kołem-kluczem, silnik trybów.
#pragma once
#include "gra.h"

namespace schowek {
enum { S_SZUFLADKA };
const int N_SLOT = 7;
const char* const SYM[7] = { "RU", "PR", "DY", "HF", "BI", "SM", "GD" };
const float RX[7] = { 1000, 3300, 4700, 10000, 20000, 6800, 2200 };
enum { RU, PR, DY, HF, BI, SM, GD };
const int UKLAD[5] = { BI, HF, DY, PR, RU };                    // sloty 1–5, od największej liczby atomowej
const uint32_t PULS_MS[3] = { 0, 2400, 1600 }; const float PULS_MIN[3] = { 0, 0, .45f };
const int KROK_KLIK = 64, KROK_TAKT = 34;                       // półkroki silnika na klik korby i na skok „sekundy”

Serwo szufladka(S_SZUFLADKA, "s_szuf"); Zaliczanie zal; Baza b; bool pierwszy = true; bool wysunieta = false, dana = false; int64_t szufT = 0;   // dana = szufladka wysunęła się już w tej grze
int tryKier = 1;

int rozpoznaj(int mv) {                                         // -1 pusto, -2 nieznane
  if (mv > 2950) return -1;
  for (int i = 0; i < 7; i++) if (fabsf(mv - (500 + 2800 * RX[i] / (10000 + RX[i]))) <= 90) return i;
  return -2;
}
int slot[N_SLOT] = { -1, -1, -1, -1, -1, -1, -1 }, kand[N_SLOT] = { -1, -1, -1, -1, -1, -1, -1 }, licz[N_SLOT], mv[N_SLOT];
uint32_t zmianaT = 0; bool zlyBrzek = false, slotyZnane = false; int pomiary = 0;
bool piatka() { for (int i = 0; i < 5; i++) if (slot[i] != UKLAD[i]) return false; return true; }

void slotyPetla() {
  uint32_t t = hMs();
  if (hSlotNowy()) {
    hSlotMv(mv); if (pomiary < 100) pomiary++;
    for (int i = 0; i < N_SLOT; i++) {
      int r = rozpoznaj(mv[i]); if (r == kand[i]) licz[i]++; else { kand[i] = r; licz[i] = 1; }
      if (licz[i] >= 3 && slot[i] != kand[i]) {                 // 3 takie same pomiary z rzędu
        slot[i] = kand[i]; zmianaT = t; zlyBrzek = false; if (slot[i] >= 0 && slotyZnane) hNow('G', 1);
      }
    }
    if (pomiary >= 4) slotyZnane = true;
  }
  if (pierwszy) return;
  bool pelne = true; for (int i = 0; i < 5; i++) pelne &= slot[i] >= 0;
  if (otwarty(b.kroki, KOLA) && t - zmianaT >= 900) {
    if (piatka()) zal.zalicz(KOLA, "Schowek: 5 baterii we właściwej kolejności");
    else if (pelne && !zlyBrzek && t - zmianaT >= 2500) { zlyBrzek = true; hNow('G', 2); dbZdarzenie("Schowek: baterie w złej kolejności"); }
  }
  if (otwarty(b.kroki, AWARIA) && t - zmianaT >= 900) {
    if (piatka() && slot[5] == GD) zal.zalicz(AWARIA, "Schowek: Gadolin na szóstym miejscu");
    else if (slot[5] >= 0 && !zlyBrzek && t - zmianaT >= 2500) { zlyBrzek = true; hNow('G', 2); }
  }
}

// ---------- światło baterii ----------
float jas[N_SLOT], cel[N_SLOT]; uint32_t plT[N_SLOT], trybOd = 0, zaplonOd = 0, cisza = 0, swT = 0; int tryb = 0;
float puls(int tr, uint32_t dt) { return PULS_MIN[tr] + (1 - PULS_MIN[tr]) * (.5f - .5f * cosf(2 * (float)M_PI * (dt % PULS_MS[tr]) / PULS_MS[tr])); }
int trybGry() { return ma(b.kroki, AWARIA) ? 2 : ma(b.kroki, KOLA) && !ma(b.kroki, ZAPLON) ? 1 : 0; }
// pomiar gasi diody na ok. 3 ms: w płomieniu nie widać, w równym pulsie byłoby widać drżenie — tam mierzymy raz na okres, w najciemniejszym miejscu
uint32_t mierzT = 0, mierzOkr = 0;
bool czasMierzyc() {
  uint32_t t = hMs(); if (!tryb) { if (t - mierzT < 200) return false; mierzT = t; return true; }
  uint32_t o = (t - trybOd) / PULS_MS[tryb] + 1; if (o == mierzOkr) return false; mierzOkr = o; mierzT = t; return true;
}
void swiatlo() {
  uint32_t t = hMs(); if (t - swT < 20) return; swT = t;
  int tr = trybGry(); if (tr != tryb) { tryb = tr; trybOd = t; mierzOkr = 0; }
  bool ciemno = cisza && t - cisza < 5000;
  for (int i = 0; i < N_SLOT; i++) {
    float j = 0;
    if (slot[i] < 0 || ciemno) { jas[i] = 0; hSlotSwiec(i, 0); continue; }
    if (zaplonOd && t - zaplonOd < 5600) {                      // zapłon: płomienie rosną, potem awaria i ciemność (jak na wieży)
      uint32_t d = t - zaplonOd; if (d < 3400) j = .3f + .7f * d / 3400; else { d -= 3400; j = d < 220 ? .2f : d < 520 ? .9f : d < 700 ? .1f : d < 1050 ? .8f : d < 1250 ? .1f : d < 1700 ? .5f : 0; }
    } else if (ma(b.kroki, ZAPLON) && !ma(b.kroki, AWARIA)) j = i < 5 ? 0 : 1;   // awaria: piątka zgasła; nowo włożona bateria świeci
    else if (tryb) j = puls(tryb, t - trybOd);
    else {                                                      // każda migocze sama jak płomień
      if ((int32_t)(t - plT[i]) >= 0) { plT[i] = t + hLos(30, 80); cel[i] = hLos(0, 100) < 6 ? .25f : hLos(45, 101) / 100.0f; }
      jas[i] += (cel[i] - jas[i]) * .25f; j = jas[i];
    }
    hSlotSwiec(i, j * j);
  }
}

// ---------- tryby ----------
int zgFaza = 0, drzy = 0; uint32_t zgT = 0, taktT = 0;
// Rytm mechanizmu (pomysł autora 2026-12-29): po antenie koła wystukują kod dla graczy — cyfra = tyle ruchów. Kod jak RYTM w docs/common.js.
const int RYTM_N = 4, RYTM_KOD[RYTM_N] = { 4, 2, 5, 3 }, RYTM_RUCH = 128;             // półkroki na ruch (2 ms → ok. 0,26 s)
const uint32_t RYTM_PRZERWA = 500, RYTM_CYFRA = 2000, RYTM_KONIEC = 5000;             // postój: między ruchami, między cyframi, po całym kodzie
int ryCyfra = 0, ryIle = 0; bool ryGra = false, ryRuch = false; uint32_t ryT = 0;
void rytm() {
  uint32_t t = hMs();
  if (!ryGra) { ryGra = true; ryCyfra = ryIle = 0; ryRuch = false; ryT = t + RYTM_KONIEC; return; }   // zgrzyt milknie, chwila ciszy
  if (!hSilnikStoi()) return;
  if (ryRuch) {
    ryRuch = false; ryT = t + RYTM_PRZERWA;
    if (++ryIle >= RYTM_KOD[ryCyfra]) { ryIle = 0; ryCyfra = (ryCyfra + 1) % RYTM_N; ryT = t + (ryCyfra ? RYTM_CYFRA : RYTM_KONIEC); }
  } else if ((int32_t)(t - ryT) >= 0) { hKroki(RYTM_RUCH * tryKier, 2); ryRuch = true; }
}
void tryby() {
  uint32_t t = hMs(), k = b.kroki; if (pierwszy) return;
  if (!otwarty(k, RYTM)) ryGra = false;
  if (ma(k, ZEGARY)) {                                          // same: skok co 1 s, przy pracującym reaktorze co 0,5 s, w awarii stoją
    if (ma(k, ZAPLON) && !ma(k, AWARIA)) return;
    if (cisza && t - cisza < 5000) return;
    uint32_t okres = ma(k, AWARIA) ? 500 : 1000; if (t - taktT >= okres) { taktT = t; hKroki(KROK_TAKT * tryKier, 2); }
  } else if (otwarty(k, RYTM)) { rytm();
  } else if (ma(k, LOGOWANIE) && !otwarty(k, ZEGARY)) {         // zacięte: szarpnięcie, cofnięcie, czasem drżenie, pauza
    if (!hSilnikStoi() || (int32_t)(t - zgT) < 0) return;
    if (zgFaza == 0) { hKroki(hLos(18, 70), 2); zgFaza = 1; zgT = t + hLos(30, 160); }
    else if (zgFaza == 1) { hKroki(-hLos(10, 55), 2); zgFaza = hLos(0, 4) == 0 ? 2 : 3; zgT = t + hLos(20, 120); }
    else if (zgFaza == 2) { hKroki(drzy & 1 ? -4 : 4, 2); if (++drzy >= 6) { drzy = 0; zgFaza = 3; } zgT = t + 25; }
    else { zgFaza = 0; zgT = t + hLos(250, 1600); }
  }
}
void odebrane(char typ, int32_t v) { if (typ == 'K' && otwarty(b.kroki, ZEGARY)) hKroki((long)v * KROK_KLIK * tryKier, 2); }

// ---------- szufladka, baza, serwis ----------
void szuflada(bool wysun) { szufladka.jedz(us180(wysun ? 180 : 0), wysun ? 700 : 900); if (wysun != wysunieta) { wysunieta = wysun; pamZapisz("szuf", wysun); } }
void ustawDana(bool d) { if (d != dana) { dana = d; pamZapisz("szufDana", d); } }
void baza(const Baza& n) {
  uint32_t nowe = pierwszy ? 0 : n.kroki & ~b.kroki, stare = b.kroki; bool start = pierwszy, bylaF = b.fiolka;
  b = n; pierwszy = false; zal.baza(n.kroki);
  if (!n.kroki && (start ? dana : stare != 0)) { zal = Zaliczanie(); szuflada(false); zaplonOd = cisza = 0; }
  if (!ma(n.kroki, PLANETY)) ustawDana(false);
  else if (!dana) { ustawDana(true); szuflada(true); }
  if (n.szufladka && n.szufladka != szufT) { if (!start) szuflada(true); }
  szufT = n.szufladka;
  if (ma(nowe, RYTM) && !ma(n.kroki, ZEGARY)) { hKroki(2048 * tryKier, 2); zgFaza = 0; }   // kod wpisany: koła obracają się raz płynnie, potem znowu zgrzytają
  if (ma(nowe, ZAPLON)) zaplonOd = hMs();
  if (!ma(n.kroki, ZAPLON)) zaplonOd = 0;
  if (n.fiolka && !bylaF && !start) cisza = hMs();
}
bool serwis(const char* co, int a) {
  if (!strcmp(co, "start")) szuflada(false);
  else if (!strcmp(co, "szufladka")) szuflada(a);
  else if (!strcmp(co, "trybyodw")) { tryKier = -tryKier; pamZapisz("tryby", tryKier); hKroki(512 * tryKier, 2); }
  else if (!strcmp(co, "tryby")) hKroki(1024 * tryKier, 2);
  else return false;
  return true;
}
int stan(char* s, int n) {
  int k = snprintf(s, n, "\"szufladka\":%s,\"sloty\":[", wysunieta ? "true" : "false");
  for (int i = 0; i < N_SLOT; i++) k += snprintf(s + k, n - k, "%s[\"%s\",%d]", i ? "," : "", slot[i] >= 0 ? SYM[slot[i]] : slot[i] == -2 ? "?" : "", mv[i]);
  return k + snprintf(s + k, n - k, "]");
}
void start() { wysunieta = pamInt("szuf", 0); dana = pamInt("szufDana", 0); tryKier = pamInt("tryby", 1) < 0 ? -1 : 1; }
void petla() { slotyPetla(); swiatlo(); tryby(); szufladka.petla(); }
}  // namespace schowek
