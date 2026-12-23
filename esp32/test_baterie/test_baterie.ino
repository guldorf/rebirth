// REBIRTH — TEST BATERII Z PIERWIASTKÓW (ESP32-S3) — 2026-12-11
// Symuluje krok „Baterie z pierwiastków” bez reszty gry: rozpoznaje baterie po rezystorze, zapala w nich diodę
// jak płomień i sprawdza kolejność. Na razie na przewodach (bez magnetycznych złączy pogo).
//
// Płytka: ESP32-S3 DevKit (Arduino IDE: „ESP32S3 Dev Module”), pakiet esp32 by Espressif 2.0.x albo 3.x (oba działają).
// Monitor portu szeregowego: 115200, „Nowa linia”. Wpisz ?  — lista komend.
//
// KAŻDE MIEJSCE (slot) = 2 nóżki ESP:
//   A (plus baterii)  — PWM, świecenie diody
//   B (minus baterii) — wejście ADC + rezystor 10 kΩ do 3V3 (osobny na każdy slot)
// W BATERII między + i − (dwa przewody, nic więcej):
//   gałąź świecenia:      + → LED biała 5 mm (anoda, dłuższa nóżka) → katoda → 22 Ω → −   (33 Ω też dobre, 47 Ω ciemniej)
//   gałąź rozpoznawania:  − → Rx (rezystor pierwiastka) → 1N4148 (anoda) → katoda (pasek) → +
// Pomiar:   A = 0 V, B wejście → prąd z 3V3 przez 10 kΩ, Rx i 1N4148 do A; LED zatkana.  U = Ud + (3,3 − Ud)·Rx/(10k + Rx)
// Świecenie: A = PWM, B = 0 V → świeci LED; 1N4148 zatkana, prąd nie idzie przez Rx.
// Odwrotnie wpięta bateria (na przewodach to możliwe; w kostce z magnesami N/S nie) świeci przy pomiarze
// słabo i czyta się ok. 2,4–2,6 V — może udawać SM albo GD. Pilnuj + i −.
//
// Kolejność w grze: od największej masy atomowej: BI → HF → DY → PR → RU na miejscach 1–5, 6 i 7 puste.
// Po „awarii reaktora” (komenda: awaria) dochodzi GD na miejscu 6. SM to zmyłka.

#include <Preferences.h>

// PWM: pakiet esp32 3.x ma ledcAttach/ledcWrite(nóżka), 2.0.x — kanały (ledcSetup/ledcAttachPin/ledcWrite(kanał))
#if ESP_ARDUINO_VERSION_MAJOR >= 3
  #define PWM_START(i, pin) ledcAttach(pin, 5000, 10)
  #define PWM(i, duty) ledcWrite(PIN_A[i], duty)
#else
  #define PWM_START(i, pin) do { ledcSetup(i, 5000, 10); ledcAttachPin(pin, i); } while (0)
  #define PWM(i, duty) ledcWrite(i, duty)
#endif

// ---------------- USTAWIENIA ----------------
const int N = 7;                                     // miejsc na baterie
const int PIN_A[N] = { 9, 10, 11, 12, 13, 14, 21 };  // plus baterii (PWM)
const int PIN_B[N] = { 1, 2, 4, 5, 6, 7, 8 };        // minus baterii (ADC1: GPIO1–10; Wi-Fi/ESP-NOW nie przeszkadza)
#define SLOT_LEDY 0          // 1 = diody WS2812B przy slotach (łańcuch 7 sztuk), wymaga biblioteki Adafruit NeoPixel
const int PIN_SLOT_LED = 17; // DIN pierwszej diody przez 330 Ω
const float UD = 500;        // spadek na 1N4148 przy ok. 0,1–0,25 mA, mV (dokładne wartości: komenda „naucz”)
const float R_DZIELNIK = 10000;
const int TOL = 90;          // mV — dalej niż tyle od najbliższej wartości = „nieznana”
const int PUSTO = 2950;      // mV — powyżej: pusty slot

