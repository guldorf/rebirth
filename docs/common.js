'use strict';
/* REBIRTH — wspólny kod strony gracza i panelu:
   konfiguracja, synchronizacja stanu, definicje gry, dźwięki, rysunek mechanizmu sejfu. */

// 1) Firebase: projekt "rebirth" (rebirth-dd1de), Realtime Database w Belgii.
//    Klucz apiKey aplikacji webowej jest publiczny z założenia; dostęp do danych pilnują reguły bazy (database.rules.json).
//    Ustaw na null, żeby wrócić do TRYBU DEMO (stan tylko w tej przeglądarce). ?demo=1 w adresie robi to samo.
const FIREBASE_CONFIG = (new URLSearchParams(location.search)).get('demo') === '1' ? null : {
  apiKey: 'AIzaSyD_qrKa_WyuTuCzFHqa3dFviqF_NZVr3ck',
  authDomain: 'rebirth-dd1de.firebaseapp.com',
  databaseURL: 'https://rebirth-dd1de-default-rtdb.europe-west1.firebasedatabase.app',
  projectId: 'rebirth-dd1de',
  storageBucket: 'rebirth-dd1de.firebasestorage.app',
  messagingSenderId: '41759849913',
  appId: '1:41759849913:web:44f930bcd3e615ea130a68',
};

// Jedna baza może trzymać kilka rozgrywek: ?g=nazwa w adresie (domyślnie "rebirth").
const GAME_ID = ((new URLSearchParams(location.search)).get('g') || 'rebirth').replace(/[^a-z0-9_-]/gi, '') || 'rebirth';

// Gracze: 3 lub 4 miejsca. Imiona, liczbę graczy i talenty wpisuje mistrz gry w panelu; mechanizm sejfu widzi Logik.
const ROLES = {
  g1: { n: 1, color: '#5b8fd6' },
  g2: { n: 2, color: '#d2544f' },
  g3: { n: 3, color: '#a77bd6' },
  g4: { n: 4, color: '#3faf7f' },
};
const ROLE_KEYS = ['g1', 'g2', 'g3', 'g4'];
const pname = (k, meta) => ((meta && meta.names && meta.names[k]) || '').trim() || ('Gracz ' + ROLES[k].n);
// Liczba graczy: 3 albo 4 (meta/count, ustawia mistrz gry). Przy 3 grają Gracz 1–3.
const playerCount = meta => (meta && +meta.count === 3 ? 3 : 4);
const activeRoles = meta => ROLE_KEYS.slice(0, playerCount(meta));
// Ukryte talenty. Mistrz gry daje każdemu graczowi jeden talent (meta/talentMain = { g1: 'logik', ... }).
// Przy 3 graczach czwarty talent dostaje losowo jedna z osób, więc ktoś ma dwa talenty.
// Pełny przydział: meta/talentOwner = { talent: rola }.
// Gracz poznaje talent, gdy ten „się obudzi” przy zagadce (meta/awakened/{rola}/{talent} = czas).
const TALENTS = {
  logik:       { name: 'Logik',                desc: 'widzi mechanizm sejfu i kieruje resztą' },
  odtworca:    { name: 'Odtwórca przeszłości', desc: 'odbudowuje spalony list' },
  konstruktor: { name: 'Fizyk',                desc: 'rozumie światło i materię' },   // klucz zostaje „konstruktor” (zapisane gry)
  astronom:    { name: 'Astronom',             desc: 'odczytuje znaki na tabliczkach wieży' },
};
const TALENT_KEYS = Object.keys(TALENTS);
// karty talentów na finał (tkanina): symbol karty = symbol pola na tkaninie; kolejność = karty I–IV w tkanina.html
const TALENT_ZNAK = { logik: 'klepsydra', odtworca: 'oko', konstruktor: 'atom', astronom: 'planeta' };
// poprawny przydział: każdy talent ma grającą osobę i każdy grający ma co najmniej jeden talent
const validOwners = (o, meta) => { const act = activeRoles(meta); return !!o && TALENT_KEYS.every(t => act.includes(o[t])) && act.every(k => TALENT_KEYS.some(t => o[t] === k)); };
function talentOwners(meta) {
  if (meta && validOwners(meta.talentOwner, meta)) return meta.talentOwner;
  const old = meta && meta.talents;                         // starszy zapis: rola -> talent (4 graczy)
  if (old) { const o = {}; ROLE_KEYS.forEach(k => { if (TALENTS[old[k]]) o[old[k]] = k; }); if (validOwners(o, meta)) return o; }
  // brak przydziału: Logik = dawny meta.viewer (albo Gracz 3), reszta po kolei
  const act = activeRoles(meta), v = meta && act.includes(meta.viewer) ? meta.viewer : act[2];
  const rest = act.filter(k => k !== v), o = { logik: v };
  TALENT_KEYS.slice(1).forEach((t, i) => { o[t] = rest[i % rest.length]; });
  return o;
}
const whoHas = (talent, meta) => talentOwners(meta)[talent];
const talentsOfRole = (k, meta) => TALENT_KEYS.filter(t => whoHas(t, meta) === k);
const hasTalent = (k, talent, meta) => whoHas(talent, meta) === k;
const talentOf = (k, meta) => talentsOfRole(k, meta)[0];
const viewerOf = meta => whoHas('logik', meta);
const talentNames = (k, meta) => talentsOfRole(k, meta).map(t => TALENTS[t].name).join(' + ');
// kiedy talent się obudził (0 = jeszcze nie); bez talentu = najwcześniejszy z talentów tej osoby
function awakenedAt(k, meta, talent) {
  const a = meta && meta.awakened && meta.awakened[k];
  if (!a || typeof a !== 'object') return 0;
  const ts = (talent ? [talent] : talentsOfRole(k, meta)).filter(t => hasTalent(k, t, meta) && a[t]);
  return ts.length ? Math.min(...ts.map(t => a[t])) : 0;
}
// tarcze sejfu: dzielą się po równo między osoby bez mechanizmu (przy 4 graczach po 2, przy 3 po 3)
function dialOwners(meta) {
  const o = activeRoles(meta).filter(k => k !== viewerOf(meta));
  return [0, 1, 2, 3, 4, 5].map(i => o[i % o.length]);
}
const myDials = (k, meta) => dialOwners(meta).map((o, i) => (o === k ? i : -1)).filter(i => i >= 0);

