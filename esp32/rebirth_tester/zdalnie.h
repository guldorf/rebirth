// REBIRTH — wgrywanie programu przez Wi-Fi (autor 2026-12-22: „program do ESP, abym mógł go wgrywać zdalnie”).
// Hasło sieci NIE jest w kodzie (repo jest publiczne): ustawia się je raz przez USB poleceniem WIFI, ESP pamięta je
// w pamięci nieulotnej (Preferences). Po połączeniu z siecią są 3 drogi wgrania nowego programu:
//   1) Arduino IDE → Narzędzia → Port → port sieciowy „rebirth-<nazwa>” (ArduinoOTA), zwykłe „Wgraj”;
//   2) przeglądarka: http://rebirth-<nazwa>.local (albo adres IP) → wybierz plik .bin → „Wgraj”;
//   3) jeden przycisk / polecenie AKTUALIZUJ: ESP sam pobiera najnowszy program z GitHub Pages (docs/firmware/rebirth_tester.bin).
// Polecenia (USB albo strona testera):
//   WIFI nazwa_sieci|hasło    zapamiętaj sieć i połącz (spacje w nazwie dozwolone; rozdziela znak |)    WIFI -   zapomnij
//   NAZWA wieza               nazwa płytki w sieci: rebirth-wieza / rebirth-schowek
//   OTAHASLO tajne            hasło do wgrywania przez sieć (IDE i strona); OTAHASLO - = bez hasła
//   AKTUALIZUJ [adres]        pobierz program z adresu (domyślnie GitHub Pages) i uruchom ponownie
//   SIEC                      stan: sieć, adres IP, nazwa
// Plik .bin do pobierania: po każdej zmianie programu uruchomić esp32/zbuduj.ps1 → docs/firmware (arduino-cli
// --output-dir), inaczej AKTUALIZUJ wgra starszą wersję.
#pragma once
#include <Preferences.h>
#include <WebServer.h>
#include <ArduinoOTA.h>
#include <Update.h>
#include <HTTPUpdate.h>
#include <WiFiClientSecure.h>
#include <ESPmDNS.h>

void wyslij(const String& s);
void stopWszystko();
void zdAktualizuj(const String& url);

Preferences zdPref;
WebServer zdWww(80);
bool zdUslugi = false;            // OTA i strona uruchomione (po połączeniu z siecią)
uint32_t zdOstProba = 0;
const char* ZD_URL = "https://guldorf.github.io/rebirth/firmware/rebirth_tester.bin";

String zdGet(const char* k) { zdPref.begin("rebirth", true); String v = zdPref.getString(k, ""); zdPref.end(); return v; }
void zdSet(const char* k, const String& v) { zdPref.begin("rebirth", false); if (v.length()) zdPref.putString(k, v); else zdPref.remove(k); zdPref.end(); }
String zdNazwa() { String n = zdGet("nazwa"); return "rebirth-" + (n.length() ? n : String("esp")); }
bool zdMaSiec() { return zdGet("ssid").length() > 0; }

String zdStan() {
  String s = "{\"t\":\"siec\",\"ssid\":\"" + zdGet("ssid") + "\",\"nazwa\":\"" + zdNazwa() + "\",\"polaczono\":" + (WiFi.status() == WL_CONNECTED ? "true" : "false");
  if (WiFi.status() == WL_CONNECTED) s += ",\"ip\":\"" + WiFi.localIP().toString() + "\",\"strona\":\"http://" + zdNazwa() + ".local\"";
  return s + ",\"haslo_ota\":" + (zdGet("ota").length() ? "true" : "false") + "}";
}

void zdLacz() {
  String ssid = zdGet("ssid"); if (!ssid.length()) return;
  WiFi.mode(WIFI_STA); WiFi.setHostname(zdNazwa().c_str());
  WiFi.begin(ssid.c_str(), zdGet("haslo").c_str());
  zdOstProba = millis();
}