struct Pierwiastek { const char* sym; const char* nazwa; float r; float mv; };
Pierwiastek P[] = {
  { "RU", "Ruten",     1000,  0 },
  { "PR", "Prazeodym", 3300,  0 },
  { "DY", "Dysproz",   4700,  0 },
  { "HF", "Hafn",      10000, 0 },
  { "BI", "Bizmut",    20000, 0 },   // 2026-12-19: wartości z zestawu autora (600 szt., 1 %): BI 20 k, SM 6,8 k, GD 2,2 k
  { "SM", "Samar",      6800, 0 },   // (wcześniej 15 k / 22 k / 33 k — ich w zestawie nie ma)
  { "GD", "Gadolin",    2200, 0 },
};
const int NP = sizeof(P) / sizeof(P[0]);
const char* CEL1[N] = { "BI", "HF", "DY", "PR", "RU", "", "" };
const char* CEL2[N] = { "BI", "HF", "DY", "PR", "RU", "GD", "" };

#if SLOT_LEDY
#include <Adafruit_NeoPixel.h>
Adafruit_NeoPixel slotLed(N, PIN_SLOT_LED, NEO_GRB + NEO_KHZ800);
#endif

// ---------------- STAN ----------------
Preferences pref;
int stan[N], kandydat[N], licz[N];      // stan: -1 pusto, -2 nieznana, 0..NP-1 pierwiastek
int ostMv[N];
float plom[N], cel[N]; uint32_t nastCel[N];
enum Faza { FAZA1, REAKTOR1, AWARIA, FAZA2, REAKTOR2 } faza = FAZA1;
uint32_t fazaOd = 0, okOd = 0;
bool podglad = false;
int testSlot = -1; uint32_t testOd = 0;

const char* fazaNazwa() {
  switch (faza) {
    case FAZA1: return "krok baterii (5 baterii)";
    case REAKTOR1: return "REAKTOR DZIAŁA";
    case AWARIA: return "AWARIA REAKTORA";
    case FAZA2: return "po awarii (6 baterii, GD na 6.)";
    default: return "REAKTOR ZNÓW BUCZY";
  }
}

// ---------------- POMIAR ----------------
int zmierz(int i) {
  PWM(i, 0);                             // A = 0 V
  pinMode(PIN_B[i], INPUT_PULLUP);       // 2026-12-22: najpierw z wewn. podciąganiem — niepodłączone B idzie pod 3,3 V = pusto
  delayMicroseconds(300);
  if (analogReadMilliVolts(PIN_B[i]) > PUSTO) { pinMode(PIN_B[i], OUTPUT); digitalWrite(PIN_B[i], LOW); return 3300; }
  pinMode(PIN_B[i], INPUT);              // B swobodne — ciągnie je 10 kΩ
  delayMicroseconds(300);
  analogReadMilliVolts(PIN_B[i]);        // pierwszy odczyt po przełączeniu odrzucamy
  uint32_t s = 0;
  for (int k = 0; k < 8; k++) s += analogReadMilliVolts(PIN_B[i]);
  pinMode(PIN_B[i], OUTPUT); digitalWrite(PIN_B[i], LOW);   // z powrotem: B = 0 V, można świecić
  return s / 8;
}

int rozpoznaj(int mv) {
  if (mv > PUSTO) return -1;
  int best = -2, bd = TOL + 1;
  for (int p = 0; p < NP; p++) { int d = abs(mv - (int)P[p].mv); if (d < bd) { bd = d; best = p; } }
  return bd <= TOL ? best : -2;
}

String opis(int i) {
  if (stan[i] == -1) return "--";
  if (stan[i] == -2) return "?" + String(ostMv[i]);
  return P[stan[i]].sym;
}

bool kolejnoscOk(const char** c) {
  for (int i = 0; i < N; i++) {
    if (c[i][0] == 0) { if (stan[i] != -1) return false; }
    else if (stan[i] < 0 || strcmp(P[stan[i]].sym, c[i]) != 0) return false;
  }
  return true;
}

String podpowiedz(const char** c) {
  for (int i = 0; i < N; i++) {
    String jest = opis(i);
    if (c[i][0] == 0 && stan[i] != -1) return "miejsce " + String(i + 1) + " ma być puste (jest " + jest + ")";
    if (c[i][0] != 0 && (stan[i] < 0 || strcmp(P[stan[i]].sym, c[i]) != 0))
      return "miejsce " + String(i + 1) + ": oczekuję " + c[i] + ", jest " + jest;
  }
  return "";
}

