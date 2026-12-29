// REBIRTH — Tester zagadek: przydział nóżek i definicje testów (2026-12-15, aktualizacja 2026-12-21: serwo schowka pod niebem,
// test „serwo na środek”, tryby 2× szybciej przy pracy reaktora, rdzeń na przednim sześciokącie).
// JEDYNE miejsce z przydziałem nóżek ESP32-S3 — program esp32/rebirth_tester wykonuje tylko polecenia ze strony.
// Gdy zmienisz nóżkę tutaj, zmień ją też w programach gry (wieża, schowek), kiedy powstaną.

const PINY = {
  wieza: {
    hall_beben: 1, hall_antena: 2, hall_wieza: 4,          // SS49E prosto do ADC1
    sda: 8, scl: 9,                                          // I²C: MCP23017 w wieży + przez zawias do blatu
    serwo_beben: 11, serwo_kryptex: 12,
    serwo_niebo: 10,                                         // 2026-12-18: zamek klapy schowka pod niebem (segmenty 3+4), przez zawias 2|3 — 7. żyła do potwierdzenia
    ws_pasek: 13, ws_blat: 14,                               // pasek ściany 1 / dane do blatu (rdzeń, pierścienie totemów)
    enc_clk: 15, enc_dt: 16,                                 // KY-040 korby
    df_tx: 17, df_rx: 18,                                    // DFPlayer
    lampka: 21,                                              // lampka nad kieszenią bębna
    serwo_fiolka: 7,                                         // 2026-12-24: dźwignia fiolki w szkatułce rdzenia (sygnał przez zawiasy — 8. żyła do potwierdzenia)
    n_pasek: 14, n_rdzen: 16, n_totem: 12,
  },
  schowek: {
    slotA: [9, 10, 11, 12, 13, 14, 21], slotB: [1, 2, 4, 5, 6, 7, 8],
    ws_sloty: 17, serwo_szufladka: 18, step: [38, 39, 40, 41], n_sloty: 7,
  },
  i2c: { mcp: 0x20, pca: 0x40, adsB: 0x49 },   // ADS1115: ADDR→VDD (Słońce, Księżyc, czytnik); ADS 0x48 z 4 fragmentami odpadł 2026-12-15
};
const W = PINY.wieza, SCH = PINY.schowek, I2 = PINY.i2c;

// serwo: kąt → impuls (µs); SG90 180°, bęben 270°
const us180 = a => Math.round(500 + a / 180 * 2000);
const us270 = a => Math.round(500 + a / 270 * 2000);

// baterie: Rx → napięcie przy 10 kΩ do 3,3 V i 1N4148 (jak test_baterie.ino)
const BATERIE = [['RU', 1000], ['PR', 3300], ['DY', 4700], ['HF', 10000], ['BI', 20000], ['SM', 6800], ['GD', 2200]]   // 2026-12-19: z zestawu autora (wcześniej 15 k / 22 k / 33 k)
  .map(([s, r]) => ({ s, r, mv: Math.round(500 + 2800 * r / (10000 + r)) }));
const KOLEJNOSC = ['BI', 'HF', 'DY', 'PR', 'RU'];
const NAZWA_PIERW = { RU: 'Ruten', PR: 'Prazeodym', DY: 'Dysproz', HF: 'Hafn', BI: 'Bizmut', SM: 'Samar (zmyłka)', GD: 'Gadolin' };
const kOhm = r => r >= 1000 ? String(r / 1000).replace('.', ',') + ' kΩ' : r + ' Ω';
// rezystory w każdej baterii (karta „sloty”, prośba autora 2026-12-21)
const TAB_REZ = [['bateria', 'Rx (rozpoznawanie)', '+ dioda', 'LED', 'napięcie na B', 'miejsce w grze'],
  ...BATERIE.map(b => [b.s + ' ' + NAZWA_PIERW[b.s], '<b>' + kOhm(b.r) + '</b>', '1N4148', 'biała + 22 Ω', (b.mv / 1000).toFixed(2).replace('.', ',') + ' V',
    KOLEJNOSC.includes(b.s) ? String(KOLEJNOSC.indexOf(b.s) + 1) : b.s === 'GD' ? '6 (po awarii)' : '—'])];

// ---- wspólne kawałki schematów ----
const z = (kolor) => kolor;   // kolory przewodów: czerwony 5 V, pomarańczowy 3,3 V, czarny GND, żółty sygnał, niebieski SDA, zielony SCL
const hall = (nazwa, gpio) => ({ nazwa: 'SS49E — ' + nazwa, piny: [['VCC', 'ESP:3V3', 'pomaranczowy'], ['GND', 'ESP:GND', 'czarny'], ['OUT', 'ESP:GPIO' + gpio, 'zolty']],
  uwaga: 'napisem do siebie: lewa nóżka VCC, środkowa GND, prawa OUT; zasilanie 3,3 V (nie 5 V — ADC ESP32 znosi do 3,3 V)' });
const hallAds = (nazwa, ads, ch) => ({ nazwa: 'SS49E — ' + nazwa, piny: [['VCC', 'ESP:3V3', 'pomaranczowy'], ['GND', 'ESP:GND', 'czarny'], ['OUT', ads + ':A' + ch, 'zolty']] });
const serwo = (nazwa, gpio) => ({ nazwa: 'serwo — ' + nazwa, piny: [['brązowy (GND)', 'ESP:GND', 'czarny'], ['czerwony (+5 V)', 'ESP:5V', 'czerwony'], ['pomarańczowy (sygnał)', 'ESP:GPIO' + gpio, 'zolty']],
  uwaga: 'na próbę wystarczy 5 V z USB; przy kilku serwach naraz — osobne 5 V, masa wspólna z ESP' });
