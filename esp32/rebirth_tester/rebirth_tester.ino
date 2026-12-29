// REBIRTH — PROGRAM TESTOWY (ESP32-S3) — 2026-12-15, aktualizacja 2026-12-21
// Jeden program do sprawdzania elektroniki wszystkich zagadek PRZED montażem. Steruje nim strona
// Make Rebirth → „Tester zagadek” (docs/tester.html) przez kabel USB (Web Serial, Chrome / Edge na komputerze).
// Strona wybiera test, pokazuje schemat podłączenia i na żywo, czy sygnał dochodzi. Przydział nóżek jest
// na stronie (docs/tester.js) — program tylko wykonuje proste polecenia, więc ten sam wsad służy wieży i schowkowi.
//
// Arduino IDE: płytka „ESP32S3 Dev Module”, pakiet esp32 by Espressif 2.0.x albo 3.x, biblioteka Adafruit NeoPixel.
// Działa przez oba gniazda USB płytki (COM/UART i USB). Monitor portu: 115200, „Nowa linia”, ? = lista poleceń.
//
// Polecenia (jedna linijka; liczby dziesiętne, listy nóżek po przecinku):
//   ?                     lista poleceń            I                     informacja o programie
//   X                     stop: wszystko wyłącz, serwa puść, nic nie czytaj
//   A 1,2,4               czytaj napięcie (mV) na wejściach ADC          A -          koniec
//   D 15,16               czytaj wejścia cyfrowe (podciągnięte do 3,3 V)  D -          koniec
//   SCAN                  szukaj urządzeń I²C (nóżki z polecenia W)
//   W 8,9                 I²C: SDA, SCL (100 kHz)
//   ADS 72                czytaj 4 wejścia ADS1115 (adres dziesiętnie: 72 = 0x48, 73 = 0x49)   ADS 72 -  koniec
//   MCP 32                czytaj 16 wejść MCP23017 z podciąganiem (32 = 0x20)                  MCP 32 -  koniec
//   PCAF 1600             PCA9685: start, częstotliwość PWM (Hz)
//   PCA 0 2048            PCA9685: kanał 0–15, wypełnienie 0–4095
//   S 11 1500             serwo na nóżce 11: impuls w µs (500–2500); S 11 0 = puść
//   SRODEK 10,11,12       serwa na środek (1500 µs = 90° dla SG90, 135° dla bębna 270°) — do zakładania orczyków; trzymają
//                         pozycję, aż X albo S pin 0. Bez strony: wpisz w monitorze portu (115200, „Nowa linia”).
//   L 21 512              PWM 5 kHz na nóżce (dioda): 0–1023
//   O 21 1                wyjście cyfrowe 0 / 1
//   WS 0 13 30            taśma WS2812B nr 0 (lub 1) na nóżce 13, 30 diod
//   WSF 0 255 0 0         cała taśma jednym kolorem      WSP 0 5 0 0 255   jedna dioda
//   WSB 0 60              jasność 0–255 (limit prądu)    WSA 0 1           animacja: 0 stop, 1 piksel, 2 ładowanie,
//                                                                            3 dzień i noc (30 s), 4 tęcza, 5 mruganie (awaria)
//   ENC 15 16             enkoder (KY-040: CLK, DT) — licznik i kierunek   ENC -  koniec
//   DF 17 18              DFPlayer: TX, RX (9600)      DFV 20   głośność 0–30     DFP 1   graj utwór 1    DFS  stop
//   STEP 38,39,40,41      silnik 28BYJ-48 przez ULN2003 (IN1–IN4)
//   STEPM 2048 8          obróć o kroki (półkroki; 4096 = obrót), prędkość ms/krok     STEPT 1   skokowo co 1 s (0 = stop)
//                         STEPT 500 = skok co 500 ms (reaktor pracuje — tryby 2× szybciej); liczby 1–10 = sekundy
//   STEPK 64              tryby za korbą: tyle półkroków na klik enkodera (z ESP-NOW)
//   STEPL 64              to samo na JEDNEJ płytce: silnik idzie za enkoderem podłączonym do tego ESP (najpierw ENC i STEP; −64 = odwrotnie, 0 = stop)
//   STEPZ 1               tryby „zacięte” (po zalogowaniu): szarpnięcia do przodu i do tyłu, drżenie, pauzy; STEPZ 0 = stop
//   STEPR 4253 128 500 2000 5000   rytm mechanizmu (autor 2026-12-29): koła wystukują kod w kółko — cyfra = tyle ruchów po 128 półkroków;
//                         postoje w ms: między ruchami, między cyframi, po całym kodzie; STEPR 0 = stop
//   SLOT 9,10,11,12,13,14,21 1,2,4,5,6,7,8   sloty baterii: nóżki A (plus, PWM) i B (minus, ADC + 10 kΩ do 3,3 V)
//   SLOTF 31 0            światło w slotach z maski (bit 0 = slot 1); druga liczba = tryb (autor 2026-12-23):
//                         0 (albo brak) każda bateria migocze sama jak płomień, 1 = 5 baterii: pulsują razem i gasną do zera,
//                         2 = 6 baterii: pulsują razem, ale nie gasną          SLOT -  koniec
//   NOW 1                 ESP-NOW: 1 = wysyłaj kliki enkodera (wieża), 2 = odbieraj (schowek), 0 = wył.
//   WIFI sieć|hasło · NAZWA wieza · OTAHASLO x · AKTUALIZUJ [adres] · SIEC · RESTART — wgrywanie przez Wi-Fi (opis w zdalnie.h)
// Wynik: co ok. 100 ms linijka JSON {"t":"s", …} z tym, co jest czytane; odpowiedzi {"t":"ok"|"err"|"i2c"|"df"|"now"|…}.