// Kolejność gry (wersja 3): 16 kroków w 4 aktach (ZAGADKI.md). Krok odblokowuje się dopiero, gdy poprzedni jest rozwiązany,
// więc zagadka talentu (np. pierścień planet Astronoma) nie jest dostępna wcześniej.
// who = talent z kluczem do zagadki, awake = tu ten talent się budzi. Stan: puzzles/{key} = { status: 'solved', t }.
// Logowanie jest pierwszym krokiem (QR z wizytówki Chronos Ekspres) — zalicza je zalogowanie wszystkich.
// Sieć maszyny = prawdziwe Wi-Fi: hotspot z komórki mistrza gry (decyzja 2026-12-01), nazwa z wizytówki Chronos Ekspres, hasło = numer, który podaje kurierka.
// wStronie: true włącza z powrotem udawaną listę sieci w stronie gry (ekran s-wifi w index.html).
const WIFI = { ssid: 'Chronos_Ekspres', haslo: '205920360', wStronie: false };
// Zegary, które kłamią (wersja z korbką): A, B, C = trzej pierwsi gracze, spieszą się o 2x, 5x, 4x minut.
// Korba jest fizyczna (jedna część, gracze wyjmują ją z figurki Dooma i nakładają na oś w boku wieży): wieża liczy jej obroty i zapisuje zegary/korbka (minuty 0–719, 1 obrót = 1 h).
// Wskazówki widzi w AR czwarty gracz (przy 3 graczach gracz A). logo = godzina z logo Chronos Ekspres (minuty 0–719).
// Finał: ósmy, zapomniany pierwiastek (z trzech „zmyłek” — dopiero teraz okazuje się potrzebny)
// Teleport w wieży (kolejność wersja 4, 2026-12-06): dostawę uruchamia gra sama po kroku „po”. Wieża: „Międzyczasowa paczka.
// Przygotuj się na odbiór.” → szum przesyłu, pasek LED napełnia się na zielono → „Paczka dotarła.” → bęben (serwo 270°) obraca się, lampka.
// Dźwięki: lektor/teleport_tts.ps1 + lektor/teleport.js → docs/audio/teleport_1_odbior / _2_przesyl / _3_dotarla.wav, całość teleport.wav.
const TELEPORT = { audio: 'audio/teleport.wav', dostawy: [{ po: 'antena', co: '1 bateria' }, { po: 'most', co: 'Kogut' }, { po: 'zegary', co: 'Sowa' }, { po: 'planety', co: 'kapsuła z próbką' }] };   // 2026-12-23 (autor): kapsuła dopiero po planetach, razem z kołem-kluczem, tuż przed bateriami
// 2026-12-13: kapsuła w teleporcie, 6 baterii w szkatułce (mikrofalówka)
// 2026-12-14 (autor): koło-klucz szkatułki nie z teleportu — wysuwa je szufladka w bocznym trójkącie schowka z trybami (serwo); od 2026-12-23 (autor) po planetach, tuż przed bateriami.
// ESP schowka otwiera ją, gdy puzzles/planety = solved albo na cmd/szufladka (przycisk w panelu).
const SZUFLADKA = { po: 'planety', co: 'koło-klucz do szkatułki (szufladka w bocznym trójkącie schowka z trybami, po stronie wieży)', cmd: 'cmd/szufladka' };
const teleportPo = key => { const i = TELEPORT.dostawy.findIndex(d => d.po === key); return i < 0 ? null : { n: i + 1, co: TELEPORT.dostawy[i].co }; };
const OSTATNI = { z: 64, nazwa: 'Gadolin', sym: 'GD', miejsce: 6 };   // miejsce w szeregu (decyzja autora 2026-12-08: przy awarii GD wchodzi jako szósty, za RU, bez przepinania; siódme miejsce zostaje puste); symbole WIELKIMI literami (zmyłka: wyglądają jak litery do słowa)
const ZEGARY = { logo: 3 * 60 + 35, mnoz: [2, 5, 4], xy: [10, 15, 20] };
// Most w czasie — fale światła (krok 8, klucz 'most'; autor 2026-12-13, zastępuje fuzję pierwiastków): 4 fale muszą przejść
// przez portal na brzeg 2059, zanim zamknie się po 17 minutach. Najwyżej dwie naraz, w tempie wolniejszej, zawsze przez jedyną
// soczewkę, która musi wrócić. Czas fali = liczba grzbietów na tabliczce (czerwona 1, żółta 2, zielona 5, fioletowa 10).
// Rozwiązanie: cz+ż tam (2), cz wraca (1), zi+fi tam (10), ż wraca (2), cz+ż tam (2) = 17.
// most/{ s: {r, y, g, v: 0 = teraz, 1 = 2059}, so: strona soczewki, t: minuty, ruchy: ['ry', 'r', …], ost: {ruchy, t, tt} }
const MOST = { limit: 17, fale: [
  { k: 'r', n: 'czerwona', t: 1, kol: '#e0452f' }, { k: 'y', n: 'żółta', t: 2, kol: '#f2c230' },
  { k: 'g', n: 'zielona', t: 5, kol: '#3fae5a' }, { k: 'v', n: 'fioletowa', t: 10, kol: '#8a4fd0' } ] };
const mostFala = k => MOST.fale.find(f => f.k === k);
const zegaryRole = meta => { const a = activeRoles(meta); return { clocks: a.slice(0, 3), crank: a[3] || a[0] }; };
// Zapłon reaktora (autor 2026-12-15): zagadka matematyczna Logika. Hasło IKCELUG, potem warunki rozdzielone między telefony
// (warunek i → gracz activeRoles[i % liczba graczy]); kod zapłonu Os Nb / Re Ir. Jedno rozwiązanie: Os 9, Re 3, Nb 6, Ir 4.
const ZAPLON = { haslo: 'IKCELUG', kod: ['96', '34'], warunki: [
  'Każdy z czterech pierwiastków to inna cyfra.', 'Iryd (Ir) jest większy niż 3.', 'Osm (Os) minus iryd (Ir) daje więcej niż 3.',
  'Iryd (Ir) jest mniejszy niż 5.', 'Niob (Nb) jest dwa razy większy niż ren (Re).', 'Osm (Os) to nie 8.', 'Niob (Nb) jest większy niż 3, ale mniejszy niż 8.' ] };
