// REBIRTH — PROGRAM GRY (finalny), ESP32-S3 — 2026-12-24. Program TESTOWY to osobny folder: esp32/rebirth_tester.
// Ten sam plik na obie płytki; rolę wybiera nazwa zapisana w pamięci: polecenie NAZWA wieza albo NAZWA schowek.
//   gra.h      kroki gry i wspólne części        wieza.h    logika wieży        schowek.h  logika schowka z trybami
//   siec.h     baza gry (Firebase)               zdalnie.h  sieć Wi-Fi i wgrywanie bez kabla
//   ten plik   nóżki i sprzęt — przydział jak w docs/tester.js (PINY); zmiana tam = zmiana tutaj
// Symulacja całej gry na komputerze: esp32/symulacja. Dźwięki na kartę microSD: rekwizyty/generuj_dzwieki.py.
//
// Arduino IDE: „ESP32S3 Dev Module”, pakiet esp32 2.0.x albo 3.x, biblioteka Adafruit NeoPixel. Albo strona testera (USB).
// Polecenia w monitorze portu (115200, „Nowa linia”):
//   NAZWA wieza | NAZWA schowek   rola płytki (potem RESTART)
//   WIFI sieć|hasło               sieć Chronos_Ekspres (hasło zostaje tylko w pamięci ESP)     SIEC   stan sieci
//   GRA rebirth                   której gry słucha (np. GRA proba do prób)
//   STAN                          co widzą czujniki          SERWIS beben 2   polecenie jak ze strony „Skrzynka” (docs/skrzynka.html)
//   AKTUALIZUJ, RESTART, I
#include <Wire.h>
#include <WiFi.h>
#include <esp_now.h>
#include <Adafruit_NeoPixel.h>

#define WERSJA "gra 2026-12-24"
#if ARDUINO_USB_MODE && !ARDUINO_USB_CDC_ON_BOOT
  #define MA_USBSERIAL 1
#else
  #define MA_USBSERIAL 0
#endif
#include "zdalnie.h"
#include "gra.h"
#include "wieza.h"
#include "schowek.h"
#include "siec.h"

// ---------- nóżki (docs/tester.js → PINY) ----------
namespace W { const int HALL[3] = { 1, 2, 4 }, SDA_ = 8, SCL_ = 9, NIEBO = 10, BEBEN = 11, KRYPTEX = 12, FIOLKA = 7, PASEK = 13, BLAT = 14, ENC_A = 15, ENC_B = 16, DF_TX = 17, DF_RX = 18, LAMPKA = 21; }
namespace S { const int A[7] = { 9, 10, 11, 12, 13, 14, 21 }, B[7] = { 1, 2, 4, 5, 6, 7, 8 }, SZUFLADKA = 18, KROKI[4] = { 38, 39, 40, 41 }; }
const uint8_t MCP = 0x20, ADS = 0x49;
const int JASNOSC = 70;                          // 0–255: ogranicza prąd diod (cały pasek i blat najwyżej ok. 1 A)
enum { NIKT, WIEZA, SCHOWEK } rola = NIKT;

void wyslij(const String& s) {
  Serial.println(s);
#if MA_USBSERIAL
  USBSerial.println(s);
#endif
}
void raport(const char* t) { wyslij(t); }
uint32_t hMs() { return millis(); }
int hLos(int a, int b) { return random(a, b); }

// ---------- PWM: stałe kanały (w pakiecie 2.0.x sąsiednie kanały mają wspólną częstotliwość) ----------
void pwmStart(int pin, int kanal, int freq, int bity) {
#if ESP_ARDUINO_VERSION_MAJOR >= 3
  ledcAttachChannel(pin, freq, bity, kanal);
#else
  ledcSetup(kanal, freq, bity); ledcAttachPin(pin, kanal);
#endif
}
void pwmPisz(int pin, int kanal, uint32_t d) {
#if ESP_ARDUINO_VERSION_MAJOR >= 3
  ledcWrite(pin, d);
#else
  ledcWrite(kanal, d);
#endif
}
void pwmStop(int pin) {
#if ESP_ARDUINO_VERSION_MAJOR >= 3
  ledcDetach(pin);
#else
  ledcDetachPin(pin);
#endif
  pinMode(pin, OUTPUT); digitalWrite(pin, 0);
}