void drukujStan() {
  String s = "[" + String(fazaNazwa()) + "]  ";
  for (int i = 0; i < N; i++) s += String(i + 1) + ":" + opis(i) + "  ";
  if (faza == FAZA1 || faza == FAZA2) {
    String p = podpowiedz(faza == FAZA1 ? CEL1 : CEL2);
    s += p.length() ? "| " + p : "| kolejność OK";
  }
  Serial.println(s);
}

// ---------------- ŚWIATŁO ----------------
void ustawJasnosc(int i, float j) {      // j 0..1, korekcja gamma
  j = constrain(j, 0, 1);
  PWM(i, (uint32_t)(powf(j, 2.2f) * 1023));
}

void plomien(int i, uint32_t t) {        // migotanie jak świeca, każda bateria z własnym losowaniem
  if (t >= nastCel[i]) {
    cel[i] = random(100) < 8 ? 0.25f : 0.45f + random(56) / 100.0f;
    nastCel[i] = t + 30 + random(51);
  }
  plom[i] += (cel[i] - plom[i]) * 0.18f;
  ustawJasnosc(i, plom[i]);
}

void kolorSlotu(int i, uint8_t r, uint8_t g, uint8_t b) {
#if SLOT_LEDY
  slotLed.setPixelColor(i, slotLed.Color(r, g, b));
#endif
}

void wbudowana(uint8_t r, uint8_t g, uint8_t b) {
#ifdef RGB_BUILTIN
  static uint32_t ost = 0xFFFFFFFF; uint32_t k = (r << 16) | (g << 8) | b;
  if (k != ost) { neopixelWrite(RGB_BUILTIN, r, g, b); ost = k; }
#endif
}

void swiatla(uint32_t t) {
  uint32_t dt = t - fazaOd;
  for (int i = 0; i < N; i++) {
    bool jest = stan[i] != -1;
    if (testSlot >= 0) {                                         // komenda „test”: po kolei pełna jasność
      ustawJasnosc(i, i == testSlot ? 1.0f : 0); kolorSlotu(i, i == testSlot ? 40 : 0, i == testSlot ? 40 : 0, i == testSlot ? 40 : 0);
      continue;
    }
    switch (faza) {
      case FAZA1: case FAZA2:
        if (jest) plomien(i, t); else ustawJasnosc(i, 0);
        if (jest) kolorSlotu(i, 40, 22, 4); else kolorSlotu(i, 0, 0, 0);   // przyłożona (każda) = ciepłe światło
        break;
      case REAKTOR1: case REAKTOR2: {                            // autor 2026-12-23: 5 baterii pulsuje razem i gaśnie do zera, 6 pulsuje, ale nie gaśnie
        const float okres = faza == REAKTOR1 ? 2400 : 1600, mn = faza == REAKTOR1 ? 0.0f : 0.45f;
        float f = mn + (1 - mn) * (0.5f - 0.5f * cosf(2 * PI * fmodf(dt, okres) / okres));
        if (jest) ustawJasnosc(i, f); else ustawJasnosc(i, 0);
        kolorSlotu(i, 0, (uint8_t)(10 + 40 * f), (uint8_t)(30 + 30 * f));
        break; }
      case AWARIA: {                                             // mruga coraz wolniej i gaśnie
        float j = dt < 3000 ? (((dt / (60 + dt / 30)) % 2) ? 1.0f : 0.1f) * (1 - dt / 3500.0f) : 0;
        if (jest) ustawJasnosc(i, j); else ustawJasnosc(i, 0);
        kolorSlotu(i, (uint8_t)(60 * j), 0, 0);
        break; }
    }
  }
#if SLOT_LEDY
  slotLed.show();
#endif
  if (faza == REAKTOR1 || faza == REAKTOR2) wbudowana(0, 30, 10);
  else if (faza == AWARIA) wbudowana((dt / 150) % 2 ? 40 : 0, 0, 0);
  else wbudowana(8, 5, 0);
}

// ---------------- GRA (symulacja) ----------------
void zmienFaze(Faza f) { faza = f; fazaOd = millis(); okOd = 0; Serial.printf("\n>>> %s\n", fazaNazwa()); drukujStan(); }