// Rytm mechanizmu (pomysł autora 2026-12-29): po antenie tryby w schowku przestają zgrzytać i wystukują kod — cyfra = tyle ruchów kół,
// krótka przerwa między cyframi, długa na końcu, potem od nowa. Ten sam kod i czasy: esp32/rebirth_gra/schowek.h (RYTM_…).
const RYTM = { kod: '4253' };
const ACTS = ['Przebudzenie', 'Echo przeszłości', 'Niebo i światło', 'Serce maszyny'];   // 2026-12-23: totemy, tabliczki i planety = akt III, baterie otwierają akt IV
const STEPS = [
  { key: 'logowanie',   act: 0, name: 'Logowanie',            how: 'na starcie: sieć Chronos_Ekspres (hasło = numer z wizytówki kurierki), adres gry z QR na wizytówce; każdy telefon: układanka (ok. 4 ruchy)' },
  { key: 'sejf',        act: 0, name: 'Sejf czasu',           how: '6 tarcz, 2 ogniwa → kod 6 cyfr = 3 liczby dwucyfrowe (numery glifów na tkaninie, w którą zawinięto paczkę)', who: 'logik', awake: true },
  { key: 'pierscienie', act: 0, name: 'Pierścienie',          how: 'liczby z sejfu → 3 glify z tkaniny (rozsypane numery) → pierścienie z konstelacjami → pudełko się otwiera i rozkłada' },
  { key: 'list',        act: 0, name: 'Przypalony list',      how: 'po rozłożeniu pudełka owinięty wokół leżącej wieży, przewiązany sznurkiem; AR: 7 × przycisk SCAN (laser poziomo i pionowo) odbudowuje spaloną część → rysunek techniczny wieży bez końcówek: wieża sama jest anteną, przypatrzcie się jej', who: 'odtworca', awake: true },
  { key: 'labirynt',    act: 0, name: 'Śrubokręt z anteny',               how: '5 złotych końcówek z co drugiej ścianki wieży (dziesięciokąt; wszystkie jednakowe, trójkątny czop i gniazdo, magnesy) składają się w śrubokręt; w otwór ze złotym kołnierzem → wykręcić śrubę → wieża staje (klucz labirynt z wcześniejszej wersji)' },
  { key: 'antena',      act: 0, name: 'Zasięg',               how: 'po postawieniu wieży transmisja się rwie: SŁABY ZASIĘG; antenę z 5 końcówek trzeba zamontować na szczycie wieży (puste gniazdo na środku dachu) → czujnik Halla ją wykrywa, sygnał wraca; teleport w wieży — próba bez deflektora (dostawa 1): 1 bateria, gracze jeszcze nie wiedzą po co' },
  { key: 'rytm',        act: 0, name: 'Rytm mechanizmu',      how: 'autor 2026-12-29: po antenie tryby w schowku przestają zgrzytać i wystukują kod 4 · 2 · 5 · 3 (cyfra = liczba ruchów kół, ok. 2 s przerwy między cyframi, 5 s po całym kodzie, w kółko); Zegarmistrz nie podaje kodu na głos; gracze liczą i wpisują 4 cyfry na dowolnym telefonie → serwo otwiera panel wieży, za nim kryptex i strona z dziennika; koła znowu zgrzytają, aż do korby' },
  { key: 'kryptex',     act: 0, name: 'Kryptex',              how: 'za panelem wieży otwartym przez serwo (po kodzie z trybów): kryptex (5 pierścieni 1–20) + strona z dziennika + karta Atlas (druk 3D); kod = numery błędnych słów w dzienniku Zegarmistrza (11 10 8 3 15) → wyblakłe zdjęcie' },
  { key: 'most',        act: 1, name: 'Most w czasie',        how: 'autor 2026-12-13 (zamiast fuzji): 4 fale światła (płaskie tabliczki z nitkami, ikona fali: czerwona 1, żółta 2, zielona 5, fioletowa 10 grzbietów = minut) muszą przejść przez portal na brzeg 2059 w 17 min; najwyżej dwie naraz, w tempie wolniejszej, zawsze przez jedyną soczewkę, która musi wrócić; tabliczki i soczewkę gracze przekładają obok stołu, bez mostu i gniazd na planszy (autor 2026-12-13); przejścia na telefonach (wspólny stan most/); Fizyk budzi się i wie, że grzbiety = minuty; udane przejście → deflektor pełen światła → teleport w wieży: Kogut' },
  { key: 'zdjecie',     act: 1, name: 'Wyblakłe zdjęcie',     how: 'AR: 7 × SCAN → zdjęcie pokoju jak rysunek, zakreślona figurka Dr Dooma na półce → w schowku od spodu (zakrętka) korba (jedna część)', who: 'odtworca' },
  { key: 'zegary',      act: 1, name: 'Zegary, które kłamią', how: 'zegary A–C spieszą się o 2x, 5x, 4x; korba z figurki nałożona na oś w boku wieży obraca wskazówki widoczne w AR na tarczy na pleksie schowka z trybami (telefon 4. gracza), a tryby za pleksą kręcą się razem z korbą; po rozwiązaniu tryby kręcą się same, wolno i skokowo (autor 2026-12-14) → godzina z logo: wtedy w AR budzi się drugi zegar (czerwone ozdobne wskazówki, logo + x; autor 2026-12-16, zamiast fizycznego na segmencie 3) i zdradza x; trzej wpisują prawdziwą godzinę → teleport w wieży (dostawa 3): Sowa' },
  { key: 'totemy',      act: 2, name: 'Totemy',               how: 'Kogut (teleport po moście) i Sowa (teleport po zegarach), wiersz, pasek LED → dzień i noc dostrojone; transmisja: kolejność na wieży (Fibonacci), muszla ślimaka na wierzchu segmentu 1, obok faz Księżyca' },
  { key: 'tabliczki',   act: 2, name: 'Tabliczki na wieży',   how: 'na 9 segmentach gwiazdozbiory, tylko Astronom widzi w AR znak planety = miejsce od Słońca (Merkury 1 … Pluton 9, decyzja 2026-12-08); cyfry Fibonacciego 1 · 2 · 3 · 5 · 8 = Merkury, Wenus, Ziemia, Jowisz, Neptun; zła kolejność → po 10 s brzęczyk, wszystkie w dół i od nowa (podpowiedź w transmisji po totemach: każda liczba to suma dwóch poprzednich; muszla ślimaka na wierzchu segmentu 1, obok faz Księżyca; zacznijcie od jedynki)', who: 'astronom', awake: true },
  { key: 'planety',     act: 2, name: 'Pięć planet na niebie',   how: 'karta Atlas (druk 3D, leżała ze stroną dziennika za panelem kryptexu) oglądana przez aparat telefonu (AR, atlas-karta.html; otwiera Atlas tylko Astronomowi) → Astronom dyktuje położenia z Atlasu nieba, a ktoś INNY przesuwa planety w AR na mapie nieba (klapa schowka, niebo.html) → maszyna dostrojona; klapa z niebem odsłania listę książek i dyplom, teleport (dostawa 4) oddaje kapsułę z próbką, a z bocznego trójkąta schowka z trybami wysuwa się szufladka z kołem-kluczem do szkatułki (baterie)', who: 'astronom' },
  { key: 'kola',        act: 3, name: 'Baterie z pierwiastków', how: '5 z 7 baterii (od 2026-12-07; GD potrzebny dopiero przy awarii, SM to zmyłka; które 5 — z analizatora: próbka z kapsuły (teleport po planetach, 2026-12-23) w czytniku ze znakiem promieniowania → telefon Fizyka: analiza.html, po niej tablica Mendelejewa z liczbą i masą atomową; próbka służy tylko analizie; sloty pod klapką segmentu 1 — 3 suwaki na fazy Księżyca przesuwane kółkami z magnesem z wieczka szkatułki, potem pokrętło; fazy są na płytce pod bateriami w szkatułce; 1 bateria z teleportu, 6 w szkatułce w mikrofalówce — „fale ją ściągnęły” — otwiera ją koło-klucz z szufladki schowka z trybami, ok. 2 obroty): baterie-kostki wpiąć na magnetyczne złącza w segmencie 1 (7 miejsc), od największej MASY atomowej (słowo „masy” w podpowiedzi zamazane szumem — trzeba się domyślić): BI 208,98 → HF 178,49 → DY 162,50 → PR 140,91 → RU 101,07 → serce maszyny bije (do tej pory każda bateria migotała sama; teraz 5 pulsuje razem, zapalając się i gasnąc — to dopiero rozruch), transmisja: hasło do zapłonu', who: 'konstruktor' },
  { key: 'zaplon',      act: 3, name: 'Zapłon reaktora',      how: 'autor 2026-12-15 (zagadka matematyczna zamiast 4 fragmentów rdzenia): transmisja po bateriach — hasło to jedyne słowo, którego Ikcelug nigdy by nie wpisał → Logik wpisuje IKCELUG na telefonie → każdy telefon dostaje inne warunki (Os, Re, Nb, Ir = 4 różne cyfry, nie liczby atomowe) → razem na kartce: Os 9, Re 3, Nb 6, Ir 4 → Logik wpisuje kod zapłonu Os Nb / Re Ir = 96 / 34 → reaktor rusza (płomienie w bateriach rosną od BI do RU, rdzeń się rozświetla)… i nagle awaria', who: 'logik' },
  { key: 'awaria',      act: 3, name: 'Awaria reaktora',      how: 'wszystko mruga i gaśnie; transmisja: ostatni pierwiastek ma liczbę atomową 64 (Gadolin) → bateria GD (masa 157,25) wpięta jako szósta, na pierwsze wolne miejsce za RU (decyzja 2026-12-08; siódme miejsce dalej puste) → 6 baterii pulsuje razem i już nie gaśnie, reaktor znów buczy; rdzeń jest pusty — jego 4 fragmenty to gracze: 4 karty talentów czekają w 4 książkach (list z tytułami ze schowka pod niebem)', who: 'konstruktor' },
  { key: 'reaktor',     act: 3, name: 'Brama czasu',          how: 'tkanina z paczki rozłożona na podłodze; 4 karty talentów (klepsydra Logik, oko Odtwórca, atom Fizyk, planeta Astronom) na pola z tymi samymi znakami; wszyscy naraz patrzą przez telefony (tkanina.html) → z tkaniny składa się maszyna, w rdzeniu cień Zegarmistrza macha na pożegnanie (ok. 30 s) → rdzeń z fiolką się otwiera' },
  { key: 'final',       act: 3, name: 'Finał',                how: 'rdzeń otwarty → fiolka („Mamy fiolkę”) → 5 s ciszy → serce → ostatnia transmisja → epilog → 4 podziękowania, jedno po drugim' },
];
const PUZZLES = STEPS;
const stepIndex = key => STEPS.findIndex(s => s.key === key);
function stepSolved(st, i) {
  if (i <= stepIndex('logowanie') && st && st.meta && st.meta.allJoined) return true;
  const p = st && st.puzzles && st.puzzles[STEPS[i].key];
  return !!(p && p.status === 'solved');
}
// 'solved' | 'active' | 'locked'
// Zegar gry na telefonach graczy (decyzja autora 2026-12-03). Start: koniec nagrania kurierki w panelu (▶ Kurierka) albo
// przycisk „⏱ Zegar od teraz” w panelu (gdy kurierka idzie przez WhatsApp) → meta/zegarOd; bez tego pierwsze logowanie (meta/startedAt).
// odliczanieMin = 0 → stoper (gra testowa: zobaczymy, ile im zajmie); 60 → odliczanie od godziny (po czasie „+mm:ss” na czerwono).
// Zegar staje po ostatnim kroku (final).
const ZEGAR = { odliczanieMin: 0 };
function fmtZegar(ms) {
  const s = Math.max(0, Math.floor(ms / 1000)), h = Math.floor(s / 3600), m = Math.floor(s / 60) % 60, ss = s % 60;
  return (h ? h + ':' + String(m).padStart(2, '0') : m) + ':' + String(ss).padStart(2, '0');
}
function zegarGry(st) {
  const m = (st && st.meta) || {}, od = m.zegarOd || m.startedAt;
  if (!od) return null;
  const p = ((st && st.puzzles) || {})[STEPS[STEPS.length - 1].key];
  const koniec = p && p.status === 'solved' ? (p.t || Date.now()) : null;
  const ms = (koniec || Date.now()) - od, lim = ZEGAR.odliczanieMin * 60000;
  return { ms, stop: !!koniec, po: !!lim && ms > lim, tekst: !lim ? fmtZegar(ms) : ms <= lim ? fmtZegar(lim - ms) : '+' + fmtZegar(ms - lim) };
}

function stepStatus(st, key) {
  const i = stepIndex(key);
  if (stepSolved(st, i)) return 'solved';
  return i === 0 || stepSolved(st, i - 1) ? 'active' : 'locked';
}
const stepOpen = (st, key) => stepStatus(st, key) !== 'locked';
// Rok wybuchu zarazy wydrukowany na dyplomie (ANT-36, Genewa 2041 = 5. rocznica). Fabuła: paczka trafiła 10 lat
// przed zarazą, czyli do roku gry. Gdy gracie w innym roku, panel przypomina o nowym dyplomie.
const DRUK = { rokZarazy: 2036 };
const rokZarazyDlaGry = () => new Date().getFullYear() + 10;
// godzina zegarowa z minut (0–719): 12-godzinna, np. 7:05
const clockFmt = m => { m = ((m % 720) + 720) % 720; return (Math.floor(m / 60) || 12) + ':' + String(m % 60).padStart(2, '0'); };
const currentStep = st => STEPS.find((s, i) => !stepSolved(st, i)) || null;   // null = cała gra przeszła
// talent jest odkryty: obudził się sam (AR, sejf) albo jego krok przebudzenia został zaliczony (np. przez panel)
const knownTalents = (st, k) => talentsOfRole(k, st && st.meta).filter(t => awakenedAt(k, st && st.meta, t) || STEPS.some((s, i) => s.awake && s.who === t && stepSolved(st, i)));
const talentKnown = (st, k, talent) => talent ? knownTalents(st, k).includes(talent) : knownTalents(st, k).length > 0;