// ---------- serwa ----------
int serPin[4], serKan[4]; bool serOn[4]; bool slotyPauza = false;
void slotyZgas();
void hSerwo(int nr, int us) {
  int p = serPin[nr], k = serKan[nr];
  if (!us) { if (serOn[nr]) { pwmPisz(p, k, 0); pwmStop(p); serOn[nr] = false; } if (rola == SCHOWEK) slotyPauza = false; return; }
  if (!serOn[nr]) { if (rola == SCHOWEK) { slotyPauza = true; slotyZgas(); } pwmStart(p, k, 50, 14); serOn[nr] = true; }   // schowek: 8. kanał dzieli zegar z 7. slotem
  pwmPisz(p, k, (uint32_t)constrain(us, 400, 2600) * 16384UL / 20000UL);
}

// ---------- WIEŻA: diody, lampka, dźwięk ----------
Adafruit_NeoPixel tasma[2] = { Adafruit_NeoPixel(wieza::N_PASEK, W::PASEK, NEO_GRB + NEO_KHZ800), Adafruit_NeoPixel(wieza::N_BLAT, W::BLAT, NEO_GRB + NEO_KHZ800) };
void hLed(int t, int i, float r, float g, float b) { if (rola != WIEZA) return; auto z = [](float x) { x = constrain(x, 0.0f, 1.0f); return (uint8_t)lroundf(powf(x, 1.6f) * 255); }; tasma[t].setPixelColor(i, z(r), z(g), z(b)); }
void hLedPokaz(int t) { if (rola == WIEZA) tasma[t].show(); }
void hLampka(float j) { if (rola == WIEZA) pwmPisz(W::LAMPKA, 0, (uint32_t)(constrain(j, 0.0f, 1.0f) * 1023)); }
void dfCmd(uint8_t cmd, uint16_t par) {
  uint8_t f[10] = { 0x7E, 0xFF, 0x06, cmd, 0x00, (uint8_t)(par >> 8), (uint8_t)(par & 0xFF), 0, 0, 0xEF };
  int16_t sum = -(f[1] + f[2] + f[3] + f[4] + f[5] + f[6]); f[7] = sum >> 8; f[8] = sum & 0xFF; Serial1.write(f, 10);
}
void hDzwiek(int nr) { if (rola == WIEZA) dfCmd(0x12, nr); }        // 0x12 = folder „mp3”, numer z nazwy pliku (kolejność kopiowania nie ma znaczenia)
int dfGlos = -1; uint32_t dfKiedy = 0;                              // głośność wysyłana, gdy moduł wstanie (ok. 2 s po włączeniu)
void hGlosnosc(int v) { dfGlos = constrain(v, 0, 30); dfKiedy = millis() < 2500 ? 2500 : millis(); }

// ---------- WIEŻA: czujniki ----------
bool zapisz8(uint8_t adr, uint8_t reg, uint8_t v) { Wire.beginTransmission(adr); Wire.write(reg); Wire.write(v); return Wire.endTransmission() == 0; }
int czytaj8(uint8_t adr, uint8_t reg) { Wire.beginTransmission(adr); Wire.write(reg); if (Wire.endTransmission(false) != 0) return -1; if (Wire.requestFrom((int)adr, 1) != 1) return -1; return Wire.read(); }
int adsMv[3] = { BRAK, BRAK, BRAK }, adsKan = -1; uint32_t adsT = 0; long mcpStan = -1; uint32_t mcpT = 0; bool mcpOk = false;
bool adsStart(int ch) { uint16_t c = 0x8000 | ((4 + ch) << 12) | (1 << 9) | (1 << 8) | (4 << 5) | 3; Wire.beginTransmission(ADS); Wire.write(1); Wire.write(c >> 8); Wire.write(c & 0xFF); return Wire.endTransmission() == 0; }
void i2cPetla() {                                                   // bez czekania: pomiar startuje w jednym obiegu, wynik po 10 ms
  uint32_t t = millis();
  if (t - adsT >= (adsKan < 0 ? 500u : 11u)) {
    adsT = t; int nast = (adsKan + 1) % 3;
    if (adsKan >= 0) {
      Wire.beginTransmission(ADS); Wire.write(0); bool ok = Wire.endTransmission(false) == 0 && Wire.requestFrom((int)ADS, 2) == 2;
      if (ok) { int16_t r = Wire.read() << 8; r |= Wire.read(); adsMv[adsKan] = r / 8; } else { for (int& m : adsMv) m = BRAK; }
    }
    adsKan = adsStart(nast) ? nast : -1; if (adsKan < 0) for (int& m : adsMv) m = BRAK;
  }
  if (t - mcpT >= (mcpOk ? 20u : 500u)) {
    mcpT = t; if (!mcpOk) mcpOk = zapisz8(MCP, 0, 0xFF) && zapisz8(MCP, 1, 0xFF) && zapisz8(MCP, 0x0C, 0xFF) && zapisz8(MCP, 0x0D, 0xFF);
    int a = mcpOk ? czytaj8(MCP, 0x12) : -1, b = mcpOk ? czytaj8(MCP, 0x13) : -1; if (a < 0 || b < 0) { mcpOk = false; mcpStan = -1; } else mcpStan = (b << 8) | a;
  }
}
int hHall(int n) { if (n >= 3) return adsMv[n - 3]; long s = 0; for (int i = 0; i < 8; i++) s += analogReadMilliVolts(W::HALL[n]); return s / 8; }
long hSegmenty() { return mcpStan; }
volatile long encLicz = 0; volatile int8_t encStan = 0;
const int8_t DRAM_ATTR ENC_TAB[16] = { 0, -1, 1, 0, 1, 0, 0, -1, -1, 0, 0, 1, 0, 1, -1, 0 };
void IRAM_ATTR encIsr() { int8_t s = (digitalRead(W::ENC_A) << 1) | digitalRead(W::ENC_B); encLicz += ENC_TAB[(encStan << 2) | s]; encStan = s; }
long hKorba() { return encLicz / 4; }