void logikaGry(uint32_t t) {
  if (faza == FAZA1 || faza == FAZA2) {
    bool ok = kolejnoscOk(faza == FAZA1 ? CEL1 : CEL2);
    if (!ok) okOd = 0;
    else if (!okOd) okOd = t;
    else if (t - okOd > 1000) zmienFaze(faza == FAZA1 ? REAKTOR1 : REAKTOR2);   // stoi dobrze 1 s
  } else if (faza == REAKTOR1 || faza == REAKTOR2) {
    if (!kolejnoscOk(faza == REAKTOR1 ? CEL1 : CEL2)) {
      Serial.println("(bateria ruszona — wracam do sprawdzania kolejności)");
      zmienFaze(faza == REAKTOR1 ? FAZA1 : FAZA2);
    }
  } else if (faza == AWARIA && t - fazaOd > 4000) {
    Serial.println("Transmisja: ostatni pierwiastek ma liczbę atomową 64 → wepnij GD na miejsce 6.");
    zmienFaze(FAZA2);
  }
}

// ---------------- KOMENDY ----------------
void zapiszWzorce() { for (int p = 0; p < NP; p++) pref.putFloat(P[p].sym, P[p].mv); }

void drukujTabele() {
  Serial.println("Pierwiastek  Rx       wzorzec mV   (wzór: Ud + (3300-Ud)*Rx/(10k+Rx), Ud = 500)");
  for (int p = 0; p < NP; p++)
    Serial.printf("  %-2s %-10s %5.1f k  %6.0f   (wzór %4.0f)\n", P[p].sym, P[p].nazwa, P[p].r / 1000, P[p].mv,
                  UD + (3300 - UD) * P[p].r / (R_DZIELNIK + P[p].r));
}

void pomoc() {
  Serial.println(F(
    "\nKomendy:\n"
    "  ?            ta lista\n"
    "  stan         miejsca i kolejność\n"
    "  pomiar       włącz/wyłącz podgląd napięć co 0,5 s\n"
    "  tabela       wzorce napięć pierwiastków\n"
    "  naucz SYM    zapamiętaj napięcie baterii SYM (np. naucz RU) — w ESP wpięta TYLKO ta jedna bateria\n"
    "  naucz SYM n  to samo z miejsca n (1–7)\n"
    "  wzor         wróć do wartości z wzoru (kasuje nauczone)\n"
    "  test         zapal po kolei diody w miejscach 1–7 (sprawdzenie LED i przewodów)\n"
    "  awaria       symuluj awarię reaktora (potem GD na miejsce 6)\n"
    "  reset        od początku (krok baterii)\n"));
}

void komenda(String k) {
  k.trim(); if (!k.length()) return;
  String ku = k; ku.toUpperCase();
  if (k == "?" || k == "pomoc") pomoc();
  else if (k == "stan") drukujStan();
  else if (k == "pomiar") { podglad = !podglad; Serial.println(podglad ? "podgląd napięć: wł." : "podgląd napięć: wył."); }
  else if (k == "tabela") drukujTabele();
  else if (k == "test") { testSlot = 0; testOd = millis(); Serial.println("test diod: miejsca 1–7 po 1 s (świeci tylko wpięta bateria)"); Serial.println("  świeci miejsce 1"); }
  else if (k == "awaria") zmienFaze(AWARIA);
  else if (k == "reset") zmienFaze(FAZA1);
  else if (k == "wzor") {
    for (int p = 0; p < NP; p++) P[p].mv = UD + (3300 - UD) * P[p].r / (R_DZIELNIK + P[p].r);
    pref.clear(); Serial.println("wzorce z wzoru"); drukujTabele();
  } else if (ku.startsWith("NAUCZ ")) {
    int sp = ku.indexOf(' ', 6);
    String sym = sp > 0 ? ku.substring(6, sp) : ku.substring(6);
    int slot = sp > 0 ? ku.substring(sp + 1).toInt() - 1 : -1;
    int p = -1; for (int q = 0; q < NP; q++) if (sym == P[q].sym) p = q;
    if (p < 0) { Serial.println("nie znam symbolu " + sym); return; }
    if (slot < 0) {                                   // jedyne zajęte miejsce
      int ile = 0; for (int i = 0; i < N; i++) if (ostMv[i] <= PUSTO) { ile++; slot = i; }
      if (ile != 1) { Serial.printf("wepnij dokładnie jedną baterię (zajętych: %d) albo podaj miejsce: naucz %s 3\n", ile, P[p].sym); return; }
    }
    if (slot < 0 || slot >= N || ostMv[slot] > PUSTO) { Serial.println("na tym miejscu nic nie ma"); return; }
    uint32_t s = 0; for (int k2 = 0; k2 < 16; k2++) { s += zmierz(slot); delay(5); }
    P[p].mv = s / 16.0f; zapiszWzorce();
    Serial.printf("%s = %.0f mV (miejsce %d) — zapisane\n", P[p].sym, P[p].mv, slot + 1);
    for (int q = 0; q < NP; q++) if (q != p && fabsf(P[q].mv - P[p].mv) < 2 * TOL)
      Serial.printf("  UWAGA: blisko %s (%.0f mV) — mogą się mylić\n", P[q].sym, P[q].mv);
  } else Serial.println("nie rozumiem: " + k + "  (? = pomoc)");
}