/* ---------- Synchronizacja stanu ---------- */
const Store = (() => {
  if (FIREBASE_CONFIG && window.firebase) {
    firebase.initializeApp(FIREBASE_CONFIG);
    const db = firebase.database();
    const root = db.ref('games/' + GAME_ID);
    const ref = p => (p ? root.child(p) : root);
    return {
      mode: 'firebase',
      on(p, cb) { const r = ref(p); const h = r.on('value', s => cb(s.val())); return () => r.off('value', h); },
      once(p) { return ref(p).once('value').then(s => s.val()); },
      set(p, v) { return ref(p).set(v); },
      update(p, v) { return ref(p).update(v); },
      push(p, v) { return ref(p).push(v); },
      remove(p) { return ref(p).remove(); },
      onDisconnect(p, v) { ref(p).onDisconnect().set(v); },
      connected(cb) { db.ref('.info/connected').on('value', s => cb(!!s.val())); },
    };
  }
  // TRYB DEMO: localStorage + BroadcastChannel (karty tej samej przeglądarki)
  const KEY = 'rebirth-demo-' + GAME_ID;
  const bc = 'BroadcastChannel' in window ? new BroadcastChannel(KEY) : null;
  const listeners = [];
  let tree = load();
  function load() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }
  const clone = v => (v === undefined ? null : JSON.parse(JSON.stringify(v)));
  const get = p => (p ? p.split('/').reduce((o, k) => (o == null ? undefined : o[k]), tree) : tree);
  function write(p, fn) {
    tree = load(); // świeży stan przed zapisem, żeby kilka okien nie nadpisywało sobie zmian
    if (!p) { fn(null, null); save(); return; }
    const ks = p.split('/'); let o = tree;
    for (let i = 0; i < ks.length - 1; i++) {
      if (typeof o[ks[i]] !== 'object' || o[ks[i]] === null) o[ks[i]] = {};
      o = o[ks[i]];
    }
    fn(o, ks[ks.length - 1]); save();
  }
  function save() { localStorage.setItem(KEY, JSON.stringify(tree)); if (bc) bc.postMessage(1); fire(); }
  function fire() { listeners.forEach(l => l.cb(clone(get(l.path)))); }
  if (bc) bc.onmessage = () => { tree = load(); fire(); };
  return {
    mode: 'demo',
    on(p, cb) { const l = { path: p, cb }; listeners.push(l); setTimeout(() => cb(clone(get(p))), 0); return () => listeners.splice(listeners.indexOf(l), 1); },
    once(p) { return Promise.resolve(clone(get(p))); },
    set(p, v) { if (!p) { tree = v || {}; save(); return Promise.resolve(); } write(p, (o, k) => { if (v === null) delete o[k]; else o[k] = clone(v); }); return Promise.resolve(); },
    update(p, v) { Object.keys(v).forEach(k => this.set(p ? p + '/' + k : k, v[k])); return Promise.resolve(); },
    push(p, v) { const k = Date.now().toString(36) + Math.random().toString(36).slice(2, 6); return this.set(p + '/' + k, v); },
    remove(p) { return this.set(p, null); },
    onDisconnect(p, v) { addEventListener('pagehide', () => this.set(p, v)); },
    connected(cb) { cb(true); },
  };
})();

function logEvent(who, text) { return Store.push('events', { t: Date.now(), who: who || '', text }); }

function fmtTime(ms) {
  if (!ms) return '—';
  const d = new Date(ms);
  return d.toLocaleTimeString('pl-PL', { hour: '2-digit', minute: '2-digit', second: '2-digit' });
}
function fmtDur(ms) {
  if (ms < 0 || !isFinite(ms)) return '0:00';
  const s = Math.floor(ms / 1000), h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60), r = s % 60;
  return (h ? h + ':' + String(m).padStart(2, '0') : m) + ':' + String(r).padStart(2, '0');
}

/* ---------- Sejf: logika ----------
   Każda tarcza ma 12 pozycji. Tarcze napędzają koła mechanizmu z przełożeniami:
   Ogniwo I:  A = t1 - t2,  B = t2 + 2*t3,  C = t3     (t1 Tata, t2 Mama, t3 Córka)
   Ogniwo II: D = t4 + t6,  E = t5 - t4,    F = t6     (t4 Tata, t5 Mama, t6 Córka)
   Ogniwo spada, gdy wszystkie trzy wycięcia stoją na górze. Zawsze rozwiązywalne:
   najpierw koło z jednym napędem, potem kolejne. */
const SAFE = {
  N: 12,
  mod: v => ((v % 12) + 12) % 12,
  raw(d, o) {
    d = d || []; o = o || [];
    const g = i => d[i] || 0, f = i => o[i] || 0;
    return [g(0) - g(1) + f(0), g(1) + 2 * g(2) + f(1), g(2) + f(2),
            g(3) + g(5) + f(3), g(4) - g(3) + f(4), g(5) + f(5)];
  },
  state(s) {
    const w = SAFE.raw(s && s.dials, s && s.off);
    const al = w.map(v => SAFE.mod(v) === 0);
    const link1 = al[0] && al[1] && al[2];
    const link2 = link1 && al[3] && al[4] && al[5];
    return { w, al, link1, link2 };
  },
  canTurn(i, st) { return i < 3 ? !st.link1 : (st.link1 && !st.link2); },
  newOffsets() { return [0, 0, 0, 0, 0, 0].map(() => 1 + Math.floor(Math.random() * 11)); },
  // które tarcze napędzają dane koło (kropki w środku koła; B dwa razy, bo przełożenie 2:1)
  wheelDials: [[0, 1], [1, 2, 2], [2], [3, 5], [4, 3], [5]],
  // Cyfry na kołach: w okienku nad kołem widać cyfrę z pozycji, która jest na górze.
  // Gdy koło stoi dobrze (wycięcie pod sztyftem), w okienku jest cyfra kodu -> po otwarciu 6-cyfrowy kod.
  // Kod = 6 RÓŻNYCH cyfr (od 2026-12-08 kod sejfu służy już tylko glifom; segmenty wieży mają własny kod WIEZA).
  // Kod jest STAŁY: 3 liczby dwucyfrowe = numery właściwych glifów na tkaninie z paczki
  // (rekwizyty/generuj_tkanine.js = te same numery co generuj_tabelke_glifow.js, rozwiązanie zamka SOL w cad/zamek.py). Zmiana tabelki = zmiana kodu tutaj.
  KOD: '145872',
  // 9 segmentów wieży (cyfry 1–9): hasło = cyfry Fibonacciego 1, 1, 2, 3, 5, 8 → segmenty 1 · 2 · 3 · 5 · 8 w tej kolejności (decyzja autora 2026-12-08)
  WIEZA: '12358',
  newCode() { return SAFE.KOD; },
  validCode(c) { return /^[1-9]{6}$/.test(String(c || '')) && new Set(String(c)).size === 6; },
  digit(code, wheel, raw) {
    const p = SAFE.mod(-raw), c = +String(code || '000000')[wheel] || 0;
    return p === 0 ? c : (c + 1 + ((wheel * 7 + p * 5) % 9)) % 10; // na innych pozycjach zawsze inna cyfra niż kod
  },
  reading(safe) { const st = SAFE.state(safe); return st.w.map((v, i) => SAFE.digit(safe && safe.code, i, v)).join(''); },
};

/* ---------- Logowanie do panelu ----------
   To tylko zamek przed przypadkowym wejściem (strona jest publiczna, w kodzie jest wyłącznie skrót hasła). */