// ---------- SCHOWEK: sloty ----------
int slMv[7] = { 3300, 3300, 3300, 3300, 3300, 3300, 3300 }; bool slNowy = false, slOn[7]; float slJ[7];
void slotyZgas() { for (int i = 0; i < 7; i++) { if (slOn[i]) { pwmPisz(S::A[i], i, 0); pwmStop(S::A[i]); slOn[i] = false; } pinMode(S::B[i], INPUT); } }
void hSlotSwiec(int i, float j) { if (rola == SCHOWEK) slJ[i] = j; }
void hSlotMv(int* m) { memcpy(m, slMv, sizeof slMv); }
bool hSlotNowy() { bool n = slNowy; slNowy = false; return n; }
void slotySprzet() {
  if (!slotyPauza && schowek::czasMierzyc()) {                      // A = 0 V, czyta się B; pusty slot sprawdza wewnętrzne podciąganie (jak w testerze)
    slotyZgas(); for (int i = 0; i < 7; i++) { pinMode(S::A[i], OUTPUT); digitalWrite(S::A[i], 0); pinMode(S::B[i], INPUT_PULLUP); }
    delayMicroseconds(300); bool pusty[7]; for (int i = 0; i < 7; i++) pusty[i] = analogReadMilliVolts(S::B[i]) > 2950;
    for (int i = 0; i < 7; i++) pinMode(S::B[i], INPUT);
    delayMicroseconds(800); for (int i = 0; i < 7; i++) { if (pusty[i]) { slMv[i] = 3300; continue; } long s = 0; for (int k = 0; k < 4; k++) s += analogReadMilliVolts(S::B[i]); slMv[i] = s / 4; }
    slNowy = true;
  }
  if (slotyPauza) return;
  for (int i = 0; i < 7; i++) {
    if (slJ[i] > 0 && !slOn[i]) { pinMode(S::B[i], OUTPUT); digitalWrite(S::B[i], 0); pwmStart(S::A[i], i, 5000, 10); slOn[i] = true; }
    if (slOn[i]) pwmPisz(S::A[i], i, (uint32_t)(constrain(slJ[i], 0.0f, 1.0f) * 1023));
  }
}

// ---------- SCHOWEK: silnik trybów 28BYJ-48 ----------
long stIle = 0; int stMs = 2, stFaza = 0; uint32_t stOst = 0;
const uint8_t POLKROKI[8] = { 0b1000, 0b1100, 0b0100, 0b0110, 0b0010, 0b0011, 0b0001, 0b1001 };
void hKroki(long n, int ms) { stIle += n; stMs = ms; }
bool hSilnikStoi() { return !stIle; }
void silnikPetla() {
  uint32_t t = millis(); if (!stIle || t - stOst < (uint32_t)stMs) return; stOst = t;
  int k = stIle > 0 ? 1 : -1; stFaza = (stFaza + k + 8) % 8; stIle -= k;
  for (int i = 0; i < 4; i++) digitalWrite(S::KROKI[i], stIle ? (POLKROKI[stFaza] >> (3 - i)) & 1 : 0);   // po ruchu bez prądu — silnik się nie grzeje
}

// ---------- pamięć i baza ----------
Preferences pam;                                                    // osobna przestrzeń „gra”; sieć i nazwa zostają w „rebirth” (wspólne z testerem)
long pamInt(const char* k, long d) { return pam.getLong(k, d); }
void pamZapisz(const char* k, long v) { if (pam.getLong(k, -987654321) != v) pam.putLong(k, v); }
void dbPut(const char* sc, const char* js) { doKolejki(sc, js, 'P'); }
void dbZdarzenie(const char* t) { char s[200]; snprintf(s, sizeof s, "{\"t\":%s,\"who\":\"%s\",\"text\":\"%s\"}", TERAZ, rola == WIEZA ? "Wieża" : "Schowek", t); doKolejki("events", s, 'O'); }

