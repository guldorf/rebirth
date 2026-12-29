// REBIRTH — symulacja programu gry na komputerze: prawdziwa logika (rebirth_gra/wieza.h i schowek.h), udawane czujniki,
// serwa, baza i telefony. Przechodzi całą grę od logowania do finału i sprawdza, co robi pudełko — także pomyłki graczy,
// brak internetu, restart ESP w środku gry, cofnięcie kroku w panelu i nową grę.
// Uruchomienie (kompilator z pakietu Pythona: pip install ziglang):
//   python -m ziglang c++ -std=c++17 -O1 esp32/symulacja/symulacja.cpp -o sym.exe && sym.exe
#include <map>
#include <string>
#include <vector>
#include <deque>
#include <random>
#include <fstream>
#include "../rebirth_gra/gra.h"
#include "../rebirth_gra/wieza.h"
#include "../rebirth_gra/schowek.h"
struct String : std::string {                         // tyle z arduinowego String, ile potrzebuje odczyt.h
  using std::string::string; String(const std::string& s) : std::string(s) {} String() {}
  int indexOf(const std::string& s, int od = 0) const { auto i = find(s, od); return i == npos ? -1 : (int)i; } int indexOf(char c, int od = 0) const { auto i = find(c, od); return i == npos ? -1 : (int)i; }
};
#include "../rebirth_gra/odczyt.h"
using namespace std;

// ---------- udawany świat ----------
uint32_t T = 1000; int kto = 0;                       // 0 wieża, 1 schowek
map<string, long> pam[2]; mt19937 los(7);
int serwo[2][4]; float led[52][3], pas[14][3], lampka; vector<pair<uint32_t, int>> dzwieki; vector<string> zdarzenia;
int hala[6] = { 1643, 1661, 1655, 1640, 1668, 1650 }, magnes[6]; long segm = 0xFFFF; long korba = 0; bool i2c = true;
int bat[7] = { -1, -1, -1, -1, -1, -1, -1 }; float swieci[7]; bool nowyPomiar = false; long krokiSil = 0, krokiAbs = 0, silnik = 0; uint32_t mierz = 0;
struct Now { uint32_t t; int doKogo; char typ; int32_t v; }; deque<Now> eter;
struct Db { uint32_t kroki = 0; bool fiolka = false, zegar = false; int korbka = 0; int64_t szuf = 0; map<string, int> puty; string kapsula; } db;
struct Put { uint32_t t; string sc, js; }; deque<Put> siecKol; bool internet = true; uint32_t ankieta[2]; Baza widok;

uint32_t hMs() { return T; }
int hLos(int a, int b) { return a + (int)(los() % (unsigned)(b - a)); }
void hSerwo(int n, int us) { if (us) serwo[kto][n] = us; }
void hLed(int t, int i, float r, float g, float b) { float* p = t ? led[i] : pas[i]; p[0] = r; p[1] = g; p[2] = b; }
void hLedPokaz(int) {}
void hLampka(float j) { lampka = j; }
void hDzwiek(int n) { dzwieki.push_back({ T, n }); }
void hGlosnosc(int) {}
int hHall(int n) { return n >= 3 && !i2c ? BRAK : hala[n] + magnes[n] + (int)(los() % 21) - 10; }
long hSegmenty() { return i2c ? segm : -1; }
long hKorba() { return korba; }
void hNow(char typ, int32_t v) { eter.push_back({ T + 5, 1 - kto, typ, v }); }
void hSlotMv(int* m) { for (int i = 0; i < 7; i++) m[i] = (bat[i] < 0 ? 3300 : (int)(500 + 2800 * schowek::RX[bat[i]] / (10000 + schowek::RX[bat[i]]))) + (int)(los() % 41) - 20; }
bool hSlotNowy() { bool n = nowyPomiar; nowyPomiar = false; return n; }
void hSlotSwiec(int i, float j) { swieci[i] = j; }
vector<uint32_t> ruchy;
void hKroki(long n, int) { ruchy.push_back(T); silnik += n; krokiSil += n; krokiAbs += labs(n); }
bool hSilnikStoi() { return !silnik; }
long pamInt(const char* k, long d) { auto i = pam[kto].find(k); return i == pam[kto].end() ? d : i->second; }
void pamZapisz(const char* k, long v) { if (strlen(k) > 15) { printf("!! klucz pamięci za długi (maks. 15 znaków): %s\n", k); exit(2); } pam[kto][k] = v; }
void dbPut(const char* sc, const char* js) { siecKol.push_back({ T + 250, sc, js }); }
void dbZdarzenie(const char* t) { zdarzenia.push_back(t); }
void raport(const char*) {}