const PANEL_HASH = '65d822c812f38763d1fccdbb1a2c06b12dfb951275fe77bda462086863373fc0';
async function sha256(t) {
  const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t));
  return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
}
function requireLogin(onOk) {
  if (localStorage.getItem('rebirth-panel-auth') === PANEL_HASH) { onOk(); return; }
  const d = document.createElement('div');
  d.style.cssText = 'position:fixed;inset:0;background:#120f0b;display:flex;align-items:center;justify-content:center;z-index:99';
  d.innerHTML = '<form class="card" style="width:300px"><h2>REBIRTH · PANEL</h2>'
    + '<input id="lg-u" placeholder="Login" autocomplete="username" style="margin-bottom:8px">'
    + '<input id="lg-p" type="password" placeholder="Hasło" autocomplete="current-password">'
    + '<div id="lg-e" style="color:var(--danger);font-size:13px;min-height:18px;margin:6px 0"></div>'
    + '<button class="big" type="submit">Zaloguj</button></form>';
  document.body.appendChild(d);
  const f = d.querySelector('form');
  f.querySelectorAll('input').forEach(i => i.addEventListener('input', () => { f.querySelector('#lg-e').textContent = ''; }));
  f.onsubmit = async e => {
    e.preventDefault();
    const h = await sha256(f.querySelector('#lg-u').value.trim() + ':' + f.querySelector('#lg-p').value);
    if (h !== PANEL_HASH) { f.querySelector('#lg-e').textContent = 'Zły login albo hasło.'; return; }
    localStorage.setItem('rebirth-panel-auth', h); d.remove(); onOk();
  };
  f.querySelector('#lg-u').focus();
}
function logout() { localStorage.removeItem('rebirth-panel-auth'); location.reload(); }

/* ---------- Dźwięki (syntezowane, bez plików) ---------- */
const Snd = (() => {
  let ctx = null;
  const ac = () => ctx || (ctx = new (window.AudioContext || window.webkitAudioContext)());
  const vib = p => { try { navigator.vibrate && navigator.vibrate(p); } catch (e) {} };
  function noise(c, dur) {
    const b = c.createBuffer(1, Math.ceil(c.sampleRate * dur), c.sampleRate), d = b.getChannelData(0);
    for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
    const s = c.createBufferSource(); s.buffer = b; return s;
  }
  function env(c, t, peak, dur) {
    const g = c.createGain(); g.gain.setValueAtTime(0.0001, t);
    g.gain.exponentialRampToValueAtTime(peak, t + 0.004);
    g.gain.exponentialRampToValueAtTime(0.0001, t + dur); g.connect(c.destination); return g;
  }
  function tone(c, t, f, peak, dur, type) {
    const o = c.createOscillator(); o.type = type || 'sine'; o.frequency.value = f;
    o.connect(env(c, t, peak, dur)); o.start(t); o.stop(t + dur + 0.05);
  }
  return {
    unlock() { try { ac().resume(); } catch (e) {} },
    // pojedynczy "ząbek" zapadki przy przekręceniu tarczy
    click() {
      const c = ac(), t = c.currentTime;
      const n = noise(c, 0.04), f = c.createBiquadFilter(); f.type = 'bandpass'; f.frequency.value = 3800; f.Q.value = 2;
      n.connect(f).connect(env(c, t, 0.9, 0.035)); n.start(t);
      tone(c, t, 2900 + Math.random() * 400, 0.12, 0.05, 'triangle');
      tone(c, t + 0.012, 1450, 0.05, 0.04, 'square');
      vib(12);
    },
    // metaliczne uderzenie zapadki (ogniwo spada)
    clank(big) {
      const c = ac(), t = c.currentTime, base = big ? 230 : 380;
      [1, 2.76, 5.4, 8.93, 13.3].forEach((m, i) => tone(c, t, base * m, 0.22 / (i + 1), (big ? 2.2 : 1.4) / (1 + i * 0.35)));
      const o = c.createOscillator(); o.frequency.setValueAtTime(140, t); o.frequency.exponentialRampToValueAtTime(45, t + 0.18);
      o.connect(env(c, t, 0.7, 0.22)); o.start(t); o.stop(t + 0.3);
      const n = noise(c, 0.1), f = c.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = 1800;
      n.connect(f).connect(env(c, t, 0.6, 0.09)); n.start(t);
      vib(big ? [40, 60, 220] : [30, 40, 120]);
    },
    // przesuwający się rygiel + ciężkie uderzenie
    bolt() {
      const c = ac(), t = c.currentTime;
      const n = noise(c, 0.7), f = c.createBiquadFilter(); f.type = 'lowpass';
      f.frequency.setValueAtTime(1600, t); f.frequency.exponentialRampToValueAtTime(220, t + 0.6);
      const g = c.createGain(); g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.35, t + 0.08);
      g.gain.exponentialRampToValueAtTime(0.0001, t + 0.65); n.connect(f).connect(g).connect(c.destination); n.start(t);
      for (let i = 0; i < 6; i++) tone(c, t + i * 0.09, 900 + i * 40, 0.05, 0.03, 'square');
      setTimeout(() => this.clank(true), 600);
    },
    deny() { const c = ac(); tone(c, c.currentTime, 95, 0.25, 0.18, 'sawtooth'); vib(80); },
    chime() { const c = ac(), t = c.currentTime; tone(c, t, 1320, 0.15, 0.9); tone(c, t + 0.12, 1760, 0.12, 1.1); vib(30); },
    // serce maszyny: dwa głuche uderzenia (finał, po wyjęciu fiolki); moc 0…1
    serce(moc = 1) {
      const c = ac(), t = c.currentTime;
      [[0, 78, 1], [0.26, 62, .75]].forEach(([d, f, a]) => { const o = c.createOscillator(); o.frequency.setValueAtTime(f, t + d); o.frequency.exponentialRampToValueAtTime(f * .55, t + d + .2); o.connect(env(c, t + d, .85 * a * moc, .3)); o.start(t + d); o.stop(t + d + .35); tone(c, t + d, f * 3, .1 * a * moc, .09, 'triangle'); });
      vib([70, 140, 50]);
    },
    // awaria: trzaski, potem ton maszyny opadający aż do ciszy (jak wyłączana turbina)
    powerDown() {
      const c = ac(), t = c.currentTime;
      for (let i = 0; i < 5; i++) { const n = noise(c, 0.06), f = c.createBiquadFilter(); f.type = 'bandpass'; f.frequency.value = 1500 + Math.random() * 2000; n.connect(f).connect(env(c, t + i * 0.23 + Math.random() * 0.08, 0.5, 0.06)); n.start(t + i * 0.23); }
      [1, 2.01, 3.02].forEach((m, i) => {
        const o = c.createOscillator(); o.type = i ? 'sine' : 'sawtooth';
        o.frequency.setValueAtTime(220 * m, t + 0.9); o.frequency.exponentialRampToValueAtTime(18 * m, t + 4.2);
        const g = c.createGain(); g.gain.setValueAtTime(0.0001, t + 0.85); g.gain.exponentialRampToValueAtTime(0.28 / (i + 1), t + 1.0); g.gain.exponentialRampToValueAtTime(0.0001, t + 4.3);
        const lp = c.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 1400;
        o.connect(lp).connect(g).connect(c.destination); o.start(t + 0.85); o.stop(t + 4.4);
      });
      vib([60, 80, 60, 80, 400]);
    },
    // reaktor wraca: narastające buczenie (50 Hz + harmoniczne) z lekkim pulsowaniem
    reactorHum(sec = 6) {
      const c = ac(), t = c.currentTime;
      [[55, .32], [110, .18], [165, .1], [220, .06]].forEach(([f, a]) => {
        const o = c.createOscillator(); o.type = 'sawtooth'; o.frequency.setValueAtTime(f * 0.55, t); o.frequency.exponentialRampToValueAtTime(f, t + 2.2);
        const lp = c.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 600;
        const g = c.createGain(); g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(a, t + 2.2); g.gain.setValueAtTime(a, t + sec - 1.5); g.gain.exponentialRampToValueAtTime(0.0001, t + sec);
        const lfo = c.createOscillator(), lg = c.createGain(); lfo.frequency.value = 3.1; lg.gain.value = a * 0.25; lfo.connect(lg).connect(g.gain); lfo.start(t); lfo.stop(t + sec);
        o.connect(lp).connect(g).connect(c.destination); o.start(t); o.stop(t + sec + 0.1);
      });
      vib([30, 50, 30, 50, 30]);
    },
  };
})();

// ?mute=1: bez dźwięku i wibracji (panel testowy z kilkoma telefonami naraz)
if ((new URLSearchParams(location.search)).get('mute') === '1') Object.keys(Snd).forEach(k => { Snd[k] = () => {}; });

/* ---------- Sejf: rysunek mechanizmu (widzi go tylko Logik i panel) ----------
   Wygląd 2026-12-05 (prośba autora: bardziej finezyjny): koła różnej wielkości i typu (szprychy łukowe, gwiazda,
   zapadkowe, wewnętrzny wieniec, nałożony zębnik), materiały: satynowy mosiądz, ciemny brąz, brudne srebro, miedź z patyną;
   w tle ozdobne koła, sprężyna balansu, nity. Logika bez zmian (te same id: w0–5, lamp, dg, bar, shade, rygiel, idl, hd). */