bool zdAuth() {                    // strona: hasło OTA (jeśli ustawione), użytkownik „rebirth”
  String h = zdGet("ota");
  if (h.length() && !zdWww.authenticate("rebirth", h.c_str())) { zdWww.requestAuthentication(); return false; }
  return true;
}

const char ZD_STRONA[] PROGMEM = R"HTML(<!doctype html><html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>REBIRTH — wgrywanie</title><style>body{font-family:Georgia,serif;background:#16110b;color:#e8dcc0;max-width:560px;margin:24px auto;padding:0 14px}
h1{color:#d9b45a;font-weight:normal;letter-spacing:.15em}button,input{font:inherit;padding:8px 12px;border-radius:8px;border:1px solid #b08d3a;background:#2a1f12;color:#f0d58a}
.k{border:1px solid #4a3a24;border-radius:12px;padding:12px;margin:12px 0}small{color:#9c8b6a}</style></head><body>
<h1>REBIRTH</h1><div class="k">%INFO%</div>
<div class="k"><b>Wgraj plik .bin</b><br><small>Arduino IDE: Szkic → Eksportuj skompilowany plik binarny (rebirth_tester.ino.bin).</small>
<form method="POST" action="/update" enctype="multipart/form-data"><p><input type="file" name="f" accept=".bin"></p><button>Wgraj</button></form></div>
<div class="k"><b>Najnowszy z GitHuba</b><br><small>%URL%</small><form method="POST" action="/pobierz"><p><button>Pobierz i wgraj</button></p></form></div>
</body></html>)HTML";

void zdUruchomUslugi() {
  String n = zdNazwa();
  MDNS.begin(n.c_str());
  ArduinoOTA.setHostname(n.c_str());
  String h = zdGet("ota"); if (h.length()) ArduinoOTA.setPassword(h.c_str());
  ArduinoOTA.onStart([]() { stopWszystko(); wyslij("{\"t\":\"ok\",\"m\":\"wgrywanie przez sieć…\"}"); });
  ArduinoOTA.onEnd([]() { wyslij("{\"t\":\"ok\",\"m\":\"wgrane — restart\"}"); });
  ArduinoOTA.begin();
  zdWww.on("/", HTTP_GET, []() {
    if (!zdAuth()) return;
    String s = FPSTR(ZD_STRONA);
    s.replace("%INFO%", String("<b>") + zdNazwa() + "</b><br>program " + WERSJA + " · " + ESP.getChipModel() + "<br>sieć " + zdGet("ssid") + " · " + WiFi.localIP().toString());
    s.replace("%URL%", ZD_URL);
    zdWww.send(200, "text/html; charset=utf-8", s);
  });
  zdWww.on("/update", HTTP_POST, []() {
    if (!zdAuth()) return;
    bool ok = !Update.hasError();
    zdWww.send(200, "text/html; charset=utf-8", ok ? "<meta charset=utf-8>Wgrane — ESP uruchamia się ponownie. <a href=/>wróć</a>" : "<meta charset=utf-8>Błąd wgrywania.");
    delay(500); if (ok) ESP.restart();
  }, []() {
    HTTPUpload& u = zdWww.upload();
    if (u.status == UPLOAD_FILE_START) { if (zdGet("ota").length() && !zdWww.authenticate("rebirth", zdGet("ota").c_str())) return; stopWszystko(); Update.begin(UPDATE_SIZE_UNKNOWN); }
    else if (u.status == UPLOAD_FILE_WRITE) Update.write(u.buf, u.currentSize);
    else if (u.status == UPLOAD_FILE_END) Update.end(true);
  });
  zdWww.on("/pobierz", HTTP_POST, []() {
    if (!zdAuth()) return;
    zdWww.send(200, "text/html; charset=utf-8", "<meta charset=utf-8>Pobieram najnowszy program z GitHuba… po ok. minucie ESP uruchomi się ponownie. <a href=/>wróć</a>");
    delay(200); zdAktualizuj(ZD_URL);
  });
  zdWww.begin();
  zdUslugi = true;
  wyslij(zdStan());
}

void zdAktualizuj(const String& url) {
  if (WiFi.status() != WL_CONNECTED) { wyslij("{\"t\":\"err\",\"m\":\"brak sieci — najpierw WIFI\"}"); return; }
  stopWszystko();
  wyslij("{\"t\":\"ok\",\"m\":\"pobieram " + url + "\"}");
  WiFiClientSecure k; k.setInsecure();
  httpUpdate.setFollowRedirects(HTTPC_STRICT_FOLLOW_REDIRECTS);
  httpUpdate.rebootOnUpdate(true);
  static int zdProc; zdProc = -1;                             // postęp dla strony testera (pasek), co 2 %
  httpUpdate.onProgress([](int n, int z) {
    int p = z > 0 ? (int)(100LL * n / z) : 0;
    if (p / 2 != zdProc / 2 || zdProc < 0) { zdProc = p; wyslij("{\"t\":\"wgr\",\"p\":" + String(p) + "}"); }
  });
  t_httpUpdate_return w = httpUpdate.update(k, url);
  if (w == HTTP_UPDATE_FAILED) wyslij("{\"t\":\"err\",\"m\":\"aktualizacja nieudana: " + httpUpdate.getLastErrorString() + "\"}");
  else if (w == HTTP_UPDATE_NO_UPDATES) wyslij("{\"t\":\"ok\",\"m\":\"bez zmian\"}");
}

// polecenia sieci — zwraca true, jeśli rozpoznane
bool zdPolecenie(const String& c, const String& r) {
  if (c == "WIFI") {
    if (r == "-") { zdSet("ssid", ""); zdSet("haslo", ""); WiFi.disconnect(); wyslij("{\"t\":\"ok\",\"m\":\"sieć zapomniana\"}"); return true; }
    int p = r.indexOf('|'); String ssid = p < 0 ? r : r.substring(0, p), haslo = p < 0 ? "" : r.substring(p + 1);
    if (!ssid.length()) { wyslij("{\"t\":\"err\",\"m\":\"WIFI nazwa|hasło\"}"); return true; }
    zdSet("ssid", ssid); zdSet("haslo", haslo); zdUslugi = false; zdLacz();
    wyslij("{\"t\":\"ok\",\"m\":\"zapisano sieć " + ssid + " — łączę\"}"); return true;
  }
  if (c == "NAZWA") { String n = r; n.toLowerCase(); n.replace(" ", "-"); zdSet("nazwa", n); wyslij("{\"t\":\"ok\",\"m\":\"nazwa " + zdNazwa() + " (po restarcie)\"}"); return true; }
  if (c == "OTAHASLO") { zdSet("ota", r == "-" ? String("") : r); wyslij("{\"t\":\"ok\",\"m\":\"hasło wgrywania " + String(r == "-" ? "usunięte" : "ustawione") + " (po restarcie)\"}"); return true; }
  if (c == "AKTUALIZUJ") { zdAktualizuj(r.length() ? r : String(ZD_URL)); return true; }
  if (c == "SIEC") { wyslij(zdStan()); return true; }
  if (c == "RESTART") { wyslij("{\"t\":\"ok\",\"m\":\"restart\"}"); delay(200); ESP.restart(); return true; }
  return false;
}

void zdSetup() { if (zdMaSiec()) zdLacz(); }

void zdPetla() {
  if (!zdMaSiec()) return;
  if (WiFi.status() == WL_CONNECTED) {
    if (!zdUslugi) zdUruchomUslugi();
    ArduinoOTA.handle(); zdWww.handleClient();
  } else if (millis() - zdOstProba > 20000) zdLacz();       // ponowna próba co 20 s
}