int bledy = 0, sprawdzen = 0;
void SPR(bool ok, const char* co) { sprawdzen++; if (!ok) bledy++; printf("%s %6.1f s  %s\n", ok ? "  ok" : "!! ŹLE", T / 1000.0, co); }

void obieg() {
  T += 5;
  while (internet && !siecKol.empty() && siecKol.front().t <= T) {
    Put p = siecKol.front(); siecKol.pop_front(); db.puty[p.sc]++;
    if (p.sc.rfind("puzzles/", 0) == 0) { for (int i = 0; i < N_KROKOW; i++) if (p.sc.substr(8) == KLUCZ[i]) db.kroki |= B_(i); }
    else if (p.sc == "zegary/korbka") db.korbka = atoi(p.js.c_str());
    else if (p.sc == "sensors/kapsula") db.kapsula = p.js;
  }
  for (kto = 0; kto < 2; kto++) {
    if (internet && T >= ankieta[kto]) { ankieta[kto] = T + 700 + los() % 300; Baza b; b.kroki = db.kroki; b.fiolka = db.fiolka; b.zegarGotowy = db.zegar && otwarty(db.kroki, ZEGARY); b.korbka = db.korbka; b.szufladka = db.szuf; kto ? schowek::baza(b) : wieza::baza(b); }
    for (size_t i = 0; i < eter.size();) if (eter[i].doKogo == kto && eter[i].t <= T) { Now n = eter[i]; eter.erase(eter.begin() + i); kto ? schowek::odebrane(n.typ, n.v) : wieza::odebrane(n.typ, n.v); } else i++;
    if (kto) { if (schowek::czasMierzyc()) nowyPomiar = true; schowek::petla(); for (int i = 0; i < 2 && silnik; i++) silnik += silnik > 0 ? -1 : 1; }
    else wieza::petla();
  }
  kto = 0;
}
void czekaj(float s) { uint32_t k = T + (uint32_t)(s * 1000); while ((int32_t)(k - T) > 0) obieg(); }
template <class F> bool az(F f, float s) { uint32_t k = T + (uint32_t)(s * 1000); while ((int32_t)(k - T) > 0) { if (f()) return true; obieg(); } return f(); }
void panel(int k) { db.kroki |= B_(k); }
bool jest(int k) { return db.kroki & B_(k); }
int ileDzw(int nr, uint32_t od) { int n = 0; for (auto& d : dzwieki) if (d.first >= od && d.second == nr) n++; return n; }
float jasPas() { float s = 0; for (auto& p : pas) s += p[0] + p[1] + p[2]; return s; }
float jasRdz() { float s = 0; for (int i = 0; i < 16; i++) s += led[i][0] + led[i][1] + led[i][2]; return s; }
float jasPole(int od) { float s = 0; for (int i = od; i < od + 12; i++) s += led[i][0] + led[i][1] + led[i][2]; return s; }
bool serwoNa(int p, int n, float us) { return abs(serwo[p][n] - (int)us) <= 2; }
void segment(int nr, bool gora) { for (int i = 0; i < 9; i++) if (wieza::cyfra[i] == nr) { if (gora) segm &= ~(1L << i); else segm |= 1L << i; } }
bool faza(float r, float g, float b, float tol) { return fabsf(pas[7][0] - r) < tol && fabsf(pas[7][1] - g) < tol && fabsf(pas[7][2] - b) < tol; }
bool zloto() { return faza(1, .82f, .22f, .06f); }
bool srebro() { return faza(.66f, .8f, 1, .06f); }