function gearPath(rOut, rIn, teeth) {
  const pt = (r, a) => (r * Math.sin(a)).toFixed(1) + ',' + (-r * Math.cos(a)).toFixed(1);
  let p = '';
  for (let i = 0; i < teeth; i++) {
    const a = k => (i + k) / teeth * 2 * Math.PI;
    p += (i ? 'L' : 'M') + pt(rIn, a(0)) + 'L' + pt(rOut, a(0.15)) + 'L' + pt(rOut, a(0.45)) + 'L' + pt(rIn, a(0.6));
  }
  return p + 'Z';
}
function ratchetPath(rOut, rIn, teeth) {      // zęby zapadkowe (piła)
  const pt = (r, a) => (r * Math.sin(a)).toFixed(1) + ',' + (-r * Math.cos(a)).toFixed(1);
  let p = '';
  for (let i = 0; i < teeth; i++) { const a = k => (i + k) / teeth * 2 * Math.PI; p += (i ? 'L' : 'M') + pt(rIn, a(0)) + 'L' + pt(rOut, a(0.82)) + 'L' + pt(rIn, a(0.86)); }
  return p + 'Z';
}
function ringTeeth(r, n, h) {                  // wewnętrzny wieniec: zęby skierowane do środka
  const pt = (rr, a) => (rr * Math.sin(a)).toFixed(1) + ',' + (-rr * Math.cos(a)).toFixed(1);
  let p = '';
  for (let i = 0; i < n; i++) { const a = k => (i + k) / n * 2 * Math.PI; p += (i ? 'L' : 'M') + pt(r, a(0)) + 'L' + pt(r - h, a(0.2)) + 'L' + pt(r - h, a(0.45)) + 'L' + pt(r, a(0.65)); }
  return p + 'Z';
}
const P = (r, a) => [(r * Math.sin(a)).toFixed(1), (-r * Math.cos(a)).toFixed(1)];
function kolo(typ, m) {
  // m = materiał: { f: wypełnienie, d: ciemny, l: jasny, pat: patyna? }
  const ciemno = '#120e0a';
  let h = '';
  if (typ === 0) {        // klasyczne: 30 zębów, 5 okien, nity
    h += '<path d="' + gearPath(48, 42, 30) + '" fill="' + m.f + '" stroke="' + m.d + '" stroke-width="1.1"/>';
    h += '<circle r="37" fill="none" stroke="' + m.l + '" stroke-width="1" opacity=".6"/>';
    for (let s = 0; s < 5; s++) { const [x, y] = P(23, (s * 72 + 36) * Math.PI / 180); h += '<circle cx="' + x + '" cy="' + y + '" r="8.5" fill="' + ciemno + '" stroke="' + m.d + '"/>'; }
  } else if (typ === 1) { // drobne zęby, 6 łukowych szprych
    h += '<path d="' + gearPath(47, 43, 40) + '" fill="' + m.f + '" stroke="' + m.d + '" stroke-width="1"/>';
    for (let s = 0; s < 6; s++) {
      const a0 = s * 60 * Math.PI / 180, a1 = a0 + 0.75, a2 = a0 + 0.35;
      const [x0, y0] = P(36, a0), [x1, y1] = P(36, a1), [x2, y2] = P(13, a2 + 0.6), [x3, y3] = P(13, a2 + 0.15), [cx, cy] = P(24, a0 + 0.9);
      h += '<path d="M' + x0 + ',' + y0 + ' A36,36 0 0 1 ' + x1 + ',' + y1 + ' Q' + cx + ',' + cy + ' ' + x2 + ',' + y2 + ' A13,13 0 0 0 ' + x3 + ',' + y3 + ' Q' + P(25, a0 + 0.3).join(',') + ' ' + x0 + ',' + y0 + 'Z" fill="' + ciemno + '" stroke="' + m.d + '" stroke-width=".8"/>';
    }
  } else if (typ === 2) { // gwiazda pięcioramienna wycięta w tarczy
    h += '<path d="' + gearPath(46, 40, 24) + '" fill="' + m.f + '" stroke="' + m.d + '" stroke-width="1.1"/>';
    let st = ''; for (let s = 0; s < 10; s++) { const [x, y] = P(s % 2 ? 13 : 31, s * 36 * Math.PI / 180); st += (s ? 'L' : 'M') + x + ',' + y; }
    h += '<path d="' + st + 'Z" fill="' + ciemno + '" stroke="' + m.d + '"/>';
    h += '<circle r="35" fill="none" stroke="' + m.d + '" stroke-width="1.4" stroke-dasharray="2 3"/>';
  } else if (typ === 3) { // zapadkowe (piła) + nałożony mały zębnik
    h += '<path d="' + ratchetPath(48, 40, 26) + '" fill="' + m.f + '" stroke="' + m.d + '" stroke-width="1.1"/>';
    for (let s = 0; s < 8; s++) { const [x, y] = P(28, s * 45 * Math.PI / 180); h += '<circle cx="' + x + '" cy="' + y + '" r="4" fill="' + ciemno + '"/>'; }
    h += '<path d="' + gearPath(19, 15, 12) + '" fill="url(#m-srebro)" stroke="#4a4840" stroke-width=".8"/>';
  } else if (typ === 4) { // korona: pierścień małych otworów, kwiat w środku
    h += '<path d="' + gearPath(47, 41, 34) + '" fill="' + m.f + '" stroke="' + m.d + '" stroke-width="1.1"/>';
    for (let s = 0; s < 12; s++) { const [x, y] = P(32, s * 30 * Math.PI / 180); h += '<circle cx="' + x + '" cy="' + y + '" r="3.6" fill="' + ciemno + '"/>'; }
    for (let s = 0; s < 6; s++) { const a = s * 60 * Math.PI / 180; const [x, y] = P(17, a); h += '<ellipse cx="' + x + '" cy="' + y + '" rx="4.5" ry="8" transform="rotate(' + (s * 60) + ' ' + x + ' ' + y + ')" fill="' + ciemno + '" stroke="' + m.d + '" stroke-width=".6"/>'; }
  } else {                // wewnętrzny wieniec zębaty
    h += '<path d="' + gearPath(48, 43, 28) + '" fill="' + m.f + '" stroke="' + m.d + '" stroke-width="1.1"/>';
    h += '<circle r="33" fill="' + ciemno + '"/><path d="' + ringTeeth(33, 22, 4) + '" fill="' + m.f + '" stroke="' + m.d + '" stroke-width=".6"/>';
    h += '<path d="' + gearPath(20, 16, 11) + '" fill="url(#m-braz)" stroke="#3a2c14" stroke-width=".8"/>';
  }
  if (m.pat) h += '<path d="' + gearPath(48, 42, 30) + '" fill="url(#patyna)" opacity=".85" style="mix-blend-mode:multiply" pointer-events="none"/>';
  for (let s = 0; s < 12; s++) { const a = s * 30 * Math.PI / 180, [x1, y1] = P(37.5, a), [x2, y2] = P(40, a); h += '<line x1="' + x1 + '" y1="' + y1 + '" x2="' + x2 + '" y2="' + y2 + '" stroke="' + m.d + '" stroke-width="1"/>'; }
  h += '<rect x="-6" y="-51" width="12" height="17" rx="2" fill="#0b0806" stroke="' + m.d + '"/>';   // wycięcie (ustawienie)
  return h;
}
function Mechanism(el) {
  const NS = 'http://www.w3.org/2000/svg';
  const X = [70, 180, 290];
  const ROWS = [{ cy: 150, barY: 70, label: 'OGNIWO I' }, { cy: 372, barY: 292, label: 'OGNIWO II' }];
  const MAT = {
    zloto: { f: 'url(#m-zloto)', d: '#4a3818', l: '#f2d98a' }, jasne: { f: 'url(#m-jasne)', d: '#5a4620', l: '#fff0b8' },
    braz: { f: 'url(#m-braz)', d: '#2e2010', l: '#b08a4a' }, srebro: { f: 'url(#m-srebro)', d: '#3e3c36', l: '#eeece4' },
    miedz: { f: 'url(#m-miedz)', d: '#4a2412', l: '#f0a070', pat: true },
  };
  const KOLA = [[0, 'zloto'], [1, 'miedz'], [2, 'srebro'], [3, 'braz'], [4, 'jasne'], [5, 'miedz']];
  const POS = [[0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0]];
  // małe koła pośrednie: różne wielkości i materiały (obracają się jak dotąd)
  const IDL = [[17, 13, 10, 'braz'], [14, 10.5, 9, 'srebro'], [19, 15, 12, 'miedz'], [15, 11.5, 8, 'jasne']];
  const grad = (id, kol) => '<linearGradient id="' + id + '" x1="0" y1="0" x2="1" y2="1">' + kol.map(([o, c]) => '<stop offset="' + o + '" stop-color="' + c + '"/>').join('') + '</linearGradient>';
  let h = '<svg viewBox="0 0 360 500" class="mech" xmlns="' + NS + '">';
  h += '<defs>'
    + '<pattern id="mx" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="#18130e"/><line x1="0" y1="0" x2="0" y2="6" stroke="#211a12" stroke-width="2"/></pattern>'
    + grad('m-zloto', [[0, '#e6c878'], [.35, '#b8913f'], [.6, '#d8b866'], [1, '#8a6a2c']])
    + grad('m-jasne', [[0, '#fff1c0'], [.4, '#d9bc6e'], [.7, '#f0d890'], [1, '#a88a44']])
    + grad('m-braz', [[0, '#a07a40'], [.5, '#6a4c22'], [1, '#4a3416']])
    + grad('m-srebro', [[0, '#e2e0d6'], [.3, '#a9a69a'], [.55, '#cfccc0'], [.8, '#8a877c'], [1, '#b4b1a4']])
    + grad('m-miedz', [[0, '#e09060'], [.45, '#b8653a'], [.75, '#d4865a'], [1, '#7a3a1c']])
    + '<pattern id="patyna" width="40" height="40" patternUnits="userSpaceOnUse">'
    + '<circle cx="8" cy="9" r="6" fill="#5c9c86" opacity=".55"/><circle cx="27" cy="22" r="8" fill="#4e8c78" opacity=".45"/><circle cx="14" cy="31" r="4" fill="#6fae96" opacity=".5"/><circle cx="34" cy="5" r="3" fill="#5c9c86" opacity=".5"/></pattern>'
    + '<radialGradient id="poswiata" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd890" stop-opacity=".09"/><stop offset="1" stop-color="#ffd890" stop-opacity="0"/></radialGradient>'
    + '</defs>';
  h += '<rect x="4" y="4" width="352" height="492" rx="14" fill="url(#mx)" stroke="#6b5530" stroke-width="2"/>';
  h += '<rect x="12" y="12" width="336" height="476" rx="10" fill="none" stroke="#3a2c18" stroke-width="1" stroke-dasharray="1 4"/>';
  [[18, 18], [342, 18], [18, 482], [342, 482]].forEach(([x, y]) => { h += '<circle cx="' + x + '" cy="' + y + '" r="5" fill="url(#m-srebro)" stroke="#2a2822"/><line x1="' + (x - 3) + '" y1="' + y + '" x2="' + (x + 3) + '" y2="' + y + '" stroke="#3a3832" stroke-width="1.2" transform="rotate(35 ' + x + ' ' + y + ')"/>'; });
  // ozdobne koła w tle (nie ruszają się) — duże, ciemne, półprzezroczyste
  [[-10, 250, 62, 40], [372, 250, 58, 36], [180, 262, 40, 26]].forEach(([x, y, r, n]) => {
    h += '<g transform="translate(' + x + ',' + y + ')" opacity=".22"><path d="' + gearPath(r, r - 6, n) + '" fill="url(#m-braz)"/><circle r="' + (r - 16) + '" fill="#18130e"/><circle r="' + (r - 22) + '" fill="url(#m-braz)"/><circle r="6" fill="#18130e"/></g>';
  });
  h += '<ellipse cx="180" cy="250" rx="175" ry="245" fill="url(#poswiata)"/>';
  h += '<path d="M338 80 L338 300" stroke="url(#m-braz)" stroke-width="6" stroke-linecap="round"/>';
  ROWS.forEach((r, ri) => {
    h += '<g class="row" id="row' + ri + '">';
    h += '<text x="22" y="' + (r.barY - 46) + '" class="mlabel">' + r.label + '</text>';
    h += '<path d="M150 ' + (r.barY - 50) + ' q20 -8 40 0 t40 0 t40 0" fill="none" stroke="#5a4626" stroke-width="1"/>';   // ornament
    for (let k = 0; k < 2; k++) {
      const ix = 125 + k * 110, wi = ri * 3 + k, [ro, rin, n, mat] = IDL[ri * 2 + k];
      h += '<g transform="translate(' + ix + ',' + (r.cy + 52) + ')"><g class="idl" data-w="' + wi + '" style="transform-origin:0 0">'
        + '<path d="' + gearPath(ro, rin, n) + '" fill="' + MAT[mat].f + '" stroke="' + MAT[mat].d + '" stroke-width="1"/>'
        + (k ? '<circle r="' + (rin - 4) + '" fill="none" stroke="' + MAT[mat].d + '" stroke-dasharray="2 2"/>' : '<circle r="' + (rin - 4) + '" fill="#120e0a"/><path d="M0,-' + (rin - 4) + 'L0,' + (rin - 4) + 'M-' + (rin - 4) + ',0L' + (rin - 4) + ',0" stroke="' + MAT[mat].f + '" stroke-width="3"/>')
        + '<circle r="3.5" fill="#2a2016" stroke="#c9a24a" stroke-width=".8"/></g></g>';
    }
    X.forEach((x, k) => {
      const wi = ri * 3 + k, [typ, mat] = KOLA[wi];
      h += '<g transform="translate(' + x + ',' + r.cy + ')">';
      h += '<g class="whl" id="w' + wi + '" style="transform-origin:0 0">' + kolo(typ, MAT[mat]) + '</g>';
      h += '<circle r="12" fill="#1e1710" stroke="#d8b866" stroke-width="1.5"/><circle r="9" fill="none" stroke="#5a4420" stroke-width=".8"/>';
      const dr = SAFE.wheelDials[wi];
      dr.forEach((di, j) => { const dx = (j - (dr.length - 1) / 2) * 7;
        h += '<circle class="hd" data-dial="' + di + '" cx="' + dx + '" cy="0" r="3.2"/>'; });
      h += '</g>';
    });
    h += '<g class="bar" id="bar' + ri + '">';
    h += '<rect x="26" y="' + r.barY + '" width="316" height="14" rx="7" fill="url(#m-zloto)" stroke="#3a2c14"/>';
    h += '<line x1="40" y1="' + (r.barY + 4) + '" x2="328" y2="' + (r.barY + 4) + '" stroke="#f2d98a" stroke-width=".8" opacity=".5"/>';
    [34, 334].forEach(x => { h += '<circle cx="' + x + '" cy="' + (r.barY + 7) + '" r="3.2" fill="url(#m-srebro)" stroke="#2a2822"/>'; });
    X.forEach(x => {
      h += '<path d="M' + (x - 5) + ' ' + (r.barY + 14) + ' L' + (x - 4) + ' ' + (r.cy - 52) + ' L' + (x + 4) + ' ' + (r.cy - 52) + ' L' + (x + 5) + ' ' + (r.barY + 14) + 'Z" fill="url(#m-braz)" stroke="#3a2c14"/>';
    });
    h += '</g>';
    X.forEach((x, k) => {
      h += '<rect class="lamp" id="lamp' + (ri * 3 + k) + '" x="' + (x - 12) + '" y="' + (r.barY - 32) + '" width="24" height="26" rx="5"/>'
        + '<text class="digit" id="dg' + (ri * 3 + k) + '" x="' + x + '" y="' + (r.barY - 12) + '" text-anchor="middle">0</text>';
    });
    h += '<rect class="lockshade" id="shade' + ri + '" x="10" y="' + (r.barY - 44) + '" width="340" height="' + (r.cy + 80 - r.barY + 44) + '" rx="10"/>';
    h += '</g>';
  });
  // balans ze sprężyną włosową (ozdoba, srebrny) przy ryglu
  let spr = ''; for (let i = 0; i <= 120; i++) { const t = i / 120, a = t * 6 * Math.PI, rr = 2 + t * 13; spr += (i ? 'L' : 'M') + (300 + rr * Math.cos(a)).toFixed(1) + ',' + (465 + rr * Math.sin(a)).toFixed(1); }
  h += '<circle cx="300" cy="465" r="20" fill="none" stroke="url(#m-srebro)" stroke-width="3"/><path d="' + spr + '" fill="none" stroke="#cfccc0" stroke-width=".9"/>';
  h += '<g transform="translate(262,470)"><path d="' + gearPath(11, 8.5, 9) + '" fill="url(#m-miedz)" stroke="#4a2412"/><path d="' + gearPath(11, 8.5, 9) + '" fill="url(#patyna)" opacity=".8"/></g>';
  h += '<g id="rygiel"><rect x="26" y="452" width="200" height="26" rx="13" fill="url(#m-jasne)" stroke="#3a2c14" stroke-width="1.5"/>'
    + '<g stroke="#8a6a2c" stroke-width="1">' + Array.from({ length: 8 }, (_, i) => '<line x1="' + (34 + i * 3) + '" y1="456" x2="' + (34 + i * 3) + '" y2="474"/><line x1="' + (197 + i * 3) + '" y1="456" x2="' + (197 + i * 3) + '" y2="474"/>').join('') + '</g>'
    + '<text x="126" y="470" text-anchor="middle" class="mlabel" style="fill:#3a2a10">RYGIEL</text></g>';
  h += '<rect x="228" y="444" width="14" height="40" rx="3" fill="url(#m-braz)" stroke="#2a1e10"/>';
  h += '</svg>';
  el.innerHTML = h;
  const $ = id => el.querySelector('#' + id);
  const idl = [...el.querySelectorAll('.idl')];
  return {
    update(safe, meta) {
      const st = SAFE.state(safe), own = dialOwners(meta);
      st.w.forEach((v, i) => {
        $('w' + i).style.transform = 'rotate(' + (v * 30) + 'deg)';
        $('lamp' + i).classList.toggle('on', st.al[i]);
        $('dg' + i).textContent = SAFE.digit(safe && safe.code, i, v);
      });
      el.querySelectorAll('.hd').forEach(c => c.setAttribute('fill', ROLES[own[+c.dataset.dial]].color));
      idl.forEach(g => { const i = +g.dataset.w; g.style.transform = 'rotate(' + (-(st.w[i] + st.w[i + 1]) * 45) + 'deg)'; });
      $('bar0').style.transform = st.link1 ? 'translateY(14px)' : '';
      $('bar1').style.transform = st.link2 ? 'translateY(14px)' : '';
      $('shade0').classList.toggle('show', false);
      $('shade1').classList.toggle('show', !st.link1);
      $('rygiel').style.transform = st.link2 ? 'translateX(110px)' : '';
      return st;
    },
  };
}

