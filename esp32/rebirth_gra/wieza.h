// REBIRTH — program gry, ESP32-S3 WIEŻY: światła, teleport, serwa, czujniki, korba, segmenty, dźwięk.
#pragma once
#include "gra.h"

namespace wieza {
// ---------- ustawienia ----------
enum { S_NIEBO, S_BEBEN, S_KRYPTEX, S_FIOLKA };                 // numery serw dla hSerwo
enum { H_BEBEN, H_ANTENA, H_WIEZA, H_SLONCE, H_KSIEZYC, H_CZYTNIK, N_HALL };
const char* const H_KL[N_HALL] = { "z_beben", "z_antena", "z_wieza", "z_slonce", "z_ksiez", "z_czyt" };
const int N_PASEK = 14, N_BLAT = 52;                            // blat: rdzeń 0–15, Słońce 16–27, Księżyc 28–39, czytnik 40–51
const float BEBEN[5] = { 17, 57, 131, 190, 243 };               // pusto, bateria, Kogut, Sowa, kapsuła (kąt serwa 270°)
const float KRYPTEX_Z = 172, KRYPTEX_O = 8, NIEBO_Z = 0, NIEBO_O = 120, FIOLKA_A = 5, FIOLKA_B = 175;
const int PROG_ON = 150, PROG_OFF = 90;                         // mV odchyłki od zera czujnika Halla
const uint32_t CYKL = 30000;                                    // dzień i noc na pasku
const int MIN_NA_KLIK = 3;                                      // korba: 20 klików = obrót = 60 min; tarcza co 5 min
const int KOLEJNOSC[5] = { 1, 2, 3, 5, 8 };                     // segmenty: Fibonacci
const uint32_t CISZA = 10000;                                   // po złym segmencie brzęczyk dopiero po 10 s
const int DOSTAWA_PO[4] = { ANTENA, MOST, ZEGARY, PLANETY };    // teleport: bateria, Kogut, Sowa, kapsuła
const char* const DOSTAWA[4] = { "bateria", "Kogut", "Sowa", "kapsuła" };
const uint32_t T_ODBIOR = 5900, T_PRZESYL = 9100, T_DOTARLA = 3500;   // długości nagrań teleportu
// zrobione rzeczy (pamięć nieulotna) — po restarcie nic się nie powtarza
enum { Z_KRYPTEX = 0, Z_NIEBO = 1, Z_FIOLKA = 2, Z_WIEZA = 3, Z_DOSTAWA = 8 };   // Z_DOSTAWA + 0…3

Serwo niebo(S_NIEBO, "s_niebo"), beben(S_BEBEN, "s_beben"), kryptex(S_KRYPTEX, "s_kryptex"), fiolka(S_FIOLKA, "s_fiolka");
Zaliczanie zal; Baza b; bool pierwszy = true; uint32_t zrob = 0;

void zrobione(int bit) { zrob |= B_(bit); pamZapisz("zrob", zrob); }
void cofnij(int bit) { if (zrob & B_(bit)) { zrob &= ~B_(bit); pamZapisz("zrob", zrob); } }

// ---------- dźwięk: jedna kolejka ważności, żeby gong nie uciął głosu teleportu ----------
uint32_t dzDo = 0; int dzWaga = 0;
void graj(int nr, uint32_t ile, int waga) {
  uint32_t t = hMs(); if ((int32_t)(dzDo - t) > 0 && waga < dzWaga) return;
  dzDo = t + ile; dzWaga = waga; hDzwiek(nr);
}
void gong() { graj(D_GONG, 900, 1); }

// ---------- czujniki Halla: odchyłka od zapamiętanego zera, histereza, potwierdzenie czasem ----------
struct Hall { int zero = 1650, mv = BRAK, znak = 0; bool on = false, kand = false; uint32_t od = 0; } hall[N_HALL];
bool hallZmiana[N_HALL];                                        // true w jednym obiegu pętli po zmianie
uint32_t hallOst = 0;
void hallPetla() {
  uint32_t t = hMs(); for (auto& z : hallZmiana) z = false;
  if (t - hallOst < 50) return; hallOst = t;
  for (int i = 0; i < N_HALL; i++) {
    Hall& h = hall[i]; h.mv = hHall(i);
    // ok. 0 V albo 3,3 V = odpięty przewód, nie magnes
    int d = h.mv == BRAK || h.mv < 150 || h.mv > 3150 ? 0 : h.mv - h.zero;
    bool teraz = h.on ? abs(d) > PROG_OFF : abs(d) > PROG_ON;
    if (teraz != h.kand) { h.kand = teraz; h.od = t; }
    if (h.kand != h.on && t - h.od >= 400) { h.on = h.kand; if (h.on) h.znak = d > 0 ? 1 : -1; hallZmiana[i] = true; }
  }
}

// ---------- teleport ----------
int dost = -1, dFaza = 0; uint32_t dOd = 0, dWolne = 0; bool dByl = false; int wOknie = -1;
float lampka = 0, lampkaCel = 0; bool pianie = false; uint32_t pustoOd = 0;
bool teleportTrwa() { return dost >= 0; }
void teleportPetla() {
  uint32_t t = hMs();
  if (dost < 0 && !pierwszy && (int32_t)(t - dWolne) >= 0)
    for (int i = 0; i < 4; i++) if (ma(b.kroki, DOSTAWA_PO[i]) && !(zrob & B_(Z_DOSTAWA + i))) {
      dost = i; dFaza = 0; dOd = t; lampkaCel = 0; graj(D_ODBIOR, T_ODBIOR, 9); break;
    }
  if (dost >= 0) {
    uint32_t dt = t - dOd;
    if (dFaza == 0 && dt >= T_ODBIOR) { dFaza = 1; dOd = t; graj(D_PRZESYL, T_PRZESYL, 9); }
    else if (dFaza == 1 && dt >= T_PRZESYL) { dFaza = 2; dOd = t; graj(D_DOTARLA, T_DOTARLA, 9); beben.jedz(us270(BEBEN[dost + 1]), 350); }
    else if (dFaza == 2 && dt >= T_DOTARLA && beben.wolne()) {
      zrobione(Z_DOSTAWA + dost); wOknie = dost; lampkaCel = 1; dByl = false; pustoOd = 0; pianie = dost == 1;
      dWolne = t + 20000; dOd = t; char s[60]; snprintf(s, sizeof s, "Teleport: %s w oknie wieży", DOSTAWA[dost]); dbZdarzenie(s); dost = -1;
    }
  } else if (wOknie >= 0) {                                     // figurka wyjęta z okna → wieża pieje, lampka gaśnie
    bool jest = hall[H_BEBEN].on; if (jest) { dByl = true; pustoOd = 0; } else if (dByl && !pustoOd) pustoOd = t;
    bool zabrana = dByl && pustoOd && t - pustoOd > 800;
    if (zabrana && pianie) { graj(D_KOGUT, 3500, 5); pianie = false; dbZdarzenie("Kogut wyjęty z wieży"); }
    if (zabrana || t - dOd > 180000) { lampkaCel = 0; wOknie = -1; }
  }
}

// ---------- dzień i noc + totemy ----------
uint32_t cyklOd = 0, czerwOd = 0; bool cyklTrwa = false, slonceOk = false, ksiezycOk = false; int znakKoguta = 0;
int faza(uint32_t t) {                                          // 0 świt, 1 ranek, 2 złoty dzień, 3 ciemność, 4 srebrna noc, 5 ciemność
  float f = (t % CYKL) / (float)CYKL; return f < .15f ? 0 : f < .30f ? 1 : f < .50f ? 2 : f < .60f ? 3 : f < .85f ? 4 : 5;
}
bool wFazie(int f, uint32_t t) { return faza(t) == f || (t > 700 && faza(t - 700) == f); }   // 0,7 s zapasu na opóźnienie czujnika i światła
void totemBlad() { czerwOd = hMs(); cyklOd = czerwOd + 1600; graj(D_BLAD, 1000, 4); }
void totemyPetla() {
  uint32_t t = hMs(); bool krok = otwarty(b.kroki, TOTEMY) && !pierwszy;
  bool gotowe = krok && (zrob & B_(Z_DOSTAWA + 2)) && !teleportTrwa();
  if (gotowe && !cyklTrwa) { cyklTrwa = true; cyklOd = t; slonceOk = ksiezycOk = false; }
  if (!gotowe) cyklTrwa = false;
  for (int p = 0; p < 2; p++) {
    int h = p ? H_KSIEZYC : H_SLONCE; bool& ok = p ? ksiezycOk : slonceOk;
    if (!hallZmiana[h]) continue;
    if (!hall[h].on) { if (!ma(b.kroki, TOTEMY)) ok = false; continue; }
    if (!cyklTrwa) { gong(); continue; }
    int chce = !znakKoguta ? 0 : p ? -znakKoguta : znakKoguta;   // nie nauczone → każdy biegun
    bool czas = (int32_t)(t - cyklOd) >= 0 && wFazie(p ? 4 : 2, t - cyklOd);
    if (czas && (!chce || hall[h].znak == chce)) { ok = true; gong(); } else { ok = false; totemBlad(); }
  }
  if (cyklTrwa && slonceOk && ksiezycOk) zal.zalicz(TOTEMY, "Wieża: Kogut i Sowa na swoich polach");
}

// ---------- segmenty (gwiazdozbiory) ----------
int cyfra[9] = { 7, 3, 9, 1, 6, 2, 8, 4, 5 };                   // numer segmentu na wejściu 0–8 (ściany 0, 2–9) — do nauczenia w „Skrzynce”
uint32_t segStan = 0, segKand = 0, segOd = 0; int segIle = 0; uint32_t segBladOd = 0; bool segBrzeczal = false, segZnane = false;
int naukaNr = 0; uint32_t naukaOd = 0; int naukaCyfra[9];
int ile(uint32_t v) { int n = 0; for (; v; v &= v - 1) n++; return n; }
void cyfryZPamieci() { long v = pamInt("segmenty", 0); if (v > 0) for (int i = 8; i >= 0; i--) { cyfra[i] = v % 10; v /= 10; } }
void segPodniesiony(int bit) {
  if (naukaNr) {
    for (int i = 0; i < 9; i++) if (naukaCyfra[i] && i == bit) return;                      // ten już był
    naukaCyfra[bit] = naukaNr; naukaOd = hMs(); gong();
    if (++naukaNr > 9) { long v = 0; for (int i = 0; i < 9; i++) { cyfra[i] = naukaCyfra[i]; v = v * 10 + cyfra[i]; } pamZapisz("segmenty", v); naukaNr = 0; graj(D_KROK, 1500, 5); raport("{\"t\":\"ok\",\"m\":\"kolejność segmentów zapisana\"}"); }
    return;
  }
  if (!otwarty(b.kroki, TABLICZKI) || pierwszy) return;
  gong(); if (segBladOd) return;
  if (segIle < 5 && cyfra[bit] == KOLEJNOSC[segIle]) { segIle++; return; }
  segBladOd = hMs(); segBrzeczal = false;
}
void segmentyPetla() {
  uint32_t t = hMs(); static uint32_t ost = 0; if (t - ost < 20) return; ost = t;
  long v = hSegmenty(); if (v < 0) return;
  uint32_t s = ~(uint32_t)v & 0x1FF;
  if (s != segKand) { segKand = s; segOd = t; }
  if (naukaNr && t - naukaOd > 120000) { naukaNr = 0; graj(D_BLAD, 1000, 4); raport("{\"t\":\"err\",\"m\":\"nauka segmentów przerwana (2 min ciszy)\"}"); }
  if (t - segOd >= 60 && segKand != segStan) {
    uint32_t w = segKand & ~segStan, d = segStan & ~segKand; bool byloZnane = segZnane; segStan = segKand; segZnane = true;
    if (byloZnane) for (int i = 0; i < 9; i++) if (w & B_(i)) segPodniesiony(i);
    if (d && !naukaNr && segStan && !segBladOd && otwarty(b.kroki, TABLICZKI)) { segBladOd = t; segBrzeczal = false; }   // opuszczony w środku = pomyłka
  } else segZnane = segZnane || t - segOd >= 60;
  if (!segStan) { segIle = 0; segBladOd = 0; }
  if (segBladOd && !segBrzeczal && t - segBladOd >= CISZA) { segBrzeczal = true; graj(D_BLAD, 1000, 4); czerwOd = t; dbZdarzenie("Wieża: segmenty w złej kolejności"); }
  if (segIle == 5 && !segBladOd && ile(segStan) == 5 && otwarty(b.kroki, TABLICZKI)) zal.zalicz(TABLICZKI, "Wieża: segmenty 1 · 2 · 3 · 5 · 8");
}

// ---------- korba ----------
long korbaZero = 0, korbaOst = 0; int korbaBaza = 0, korbaWysl = -1; bool korbaGra = false; uint32_t korbaT = 0, klikT = 0; int korbaKier = 1;
int minuty() { long m = korbaBaza + (hKorba() - korbaZero) * korbaKier * MIN_NA_KLIK; long p = lroundf(m / 5.0f) * 5; return (int)(((p % 720) + 720) % 720); }
void korbaPetla() {
  uint32_t t = hMs(); long k = hKorba();
  bool gra = !pierwszy && otwarty(b.kroki, ZEGARY) && b.zegarGotowy;
  if (gra && !korbaGra) { korbaZero = k; korbaBaza = b.korbka; korbaWysl = b.korbka; }
  korbaGra = gra;
  if (k != korbaOst) {
    if (gra) { hNow('K', (int32_t)((k - korbaOst) * korbaKier)); if (t - klikT >= 120) { klikT = t; graj(D_KLIK, 80, 0); } }
    korbaOst = k;
  }
  if (gra && t - korbaT >= 250) { int m = minuty(); if (m != korbaWysl) { korbaT = t; korbaWysl = m; char s[12]; snprintf(s, sizeof s, "%d", m); dbPut("zegary/korbka", s); } }
}

// ---------- światło ----------
struct Kol { float r, g, b; };
Kol pas[N_PASEK], blat[N_BLAT]; uint32_t klatka = 0, wstalaOd = 0, zaplonOd = 0, sercaOd = 0, trybOd = 0; int sercNr = 0; bool ciemno = false;
Kol mix(Kol a, Kol c, float k) { return { a.r + (c.r - a.r) * k, a.g + (c.g - a.g) * k, a.b + (c.b - a.b) * k }; }
Kol razy(Kol a, float k) { return { a.r * k, a.g * k, a.b * k }; }
float oddech(uint32_t t, uint32_t okres, float min) { return min + (1 - min) * (.5f - .5f * cosf(2 * (float)M_PI * (t % okres) / okres)); }
const Kol CZARNY = { 0, 0, 0 }, ZLOTY = { 1, .55f, .16f }, CIEPLY = { 1, .72f, .38f }, ZIMNY = { .66f, .8f, 1 }, ZIELONY = { 0, 1, .16f }, BURSZTYN = { 1, .38f, .05f };
const uint32_t FIN_CISZA = 5000, FIN_CO = 1050; const int FIN_ILE = 8;
float uderzenie(uint32_t t) {                                   // jedno bicie serca (0–950 ms), jak na telefonach
  float x = t / 950.0f; if (x >= 1) return 0;
  return x < .12f ? x / .12f : x < .24f ? 1 - .55f * (x - .12f) / .12f : x < .36f ? .45f + .4f * (x - .24f) / .12f : .85f * (1 - (x - .36f) / .64f);
}
// zapłon: 3,4 s narasta, potem kilka wolnych przygaśnięć i ciemność (bez stroboskopu)
float zaplonMoc(uint32_t t) {
  if (t < 3400) return t / 3400.0f;
  t -= 3400; const uint16_t T[] = { 0, 220, 520, 700, 1050, 1250, 1700 }; const float M[] = { .15f, .9f, .1f, .8f, .05f, .5f, 0 };
  float m = 1; for (int i = 0; i < 7; i++) if (t >= T[i]) m = M[i]; return m;
}
void swiatlo() {
  uint32_t t = hMs(); if (t - klatka < 33) return; klatka = t;
  Kol p[N_PASEK], c[N_BLAT]; for (auto& x : p) x = CZARNY; for (auto& x : c) x = CZARNY;
  float szyb = .25f; uint32_t k = b.kroki; bool stoi = zrob & B_(Z_WIEZA);
  auto caly = [&](Kol x) { for (auto& y : p) y = x; };
  auto rdzen = [&](Kol x) { for (int i = 0; i < 16; i++) c[i] = x; };
  // pasek na wieży: rzeczy podstawowe wynikają z kroku gry
  if (ma(k, REAKTOR)) { caly(razy(ZLOTY, oddech(t, 6000, .7f))); rdzen(razy(ZLOTY, oddech(t, 6000, .75f))); }
  else if (ma(k, AWARIA)) { float j = oddech(t, 1600, .45f); caly(razy(BURSZTYN, j * .7f)); rdzen(razy(BURSZTYN, j * .18f)); }   // reaktor buczy, rdzeń pusty
  else if (ma(k, ZAPLON)) { }                                    // awaria: ciemno
  else if (cyklTrwa) {
    int32_t dt = t - cyklOd; if (dt >= 0) { const Kol F[6] = { { .8f, .06f, 0 }, { .9f, .3f, 0 }, { 1, .82f, .22f }, CZARNY, ZIMNY, CZARNY }; caly(F[faza(dt)]); } szyb = .15f;
  } else if (ma(k, KOLA)) { float j = oddech(t, 2400, .0f); caly(razy(BURSZTYN, j * .35f)); rdzen(razy(BURSZTYN, j * .1f)); }     // serce maszyny bije
  else if (stoi && !pierwszy) {                                  // jeden piksel jeździ powoli góra–dół (maszyna oddycha)
    float f = (t % 9000) / 9000.0f * 2; if (f > 1) f = 2 - f; float poz = f * (N_PASEK - 1);
    for (int i = 0; i < N_PASEK; i++) { float o = 1 - fabsf(i - poz) / 1.4f; if (o > 0) p[i] = razy(ZLOTY, o * o * .6f); }
  }
  // blat: totemy i czytnik
  if (slonceOk || ma(k, TOTEMY)) if (!ma(k, ZAPLON) || ma(k, REAKTOR)) for (int i = 16; i < 28; i++) c[i] = razy(CIEPLY, .8f);
  if (ksiezycOk || ma(k, TOTEMY)) if (!ma(k, ZAPLON) || ma(k, REAKTOR)) for (int i = 28; i < 40; i++) c[i] = razy(ZIMNY, .8f);
  if (hall[H_CZYTNIK].on) for (int i = 40; i < 52; i++) c[i] = { .1f, .7f, .55f };
  else if (otwarty(k, KOLA)) for (int i = 40; i < 52; i++) c[i] = razy({ .1f, .7f, .55f }, oddech(t, 5000, .05f) * .4f);
  // nakładki: wieża wstała, teleport, pomyłka, zapłon, finał
  if (wstalaOd) {                                                // rośnie od dołu, chwilę świeci, gaśnie od góry
    uint32_t dt = t - wstalaOd; const uint32_t KR = 28 * N_PASEK; szyb = .7f; caly(CZARNY);
    int n = dt < KR ? dt / 28 : dt < KR + 700 ? N_PASEK : N_PASEK - (int)(dt - KR - 700) / 28;
    for (int i = 0; i < n && i < N_PASEK; i++) p[i] = ZLOTY;
    if (dt > 2 * KR + 900) wstalaOd = 0;
  }
  if (dost >= 0) {
    uint32_t dt = t - dOd; caly(CZARNY);
    if (dFaza == 0) caly(razy(ZIELONY, oddech(dt, 1900, 0) * .35f));
    else if (dFaza == 1) { float n = N_PASEK * dt / (float)T_PRZESYL; for (int i = 0; i < N_PASEK; i++) { float o = n - i; p[i] = razy(ZIELONY, o < 0 ? 0 : o > 1 ? 1 : o); } }
    else caly(ZIELONY);
  }
  if (czerwOd) { uint32_t dt = t - czerwOd; if (dt < 1500) { caly({ .9f * oddech(dt, 750, 0), 0, 0 }); szyb = .5f; } else czerwOd = 0; }
  if (zaplonOd) { uint32_t dt = t - zaplonOd; float m = zaplonMoc(dt); caly(razy(BURSZTYN, m)); rdzen(razy(ZLOTY, m)); szyb = .45f; if (dt > 5600) zaplonOd = 0; }
  if (sercaOd) {                                                 // fiolka wyjęta: 5 s ciemności, serce maszyny, potem spokojne złoto
    uint32_t dt = t - sercaOd; for (auto& x : c) x = CZARNY; caly(CZARNY); szyb = .6f;
    if (dt >= FIN_CISZA) {
      int n = (dt - FIN_CISZA) / FIN_CO;
      if (n >= FIN_ILE) sercaOd = 0;
      else { float m = (.35f + .65f * (n + 1) / FIN_ILE) * uderzenie((dt - FIN_CISZA) % FIN_CO); caly(razy(ZLOTY, m)); rdzen(razy(ZLOTY, m)); if (n >= sercNr) { sercNr = n + 1; graj(D_SERCE, 900, 6); } }
    }
  }
  for (int i = 0; i < N_PASEK; i++) { pas[i] = mix(pas[i], p[i], szyb); hLed(0, i, pas[i].r, pas[i].g, pas[i].b); }
  for (int i = 0; i < N_BLAT; i++) { blat[i] = mix(blat[i], c[i], szyb); hLed(1, i, blat[i].r, blat[i].g, blat[i].b); }
  hLedPokaz(0); hLedPokaz(1);
  lampka += (lampkaCel - lampka) * .1f; hLampka(lampka * lampka);
}

// ---------- pozycja startowa i nowa gra ----------
float fiolkaKat(bool wysun) { return us180((pamInt("fiolkaOdw", 0) != 0) != wysun ? FIOLKA_B : FIOLKA_A); }
void pozycjaStartowa() {
  dost = -1; wOknie = -1; lampkaCel = 0; dWolne = hMs();
  beben.jedz(us270(BEBEN[0]), 350); kryptex.jedz(us180(KRYPTEX_Z), 500); niebo.jedz(us180(NIEBO_Z), 500); fiolka.jedz(fiolkaKat(false), 500);
}
void nowaGra() {
  zrob = 0; pamZapisz("zrob", 0); slonceOk = ksiezycOk = cyklTrwa = false; segIle = 0; segBladOd = 0; wstalaOd = zaplonOd = sercaOd = czerwOd = 0;
  zal = Zaliczanie(); pozycjaStartowa(); raport("{\"t\":\"ok\",\"m\":\"nowa gra: pozycja startowa\"}");
}

// ---------- nowy stan z bazy ----------
void baza(const Baza& n) {
  uint32_t nowe = pierwszy ? 0 : n.kroki & ~b.kroki, stare = b.kroki; bool bylaF = b.fiolka, start = pierwszy;
  b = n; pierwszy = false; zal.baza(n.kroki);
  if (!n.kroki && (start ? zrob != 0 : stare != 0)) { nowaGra(); return; }
  // cofnięty krok (panel) → jego nagroda może przyjść jeszcze raz
  for (int i = 0; i < 4; i++) if (!ma(n.kroki, DOSTAWA_PO[i])) cofnij(Z_DOSTAWA + i);
  if (!ma(n.kroki, RYTM)) cofnij(Z_KRYPTEX);
  if (!ma(n.kroki, PLANETY)) cofnij(Z_NIEBO);
  if (!ma(n.kroki, REAKTOR)) cofnij(Z_FIOLKA);
  if (ma(n.kroki, RYTM) && !(zrob & B_(Z_KRYPTEX))) { zrobione(Z_KRYPTEX); kryptex.jedz(us180(KRYPTEX_O), 450); }
  if (ma(n.kroki, PLANETY) && !(zrob & B_(Z_NIEBO))) { zrobione(Z_NIEBO); niebo.jedz(us180(NIEBO_O), 900); }
  if (ma(n.kroki, REAKTOR) && !(zrob & B_(Z_FIOLKA))) { zrobione(Z_FIOLKA); fiolka.jedz(fiolkaKat(true), 250); }
  if (ma(nowe, ZAPLON)) { zaplonOd = hMs(); graj(D_ROZRUCH, 5600, 7); }      // w nagraniu: rozruch, potem awaria
  else if (ma(nowe, AWARIA)) graj(D_REAKTOR, 6000, 7);
  else if (ma(nowe, REAKTOR)) graj(D_REAKTOR, 6000, 7);
  else if (nowe & (B_(LABIRYNT) | B_(TOTEMY) | B_(TABLICZKI) | B_(KOLA) | B_(ZDJECIE) | B_(RYTM) | B_(KRYPTEX))) graj(D_KROK, 1500, 3);
  if (n.fiolka && !bylaF && !start) { sercaOd = hMs(); sercNr = 0; }
}

// ---------- polecenia ze strony „Skrzynka” / USB: "beben 2", "klapka 1"… ----------
bool serwis(const char* co, int a) {
  if (!strcmp(co, "start")) pozycjaStartowa();
  else if (!strcmp(co, "beben") && a >= 0 && a <= 4) { lampkaCel = a ? 1 : 0; wOknie = -1; beben.jedz(us270(BEBEN[a]), 350); }
  else if (!strcmp(co, "klapka")) kryptex.jedz(us180(a ? KRYPTEX_O : KRYPTEX_Z), 500);
  else if (!strcmp(co, "niebo")) niebo.jedz(us180(a ? NIEBO_O : NIEBO_Z), 500);
  else if (!strcmp(co, "fiolka")) fiolka.jedz(fiolkaKat(a), 400);
  else if (!strcmp(co, "fiolkaodw")) pamZapisz("fiolkaOdw", !pamInt("fiolkaOdw", 0));
  else if (!strcmp(co, "zeruj")) {                              // pola puste, antena zdjęta, wieża leży
    int zle = 0;
    for (int i = 0; i < N_HALL; i++) { Hall& h = hall[i]; if (h.mv > 1350 && h.mv < 1950) { h.zero = h.mv; h.on = h.kand = false; pamZapisz(H_KL[i], h.mv); } else zle++; }
    char s[80]; snprintf(s, sizeof s, "{\"t\":\"%s\",\"m\":\"zerowanie: %d z 6 czujników\"}", zle ? "err" : "ok", N_HALL - zle); raport(s); graj(zle ? D_BLAD : D_KROK, 1200, 5);
  }
  else if (!strcmp(co, "kogut")) {                              // Kogut stoi na Słońcu → zapamiętaj jego biegun
    if (hall[H_SLONCE].on) { znakKoguta = hall[H_SLONCE].znak; pamZapisz("kogut", znakKoguta); graj(D_KOGUT, 3500, 5); } else graj(D_BLAD, 1000, 5);
  }
  else if (!strcmp(co, "segmenty")) { naukaNr = 1; naukaOd = hMs(); memset(naukaCyfra, 0, sizeof naukaCyfra); gong(); }
  else if (!strcmp(co, "korbaodw")) { korbaKier = -korbaKier; pamZapisz("korba", korbaKier); }
  else if (!strcmp(co, "dzwiek")) { dzDo = 0; graj(a, 1000, 0); }
  else if (!strcmp(co, "glosnosc")) { pamZapisz("glosnosc", a); hGlosnosc(a); graj(D_GONG, 900, 9); }
  else if (!strcmp(co, "swiatlo")) { wstalaOd = hMs(); }
  else return false;
  return true;
}
int stan(char* s, int n) {
  int k = snprintf(s, n, "\"zrob\":%lu,\"zero\":%s,\"kogut\":%d,\"seg\":%lu,\"nauka\":%d,\"cyfry\":\"%d%d%d%d%d%d%d%d%d\",\"mcp\":%s,\"korba\":%ld,\"beben\":%d,\"hall\":[",
    (unsigned long)zrob, pamInt(H_KL[0], 0) ? "true" : "false", znakKoguta, (unsigned long)segStan, naukaNr, cyfra[0], cyfra[1], cyfra[2], cyfra[3], cyfra[4], cyfra[5], cyfra[6], cyfra[7], cyfra[8],
    hSegmenty() < 0 ? "false" : "true", hKorba(), (int)beben.us);
  for (int i = 0; i < N_HALL; i++) k += snprintf(s + k, n - k, "%s[%d,%d,%d]", i ? "," : "", hall[i].mv, hall[i].mv == BRAK ? 0 : hall[i].mv - hall[i].zero, hall[i].on ? 1 : 0);
  return k + snprintf(s + k, n - k, "]");
}

void start() {
  zrob = pamInt("zrob", 0); znakKoguta = pamInt("kogut", 0); korbaKier = pamInt("korba", 1) < 0 ? -1 : 1; cyfryZPamieci();
  for (int i = 0; i < N_HALL; i++) hall[i].zero = pamInt(H_KL[i], 1650);
  korbaOst = korbaZero = hKorba(); hGlosnosc(pamInt("glosnosc", 20));
}
void petla() {
  hallPetla(); teleportPetla(); totemyPetla(); segmentyPetla(); korbaPetla();
  if (!pierwszy && !(zrob & B_(Z_WIEZA)) && ((hall[H_WIEZA].on && ma(b.kroki, PIERSCIENIE)) || ma(b.kroki, LABIRYNT))) { zrobione(Z_WIEZA); wstalaOd = hMs(); dbPut("box/towerUp", TERAZ); }
  if (!pierwszy && hall[H_WIEZA].on && otwarty(b.kroki, LABIRYNT)) zal.zalicz(LABIRYNT, "Wieża stoi");
  if (!pierwszy && hall[H_ANTENA].on && otwarty(b.kroki, ANTENA)) zal.zalicz(ANTENA, "Antena na szczycie wieży");
  if (hallZmiana[H_CZYTNIK] && !pierwszy) {
    char s[70]; snprintf(s, sizeof s, "{\"on\":%s,\"t\":%s}", hall[H_CZYTNIK].on ? "true" : "false", TERAZ); dbPut("sensors/kapsula", s); if (hall[H_CZYTNIK].on) gong();
  }
  niebo.petla(); beben.petla(); kryptex.petla(); fiolka.petla(); swiatlo();
}
void odebrane(char typ, int32_t v) { if (typ == 'G') { if (v == 2) graj(D_BLAD, 1000, 4); else gong(); } }   // dźwięki schowka gra głośnik wieży
}  // namespace wieza