#include <Wire.h>
#include <WiFi.h>
#include <esp_now.h>
#include <Adafruit_NeoPixel.h>

#define WERSJA "2026-12-29b"
#include "zdalnie.h"                 // wgrywanie przez Wi-Fi (OTA, strona, pobieranie z GitHuba)

// ---------- wyjście na oba porty USB ----------
#if ARDUINO_USB_MODE && !ARDUINO_USB_CDC_ON_BOOT
  #define MA_USBSERIAL 1
#else
  #define MA_USBSERIAL 0
#endif
String linia;
void wyslij(const String& s) {
  Serial.println(s);
#if MA_USBSERIAL
  USBSerial.println(s);
#endif
}
void ok(const String& co) { wyslij("{\"t\":\"ok\",\"m\":\"" + co + "\"}"); }
void blad(const String& co) { wyslij("{\"t\":\"err\",\"m\":\"" + co + "\"}"); }

// ---------- nóżki ----------
bool dozwolona(int p) {      // ESP32-S3: bez USB (19, 20), UART0 (43, 44), pamięci (26–37)
  if (p < 0 || p > 48) return false;
  if (p == 19 || p == 20 || p == 43 || p == 44) return false;
  if (p >= 22 && p <= 37) return false;
  return true;
}
int lista(const String& s, int* out, int maks) {
  int n = 0, i = 0;
  while (i < (int)s.length() && n < maks) {
    int j = s.indexOf(',', i); if (j < 0) j = s.length();
    String x = s.substring(i, j); x.trim();
    if (x.length()) out[n++] = x.toInt();
    i = j + 1;
  }
  return n;
}

// ---------- PWM (LEDC): pakiet 3.x — po nóżce, 2.0.x — kanały ----------
int kanalNozki[49];
int wolnyKanal = 0;
bool pwmStart(int pin, int freq, int bity) {
#if ESP_ARDUINO_VERSION_MAJOR >= 3
  if (kanalNozki[pin] >= 0) ledcDetach(pin);
  if (!ledcAttach(pin, freq, bity)) return false;
  kanalNozki[pin] = 1; return true;
#else
  int k = kanalNozki[pin];
  if (k < 0) { if (wolnyKanal >= 8) return false; k = wolnyKanal++; kanalNozki[pin] = k; }
  ledcSetup(k, freq, bity); ledcAttachPin(pin, k); return true;
#endif
}
void pwmPisz(int pin, uint32_t d) {
#if ESP_ARDUINO_VERSION_MAJOR >= 3
  ledcWrite(pin, d);
#else
  if (kanalNozki[pin] >= 0) ledcWrite(kanalNozki[pin], d);
#endif
}
void pwmStop(int pin) {
  if (pin < 0 || pin > 48 || kanalNozki[pin] < 0) return;
#if ESP_ARDUINO_VERSION_MAJOR >= 3
  ledcDetach(pin); kanalNozki[pin] = -1;
#else
  ledcDetachPin(pin);           // kanał zostaje przypisany do nóżki (2.0.x: tylko 8 kanałów)
#endif
  pinMode(pin, INPUT);
}
int trybPwm[49];                // 0 brak, 1 serwo 50 Hz, 2 dioda 5 kHz

// ---------- czytanie ----------
int adcPiny[10]; int nAdc = 0;
int dPiny[10]; int nD = 0;
int sda = 8, scl = 9; bool i2cStart = false;
int adsAdr[4]; int nAds = 0;
int mcpAdr[2]; int nMcp = 0;

void i2c() { if (!i2cStart) { Wire.begin(sda, scl, 100000); i2cStart = true; } }
bool zapisz8(uint8_t adr, uint8_t reg, uint8_t v) { Wire.beginTransmission(adr); Wire.write(reg); Wire.write(v); return Wire.endTransmission() == 0; }
int czytaj8(uint8_t adr, uint8_t reg) {
  Wire.beginTransmission(adr); Wire.write(reg); if (Wire.endTransmission(false) != 0) return -1;
  if (Wire.requestFrom((int)adr, 1) != 1) return -1; return Wire.read();
}
int adsCzytaj(uint8_t adr, int ch) {          // mV, ±4,096 V, pomiar pojedynczy względem GND
  uint16_t cfg = 0x8000 | ((4 + ch) << 12) | (1 << 9) | (1 << 8) | (4 << 5) | 3;
  Wire.beginTransmission(adr); Wire.write(1); Wire.write(cfg >> 8); Wire.write(cfg & 0xFF);
  if (Wire.endTransmission() != 0) return -99999;
  delay(9);
  Wire.beginTransmission(adr); Wire.write(0); if (Wire.endTransmission(false) != 0) return -99999;
  if (Wire.requestFrom((int)adr, 2) != 2) return -99999;
  int16_t raw = (Wire.read() << 8) | Wire.read();
  return raw / 8;                             // 4096 mV / 32768
}
bool mcpStart(uint8_t adr) { return zapisz8(adr, 0x00, 0xFF) && zapisz8(adr, 0x01, 0xFF) && zapisz8(adr, 0x0C, 0xFF) && zapisz8(adr, 0x0D, 0xFF); }
long mcpCzytaj(uint8_t adr) { int a = czytaj8(adr, 0x12), b = czytaj8(adr, 0x13); if (a < 0 || b < 0) return -1; return (b << 8) | a; }