// ---------- aparat (strony AR): zrozumiałe komunikaty zamiast wiecznego „Uruchamiam aparat…” / „undefined” (2026-12-23) ----------
// MindAR przy błędzie aparatu odrzuca start bez treści, a gdy przeglądarka czeka na zgodę albo aparat jest zajęty — nic nie mówi.
// Aparat.opis() = ostatnia przyczyna po polsku; podpowiedzi w trakcie czekania wpisują się same w #err.
const Aparat = (() => {
  let blad = '';
  const md = typeof navigator !== 'undefined' && navigator.mediaDevices;
  const pisz = s => { const e = document.getElementById('err'), st = document.getElementById('start'); if (e && !(st && st.classList.contains('hidden'))) e.textContent = s; };
  const TXT = {
    NotAllowedError: 'Przeglądarka nie dostała zgody na aparat. Dotknij kłódki (albo „aA”) obok adresu strony, zezwól na aparat i odśwież stronę.',
    NotReadableError: 'Aparat jest zajęty. Zamknij inne programy i karty, które z niego korzystają, i spróbuj jeszcze raz.',
    NotFoundError: 'To urządzenie nie ma aparatu. Otwórz tę stronę na telefonie.',
  };
  TXT.SecurityError = TXT.NotAllowedError; TXT.AbortError = TXT.NotReadableError; TXT.DevicesNotFoundError = TXT.NotFoundError;
  if (md && md.getUserMedia) {
    const gum = md.getUserMedia.bind(md);
    md.getUserMedia = async c => {
      blad = '';
      const zgoda = setTimeout(() => pisz('Przeglądarka czeka na zgodę na aparat. Wybierz „Zezwól” w okienku przy adresie strony. Jeśli okienka nie ma, dotknij kłódki obok adresu albo otwórz stronę w Chrome lub Safari.'), 5000);
      try {
        let s;
        try { s = await gum(c); }
        catch (e) {   // aparat nie umie prosić o tę rozdzielczość → drugi raz bez wymagań
          if (!c || typeof c.video !== 'object' || !/NotReadable|Overconstrained|Abort/.test(e.name)) throw e;
          s = await gum({ audio: false, video: c.video.facingMode ? { facingMode: 'environment' } : true });
        }
        setTimeout(() => { const v = document.querySelector('video'); if (!v || v.readyState < 2) pisz('Aparat się włączył, ale nie daje obrazu. Zamknij inne programy, które z niego korzystają, i odśwież stronę.'); }, 7000);
        return s;
      } catch (e) { blad = TXT[e.name] || (e.name + ': ' + e.message); throw e; }
      finally { clearTimeout(zgoda); }
    };
  } else blad = 'Ta przeglądarka nie daje dostępu do aparatu. Otwórz stronę w Chrome albo Safari na telefonie.';
  return { opis: e => blad || (e && e.message ? 'Nie udało się włączyć aparatu: ' + e.message : 'Nie udało się włączyć aparatu. Odśwież stronę i spróbuj jeszcze raz.') };
})();