// ---------- ESP-NOW ----------
const uint8_t WSZYSCY[6] = { 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF }; volatile long nowK = 0; volatile int nowG = 0; bool nowOk = false;
#if ESP_ARDUINO_VERSION_MAJOR >= 3
void nowOdbior(const esp_now_recv_info_t*, const uint8_t* d, int n)
#else
void nowOdbior(const uint8_t*, const uint8_t* d, int n)
#endif
{ if (n != 5) return; int32_t v; memcpy(&v, d + 1, 4); if (d[0] == 'K') nowK += v; else if (d[0] == 'G') nowG = v; }
void nowStart() {
  if (esp_now_init() != ESP_OK) return;
  esp_now_peer_info_t p = {}; memcpy(p.peer_addr, WSZYSCY, 6); esp_now_add_peer(&p); esp_now_register_recv_cb(nowOdbior); nowOk = true;
}
void hNow(char typ, int32_t v) { if (!nowOk) return; uint8_t m[5] = { (uint8_t)typ }; memcpy(m + 1, &v, 4); esp_now_send(WSZYSCY, m, 5); }

// ---------- serwis, stan, polecenia ----------
void stopWszystko() {                                               // przed wgrywaniem nowego programu
  sieStop = true; for (int i = 0; i < 200 && !sieStoi; i++) delay(50);
  if (rola == WIEZA) for (auto& t : tasma) { t.clear(); t.show(); }
  if (rola == SCHOWEK) slotyZgas();
}
bool serwis(const char* linia) {                                    // "beben 2"
  char co[24] = ""; int a = 0; sscanf(linia, "%23s %d", co, &a);
  bool ok = rola == WIEZA ? wieza::serwis(co, a) : rola == SCHOWEK ? schowek::serwis(co, a) : false;
  wyslij(String("{\"t\":\"") + (ok ? "ok" : "err") + "\",\"m\":\"serwis " + linia + "\"}"); return ok;
}
uint32_t stronaDo = 0;
void stanJson(char* s, int n) {
  int k = snprintf(s, n, "{\"t\":%s,\"wersja\":\"%s\",\"gra\":\"%s\",\"ip\":\"%s\",\"rssi\":%d,\"czas\":%lu,", TERAZ, WERSJA, sieGra, WiFi.localIP().toString().c_str(), WiFi.RSSI(), (unsigned long)(millis() / 1000));
  k += rola == WIEZA ? wieza::stan(s + k, n - k) : schowek::stan(s + k, n - k); snprintf(s + k, n - k, "}");
}
void polecenie(String s) {
  s.trim(); if (!s.length()) return; int sp = s.indexOf(' '); String c = sp < 0 ? s : s.substring(0, sp), r = sp < 0 ? "" : s.substring(sp + 1); r.trim(); c.toUpperCase();
  if (c == "I" || c == "?") wyslij(String("{\"t\":\"info\",\"program\":\"gra\",\"wersja\":\"") + WERSJA + "\",\"chip\":\"" + ESP.getChipModel() + "\",\"rola\":\"" + sieRola + "\",\"gra\":\"" + sieGra + "\"}");
  else if (c == "STAN") { if (rola == NIKT) wyslij("{\"t\":\"err\",\"m\":\"najpierw NAZWA wieza albo NAZWA schowek\"}"); else { static char b[700]; stanJson(b, sizeof b); String o = b; o.replace(TERAZ, "\"stan\""); wyslij(o); } }
  else if (c == "SERWIS") serwis(r.c_str());
  else if (c == "GRA") { String g; for (char z : r) if (isalnum(z) || z == '-' || z == '_') g += z; if (!g.length()) g = "rebirth"; pam.putString("id", g); wyslij("{\"t\":\"ok\",\"m\":\"gra " + g + " (restart)\"}"); delay(200); ESP.restart(); }
  else if (zdPolecenie(c, r)) {}
  else wyslij("{\"t\":\"err\",\"m\":\"program gry: nie znam " + c + " (do testów elektroniki wgraj program testowy)\"}");
}