// ---------- PCA9685 ----------
const uint8_t PCA = 0x40; bool pcaOk = false;
bool pcaStart(int hz) {
  i2c();
  int pre = (int)round(25000000.0 / (4096.0 * hz)) - 1; pre = constrain(pre, 3, 255);
  if (!zapisz8(PCA, 0x00, 0x10)) return false;       // uśpij
  zapisz8(PCA, 0xFE, pre); zapisz8(PCA, 0x00, 0x20); delay(1);
  zapisz8(PCA, 0x00, 0xA0); zapisz8(PCA, 0x01, 0x04);  // auto-inkrementacja, wyjścia push-pull
  pcaOk = true; return true;
}
bool pcaPisz(int ch, int d) {
  d = constrain(d, 0, 4095);
  uint16_t on = 0, off = d;
  if (d == 4095) { on = 0x1000; off = 0; } else if (d == 0) { on = 0; off = 0x1000; }
  Wire.beginTransmission(PCA); Wire.write(0x06 + 4 * ch);
  Wire.write(on & 0xFF); Wire.write(on >> 8); Wire.write(off & 0xFF); Wire.write(off >> 8);
  return Wire.endTransmission() == 0;
}

// ---------- WS2812B ----------
Adafruit_NeoPixel ws[2] = { Adafruit_NeoPixel(0, -1, NEO_GRB + NEO_KHZ800), Adafruit_NeoPixel(0, -1, NEO_GRB + NEO_KHZ800) };
int wsPin[2] = { -1, -1 }; int wsAnim[2] = { 0, 0 }; uint32_t wsT0[2];
void wsKlatka(int k) {
  Adafruit_NeoPixel& s = ws[k]; int n = s.numPixels(); if (!n) return;
  uint32_t t = millis() - wsT0[k];
  switch (wsAnim[k]) {
    case 1: { int p = (t / 120) % (2 * n - 2 < 1 ? 1 : 2 * n - 2); if (p >= n) p = 2 * n - 2 - p;  // piksel góra–dół
              s.clear(); s.setPixelColor(p, s.Color(255, 140, 40)); break; }
    case 2: { int m = (t / 80) % (n + 10); s.clear(); for (int i = 0; i < min(m, n); i++) s.setPixelColor(i, s.Color(0, 255, 40)); break; }
    case 3: { float f = (t % 30000) / 30000.0;  // świt → ranek → dzień (Kogut) → ciemność → noc (Sowa) → ciemność
              uint32_t c = 0;
              if (f < 0.15) c = s.Color(255, 30, 0); else if (f < 0.3) c = s.Color(255, 110, 0);
              else if (f < 0.5) c = s.Color(255, 220, 60); else if (f < 0.6) c = 0;
              else if (f < 0.85) c = s.Color(170, 200, 255); else c = 0;
              s.fill(c); break; }
    case 4: for (int i = 0; i < n; i++) s.setPixelColor(i, s.gamma32(s.ColorHSV((t * 30 + i * 65536L / n) & 0xFFFF))); break;
    case 5: s.fill((t / 250) % 2 ? s.Color(255, 0, 0) : 0); break;
    default: return;
  }
  s.show();
}

// ---------- enkoder ----------
volatile long encLicz = 0; volatile int8_t encStan = 0; int encA = -1, encB = -1; long encOst = 0, encWyslane = 0;
const int8_t ENC_TAB[16] = { 0, -1, 1, 0, 1, 0, 0, -1, -1, 0, 0, 1, 0, 1, -1, 0 };
void IRAM_ATTR encIsr() {
  int8_t s = (digitalRead(encA) << 1) | digitalRead(encB);
  encLicz += ENC_TAB[(encStan << 2) | s]; encStan = s;
}
void encStop() { if (encA >= 0) { detachInterrupt(encA); detachInterrupt(encB); } encA = encB = -1; }

// ---------- DFPlayer ----------
bool dfStart = false;
void dfCmd(uint8_t cmd, uint16_t par) {
  uint8_t f[10] = { 0x7E, 0xFF, 0x06, cmd, 0x01, (uint8_t)(par >> 8), (uint8_t)(par & 0xFF), 0, 0, 0xEF };
  int16_t sum = -(f[1] + f[2] + f[3] + f[4] + f[5] + f[6]); f[7] = sum >> 8; f[8] = sum & 0xFF;
  Serial1.write(f, 10);
}

// ---------- silnik krokowy ----------
int stPin[4] = { -1, -1, -1, -1 }; long stDoZrobienia = 0; int stMs = 2; uint32_t stOst = 0; int stFaza = 0;
int stTakt = 0; uint32_t stTaktOst = 0; int stNaKlik = 0; int stLokal = 0;   // stLokal: półkroki na klik własnego enkodera (jedna płytka, autor 2026-12-29)
int stZgrzyt = 0, stZgFaza = 0; uint32_t stZgNast = 0;   // tryby „zacięte” po zalogowaniu (autor 2026-12-21)
const uint8_t PolKroki[8] = { 0b1000, 0b1100, 0b0100, 0b0110, 0b0010, 0b0011, 0b0001, 0b1001 };
char ryKod[12] = ""; int ryRuchu = 128, ryP1 = 500, ryP2 = 2000, ryP3 = 5000, ryC = 0, ryI = 0; bool ryRuch = false; uint32_t ryT = 0;   // rytm mechanizmu (autor 2026-12-29)
void stPisz(int f) { for (int i = 0; i < 4; i++) digitalWrite(stPin[i], (PolKroki[f] >> (3 - i)) & 1); }
void stWylacz() { for (int i = 0; i < 4; i++) if (stPin[i] >= 0) digitalWrite(stPin[i], 0); }