void zapisz(const char* f) { ofstream o(f); o << db.kroki << ' ' << db.korbka << ' ' << db.zegar << ' ' << korba << ' ' << segm << '\n'; for (int p = 0; p < 2; p++) for (auto& x : pam[p]) o << p << ' ' << x.first << ' ' << x.second << '\n'; for (int p = 0; p < 2; p++) for (int i = 0; i < 4; i++) o << "9 s" << i + 4 * p << ' ' << serwo[p][i] << '\n'; for (int i = 0; i < 6; i++) o << "8 m" << i << ' ' << magnes[i] << '\n'; }
void wczytaj(const char* f) { ifstream in(f); in >> db.kroki >> db.korbka >> db.zegar >> korba >> segm; int p; string k; long v; while (in >> p >> k >> v) { if (p == 9) { int n = atoi(k.c_str() + 1); serwo[n / 4][n % 4] = v; } else if (p == 8) magnes[atoi(k.c_str() + 1)] = v; else pam[p][k] = v; } }
void wlacz() { kto = 0; wieza::start(); kto = 1; schowek::start(); kto = 0; }

void dostawa(int nr, float kat, const char* co) {
  uint32_t od = T; char s[160];
  bool ok = az([&] { return serwoNa(0, wieza::S_BEBEN, us270(kat)) && lampka > .8f; }, 40);
  snprintf(s, sizeof s, "teleport %d: bęben na „%s” z lampką po %.1f s", nr, co, (T - od) / 1000.0); SPR(ok, s);
  od -= 9000;                                         // głos mógł ruszyć chwilę wcześniej (razem z klapką)
  SPR(ileDzw(D_ODBIOR, od) == 1 && ileDzw(D_PRZESYL, od) == 1 && ileDzw(D_DOTARLA, od) == 1, "  głos: odbiór, przesył, dotarła — po jednym razie");
}