void setup() {
  Serial.begin(115200);
#if MA_USBSERIAL
  USBSerial.begin(115200);
#endif
  analogReadResolution(12); pam.begin("gra", false);
  strlcpy(sieGra, pam.getString("id", "rebirth").c_str(), sizeof sieGra);
  String n = zdGet("nazwa"); if (n.startsWith("wie")) rola = WIEZA; else if (n.startsWith("sch")) rola = SCHOWEK;
  strlcpy(sieRola, rola == WIEZA ? "wieza" : rola == SCHOWEK ? "schowek" : "", sizeof sieRola);
  if (rola == WIEZA) {
    const int p[4] = { W::NIEBO, W::BEBEN, W::KRYPTEX, W::FIOLKA }; for (int i = 0; i < 4; i++) { serPin[i] = p[i]; serKan[i] = 2 + i; pinMode(p[i], OUTPUT); digitalWrite(p[i], 0); }
    pwmStart(W::LAMPKA, 0, 5000, 10); for (auto& t : tasma) { t.begin(); t.setBrightness(JASNOSC); t.clear(); t.show(); }
    Wire.begin(W::SDA_, W::SCL_, 100000); Wire.setTimeOut(20);
    pinMode(W::ENC_A, INPUT_PULLUP); pinMode(W::ENC_B, INPUT_PULLUP); encStan = (digitalRead(W::ENC_A) << 1) | digitalRead(W::ENC_B);
    attachInterrupt(W::ENC_A, encIsr, CHANGE); attachInterrupt(W::ENC_B, encIsr, CHANGE);
    Serial1.begin(9600, SERIAL_8N1, W::DF_RX, W::DF_TX); wieza::start();
  } else if (rola == SCHOWEK) {
    serPin[0] = S::SZUFLADKA; serKan[0] = 7; pinMode(S::SZUFLADKA, OUTPUT); digitalWrite(S::SZUFLADKA, 0);
    for (int p : S::KROKI) { pinMode(p, OUTPUT); digitalWrite(p, 0); } schowek::start();
  }
  sieStart(); WiFi.mode(WIFI_STA); WiFi.setSleep(false); nowStart(); zdSetup(); WiFi.setSleep(false);
  delay(200); polecenie("I"); if (rola == NIKT) wyslij("{\"t\":\"err\",\"m\":\"ustaw rolę: NAZWA wieza albo NAZWA schowek, potem RESTART\"}");
}

void loop() {
  zdPetla();
  static String l1, l2;
  auto czytaj = [](Stream& p, String& l) { while (p.available()) { char z = p.read(); if (z == '\n') { polecenie(l); l = ""; } else if (z != '\r' && l.length() < 200) l += z; } };
  czytaj(Serial, l1);
#if MA_USBSERIAL
  czytaj(USBSerial, l2);
#endif
  if (rola == NIKT) { delay(5); return; }
  uint32_t t = millis(); static Baza b; static bool pierwszy = true; static uint32_t stanT = 0;
  if (sieciStan(b)) {
    sieReaktor = ma(b.kroki, REAKTOR); sieZegary = otwarty(b.kroki, ZEGARY);
    if (rola == WIEZA) wieza::baza(b); else schowek::baza(b);
    // polecenie ze strony „Skrzynka”: "wieza beben 2" (jednorazowo; stare polecenie po włączeniu prądu jest pomijane)
    static int64_t cmdT = 0; if (pierwszy) cmdT = b.cmdT; pierwszy = false;
    if (b.cmdT != cmdT) { cmdT = b.cmdT; stronaDo = t + 120000; int d = strlen(sieRola); if (!strncmp(b.cmd, sieRola, d) && b.cmd[d] == ' ') serwis(b.cmd + d + 1); else if (!strcmp(b.cmd, "start")) serwis("start"); stanT = 0; }
  }
  if (rola == WIEZA) {
    i2cPetla(); if (dfGlos >= 0 && (int32_t)(t - dfKiedy) >= 0) { dfCmd(0x06, dfGlos); dfGlos = -1; }
    if (nowG) { int g = nowG; nowG = 0; wieza::odebrane('G', g); }
    wieza::petla();
  } else {
    slotySprzet(); if (nowK) { noInterrupts(); long k = nowK; nowK = 0; interrupts(); schowek::odebrane('K', k); }
    schowek::petla(); silnikPetla();
  }
  // stan do strony „Skrzynka”: co 30 s, a co 2 s, gdy ktoś jej używa. Osobny węzeł, telefony graczy go nie widzą.
  if (WiFi.status() == WL_CONNECTED && (!stanT || t - stanT >= ((int32_t)(stronaDo - t) > 0 ? 2000u : 30000u))) { stanT = t ? t : 1; static char s[700]; stanJson(s, sizeof s); char p[24]; snprintf(p, sizeof p, "_skrzynka/%s", sieRola); dbPut(p, s); }
}