// ---------- sloty baterii ----------
int slA[7], slB[7]; int nSl = 0; uint32_t slMaska = 0; int slMv[7]; uint32_t slOst = 0, slPl[7]; float slJas[7], slCel[7];
int slTryb = 0; uint32_t slTrybOd = 0, slOkr = 0;            // 0 płomień, 1 puls do zera (5 baterii), 2 puls bez gaśnięcia (6)
const uint32_t PULS_MS[3] = { 0, 2400, 1600 };               // okres pulsu; po Gadolinie szybciej
const float PULS_MIN[3] = { 0, 0.0, 0.45 };                  // najniższa jasność (przed korekcją gamma)
float pulsJasnosc(int tryb, uint32_t dt) { return PULS_MIN[tryb] + (1 - PULS_MIN[tryb]) * (0.5f - 0.5f * cosf(2 * PI * (dt % PULS_MS[tryb]) / PULS_MS[tryb])); }

// ---------- ESP-NOW ----------
int nowTryb = 0; uint8_t BROAD[6] = { 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF }; volatile long nowOdebrane = 0; volatile long nowKliki = 0;
#if ESP_ARDUINO_VERSION_MAJOR >= 3
void nowOdbior(const esp_now_recv_info_t*, const uint8_t* d, int n)
#else
void nowOdbior(const uint8_t*, const uint8_t* d, int n)
#endif
{ if (n == 5 && d[0] == 'K') { int32_t v; memcpy(&v, d + 1, 4); nowKliki += v; nowOdebrane++; } }
bool nowStart() {
  WiFi.mode(WIFI_STA); if (!zdMaSiec()) WiFi.disconnect();          // z zapisaną siecią zostaje połączenie (ESP-NOW na jej kanale)
  if (esp_now_init() != ESP_OK) return false;
  esp_now_peer_info_t p = {}; memcpy(p.peer_addr, BROAD, 6); p.channel = 0; p.encrypt = false;
  if (!esp_now_is_peer_exist(BROAD)) esp_now_add_peer(&p);
  esp_now_register_recv_cb(nowOdbior);
  return true;
}

// ---------- stop ----------
void stopWszystko() {
  nAdc = nD = nAds = nMcp = 0;
  for (int p = 0; p <= 48; p++) if (trybPwm[p]) { pwmPisz(p, 0); pwmStop(p); trybPwm[p] = 0; }
  for (int k = 0; k < 2; k++) if (wsPin[k] >= 0) { wsAnim[k] = 0; ws[k].clear(); ws[k].show(); }
  if (pcaOk) for (int c = 0; c < 16; c++) pcaPisz(c, 0);
  encStop();
  if (dfStart) dfCmd(0x16, 0);
  stDoZrobienia = 0; stTakt = 0; stNaKlik = 0; stLokal = 0; stZgrzyt = 0; ryKod[0] = 0; stWylacz();
  for (int i = 0; i < nSl; i++) { pinMode(slA[i], INPUT); pinMode(slB[i], INPUT); }
  nSl = 0; slMaska = 0;
  nowTryb = 0;
}

void pomoc() {
  const char* t[] = { "X stop | A 1,2 ADC mV | D 15,16 wejścia | W 8,9 I2C | SCAN | ADS 72 | MCP 32 | PCAF 1600 | PCA 0 2048",
                      "S pin us (0=puść) | SRODEK 10,11,12 serwa na 1500 us | L pin 0-1023 | O pin 0/1 | WS k pin n | WSF k r g b | WSP k i r g b | WSB k jasn | WSA k anim",
                      "ENC clk dt | DF tx rx | DFV 0-30 | DFP n | DFS | STEP a,b,c,d | STEPM kroki ms | STEPT s lub ms (500 = reaktor) | STEPK n | STEPL n | STEPZ 1 zgrzyt | STEPR kod ruch p1 p2 p3 rytm",
                      "WIFI sieć|hasło | NAZWA wieza | OTAHASLO x | AKTUALIZUJ [adres] | SIEC | RESTART",
                      "SLOT a1..a7 b1..b7 | SLOTF maska tryb | NOW 0/1/2 | I info" };
  for (auto s : t) wyslij(String("{\"t\":\"pomoc\",\"m\":\"") + s + "\"}");
}