// ---------------- SETUP / LOOP ----------------
void setup() {
  Serial.begin(115200);
  delay(300);
  analogReadResolution(12);
  for (int i = 0; i < N; i++) {
    PWM_START(i, PIN_A[i]);
    PWM(i, 0);
    pinMode(PIN_B[i], OUTPUT); digitalWrite(PIN_B[i], LOW);
    stan[i] = kandydat[i] = -1; licz[i] = 0; plom[i] = cel[i] = 0; nastCel[i] = 0; ostMv[i] = 3300;
  }
#if SLOT_LEDY
  slotLed.begin(); slotLed.setBrightness(80); slotLed.show();
#endif
  pref.begin("baterie", false);
  for (int p = 0; p < NP; p++) P[p].mv = pref.getFloat(P[p].sym, UD + (3300 - UD) * P[p].r / (R_DZIELNIK + P[p].r));
  randomSeed(esp_random());
  Serial.println(F("\n=== REBIRTH — test baterii z pierwiastków ==="));
  Serial.println(F("Cel: BI HF DY PR RU na miejscach 1–5 (6 i 7 puste). Po komendzie „awaria”: GD na 6."));
  drukujTabele(); pomoc();
  fazaOd = millis(); drukujStan();
}

void loop() {
  static uint32_t tPom = 0, tSw = 0, tPod = 0; static int slotPom = 0;
  static String bufor;
  uint32_t t = millis();

  while (Serial.available()) {
    char c = Serial.read();
    if (c == '\n' || c == '\r') { komenda(bufor); bufor = ""; } else bufor += c;
  }

  if (t - tPom >= 200 / N) {             // jeden slot co ok. 28 ms → każdy co ok. 200 ms; dioda gaśnie na ok. 1 ms
    tPom = t;
    int i = slotPom; slotPom = (slotPom + 1) % N;
    int mv = zmierz(i); ostMv[i] = mv;
    int r = rozpoznaj(mv);
    if (r == kandydat[i]) { if (licz[i] < 3) licz[i]++; } else { kandydat[i] = r; licz[i] = 1; }
    if (licz[i] >= 3 && stan[i] != r) {  // 3 takie same odczyty z rzędu = zmiana
      stan[i] = r;
      Serial.printf("miejsce %d: %s (%d mV)\n", i + 1, opis(i).c_str(), mv);
      drukujStan();
    }
  }

  if (testSlot >= 0 && t - testOd > 1000) {
    testOd = t;
    if (++testSlot >= N) { testSlot = -1; Serial.println("test diod: koniec"); }
    else Serial.printf("  świeci miejsce %d\n", testSlot + 1);
  }

  if (t - tSw >= 5) { tSw = t; swiatla(t); }
  logikaGry(t);

  if (podglad && t - tPod >= 500) {
    tPod = t; String s = "mV:";
    for (int i = 0; i < N; i++) s += " " + String(i + 1) + "=" + String(ostMv[i]);
    Serial.println(s);
  }
}