int main(int argc, char** argv) {
  string tryb = argc > 1 ? argv[1] : "gra"; const char* plik = argc > 2 ? argv[2] : "sym_stan.txt";
  if (tryb == "odczyt") {                             // odczyt <puzzles.json> <cmd.json> <zegary.json>: co ESP zrozumie z odpowiedzi bazy
    auto wez = [&](int i) { ifstream f(argv[i]); return String(string(istreambuf_iterator<char>(f), {})); }; String p = wez(2), c = wez(3), z = wez(4); char co[40]; jTekst(c, "co", co, sizeof co);
    printf("kroki:"); for (int i = 0; i < N_KROKOW; i++) if (ma(jKroki(p), i)) printf(" %s", KLUCZ[i]); printf("\ncmd: [%s] t=%lld\nkorbka: %lld, zegar gotowy: %d\n", co, (long long)jLiczba(c, "t"), (long long)jLiczba(z, "korbka"), z.indexOf("\"logo\":") >= 0); return 0;
  }
  if (tryb == "stan") {                               // przykładowy stan obu płytek dla strony docs/skrzynka.html
    wlacz(); magnes[0] = -350; magnes[4] = 390; bat[0] = 4; bat[1] = 3; bat[4] = 5; segm = 0xFFFF & ~0x23; korba = -1234; pam[0]["z_beben"] = 1650; czekaj(3); char s[700];
    kto = 0; int a = wieza::stan(s, sizeof s); printf("{\"wieza\":{\"t\":0,\"wersja\":\"gra\",\"gra\":\"rebirth\",\"ip\":\"192.168.100.100\",\"rssi\":-61,\"czas\":99999,%s},", s); kto = 1; int b = schowek::stan(s, sizeof s); printf("\"schowek\":{\"t\":0,\"wersja\":\"gra\",\"gra\":\"rebirth\",\"ip\":\"192.168.100.101\",\"rssi\":-70,\"czas\":99999,%s}}\n", s); fprintf(stderr, "długość: wieża %d, schowek %d (+ ok. 190, limit 700)\n", a, b); return 0;
  }
  if (tryb == "wznow") {                              // drugi proces = ESP po wyłączeniu prądu w środku gry
    wczytaj(plik); int s0[2][4]; memcpy(s0, serwo, sizeof s0); wlacz(); puts("== restart obu płytek w kroku Zegary (korba w połowie)");
    int k0 = db.korbka; czekaj(30); SPR(!memcmp(s0, serwo, sizeof s0), "żadne serwo się nie ruszyło, dostawy się nie powtórzyły"); SPR(ileDzw(D_ODBIOR, 0) == 0 && ileDzw(D_KROK, 0) == 0, "cisza — żadnych powtórzonych dźwięków");
    SPR(db.korbka == k0, "godzina na zegarze została"); korba += 5; czekaj(1); char s[90]; snprintf(s, sizeof s, "korba liczy dalej: %d → %d min (5 klików = 15 min)", k0, db.korbka); SPR(db.korbka == (k0 + 15) % 720, s);
    SPR(jasPas() > .1f, "pasek wieży świeci dalej"); printf("WYNIK wznowienie: %d sprawdzeń, %d błędów\n", sprawdzen, bledy); return bledy != 0;
  }
  wlacz(); wieza::serwis("zeruj", 0); czekaj(1); wieza::serwis("zeruj", 0); wieza::serwis("start", 0); czekaj(5);
  puts("== przygotowanie"); SPR(serwoNa(0, wieza::S_BEBEN, us270(17)) && serwoNa(0, wieza::S_KRYPTEX, us180(172)) && serwoNa(0, wieza::S_NIEBO, us180(0)) && serwoNa(0, wieza::S_FIOLKA, us180(5)), "pozycja startowa serw");
  // nauka segmentów: kolejność na wieży inna niż domyślna
  { int wzor[9] = { 4, 8, 1, 9, 5, 3, 7, 2, 6 }; wieza::serwis("segmenty", 0); for (int n = 1; n <= 9; n++) for (int i = 0; i < 9; i++) if (wzor[i] == n) { segm &= ~(1L << i); czekaj(.3f); segm |= 1L << i; czekaj(.3f); }
    SPR(!memcmp(wieza::cyfra, wzor, sizeof wzor), "nauka segmentów: zapamiętana nowa kolejność"); }
  { magnes[wieza::H_SLONCE] = -420; czekaj(1); wieza::serwis("kogut", 0); SPR(wieza::znakKoguta == -1, "nauczony biegun Koguta"); magnes[wieza::H_SLONCE] = 0; czekaj(1); }

  puts("== akt I"); SPR(krokiAbs == 0, "przed logowaniem tryby stoją"); panel(LOGOWANIE); czekaj(10); SPR(krokiAbs > 300 && labs(krokiSil) < krokiAbs, "po zalogowaniu tryby szarpią w przód i w tył");
  SPR(jasPas() < .01f, "wieża jeszcze ciemna"); panel(SEJF); panel(PIERSCIENIE); czekaj(3);
  magnes[wieza::H_WIEZA] = 380; SPR(az([] { return jasPas() > 12; }, 4), "wieża wstała: pasek rośnie do pełna"); czekaj(4); SPR(jasPas() > .1f && jasPas() < 3, "potem jeden piksel w górę i w dół");
  SPR(!jest(LABIRYNT), "krok „śrubokręt” czeka, aż list będzie odczytany"); panel(LIST); SPR(az([] { return jest(LABIRYNT); }, 4), "po liście krok zalicza się sam (wieża stoi)");
  SPR(serwoNa(0, wieza::S_KRYPTEX, us180(172)), "klapka kryptexu zamknięta"); czekaj(3); magnes[wieza::H_ANTENA] = -300; SPR(az([] { return jest(ANTENA); }, 4), "antena na szczycie zalicza krok");
  uint32_t odR = T; dostawa(1, 57, "bateria"); SPR(serwoNa(0, wieza::S_KRYPTEX, us180(172)), "po antenie klapka dalej zamknięta — czeka na kod z trybów");
  { czekaj(1); while (T < odR + 62000) obieg(); string s; int n = 0; vector<uint32_t> r; for (uint32_t x : ruchy) if (x > odR + 4500) r.push_back(x);   // gracz liczy: przerwa > 1,5 s = nowa cyfra, > 4 s = od nowa
    for (size_t i = 0; i < r.size(); i++) { n++; uint32_t p = i + 1 < r.size() ? r[i + 1] - r[i] : 0; if (p > 1500) { s += char('0' + n); n = 0; if (p > 4000) s += ' '; } }
    printf("     koła wystukały: %s\n", s.c_str()); SPR(s.rfind("4253 4253 ", 0) == 0, "tryby wystukują kod 4 · 2 · 5 · 3 w kółko"); }
  panel(RYTM); SPR(az([] { return serwoNa(0, wieza::S_KRYPTEX, us180(8)); }, 8), "kod wpisany: klapka kryptexu otwarta"); czekaj(8); { long a = krokiSil, c = krokiAbs; czekaj(10); SPR(krokiAbs - c > 300 && labs(krokiSil - a) < krokiAbs - c, "tryby znowu zgrzytają"); }
  panel(KRYPTEX); czekaj(3); internet = false; panel(MOST); czekaj(20); SPR(serwoNa(0, wieza::S_BEBEN, us270(57)), "bez internetu nic się nie dzieje"); internet = true;
  dostawa(2, 131, "Kogut"); uint32_t od = T; magnes[wieza::H_BEBEN] = -350; czekaj(4); SPR(!ileDzw(D_KOGUT, od), "Kogut w oknie: cisza"); magnes[wieza::H_BEBEN] = 0; czekaj(3); SPR(ileDzw(D_KOGUT, od) == 1, "Kogut wyjęty: wieża pieje raz"); SPR(az([] { return lampka < .05f; }, 5), "lampka gaśnie");
  magnes[wieza::H_SLONCE] = -400; czekaj(2); SPR(jasPole(16) < .1f, "Kogut postawiony za wcześnie: bez światła i bez kary");

  puts("== zegary"); krokiSil = 0; panel(ZDJECIE); czekaj(2); korba += 4; czekaj(2); SPR(db.puty["zegary/korbka"] == 0, "wieża czeka, aż telefony przygotują zegary"); db.zegar = true; db.korbka = 0; czekaj(3);
  { silnik = 0; krokiSil = 0; bool trafil = false, zla = false; for (int i = 0; i < 73; i++) { korba++; czekaj(.12f); if (db.korbka % 5) zla = true; } czekaj(1.5f); trafil = db.korbka == 215 || db.korbka == 220; for (int i = 0; i < 1 && db.korbka != 215; i++) { korba--; czekaj(1); } trafil = db.korbka == 215;
    char s[120]; snprintf(s, sizeof s, "korba dochodzi do godziny z logo 3:35 (jest %d:%02d), zawsze co 5 min", db.korbka / 60, db.korbka % 60); SPR(trafil && !zla, s); snprintf(s, sizeof s, "tryby kręciły się za korbą (%ld półkroków)", krokiSil); SPR(krokiSil >= 72 * 64 && krokiSil <= 74 * 64, s); }
  korba -= 100; czekaj(2); SPR(db.korbka == 635, "w drugą stronę przez 12:00 też liczy dobrze"); zapisz(plik);
  panel(ZEGARY); od = T; dostawa(3, 190, "Sowa"); { long a = krokiSil; czekaj(10); char s[80]; snprintf(s, sizeof s, "tryby tykają same: %ld skoków w 10 s", (krokiSil - a) / 34); SPR((krokiSil - a) / 34 >= 9 && (krokiSil - a) / 34 <= 11, s); korba += 10; czekaj(1); }

  puts("== totemy"); magnes[wieza::H_BEBEN] = 330; czekaj(2); magnes[wieza::H_BEBEN] = 0; magnes[wieza::H_SLONCE] = 0; czekaj(2); SPR(!jest(TOTEMY), "Kogut stał od dawna — nie zalicza");
  SPR(az(zloto, 40), "pasek dochodzi do złotego dnia"); SPR(az(srebro, 20), "i do srebrnej nocy"); od = T; magnes[wieza::H_SLONCE] = -400; czekaj(1.5f); SPR(ileDzw(D_BLAD, od) == 1 && jasPole(16) < 1, "Kogut w nocy: błąd, czerwone mrugnięcie"); magnes[wieza::H_SLONCE] = 0; czekaj(1);
  az(zloto, 40); od = T; magnes[wieza::H_SLONCE] = 380; czekaj(1.5f); SPR(ileDzw(D_BLAD, od) == 1, "Sowa na Słońcu w dobrej chwili: błąd (zły biegun)"); magnes[wieza::H_SLONCE] = 0; czekaj(1);
  az(zloto, 40); czekaj(.3f); magnes[wieza::H_SLONCE] = -400; czekaj(2.5f); SPR(jasPole(16) > 5 && !jest(TOTEMY), "Kogut na złoto: pierścień Słońca świeci");
  az(srebro, 40); czekaj(.3f); magnes[wieza::H_KSIEZYC] = 390; SPR(az([] { return jest(TOTEMY); }, 5), "Sowa na srebro: krok zaliczony"); czekaj(3); SPR(jasPole(16) > 5 && jasPole(28) > 5, "oba pierścienie świecą");

  puts("== segmenty"); od = T; segment(1, true); czekaj(1); segment(3, true); czekaj(8); SPR(!ileDzw(D_BLAD, od), "zła kolejność: 8 s ciszy"); czekaj(4); SPR(ileDzw(D_BLAD, od) == 1, "po 10 s jeden brzęczyk"); segment(2, true); segment(5, true); segment(8, true); czekaj(3); SPR(!jest(TABLICZKI), "dokończenie bez opuszczenia nie zalicza");
  for (int n = 1; n < 10; n++) segment(n, false); czekaj(1); for (int n : { 1, 2, 3, 5, 8 }) { segment(n, true); czekaj(.8f); } SPR(az([] { return jest(TABLICZKI); }, 3), "1 · 2 · 3 · 5 · 8 zalicza krok");

  puts("== planety"); SPR(serwoNa(0, wieza::S_NIEBO, us180(0)), "klapa z niebem zamknięta"); panel(PLANETY); SPR(az([] { return serwoNa(0, wieza::S_NIEBO, us180(120)); }, 5), "klapa z niebem odskakuje"); SPR(az([] { return serwoNa(1, 0, us180(180)); }, 6), "szufladka z kołem-kluczem wysunięta"); dostawa(4, 243, "kapsuła");
  czekaj(2); magnes[wieza::H_CZYTNIK] = 500; czekaj(2); SPR(db.kapsula.find("true") != string::npos && jasPole(40) > 5, "próbka w czytniku: telefon Fizyka dostaje znak, pierścień świeci"); magnes[wieza::H_CZYTNIK] = 0; czekaj(2); SPR(db.kapsula.find("false") != string::npos, "próbka wyjęta");

  puts("== baterie"); using namespace schowek; int zle[5] = { BI, HF, SM, PR, RU }; od = T; for (int i = 0; i < 5; i++) { bat[i] = zle[i]; czekaj(1.2f); } SPR(ileDzw(D_GONG, od) == 5, "gong na każdą baterię"); czekaj(4); SPR(!jest(KOLA) && ileDzw(D_BLAD, od) == 1, "Samar zamiast Dysprozu: brzęczyk, krok stoi");
  { float mn = 9, mx = 0; bool rozne = false; for (int i = 0; i < 400; i++) { obieg(); mn = min(mn, swieci[0]); mx = max(mx, swieci[0]); rozne |= fabsf(swieci[0] - swieci[1]) > .2f; } SPR(mn > .02f && mx < 1.01f && rozne, "baterie migocą jak płomienie, każda osobno"); }
  bat[2] = -1; czekaj(1.5f); bat[2] = DY; SPR(az([] { return jest(KOLA); }, 5), "BI HF DY PR RU zalicza krok"); czekaj(3); { float mn = 9, mx = 0; bool razem = true; for (int i = 0; i < 1000; i++) { obieg(); mn = min(mn, swieci[0]); mx = max(mx, swieci[0]); razem &= fabsf(swieci[0] - swieci[4]) < .001f; } SPR(mn < .01f && mx > .95f && razem, "5 baterii pulsuje razem i gaśnie do zera"); }

  puts("== zapłon i awaria"); od = T; panel(ZAPLON); az([] { return wieza::zaplonOd != 0; }, 3); float mx = 0, mr = 0; for (int i = 0; i < 700; i++) { obieg(); mx = max(mx, jasPas()); mr = max(mr, jasRdz()); } SPR(mx > 12 && mr > 15 && ileDzw(D_ROZRUCH, od) == 1, "reaktor rusza: wieża i rdzeń na pełną moc"); czekaj(6);
  { long a = krokiSil; czekaj(5); SPR(jasPas() < .05f && jasRdz() < .05f && swieci[0] < .001f && krokiSil == a, "awaria: ciemna wieża, rdzeń i baterie, tryby stoją"); }
  bat[5] = SM; czekaj(4); SPR(!jest(AWARIA) && ileDzw(D_BLAD, od) == 1, "Samar na szóstym: brzęczyk"); bat[5] = -1; czekaj(1); bat[5] = GD; SPR(az([] { return jest(AWARIA); }, 5), "Gadolin na szóstym zalicza krok"); czekaj(3);
  { float mn = 9, mx = 0; for (int i = 0; i < 800; i++) { obieg(); mn = min(mn, swieci[5]); mx = max(mx, swieci[5]); } SPR(mn > .15f && mx > .95f && jasPas() > 3 && jasRdz() < 8, "6 baterii pulsuje i nie gaśnie, rdzeń prawie pusty"); long a = krokiSil; czekaj(10); SPR((krokiSil - a) / 34 >= 19, "tryby dwa razy szybciej"); }

  puts("== finał"); SPR(serwoNa(0, wieza::S_FIOLKA, us180(5)), "fiolka schowana"); panel(REAKTOR); SPR(az([] { return serwoNa(0, wieza::S_FIOLKA, us180(175)); }, 14), "fiolka wysunięta"); czekaj(3); SPR(jasRdz() > 15 && jasPas() > 12, "rdzeń i wieża złote");
  od = T; db.fiolka = true; czekaj(4.5f); SPR(jasRdz() < .1f && jasPas() < .1f && swieci[0] < .001f, "fiolka wyjęta: ciemność"); czekaj(12); { char s[80]; snprintf(s, sizeof s, "serce maszyny: %d uderzeń", ileDzw(D_SERCE, od)); SPR(ileDzw(D_SERCE, od) == 8, s); } czekaj(4); SPR(jasRdz() > 15, "potem spokojne złoto");

  puts("== cofnięcie kroku i nowa gra"); db.kroki &= ~B_(PLANETY); czekaj(3); od = T; panel(PLANETY); czekaj(3); SPR(ileDzw(D_ODBIOR, od) == 1, "krok cofnięty i zaliczony znowu: dostawa jeszcze raz"); czekaj(30);
  db = Db(); czekaj(12); SPR(serwoNa(0, wieza::S_BEBEN, us270(17)) && serwoNa(0, wieza::S_KRYPTEX, us180(172)) && serwoNa(0, wieza::S_NIEBO, us180(0)) && serwoNa(0, wieza::S_FIOLKA, us180(5)) && serwoNa(1, 0, us180(0)), "nowa gra: wszystko wraca na start"); czekaj(5); SPR(!db.kroki, "nic nie zalicza się samo (wieża i antena jeszcze stoją)"); SPR(jasPas() < .05f, "wieża ciemna");
  printf("WYNIK gra: %d sprawdzeń, %d błędów, %zu wpisów w dzienniku\n", sprawdzen, bledy, zdarzenia.size()); return bledy != 0;
}