// ---------- polecenia ----------
void polecenie(String s) {
  s.trim(); if (!s.length()) return;
  int sp = s.indexOf(' '); String c = sp < 0 ? s : s.substring(0, sp); String r = sp < 0 ? "" : s.substring(sp + 1); r.trim();
  c.toUpperCase();
  int a[8]; int na = 0;
  { String rr = r; rr.replace(' ', ','); na = lista(rr, a, 8); }   // liczby z reszty linijki (spacje lub przecinki)
  if (c == "?") pomoc();
  else if (c == "I") wyslij(String("{\"t\":\"info\",\"wersja\":\"") + WERSJA + "\",\"chip\":\"" + ESP.getChipModel() + "\",\"mac\":\"" + WiFi.macAddress() + "\"}");
  else if (c == "X") { stopWszystko(); ok("stop"); }
  else if (c == "A") {
    if (r == "-") { nAdc = 0; ok("A koniec"); return; }
    int p[10]; int n = lista(r, p, 10); nAdc = 0;
    for (int i = 0; i < n; i++) if (dozwolona(p[i]) && p[i] >= 1 && p[i] <= 20) { pinMode(p[i], INPUT); adcPiny[nAdc++] = p[i]; }
    ok("A " + String(nAdc));
  }
  else if (c == "D") {
    if (r == "-") { nD = 0; ok("D koniec"); return; }
    int p[10]; int n = lista(r, p, 10); nD = 0;
    for (int i = 0; i < n; i++) if (dozwolona(p[i])) { pinMode(p[i], INPUT_PULLUP); dPiny[nD++] = p[i]; }
    ok("D " + String(nD));
  }
  else if (c == "W") { if (na >= 2 && dozwolona(a[0]) && dozwolona(a[1])) { if (i2cStart) Wire.end(); i2cStart = false; sda = a[0]; scl = a[1]; i2c(); ok("I2C"); } else blad("W sda scl"); }
  else if (c == "SCAN") {
    i2c(); String o = "{\"t\":\"i2c\",\"adr\":[";
    bool pierwszy = true;
    for (int ad = 1; ad < 127; ad++) { Wire.beginTransmission(ad); if (Wire.endTransmission() == 0) { o += (pierwszy ? "" : ","); o += ad; pierwszy = false; } }
    wyslij(o + "]}");
  }
  else if (c == "ADS") {
    if (r.endsWith("-")) { nAds = 0; ok("ADS koniec"); return; }
    i2c(); if (na >= 1 && nAds < 4) { bool jest = false; for (int i = 0; i < nAds; i++) jest |= adsAdr[i] == a[0]; if (!jest) adsAdr[nAds++] = a[0]; ok("ADS"); }
  }
  else if (c == "MCP") {
    if (r.endsWith("-")) { nMcp = 0; ok("MCP koniec"); return; }
    i2c(); if (na >= 1 && nMcp < 2) { if (mcpStart(a[0])) { mcpAdr[nMcp++] = a[0]; ok("MCP"); } else blad("MCP nie odpowiada"); }
  }
  else if (c == "PCAF") { if (pcaStart(na ? a[0] : 1600)) ok("PCA"); else blad("PCA9685 nie odpowiada (0x40)"); }
  else if (c == "PCA") { if (!pcaOk && !pcaStart(1600)) { blad("PCA9685 nie odpowiada"); return; } if (na >= 2 && pcaPisz(a[0], a[1])) ok("PCA"); else blad("PCA"); }
  else if (c == "S") {
    if (na < 2 || !dozwolona(a[0])) { blad("S pin us"); return; }
    int p = a[0];
    if (a[1] == 0) { pwmPisz(p, 0); pwmStop(p); trybPwm[p] = 0; ok("serwo puszczone"); return; }
    if (trybPwm[p] != 1) { if (!pwmStart(p, 50, 14)) { blad("brak kanału PWM"); return; } trybPwm[p] = 1; }
    pwmPisz(p, (uint32_t)constrain(a[1], 400, 2600) * 16384UL / 20000UL); ok("serwo");
  }
  else if (c == "SRODEK") {                          // serwa na środek (1500 µs) — do zakładania orczyków
    if (!na) { blad("SRODEK pin,pin"); return; }
    String co = "środek:";
    for (int i = 0; i < na; i++) {
      int p = a[i]; if (!dozwolona(p)) { blad("nóżka " + String(p)); continue; }
      if (trybPwm[p] != 1) { if (!pwmStart(p, 50, 14)) { blad("brak kanału PWM " + String(p)); continue; } trybPwm[p] = 1; }
      pwmPisz(p, 1500UL * 16384UL / 20000UL); co += " " + String(p);
    }
    ok(co);
  }
  else if (c == "L") {
    if (na < 2 || !dozwolona(a[0])) { blad("L pin 0-1023"); return; }
    int p = a[0];
    if (trybPwm[p] != 2) { if (!pwmStart(p, 5000, 10)) { blad("brak kanału PWM"); return; } trybPwm[p] = 2; }
    pwmPisz(p, constrain(a[1], 0, 1023)); ok("PWM");
  }
  else if (c == "O") { if (na >= 2 && dozwolona(a[0])) { if (trybPwm[a[0]]) { pwmStop(a[0]); trybPwm[a[0]] = 0; } pinMode(a[0], OUTPUT); digitalWrite(a[0], a[1] ? 1 : 0); ok("O"); } else blad("O pin 0/1"); }
  else if (c == "WS") {
    if (na < 3 || a[0] < 0 || a[0] > 1 || !dozwolona(a[1])) { blad("WS k pin n"); return; }
    int k = a[0]; Adafruit_NeoPixel& t = ws[k];
    t.updateLength(constrain(a[2], 1, 300)); t.setPin(a[1]); t.begin(); t.setBrightness(60); t.clear(); t.show();
    wsPin[k] = a[1]; wsAnim[k] = 0; ok("WS");
  }
  else if (c == "WSF") { if (na >= 4 && wsPin[a[0] & 1] >= 0) { int k = a[0] & 1; wsAnim[k] = 0; ws[k].fill(ws[k].Color(a[1], a[2], a[3])); ws[k].show(); ok("WSF"); } else blad("najpierw WS"); }
  else if (c == "WSP") { if (na >= 5 && wsPin[a[0] & 1] >= 0) { int k = a[0] & 1; wsAnim[k] = 0; ws[k].setPixelColor(a[1], ws[k].Color(a[2], a[3], a[4])); ws[k].show(); ok("WSP"); } else blad("najpierw WS"); }
  else if (c == "WSB") { if (na >= 2 && wsPin[a[0] & 1] >= 0) { ws[a[0] & 1].setBrightness(constrain(a[1], 0, 255)); ws[a[0] & 1].show(); ok("WSB"); } else blad("najpierw WS"); }
  else if (c == "WSA") { if (na >= 2 && wsPin[a[0] & 1] >= 0) { wsAnim[a[0] & 1] = a[1]; wsT0[a[0] & 1] = millis(); if (!a[1]) { ws[a[0] & 1].clear(); ws[a[0] & 1].show(); } ok("WSA"); } else blad("najpierw WS"); }
  else if (c == "ENC") {
    encStop(); if (r == "-") { ok("ENC koniec"); return; }
    if (na < 2 || !dozwolona(a[0]) || !dozwolona(a[1])) { blad("ENC clk dt"); return; }
    encA = a[0]; encB = a[1]; pinMode(encA, INPUT_PULLUP); pinMode(encB, INPUT_PULLUP);
    encStan = (digitalRead(encA) << 1) | digitalRead(encB); encLicz = 0; encOst = encWyslane = 0;
    attachInterrupt(encA, encIsr, CHANGE); attachInterrupt(encB, encIsr, CHANGE); ok("ENC");
  }
  else if (c == "DF") { if (na >= 2 && dozwolona(a[0]) && dozwolona(a[1])) { Serial1.begin(9600, SERIAL_8N1, a[1], a[0]); dfStart = true; delay(50); dfCmd(0x48, 0); ok("DF"); } else blad("DF tx rx"); }
  else if (c == "DFV") { if (dfStart && na) { dfCmd(0x06, constrain(a[0], 0, 30)); ok("DFV"); } else blad("najpierw DF"); }
  else if (c == "DFP") { if (dfStart && na) { dfCmd(0x03, max(1, a[0])); ok("DFP"); } else blad("najpierw DF"); }
  else if (c == "DFS") { if (dfStart) { dfCmd(0x16, 0); ok("DFS"); } }
  else if (c == "STEP") {
    int p[4]; if (lista(r, p, 4) != 4) { blad("STEP in1,in2,in3,in4"); return; }
    for (int i = 0; i < 4; i++) { if (!dozwolona(p[i])) { blad("zła nóżka"); return; } stPin[i] = p[i]; pinMode(p[i], OUTPUT); digitalWrite(p[i], 0); }
    ok("STEP");
  }
  else if (c == "STEPM") { if (stPin[0] >= 0 && na) { stDoZrobienia += a[0]; if (na > 1) stMs = constrain(a[1], 1, 50); ok("STEPM"); } else blad("najpierw STEP"); }
  else if (c == "STEPZ") { if (stPin[0] >= 0) { ryKod[0] = 0; stZgrzyt = na ? a[0] : 0; stZgFaza = 0; stZgNast = millis(); if (stZgrzyt) stTakt = 0; ok("STEPZ"); } else blad("najpierw STEP"); }
  else if (c == "STEPT") { if (stPin[0] >= 0) { ryKod[0] = 0; stTakt = na ? a[0] : 0; stTaktOst = millis(); ok("STEPT"); } else blad("najpierw STEP"); }
  else if (c == "STEPR") {
    if (stPin[0] < 0) { blad("najpierw STEP"); return; }
    ryKod[0] = 0; stDoZrobienia = 0; stTakt = stNaKlik = stLokal = stZgrzyt = 0; stWylacz();
    if (na && a[0] > 0) {
      if (na > 1) ryRuchu = constrain(a[1], 8, 2048); if (na > 2) ryP1 = constrain(a[2], 50, 5000); if (na > 3) ryP2 = constrain(a[3], 100, 10000); if (na > 4) ryP3 = constrain(a[4], 200, 20000);
      stMs = 2; ryC = ryI = 0; ryRuch = false; ryT = millis() + 1000; snprintf(ryKod, sizeof ryKod, "%d", a[0]);
      for (char* z = ryKod; *z; z++) if (*z == '0') { ryKod[0] = 0; blad("STEPR: cyfry 1-9"); return; }
    }
    ok("STEPR");
  }
  else if (c == "STEPK") { if (stPin[0] >= 0) { ryKod[0] = 0; stNaKlik = na ? a[0] : 0; ok("STEPK"); } else blad("najpierw STEP"); }
  else if (c == "STEPL") {
    if (stPin[0] < 0 || encA < 0) { blad("najpierw ENC i STEP"); return; }
    ryKod[0] = 0; stLokal = na ? a[0] : 0; stMs = 2; stTakt = 0; stZgrzyt = 0; encWyslane = encLicz / 4; if (!stLokal) { stDoZrobienia = 0; stWylacz(); } ok("STEPL");
  }
  else if (c == "SLOT") {
    for (int i = 0; i < nSl; i++) { pinMode(slA[i], INPUT); pinMode(slB[i], INPUT); }
    nSl = 0; slMaska = 0; slTryb = 0; if (r == "-") { ok("SLOT koniec"); return; }
    int sp2 = r.indexOf(' '); if (sp2 < 0) { blad("SLOT a1,.. b1,.."); return; }
    int pa[7], pb[7]; int n1 = lista(r.substring(0, sp2), pa, 7), n2 = lista(r.substring(sp2 + 1), pb, 7);
    if (n1 != n2 || !n1) { blad("SLOT: tyle samo A i B"); return; }
    for (int i = 0; i < n1; i++) { slA[i] = pa[i]; slB[i] = pb[i]; slJas[i] = slCel[i] = 0; slPl[i] = 0; pinMode(slB[i], INPUT); }
    nSl = n1; ok("SLOT " + String(nSl));
  }
  else if (c == "SLOTF") {
    slMaska = na ? a[0] : 0; int tr = na > 1 ? constrain((int)a[1], 0, 2) : 0;
    if (tr != slTryb) { slTryb = tr; slTrybOd = millis(); slOkr = 0; }     // przypomnienie co 2 s tym samym trybem nie przerywa pulsu
    ok("SLOTF");
  }
  else if (c == "NOW") {
    int t = na ? a[0] : 0;
    if (t && !nowStart()) { blad("ESP-NOW nie wystartował"); return; }
    nowTryb = t; ok("NOW " + String(t));
  }
  else if (zdPolecenie(c, r)) {}
  else blad("nie znam: " + c);
}