const wsTasma = (nazwa, gpio, n) => ({ nazwa: 'WS2812B — ' + nazwa + ' (' + n + ' diod)', piny: [['+5V', 'ESP:5V', 'czerwony'], ['GND', 'ESP:GND', 'czarny'], ['DIN', 'ESP:GPIO' + gpio, 'zolty', '330 Ω']],
  uwaga: 'kondensator 470–1000 µF między +5V i GND przy początku taśmy; strzałki na taśmie od ESP' });
const modulI2C = (nazwa, extra = []) => ({ nazwa, piny: [['VCC', 'ESP:3V3', 'pomaranczowy'], ['GND', 'ESP:GND', 'czarny'], ['SDA', 'ESP:GPIO' + W.sda, 'niebieski'], ['SCL', 'ESP:GPIO' + W.scl, 'zielony'], ...extra] });
const ADS_B = 'ADS1115 (0x49)';
const adsB = () => modulI2C(ADS_B, [['ADDR', 'ESP:3V3', 'pomaranczowy']]);
const pca = () => modulI2C('PCA9685 (0x40)', [['OE', 'ESP:GND', 'czarny']]);
const kanalyStart = ['W ' + W.sda + ',' + W.scl];

// ---- testy (krok = klucz z STEPS w common.js; 'wspolne' = przed wszystkim) ----
// esp: 'wieza' | 'schowek' | null (bez prądu — lista do odhaczenia)
// polacz: elementy z pinami [pin elementu, 'ESP:…' albo 'Element:pin', kolor, (opcjonalnie) element po drodze]
// start: polecenia wysyłane po „Start” (przed nimi zawsze X)
// widok: odczyty na żywo; ster: przyciski i suwaki
const TESTY = [
  { id: 'i2c', krok: 'wspolne', esp: 'wieza', nazwa: 'Szyna I²C wieża ↔ blat (przez zawias)',
    opis: 'Najpierw ten test: ESP wieży szuka wszystkich modułów I²C. Brak któregoś = przewód SDA/SCL, zasilanie 3,3 V albo adres (zworka ADDR).',
    polacz: [modulI2C('MCP23017 (wieża, 0x20)', [['A0, A1, A2', 'ESP:GND', 'czarny'], ['RESET', 'ESP:3V3', 'pomaranczowy']]), adsB(),
      { nazwa: 'podciąganie I²C przy ESP', piny: [['4,7 kΩ', 'ESP:GPIO' + W.sda, 'niebieski'], ['4,7 kΩ ', 'ESP:GPIO' + W.scl, 'zielony'], ['drugie końce', 'ESP:3V3', 'pomaranczowy']],
        uwaga: 'jeśli moduły mają własne rezystory podciągające — przy 3 modułach razem wystarczą te; przez 0,5 m przewodu dodaj 4,7 kΩ przy ESP' }],
    start: [...kanalyStart, 'SCAN'],
    widok: [{ typ: 'i2c', oczekiwane: [[I2.mcp, 'MCP23017 — segmenty (wieża)'], [I2.adsB, 'ADS1115 — Słońce, Księżyc, czytnik (blat)']] }],
    ster: [{ typ: 'btn', label: 'szukaj jeszcze raz', cmd: 'SCAN' }],
    uwagi: 'Na końcu przetestuj to samo przez docelowy przewód przez rurkę zawiasu (ok. 0,5 m, 6 żył).' },

  { id: 'pasek', krok: 'wspolne', esp: 'wieza', nazwa: 'Pasek LED wieży (ściana 1)',
    opis: 'Pasek WS2812B za mlecznymi wkładkami: kolory, piksel „maszyna oddycha”, ładowanie teleportu, cykl dnia i nocy (totemy).',
    polacz: [wsTasma('pasek ściany 1', W.ws_pasek, W.n_pasek)],
    start: ['WS 0 ' + W.ws_pasek + ' ' + W.n_pasek, 'WSB 0 60', 'WSF 0 255 255 255'],
    widok: [],
    ster: [{ typ: 'ws', k: 0, kolory: [['biały', 255, 255, 255], ['czerwony', 255, 0, 0], ['zielony', 0, 255, 0], ['niebieski', 0, 0, 255], ['zgaś', 0, 0, 0]],
      anim: [['piksel góra–dół', 1], ['ładowanie (teleport)', 2], ['dzień i noc (30 s)', 3], ['tęcza', 4], ['awaria (mruganie)', 5]] }],
    uwagi: 'Każda dioda musi zmienić kolor — pierwsza ciemna = brak DIN/330 Ω; od którejś dalej ciemno = przerwa w taśmie. Jasność 60/255 trzyma prąd w granicach USB.' },

  { id: 'dzwiek', krok: 'wspolne', esp: 'wieza', nazwa: 'Dźwięk — DFPlayer + głośnik',
    opis: 'Gongi, transmisje i odgłosy maszyny. Program wysyła polecenie i pokazuje odpowiedź DFPlayera — jeśli przychodzi, oba przewody danych są dobrze.',
    polacz: [{ nazwa: 'DFPlayer Mini', piny: [['VCC', 'ESP:5V', 'czerwony'], ['GND', 'ESP:GND', 'czarny'], ['RX', 'ESP:GPIO' + W.df_tx, 'zolty', '1 kΩ'], ['TX', 'ESP:GPIO' + W.df_rx, 'bialy'], ['SPK_1', 'Głośnik 3 W:+', 'czerwony'], ['SPK_2', 'Głośnik 3 W:−', 'czarny']],
      uwaga: 'karta microSD FAT32, pliki 0001.mp3, 0002.mp3 … w głównym katalogu' }, { nazwa: 'Głośnik 3 W', piny: [['+', '', ''], ['−', '', '']] }],
    start: ['DF ' + W.df_tx + ' ' + W.df_rx, 'DFV 18'],
    widok: [{ typ: 'df' }],
    ster: [{ typ: 'df' }],
    uwagi: 'Sprawdź głośność w zamkniętym pudełku (rozpiska: tel-df). Brak odpowiedzi i brak dźwięku = zamienione RX/TX albo brak karty.' },

  { id: 'srodek', krok: 'wspolne', esp: 'wieza', nazwa: 'Serwo na środek (90°) — przed założeniem orczyka',
    opis: 'Ustawia serwo w połowie zakresu (1500 µs: 90° dla SG90, 135° dla serwa bębna 270°) i trzyma je tam. Wtedy zakładasz orczyk w położeniu z instrukcji montażu i wkręcasz śrubkę — każde serwo ma potem tyle samo ruchu w obie strony. Działa tak samo na ESP schowka (szufladka GPIO' + SCH.serwo_szufladka + ').',
    polacz: [serwo('dowolne (nóżka do wyboru niżej)', W.serwo_beben)],
    start: [],
    widok: [],
    ster: [{ typ: 'srodek', piny: [[W.serwo_beben, 'bęben (270°)'], [W.serwo_kryptex, 'klapka kryptexu'], [W.serwo_niebo, 'schowek pod niebem'], [SCH.serwo_szufladka, 'szufladka (ESP schowka)']] }],
    uwagi: 'Bez strony: w monitorze portu Arduino (115200, „Nowa linia”) wpisz SRODEK 11 albo kilka naraz: SRODEK 10,11,12. „X” albo „puść” zwalnia serwo. Serwo bez orczyka może się chwilę ustawiać — to normalne.' },

  { id: 'zdalnie', krok: 'wspolne', esp: 'wieza', nazwa: 'Wgrywanie przez Wi-Fi (zdalnie)',
    opis: 'Nowa płytka: najpierw przycisk „⬆ wgraj program (USB)” u góry strony (kablem, bez Arduino IDE). Raz przez USB zapisujesz w ESP sieć Wi-Fi i nazwę płytki (wieza / schowek). Potem nowy program wgrywasz bez kabla: Arduino IDE → Narzędzia → Port → port sieciowy „rebirth-wieza”, albo strona http://rebirth-wieza.local (plik .bin), albo jednym przyciskiem „najnowszy z GitHuba”. Hasło sieci zostaje tylko w ESP (nie w repo).',
    polacz: [], start: ['SIEC'], widok: [],
    ster: [{ typ: 'wifi' }],
    uwagi: 'Działa w tej samej sieci co komputer albo telefon (dom albo hotspot Chronos_Ekspres). „Najnowszy z GitHuba” pobiera docs/firmware/rebirth_tester.bin z GitHub Pages — potrzebny internet. ESP-NOW (korba → tryby) działa dalej, gdy obie płytki są w tej samej sieci.' },

  { id: 'zasilanie', krok: 'wspolne', esp: null, nazwa: 'Zasilanie 18650 + IP5328P',
    lista: ['Ładowanie przez USB-C z tyłu wieży (dioda modułu świeci)', 'Miernik: 5 V na wyjściu bez obciążenia (4,9–5,2 V)', 'Pod obciążeniem: pasek LED na biało + 2 serwa ruszają naraz → napięcie nie spada poniżej 4,7 V, ESP się nie resetuje', 'Klucz zasilania (pogo w ścianie 4): po wyjęciu wszystko gaśnie, po włożeniu wraca (moduł sam się budzi? jeśli nie — przycisk modułu)', 'Czas pracy: 2 h zabawy (pasek, dźwięk) na pełnych ogniwach'] },

  // ---------- AKT I ----------
  { id: 'logowanie', krok: 'logowanie', esp: null, lista: ['Sieć Chronos_Ekspres widoczna, hasło z wizytówki działa', 'QR z wizytówki otwiera grę na każdym telefonie', 'Układanka na start (ok. 4 ruchy) na 4 telefonach'] },
  { id: 'sejf', krok: 'sejf', esp: null, lista: ['6 tarcz kręci się lekko, bez przeskoków', 'Kod z glifów otwiera sejf; zły kod nie otwiera', '2 ogniwa w sejfie leżą stabilnie'] },
  { id: 'pierscienie', krok: 'pierscienie', esp: null, lista: ['3 glify na pierścieniach → zasuwka puszcza', 'Pudełko otwiera się i rozkłada bez zacięć (zawiasy sześciokątów leżą płasko)'] },
  { id: 'list', krok: 'list', esp: null, lista: ['AR na telefonie Odtwórcy rozpoznaje przypalony list', 'Rysunek wieży czytelny po odbudowie'] },

  { id: 'wieza-stoi', krok: 'labirynt', esp: 'wieza', nazwa: 'Wieża stoi — czujnik w podstawie',
    opis: 'Po wykręceniu śruby wieża staje; SS49E w podstawie widzi magnes. Leżąca = brak magnesu, stojąca = wyraźne odchylenie.',
    polacz: [hall('„wieża stoi” (podstawa)', W.hall_wieza)],
    start: ['A ' + W.hall_wieza],
    widok: [{ typ: 'hall', pin: W.hall_wieza, nazwa: 'wieża stoi' }],
    ster: [],
    lista: ['5 końcówek składa się w śrubokręt (magnesy trzymają)', 'Śrubokręt wchodzi przez kołnierz w ścianie 5 i wykręca śrubę', 'Wieża staje: czujnik pokazuje magnes, leżąca — brak'] },

  { id: 'zasieg', krok: 'antena', esp: 'wieza', nazwa: 'Zasięg — antena na dachu i panel kryptexu',
    opis: 'SS49E w kieszeni od spodu kielicha wykrywa złożoną antenę (kielich od 2026-12-28 przyjmuje ją tylko trójkątem w dół) → antena zaliczona. Klapkę otwiera serwo pod kryptexem (75°) dopiero po kodzie z trybów (autor 2026-12-29).',
    polacz: [hall('antena (pod kielichem)', W.hall_antena), serwo('klapka kryptexu', W.serwo_kryptex)],
    start: ['A ' + W.hall_antena],
    widok: [{ typ: 'hall', pin: W.hall_antena, nazwa: 'antena' }],
    ster: [{ typ: 'serwo', pin: W.serwo_kryptex, nazwa: 'klapka kryptexu', pozycje: [['zamknięta (172°)', us180(172)], ['środek 90°', us180(90)], ['otwarta (8°)', us180(8)]] }],
    uwagi: 'Od 2026-12-24 wieża jest odbita, więc serwo kręci się odwrotnie niż wcześniej. Najpierw „środek 90°” i dopiero wtedy załóż dźwignię: ma wskazywać prawie prosto na ścianę z oknem bębna (ok. 7° w stronę trybów). Pierwszy raz jedź powoli suwakiem. Zamknięta klapka stoi w martwym punkcie dźwigni — spróbuj ją podważyć palcem, nie może puścić.' },

  { id: 'kryptex', krok: 'kryptex', esp: null, lista: ['5 pierścieni 1–20 kręci się z wyczuwalnym zatrzaskiem', 'Kod z dziennika otwiera kryptex', 'Karta Atlas: aparat telefonu ją rozpoznaje i otwiera Atlas (Make → Piaskownica → „Karta Atlas”)'] },

  // ---------- AKT II ----------
  { id: 'teleport', krok: 'most', esp: 'wieza', nazwa: 'Teleport — bęben, lampka, czujnik kieszeni',
    opis: 'Serwo 270° obraca bęben na kieszenie (kąty serwa), lampka świeci nad kieszenią, SS49E pod kieszenią w oknie rozróżnia Koguta (N) i Sowę (S) i wie, że figurkę wyjęto.',
    polacz: [serwo('bęben (270°)', W.serwo_beben), hall('kieszeń w oknie bębna', W.hall_beben),
      { nazwa: 'lampka nad kieszenią (LED 5 mm)', piny: [['anoda (+)', 'ESP:GPIO' + W.lampka, 'zolty', '100 Ω'], ['katoda (−)', 'ESP:GND', 'czarny']] },
      wsTasma('pasek ściany 1', W.ws_pasek, W.n_pasek)],
    start: ['A ' + W.hall_beben, 'WS 0 ' + W.ws_pasek + ' ' + W.n_pasek, 'WSB 0 60'],
    widok: [{ typ: 'hall', pin: W.hall_beben, nazwa: 'kieszeń w oknie', znaki: 'Kogut i Sowa muszą dać przeciwne znaki' }],
    ster: [{ typ: 'serwo', pin: W.serwo_beben, nazwa: 'bęben', min: 500, max: 2500, pozycje: [['pusto 17°', us270(17)], ['bateria 57°', us270(57)], ['Kogut 131°', us270(131)], ['Sowa 190°', us270(190)], ['kapsuła 243°', us270(243)]] },
      { typ: 'pwm', pin: W.lampka, nazwa: 'lampka' },
      { typ: 'btn', label: 'pasek: ładowanie', cmd: 'WSA 0 2' }, { typ: 'btn', label: 'pasek: zgaś', cmd: 'WSA 0 0' }],
    uwagi: 'Bęben kręci się zawsze w jedną stronę: 17 → 57 → 131 → 190 → 243. W grze: bateria po antenie, Kogut po moście, Sowa po zegarach, kapsuła po planetach. Figurki i kapsuła muszą wychodzić przez okno.' },

  { id: 'zdjecie', krok: 'zdjecie', esp: null, lista: ['AR rozpoznaje wyblakłe zdjęcie, widać figurkę na półce', 'W figurce Dr Dooma (zakrętka od spodu) korba (jedna część)'] },

  { id: 'rytm', krok: 'rytm', esp: 'schowek', dowolny: true, nazwa: 'Rytm mechanizmu — tryby wystukują kod',
    opis: 'Nowa zagadka (autor 2026-12-29): po antenie koła przestają zgrzytać i wystukują kod 4 · 2 · 5 · 3. Cyfra = tyle ruchów kół, krótka przerwa między cyframi, długa po całym kodzie, potem od nowa. Gracze liczą i wpisują kod w telefonie, wtedy otwiera się panel z kryptexem.',
    polacz: [{ nazwa: 'ULN2003 (sterownik)', piny: [['IN1', 'ESP:GPIO' + SCH.step[0], 'zolty'], ['IN2', 'ESP:GPIO' + SCH.step[1], 'bialy'], ['IN3', 'ESP:GPIO' + SCH.step[2], 'niebieski'], ['IN4', 'ESP:GPIO' + SCH.step[3], 'zielony'], ['+', 'ESP:3V3', 'pomaranczowy'], ['−', 'ESP:GND', 'czarny']],
      uwaga: 'tak samo jak w teście silnika; dwa piny bez „−” i „+” połączone ze sobą. Plus z 3V3 tylko na próbę, w gotowej grze 5 V' }],
    rysunek: 'img/silnik_uln2003.png',
    start: ['STEP ' + SCH.step.join(',')],
    widok: [{ typ: 'st' }],
    ster: [{ typ: 'rytm' }],
    uwagi: 'Potrzebny program testowy 2026-12-29b albo nowszy; gdy zobaczysz „nie znam: STEPR”, wgraj nowy („wgraj program TESTOWY (USB)”). Najlepsza próba: załóż pleksę, kliknij „kod-niespodzianka” i policz z miejsca gracza.' },

  { id: 'korba', krok: 'zegary', esp: 'wieza', nazwa: 'Zegary — korba (KY-040) w wieży',
    opis: 'Enkoder na osi korby: kliki i kierunek. Z zaznaczonym „wysyłaj do schowka” wieża wysyła kliki przez ESP-NOW — drugi ESP (schowek, test „tryby”) kręci silnikiem.',
    polacz: [{ nazwa: 'KY-040 (korba)', piny: [['+', 'ESP:3V3', 'pomaranczowy'], ['GND', 'ESP:GND', 'czarny'], ['CLK', 'ESP:GPIO' + W.enc_clk, 'zolty'], ['DT', 'ESP:GPIO' + W.enc_dt, 'bialy'], ['SW', '', '']], uwaga: 'SW (przycisk) niepodłączony' }],
    start: ['ENC ' + W.enc_clk + ' ' + W.enc_dt],
    widok: [{ typ: 'enc' }],
    ster: [{ typ: 'btn', label: 'wysyłaj do schowka (ESP-NOW)', cmd: 'NOW 1' }, { typ: 'btn', label: 'nie wysyłaj', cmd: 'NOW 0' }],
    uwagi: 'Jeden klik = 4 zmiany stanu (EC11). Jeśli kierunek odwrotny — zamień CLK i DT.' },

  { id: 'korba_silnik', krok: 'zegary', esp: 'wieza', dowolny: true, nazwa: 'Korba kręci trybami — na jednym ESP',
    opis: 'Próba na biurku (autor 2026-12-29): korba i silnik na tej samej płytce, bez drugiego ESP. Kręcisz korbą, a silnik idzie za nią w obie strony. W gotowej grze korba jest w wieży, a silnik w schowku i kliki idą przez radio.',
    polacz: [{ nazwa: 'KY-040 (korba)', piny: [['+', 'ESP:3V3', 'pomaranczowy'], ['GND', 'ESP:GND', 'czarny'], ['CLK', 'ESP:GPIO' + W.enc_clk, 'zolty'], ['DT', 'ESP:GPIO' + W.enc_dt, 'bialy'], ['SW', '', '']], uwaga: 'SW (przycisk) niepodłączony' },
      { nazwa: 'ULN2003 (sterownik)', piny: [['IN1', 'ESP:GPIO' + SCH.step[0], 'zolty'], ['IN2', 'ESP:GPIO' + SCH.step[1], 'bialy'], ['IN3', 'ESP:GPIO' + SCH.step[2], 'niebieski'], ['IN4', 'ESP:GPIO' + SCH.step[3], 'zielony'], ['+', 'ESP:3V3', 'pomaranczowy'], ['−', 'ESP:GND', 'czarny']],
        uwaga: 'silnik we wtyczkę sterownika; dwa piny bez „−” i „+” połączone ze sobą. Plus z 3V3 tylko na tę próbę (sprawdzone 2026-12-28), w gotowej grze 5 V' }],
    rysunek: 'img/korba_silnik.png',
    start: ['ENC ' + W.enc_clk + ' ' + W.enc_dt, 'STEP ' + SCH.step.join(','), 'STEPL 64'],
    widok: [{ typ: 'enc' }, { typ: 'st' }],
    ster: [{ typ: 'btn', label: 'za korbą', cmd: 'STEPL 64' }, { typ: 'btn', label: 'za korbą, odwrotnie', cmd: 'STEPL -64' }, { typ: 'btn', label: 'szybciej (2×)', cmd: 'STEPL 128' }, { typ: 'btn', label: 'nie za korbą', cmd: 'STEPL 0' }, { typ: 'btn', label: '¼ obrotu bez korby →', cmd: 'STEPM 1024 2' }],
    uwagi: 'Potrzebny program testowy z 29.12 albo nowszy. Gdy w komunikatach zobaczysz „nie znam: STEPL”, wgraj nowy program: przycisk „wgraj program TESTOWY (USB)” na górze strony. Jeden klik korby = 1/64 obrotu silnika; przy szybkim kręceniu silnik dogania korbę z opóźnieniem.' },

  { id: 'tryby', krok: 'zegary', esp: 'schowek', nazwa: 'Tryby w schowku — silnik 28BYJ-48',
    opis: 'Od zalogowania do „Zegarów” tryby się ZACINAJĄ (autor 2026-12-21): szarpną trochę do przodu, cofną, czasem zadrżą w miejscu i stoją — jakby coś w maszynie trzymało. Za korbą do końca „Zegarów”, potem tryby kręcą się same: co 1 s mały skok jak wskazówka sekundowa; gdy reaktor pracuje — co 0,5 s (2× szybciej), w czasie awarii stoją. Od 2026-12-18 pod pleksą 9 kół (8 planet + Pluton).',
    polacz: [{ nazwa: 'ULN2003 (sterownik)', piny: [['IN1', 'ESP:GPIO' + SCH.step[0], 'zolty'], ['IN2', 'ESP:GPIO' + SCH.step[1], 'bialy'], ['IN3', 'ESP:GPIO' + SCH.step[2], 'niebieski'], ['IN4', 'ESP:GPIO' + SCH.step[3], 'zielony'], ['+ (5–12 V)', 'ESP:5V', 'czerwony'], ['−', 'ESP:GND', 'czarny']],
      uwaga: 'silnik 28BYJ-48 we wtyczkę ULN2003 (5 żył); dwa piny zasilania bez „−” i „+” połączone zworką albo przewodzikiem. SPRAWDZONE 2026-12-28: silnik kręci się dobrze; na biurku plus sterownika szedł z 3V3, bo pin 5V tego ESP nie daje napięcia z USB' }],
    rysunek: 'img/silnik_uln2003.png',
    start: ['STEP ' + SCH.step.join(',')],
    widok: [{ typ: 'st' }, { typ: 'now' }],
    ster: [{ typ: 'btn', label: '¼ obrotu →', cmd: 'STEPM 1024 2' }, { typ: 'btn', label: '¼ obrotu ←', cmd: 'STEPM -1024 2' }, { typ: 'btn', label: 'skokowo co 1 s', cmd: 'STEPT 1' }, { typ: 'btn', label: 'reaktor: co 0,5 s', cmd: 'STEPT 500' }, { typ: 'btn', label: 'zgrzyt (po zalogowaniu)', cmd: 'STEPZ 1' }, { typ: 'btn', label: 'stop zgrzytu', cmd: 'STEPZ 0' }, { typ: 'btn', label: 'stop skoków', cmd: 'STEPT 0' },
      { typ: 'btn', label: 'za korbą (odbieraj ESP-NOW)', cmd: ['NOW 2', 'STEPK 64'] }, { typ: 'btn', label: 'nie za korbą', cmd: ['STEPK 0', 'NOW 0'] }],
    uwagi: 'Za korbą: na ESP wieży test „korba” z „wysyłaj do schowka”, tu „za korbą” — licznik ESP-NOW rośnie przy kręceniu. SPRAWDZONE 2026-12-29 na dwóch ESP32-S3 (bez zapisanej sieci Wi-Fi). Obie płytki muszą być bez sieci albo w tej samej sieci, inaczej się nie słyszą.' },

  // ---------- AKT III ----------
  { id: 'totemy', krok: 'totemy', esp: 'wieza', nazwa: 'Totemy — pola Słońce i Księżyc, pierścienie LED',
    opis: 'SS49E pod polami (przez ADS1115) widzą magnes w totemie: Kogut N na Słońce, Sowa S na Księżyc. Wokół pól pierścienie WS2812B 12 diod (od 2026-12-16 zamiast COB) — w łańcuchu danych blatu za pierścieniem rdzenia: rdzeń 0–15, Słońce 16–27, Księżyc 28–39.',
    polacz: [adsB(), hallAds('pole Słońce', ADS_B, 0), hallAds('pole Księżyc', ADS_B, 1), wsTasma('rdzeń → Słońce → Księżyc (DOUT do DIN następnego)', W.ws_blat, W.n_rdzen + 2 * W.n_totem)],
    start: [...kanalyStart, 'ADS ' + I2.adsB, 'WS 1 ' + W.ws_blat + ' ' + (W.n_rdzen + 2 * W.n_totem), 'WSB 1 80',
      ...Array.from({ length: W.n_totem }, (_, i) => 'WSP 1 ' + (W.n_rdzen + i) + ' 255 150 50'),
      ...Array.from({ length: W.n_totem }, (_, i) => 'WSP 1 ' + (W.n_rdzen + W.n_totem + i) + ' 170 200 255')],
    widok: [{ typ: 'hall', ads: I2.adsB, ch: 0, nazwa: 'Słońce' }, { typ: 'hall', ads: I2.adsB, ch: 1, nazwa: 'Księżyc', znaki: 'Kogut i Sowa muszą dać przeciwne znaki' }],
    ster: [{ typ: 'ws', k: 1, kolory: [['ciepły (wszystkie)', 255, 150, 50], ['zimny (wszystkie)', 170, 200, 255], ['zgaś', 0, 0, 0]], anim: [['po kolei', 1], ['rozruch (ładowanie)', 2]] }],
    uwagi: 'Po starcie: pierścień Słońca ciepły, Księżyca zimny (rdzeń zgaszony). „Po kolei” sprawdza kolejność w łańcuchu. Totem przez 1 mm blatu: odchylenie wyraźne, inny totem — znak przeciwny.' },

  { id: 'szufladka', krok: 'planety', esp: 'schowek', nazwa: 'Szufladka z kołem-kluczem (serwo SG90)',
    opis: 'Po planetach (od 2026-12-23) serwo w bocznym trójkącie schowka wypycha szufladkę o ok. 18 mm (po stronie wieży).',
    polacz: [serwo('szufladka', SCH.serwo_szufladka)],
    start: [],
    widok: [],
    ster: [{ typ: 'serwo', pin: SCH.serwo_szufladka, nazwa: 'szufladka', pozycje: [['schowana 0°', us180(0)], ['wysunięta 180°', us180(180)]] }],
    uwagi: 'Orczyk ma wolne 0–180°. Szufladka musi wyjechać sama i dać się wyjąć palcem za wycięcie.' },

  { id: 'sloty', krok: 'kola', esp: 'schowek', nazwa: 'Baterie z pierwiastków — 7 slotów',
    opis: 'Rozpoznawanie baterii po rezystorze (ADC) i płomień w baterii (PWM). Rozpoznana bateria od razu migocze. Kolejność gry: BI HF DY PR RU na miejscach 1–5.',
    polacz: [{ nazwa: 'slot 1 (tak samo 2–7, nóżki w tabeli)', piny: [['plus baterii (A)', 'ESP:GPIO' + SCH.slotA[0], 'czerwony'], ['minus baterii (B)', 'ESP:GPIO' + SCH.slotB[0], 'czarny'], ['10 kΩ z B do 3,3 V', 'ESP:3V3', 'pomaranczowy']],
      uwaga: 'w baterii: LED biała + 22 Ω (świecenie) i Rx + 1N4148 (rozpoznawanie) — jak w karcie TEST BATERII na stronie Make' }],
    tabela: [['slot', 1, 2, 3, 4, 5, 6, 7], ['A (+, PWM)', ...SCH.slotA], ['B (−, ADC)', ...SCH.slotB]],
    tabele: [TAB_REZ],
    start: ['SLOT ' + SCH.slotA.join(',') + ' ' + SCH.slotB.join(',')],
    widok: [{ typ: 'sloty' }],
    ster: [],
    uwagi: '„?” i ok. 2940 mV = zamienione rezystory (przy LED ma być 22 Ω, przy 1N4148 Rx pierwiastka) — nie włączaj wtedy „świeć we wszystkich”. Inny odczyt daleko od tabeli (> 90 mV) = zły rezystor albo odwrotnie wpięta bateria. Pusty slot musi pokazywać ok. 3100 mV — jeśli pokazuje 0–900 mV i skacze, B nie ma rezystora 10 kΩ do 3,3 V (wejście „pływa”). Bateria liczy się po 3 takich samych odczytach. „Świeć we wszystkich” zapala diody bez rozpoznawania (test samej diody). Lista „światło” pokazuje 3 rodzaje świecenia także na jednej baterii (wymaga programu 2026-12-23).' },

  // ~~diody przy slotach~~ — od 2026-12-21 (autor) nie ma: wystarczy, że zaświeci się bateria

  { id: 'czytnik', krok: 'kola', esp: 'wieza', nazwa: 'Czytnik kapsuły (SS49E + pierścień LED)',
    opis: 'Od 2026-12-16 bez klocka: trzeci pierścień WS2812B 12 diod pod wierzchem segmentu 2 (diody 40–51 łańcucha blatu, za Księżycem), SS49E w środku. Na blacie nic nie jest zaznaczone — gdzie położyć kapsułę, pokazuje światło. Zawsze ten sam biegun.',
    polacz: [adsB(), hallAds('czytnik kapsuły', ADS_B, 2), wsTasma('… → Księżyc → pierścień próbki (DOUT do DIN następnego)', W.ws_blat, W.n_rdzen + 3 * W.n_totem)],
    start: [...kanalyStart, 'ADS ' + I2.adsB, 'WS 1 ' + W.ws_blat + ' ' + (W.n_rdzen + 3 * W.n_totem), 'WSB 1 80',
      ...Array.from({ length: W.n_totem }, (_, i) => 'WSP 1 ' + (W.n_rdzen + 2 * W.n_totem + i) + ' 120 255 120')],
    widok: [{ typ: 'hall', ads: I2.adsB, ch: 2, nazwa: 'czytnik' }],
    ster: [],
    lista: ['Szkatułka: koło-klucz wchodzi w szczelinę tylko logo do góry', 'Ok. 2 obroty → wieczko się unosi; zamykanie odwrotnie', '3 kółka z magnesem zdejmują się z wieczka i ciągną suwaki klapki slotów', 'Klapka slotów: 3 suwaki na fazach z płytki + pokrętło 60° → rygle chowają się'] },

  { id: 'segmenty', krok: 'tabliczki', esp: 'wieza', nazwa: 'Tabliczki — 9 segmentów (mikroprzełączniki)',
    opis: 'Mikroprzełącznik za każdym segmentem przez MCP23017. Segment w górze = wciśnięty (0).',
    polacz: [modulI2C('MCP23017 (wieża, 0x20)', [['A0, A1, A2', 'ESP:GND', 'czarny'], ['RESET', 'ESP:3V3', 'pomaranczowy']]),
      { nazwa: 'mikroprzełącznik × 9', piny: [['COM', 'ESP:GND', 'czarny'], ['NO', 'MCP23017 (wieża, 0x20):GPA0–7, GPB0', 'zolty']], uwaga: 'podciąganie wewnętrzne MCP — bez rezystorów; ściany 0, 2, 3 … 9 → GPA0 … GPA7, GPB0' }],
    start: [...kanalyStart, 'MCP ' + I2.mcp],
    widok: [{ typ: 'mcp', adr: I2.mcp, bity: [[0, 'ściana 0'], [1, 'ściana 2'], [2, 'ściana 3'], [3, 'ściana 4'], [4, 'ściana 5'], [5, 'ściana 6'], [6, 'ściana 7'], [7, 'ściana 8'], [8, 'ściana 9']] }],
    ster: [],
    uwagi: 'Każdy segment: w dole „puszczony”, w górze „wciśnięty”, bez drgań przy lekkim stuknięciu.' },

  // ---------- AKT IV ----------
  { id: 'planety', krok: 'planety', esp: null, lista: ['Karta Atlas przed aparatem Astronoma otwiera Atlas nieba', 'Na innym telefonie karta milczy', 'Planety na mapie nieba przesuwa inny gracz, u Astronoma są niedostępne', 'AR planet trzyma się obrazu nieba na klapie (segmenty 3+4, pod kątem ok. 42°)'] },
  { id: 'niebo', krok: 'planety', esp: 'wieza', nazwa: 'Schowek pod niebem — zamek klapy (serwo SG90)',
    opis: 'Klapa z obrazem nieba na segmentach 3+4. Krótkie ramię orczyka (ok. 10 mm) wchodzi pod wargę haka klapy: 0° = zamknięte, ok. 120° = otwarte — sprężynki z długopisu uchylają klapę. Pod klapą list z 30 tytułami.',
    polacz: [serwo('zamek klapy nieba', W.serwo_niebo)],
    start: [],
    widok: [],
    ster: [{ typ: 'serwo', pin: W.serwo_niebo, nazwa: 'zamek klapy', pozycje: [['zamknięte 0°', us180(0)], ['środek 90°', us180(90)], ['otwarte 120°', us180(120)]] }],
    uwagi: 'Montaż orczyka: serwo na 0°, orczyk pod wargą haka (zamknięta klapa nie daje się podnieść palcem). Potem 120° — klapa uchyla się sama. Przewód serwa wnęką segmentu 3 przez zawias 2|3 do wieży.' },
  { id: 'rdzen', krok: 'zaplon', esp: 'wieza', nazwa: 'Rdzeń — pierścień LED (rozruch reaktora)',
    opis: 'Po zapłonie reaktor rusza: pierścień WS2812B pod kopułą rdzenia rozświetla się i gaśnie (awaria); przy pracy reaktora pasek wieży pulsuje 2× szybciej. Od 2026-12-18 rdzeń z kopułą i fiolką stoi na przednim sześciokącie (zamek pod spodem); dane z wieży przez zawias do blatu.',
    polacz: [wsTasma('pierścień rdzenia', W.ws_blat, W.n_rdzen)],
    start: ['WS 1 ' + W.ws_blat + ' ' + W.n_rdzen, 'WSB 1 60', 'WSA 1 2'],
    widok: [],
    ster: [{ typ: 'ws', k: 1, kolory: [['biały', 255, 255, 255], ['złoty', 255, 170, 40], ['zgaś', 0, 0, 0]], anim: [['rozruch (ładowanie)', 2], ['tęcza', 4], ['awaria', 5]] }],
    uwagi: 'Wszystkie 16 diod świeci równo; „awaria” mruga wolno i gaśnie (bez stroboskopu).' },
  { id: 'fiolka', krok: 'zaplon', esp: 'wieza', nazwa: 'Rdzeń — wysuwanie fiolki (serwo SG90)',
    opis: 'Dźwignia na serwie przesuwa popychacz o ok. 15 mm, a fiolka z zaślepką wychodzi z otworu na ok. 14,5 mm. Nóżka GPIO' + W.serwo_fiolka + ', ta sama co w programie gry (od 2026-12-24).',
    polacz: [serwo('fiolka rdzenia', W.serwo_fiolka)],
    start: [],
    widok: [],
    ster: [{ typ: 'serwo', pin: W.serwo_fiolka, nazwa: 'fiolka', min: us180(5), max: us180(175), pozycje: [['środek 90°', us180(90)], ['koniec A 5°', us180(5)], ['koniec B 175°', us180(175)]] }],
    uwagi: 'Najpierw „środek”, wtedy załóż dźwignię sworzniem do góry i przykręć. Potem suwakiem powoli do końca A i B: jeden chowa fiolkę, drugi ją wysuwa. Gdy serwo buczy albo coś trze — „puść”.' },
  { id: 'awaria', krok: 'awaria', esp: 'schowek', nazwa: 'Awaria reaktora — mruganie i GD',
    opis: 'Wszystko mruga i gaśnie; potem GD na miejsce 6. Test: sloty rozpoznają GD na 6 (od 2026-12-21 bez diod przy slotach — świecą same baterie).',
    polacz: [],
    start: ['SLOT ' + SCH.slotA.join(',') + ' ' + SCH.slotB.join(',')],
    widok: [{ typ: 'sloty', awaria: true }],
    ster: [] },
  { id: 'reaktor', krok: 'reaktor', esp: null, lista: ['Tkanina na podłodze, 4 karty na polach ze znakami', 'Wszyscy naraz przez telefony — brama czasu się otwiera'] },
  { id: 'final', krok: 'final', esp: null, lista: ['Wiadomość z 2059 z imionami graczy na wszystkich telefonach'] },
];