/* ---------- Podpowiedź od mistrza gry na ekranach z aparatem (2026-12-26) ----------
   Ekran gry (index.html) pokazuje ją u siebie; tu strony otwarte z telefonu gracza (?g=…&r=osoba): zegar, wieża, niebo, list, płachta, analizator, Atlas.
   Zapamiętuje „widziane” pod tym samym kluczem co ekran gry, więc po powrocie nie wyskakuje drugi raz. */
addEventListener('DOMContentLoaded', () => {
  const r = new URLSearchParams(location.search).get('r');
  if (!ROLES[r] || document.getElementById('hint-text') || new URLSearchParams(location.search).has('pokaz')) return;
  const LS = 'rebirth-hint-seen-' + GAME_ID, el = document.createElement('div');
  el.id = 'podp-okno';
  el.style.cssText = 'display:none;position:fixed;left:10px;right:10px;top:calc(10px + env(safe-area-inset-top));z-index:2147483000;max-width:520px;margin:0 auto;padding:12px 14px;border:1px solid #c9a24a;border-radius:14px;background:rgba(42,33,19,.96);color:#f1e6cf;font:15px/1.5 system-ui,sans-serif;box-shadow:0 8px 30px rgba(0,0,0,.6)';
  el.innerHTML = '<div style="font:12px Georgia,serif;letter-spacing:.08em;color:#c9a24a">SYGNAŁ Z PRZYSZŁOŚCI</div><div id="podp-okno-t" style="margin:4px 0 10px"></div><button type="button" style="min-width:90px">OK</button>';
  document.body.appendChild(el);
  let nr = 0;
  Store.on('hints', hs => {
    const c = [hs && hs[r], hs && hs.all].filter(Boolean).sort((a, b) => b.t - a.t)[0], on = !!c && c.t > (+localStorage.getItem(LS) || 0);
    el.style.display = on ? 'block' : 'none';
    if (!on || nr === c.t) return;
    nr = c.t; el.querySelector('#podp-okno-t').textContent = c.text; try { Snd.chime(); } catch (e) {}
    el.querySelector('button').onclick = ev => { ev.stopPropagation(); localStorage.setItem(LS, c.t); el.style.display = 'none'; };
  });
});

/* ---------- Ekran nie gaśnie podczas gry (autor 2026-12-28) ----------
   Wygaszony telefon usypia stronę, więc gracz nie słyszy sygnału „Nowa transmisja”. Screen Wake Lock: Android Chrome, iPhone od iOS 16.4.
   Blokada puszcza sama, gdy strona znika z ekranu — bierzemy ją ponownie po powrocie. Safari może wymagać dotknięcia, stąd próba przy dotyku.
   Nie działa po ręcznym zablokowaniu telefonu; tryb oszczędzania baterii może ją odrzucić. Tylko strony graczy i panel mistrza gry. */
const NieGas = (() => {
  const STRONY = ['', 'index', 'panel', 'ar', 'wieza', 'niebo', 'tkanina', 'zegar', 'atlas', 'atlas-karta', 'analiza'];
  const strona = location.pathname.split('/').pop().replace(/\.html$/, '');
  let blokada = null, wToku = false;
  async function wez() {
    if (blokada || wToku || document.hidden || !('wakeLock' in navigator)) return;
    wToku = true;
    try {
      const b = await navigator.wakeLock.request('screen');
      blokada = b; b.addEventListener('release', () => { if (blokada === b) blokada = null; });
    } catch (e) { /* odmowa (bateria, brak dotknięcia) — następna próba przy dotyku albo powrocie na stronę */ }
    wToku = false;
  }
  if (STRONY.includes(strona)) {
    wez();
    document.addEventListener('visibilitychange', wez);
    addEventListener('pointerdown', wez, { passive: true });
  }
  return { aktywna: () => !!blokada, wez };
})();