// ---------- sloty: pomiar i płomień ----------
void slotyPetla() {
  if (!nSl) return;
  uint32_t t = millis();
  // pomiar: A = 0 V, B = ADC (diody gasną na ok. 3 ms). W płomieniu co 200 ms — nie widać. W równym pulsie byłoby widać
  // drżenie, dlatego tam mierzymy raz na okres, w najciemniejszym miejscu (początek okresu).
  bool mierz = t - slOst >= 200;
  if (slTryb) { uint32_t okr = (t - slTrybOd) / PULS_MS[slTryb] + 1; mierz = okr != slOkr; slOkr = okr; }
  if (mierz) {
    slOst = t;
    for (int i = 0; i < nSl; i++) {
      if (trybPwm[slA[i]]) { pwmPisz(slA[i], 0); pwmStop(slA[i]); trybPwm[slA[i]] = 0; }
      pinMode(slA[i], OUTPUT); digitalWrite(slA[i], 0); pinMode(slB[i], INPUT_PULLUP);
    }
    // 2026-12-22: najpierw z wewnętrznym podciąganiem — niepodłączone („pływające”) B idzie wtedy pod 3,3 V i liczy się
    // jako pusty slot (wcześniej czytało przypadkowe 0–1000 mV i udawało baterie). Bateria ściąga B nisko (≤ 2,5 V),
    // więc dopiero wtedy właściwy pomiar bez podciągania (tabela liczona dla samego 10 kΩ).
    delayMicroseconds(300);
    bool pusty[7];
    for (int i = 0; i < nSl; i++) pusty[i] = analogReadMilliVolts(slB[i]) > 2950;
    for (int i = 0; i < nSl; i++) pinMode(slB[i], INPUT);
    delayMicroseconds(800);
    for (int i = 0; i < nSl; i++) {
      if (pusty[i]) { slMv[i] = 3300; continue; }
      long s = 0; for (int k = 0; k < 4; k++) s += analogReadMilliVolts(slB[i]); slMv[i] = s / 4;
    }
    for (int i = 0; i < nSl; i++)                  // świecenie: B = 0 V, A = PWM
      if (slMaska & (1 << i)) { pinMode(slB[i], OUTPUT); digitalWrite(slB[i], 0); if (pwmStart(slA[i], 5000, 10)) trybPwm[slA[i]] = 2; }
  }
  for (int i = 0; i < nSl; i++) if ((slMaska & (1 << i)) && trybPwm[slA[i]] == 2) {
    if (slTryb) { float j = pulsJasnosc(slTryb, t - slTrybOd); slJas[i] = j; pwmPisz(slA[i], (uint32_t)(j * j * 1023)); continue; }
    if (t >= slPl[i]) { slPl[i] = t + random(30, 80); slCel[i] = random(100) < 6 ? 0.25 : random(45, 101) / 100.0; }
    slJas[i] += (slCel[i] - slJas[i]) * 0.25;
    pwmPisz(slA[i], (uint32_t)(slJas[i] * slJas[i] * 1023));
  }
}

void setup() {
  Serial.begin(115200);
#if MA_USBSERIAL
  USBSerial.begin(115200);
#endif
  for (int i = 0; i <= 48; i++) { kanalNozki[i] = -1; trybPwm[i] = 0; }
  analogReadResolution(12);
  delay(300);
  wyslij(String("{\"t\":\"info\",\"wersja\":\"") + WERSJA + "\",\"chip\":\"" + ESP.getChipModel() + "\"}");
  zdSetup();
}

uint32_t ostRaport = 0;
void loop() {
  zdPetla();                                                        // Wi-Fi: wgrywanie przez sieć
  // polecenia z obu portów
  while (Serial.available()) { char z = Serial.read(); if (z == '\n') { polecenie(linia); linia = ""; } else if (z != '\r' && linia.length() < 200) linia += z; }
#if MA_USBSERIAL
  static String linia2;
  while (USBSerial.available()) { char z = USBSerial.read(); if (z == '\n') { polecenie(linia2); linia2 = ""; } else if (z != '\r' && linia2.length() < 200) linia2 += z; }
#endif
  uint32_t t = millis();
  for (int k = 0; k < 2; k++) if (wsAnim[k] && wsPin[k] >= 0) { static uint32_t ost[2]; if (t - ost[k] >= 30) { ost[k] = t; wsKlatka(k); } }
  // silnik: ruch o zadaną liczbę kroków, takt co 1 s, za korbą
  if (stPin[0] >= 0) {
    uint32_t okres = stTakt <= 10 ? (uint32_t)stTakt * 1000UL : (uint32_t)stTakt;    // 1–10 = sekundy, więcej = ms (500 = reaktor)
    if (stTakt && t - stTaktOst >= okres) { stTaktOst = t; stDoZrobienia += 34; }       // skok jak wskazówka sekundowa
    // zgrzyt: szarpnięcie do przodu, cofnięcie, czasem drżenie w miejscu i dłuższa pauza — maszyna „chce ruszyć, ale coś trzyma”
    if (stZgrzyt && !stDoZrobienia && (int32_t)(t - stZgNast) >= 0) {
      if (stZgFaza == 0) { stMs = 2; stDoZrobienia += random(18, 70); stZgFaza = 1; stZgNast = t + random(30, 160); }
      else if (stZgFaza == 1) { stDoZrobienia -= random(10, 55); stZgFaza = random(0, 4) == 0 ? 2 : 3; stZgNast = t + random(20, 120); }
      else if (stZgFaza == 2) { static int ile = 0; stDoZrobienia += (ile & 1) ? -4 : 4; if (++ile >= 6) { ile = 0; stZgFaza = 3; } stZgNast = t + 25; }   // drżenie
      else { stZgFaza = 0; stZgNast = t + random(250, 1600); }
    }
    if (ryKod[0] && !stDoZrobienia) {                                                  // rytm mechanizmu: tak samo jak w programie gry (schowek.h)
      if (ryRuch) { ryRuch = false; ryT = t + ryP1; if (++ryI >= ryKod[ryC] - '0') { ryI = 0; if (!ryKod[++ryC]) ryC = 0; ryT = t + (ryC ? ryP2 : ryP3); } }
      else if ((int32_t)(t - ryT) >= 0) { stDoZrobienia += ryRuchu; ryRuch = true; }
    }
    if (stNaKlik && nowKliki) { noInterrupts(); long k = nowKliki; nowKliki = 0; interrupts(); stDoZrobienia += k * stNaKlik; }
    if (stLokal && encA >= 0) { long k = encLicz / 4; if (k != encWyslane) { stDoZrobienia += (k - encWyslane) * stLokal; encWyslane = k; } }   // korba i silnik na jednej płytce
    if (stDoZrobienia && t - stOst >= (uint32_t)stMs) {
      stOst = t; int kier = stDoZrobienia > 0 ? 1 : -1; stFaza = (stFaza + kier + 8) % 8; stPisz(stFaza); stDoZrobienia -= kier;
      if (!stDoZrobienia) stWylacz();
    }
  }
  slotyPetla();
  // DFPlayer: odpowiedzi
  if (dfStart && Serial1.available() >= 10) {
    uint8_t b[10]; Serial1.readBytes(b, 10); String o = "{\"t\":\"df\",\"h\":\"";
    for (int i = 0; i < 10; i++) { if (b[i] < 16) o += "0"; o += String(b[i], HEX); }
    wyslij(o + "\"}");
  }
  // ESP-NOW: wysyłanie klików enkodera
  if (nowTryb == 1 && encA >= 0) {
    long k = encLicz / 4; if (k != encWyslane) { int32_t d = k - encWyslane; uint8_t m[5] = { 'K' }; memcpy(m + 1, &d, 4); esp_now_send(BROAD, m, 5); encWyslane = k; }
  }
  if (t - ostRaport < 100) return;
  ostRaport = t;
  // raport
  String o = "{\"t\":\"s\",\"ms\":" + String(t);
  if (nAdc) { o += ",\"adc\":{"; for (int i = 0; i < nAdc; i++) { long s = 0; for (int k = 0; k < 8; k++) s += analogReadMilliVolts(adcPiny[i]); o += (i ? ",\"" : "\"") + String(adcPiny[i]) + "\":" + String(s / 8); } o += "}"; }
  if (nD) { o += ",\"d\":{"; for (int i = 0; i < nD; i++) o += (i ? ",\"" : "\"") + String(dPiny[i]) + "\":" + String(digitalRead(dPiny[i])); o += "}"; }
  if (nAds) { o += ",\"ads\":{"; for (int i = 0; i < nAds; i++) { o += (i ? ",\"" : "\"") + String(adsAdr[i]) + "\":["; for (int ch = 0; ch < 4; ch++) o += (ch ? "," : "") + String(adsCzytaj(adsAdr[i], ch)); o += "]"; } o += "}"; }
  if (nMcp) { o += ",\"mcp\":{"; for (int i = 0; i < nMcp; i++) o += (i ? ",\"" : "\"") + String(mcpAdr[i]) + "\":" + String(mcpCzytaj(mcpAdr[i])); o += "}"; }
  if (encA >= 0) { long v = encLicz; o += ",\"enc\":{\"n\":" + String(v) + ",\"k\":" + String(v / 4) + ",\"a\":" + digitalRead(encA) + ",\"b\":" + digitalRead(encB) + "}"; }
  if (nSl) { o += ",\"slot\":["; for (int i = 0; i < nSl; i++) o += (i ? "," : "") + String(slMv[i]); o += "]"; }
  if (stPin[0] >= 0) o += ",\"st\":" + String(stDoZrobienia);
  if (nowTryb == 2) o += ",\"now\":" + String(nowOdebrane);
  wyslij(o + "}");
}
