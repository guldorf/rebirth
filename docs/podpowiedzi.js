// REBIRTH — gotowe podpowiedzi do każdej zagadki (autor 2026-12-26: „jeżeli gracze utkną, od razu mistrz gry będzie mógł im wysłać”).
// Panel pokazuje je przy bieżącej zagadce; NIC nie wysyła się samo — zawsze klika mistrz gry. Na telefonie: „Sygnał z przyszłości”.
// Kolejność = od delikatnej do rozwiązania. o = czego dotyczy (widzi tylko mistrz gry), t = tekst dla graczy (tekst albo funkcja stanu gry S),
// koniec: true = zdradza rozwiązanie (panel pyta przed wysłaniem). Klucze jak STEPS w common.js. Bez imion graczy: repozytorium jest publiczne.
const tarczeSejfu = S => {                                         // ustawienia 6 tarcz, przy których wszystkie koła stoją dobrze (wzory z SAFE.raw)
  const f = (S.safe && S.safe.off) || [], g = i => f[i] || 0, m = SAFE.mod;
  const c = m(-g(2)), b = m(-2 * c - g(1)), a = m(b - g(0)), z = m(-g(5)), x = m(-z - g(3)), y = m(x - g(4));
  return [a, b, c, x, y, z];
};
const GODZ = ['XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI'];   // tak telefon opisuje położenie tarczy: GODZ[mod(-położenie)]
const PODPOWIEDZI = {
  logowanie: [
    { o: 'gdzie zacząć', t: 'Wszystko, czego potrzebujecie na początek, jest na wizytówce Chronos Ekspres.' },
    { o: 'Wi-Fi i adres gry', t: 'Połączcie telefony z siecią Chronos_Ekspres. Hasło to numer z wizytówki, bez odstępów. Potem zeskanujcie kod QR.', koniec: true },
  ],
  sejf: [
    { o: 'kto widzi mechanizm', t: 'Tylko jedno z Was widzi mechanizm sejfu. Niech ta osoba mówi, kto i w którą stronę kręci.' },
    { o: 'od czego zacząć', t: 'Nie kręćcie wszyscy naraz. Zacznijcie od koła, które napędza tylko jedna tarcza.' },
    { o: 'kolejność', t: 'Gdy koło z jednym napędem stoi dobrze, nie ruszajcie już jego tarczy. Ustawcie następne koło drugą tarczą, a na końcu ostatnie. Potem tak samo drugie ogniwo.' },
    { o: 'ustawienie tarcz', koniec: true, t: S => { const d = tarczeSejfu(S), o = dialOwners(S.meta); return 'Ustawcie tarcze na liczby: ' + d.map((v, i) => pname(o[i], S.meta) + ', ogniwo ' + (i < 3 ? 'I' : 'II') + ': ' + GODZ[SAFE.mod(-v)]).join('; ') + '. Najpierw całe ogniwo I.'; } },
  ],
  pierscienie: [
    { o: 'płachta', t: 'Płachta, w którą zawinięto paczkę, to nie jest zwykłe opakowanie. Rozłóżcie ją na podłodze.' },
    { o: 'cyfry parami', t: 'Czytajcie cyfry z sejfu po dwie. To trzy liczby, a każda ma na płachcie swój znak.' },
    { o: 'który pierścień', t: 'Pierwsza liczba to pierścień zewnętrzny, druga środkowy, trzecia wewnętrzny.' },
    { o: 'liczby', koniec: true, t: S => { const n = ((S.safe && S.safe.code) || SAFE.KOD).match(/../g); return 'Znajdźcie na płachcie znaki numer ' + n[0] + ', ' + n[1] + ' i ' + n[2] + '. Ustawcie je na pierścieniach: ' + n[0] + ' na zewnętrznym, ' + n[1] + ' na środkowym, ' + n[2] + ' na wewnętrznym.'; } },
  ],
  list: [
    { o: 'gdzie list', t: 'Rozwińcie nadpalony papier, którym owinięta była wieża. Część rysunku zabrał ogień.' },
    { o: 'kto go odczyta', t: 'Niech każde z Was spojrzy na list przez soczewkę czasu w telefonie. Jednej osobie list odpowie.' },
    { o: 'skanowanie', koniec: true, t: 'Trzymajcie aparat nad całym listem i naciskajcie SCAN. Trzeba siedmiu skanów, żeby wróciła spalona część.' },
  ],
  labirynt: [
    { o: 'porównać z rysunkiem', t: 'Porównajcie wieżę z rysunkiem na liście. Na rysunku czegoś brakuje.' },
    { o: 'złote końcówki', t: 'Złote końcówki na dachu wieży dają się zdjąć. Same przyciągają się do siebie.' },
    { o: 'śrubokręt', t: 'Złóżcie wszystkie pięć złotych końcówek w jeden długi pręt. Są jednakowe, a każda na jednym końcu ma trójkątny otwór.' },
    { o: 'śruba', koniec: true, t: 'Włóżcie złożony pręt w otwór ze złotym kołnierzem z boku wieży i wykręćcie śrubę. Potem postawcie wieżę pionowo.' },
  ],
  antena: [
    { o: 'słaby zasięg', t: 'Sygnał jest za słaby. Co robi się ze starym radiem, gdy trzeszczy?' },
    { o: 'mają już antenę', t: 'Wasz złoty pręt może być czymś więcej niż śrubokrętem.' },
    { o: 'gdzie ją włożyć', koniec: true, t: 'Włóżcie złoty pręt w puste gniazdo na środku dachu wieży, wystającym trójkątem w dół. To jest antena.' },
  ],
  rytm: [
    { o: 'gdzie patrzeć', t: 'Zegarmistrz nie poda kodu na głos. Popatrzcie na koła za szybą. Jeszcze niedawno tylko zgrzytały.' },
    { o: 'co znaczą ruchy', t: 'Koła ruszają, stają i znowu ruszają. Policzcie, ile razy ruszą, zanim zrobią dłuższą przerwę.' },
    { o: 'przerwy', t: 'Krótka przerwa oddziela cyfry. Po długiej wszystko zaczyna się od początku. Niech jedno z Was liczy na głos, a drugie zapisuje.' },
    { o: 'kod', koniec: true, t: () => 'Koła wystukują cyfry: ' + RYTM.kod.split('').join(', ') + '. Wpiszcie je w telefonie.' },
  ],
  kryptex: [
    { o: 'strona z dziennika', t: 'Kod do pierścieni jest na stronie z dziennika Zegarmistrza. Czytajcie ją powoli.' },
    { o: 'błędy', t: 'Zegarmistrz zrobił błędy celowo. W każdym zdaniu jedno słowo jest napisane źle.' },
    { o: 'co liczyć', t: 'Policzcie, które w zdaniu jest błędne słowo. Pięć zdań to pięć liczb.' },
    { o: 'błędne słowa', t: 'Błędne słowa to: wierzy, karze, warzyć, morze, chart.' },
    { o: 'kod', koniec: true, t: 'Ustawcie pierścienie po kolei na 11, 10, 8, 3 i 15.' },
  ],
  most: [
    { o: 'co znaczą fale', t: 'Policzcie grzbiety na każdej fali. Ile grzbietów, tyle minut idzie przez portal.' },
    { o: 'poćwiczyć na stole', t: 'Przećwiczcie przejście tabliczkami na stole. Dwie fale idą razem tak długo, jak wolniejsza z nich.' },
    { o: 'dwie wolne razem', t: 'Dwie najwolniejsze fale muszą przejść razem. Po drugiej stronie powinna już czekać szybka, która odniesie soczewkę.' },
    { o: 'przejścia', koniec: true, t: 'Czerwona i żółta tam. Czerwona wraca. Zielona i fioletowa tam. Żółta wraca. Czerwona i żółta tam. Razem 17 minut.' },
  ],
  zdjecie: [
    { o: 'zdjęcie z kryptexu', t: 'Wróćcie do wyblakłego zdjęcia z kryptexu. Ta sama osoba, która odczytała list, zobaczy na nim więcej.' },
    { o: 'skanowanie', t: 'Spójrzcie na zdjęcie przez soczewkę czasu i naciskajcie SCAN, aż wróci cały obraz.' },
    { o: 'figurka', t: 'Zakreślona na zdjęciu figurka naprawdę stoi w tym pokoju. Poszukajcie jej na półce.' },
    { o: 'schowek w figurce', koniec: true, t: 'Weźcie z półki małego strażnika w zielonym płaszczu, figurkę Dr Dooma. Od spodu ma zakrętkę, a w środku jest korba.' },
  ],
  zegary: [
    { o: 'korba', t: 'Nałóżcie korbę z figurki na oś w boku wieży. Jedno z Was zobaczy wskazówki przez aparat.' },
    { o: 'godzina z logo', t: () => 'Spójrzcie na logo Chronos Ekspres. Zegar pokazuje na nim ' + clockFmt(ZEGARY.logo) + '. Kręćcie korbą, aż wskazówki na planszy staną tak samo.' },
    { o: 'co to jest x', t: 'Czerwone wskazówki też się spieszą. O ile minut wyprzedzają godzinę z logo? To jest Wasze x.' },
    { o: 'jak liczyć', t: 'Każdy cofa swój zegar o tyle razy x, ile ma napisane nad tarczą. Wszystkim musi wyjść ta sama godzina.' },
    { o: 'prawdziwa godzina', koniec: true, t: S => { const z = S.zegary; return z && z.logo != null ? 'Wasze x to ' + z.x + ' minut, a prawdziwa godzina to ' + clockFmt(z.t) + '. Wpisuje ją każdy, kto ma zegar.' : ''; } },
  ],
  totemy: [
    { o: 'wiersz', t: 'Na stronie z dziennika jest wiersz. Mówi, na jakie światło czeka kogut, a na jakie sowa.' },
    { o: 'gdzie je postawić', t: 'Kogut należy do Słońca, sowa do Księżyca. Ich pola są na blacie obok wieży.' },
    { o: 'nie za wcześnie', t: 'Czerwone i pomarańczowe światło to jeszcze nie ta chwila. Kto się pospieszy, zaczyna dzień od nowa.' },
    { o: 'kiedy dokładnie', koniec: true, t: 'Postawcie koguta na Słońcu, gdy wieża świeci na żółto, a sowę na Księżycu, gdy świeci zimnym, białym światłem. Oboje muszą zostać na swoich polach.' },
  ],
  tabliczki: [
    { o: 'kto widzi znaki', t: 'Niech każde z Was spojrzy przez aparat na gwiazdozbiory na wieży. Jedna osoba zobaczy na nich coś innego.' },
    { o: 'znaki to planety', t: 'Znaki na segmentach to planety. Policzcie, która z kolei jest każda z nich, licząc od Słońca.' },
    { o: 'nazwy znaków', t: 'Znaki planet: ☿\uFE0E Merkury, ♀\uFE0E Wenus, ⊕ Ziemia, ♂\uFE0E Mars, ♃\uFE0E Jowisz, ♄\uFE0E Saturn, ⛢\uFE0E Uran, ♆\uFE0E Neptun, ♇\uFE0E Pluton.' },
    { o: 'muszla', t: 'Muszla na blacie rośnie według liczb. Każda jest sumą dwóch poprzednich: 1, 2, 3 i co dalej? Zatrzymajcie się przed dziesiątką.' },
    { o: 'które segmenty', koniec: true, t: 'Podnieście po kolei segmenty 1, 2, 3, 5 i 8: Wielki Wóz (Merkury), Kasjopeja (Wenus), Orion (Ziemia), Lew (Jowisz), Bliźnięta (Neptun).' },
  ],
  planety: [
    { o: 'karta Atlas', t: 'Połóżcie na stole kartę Atlas z wieży. Osoba, która czyta niebo, otwiera na telefonie „Karta Atlas (aparat)” i kieruje aparat na kartę.' },
    { o: 'która noc', t: 'Szukacie nocy, w której zadziałała pierwsza próbka leku. Mówili o niej w radiu. Nagranie jest w Transmisjach.' },
    { o: 'data', t: 'To noc z 2 na 3 listopada 2036 roku. Ustawcie tę datę w Atlasie nieba i sprawdźcie, w jakim znaku stoi każda planeta.' },
    { o: 'gdzie je ustawić', t: 'Astronom dyktuje położenia z Atlasu, a ktoś inny otwiera na swoim telefonie „Planety na mapie nieba (aparat)”, kieruje aparat na mapę nieba na maszynie i przesuwa każdą planetę do jej znaku.' },
    { o: 'ustawienie planet', koniec: true, t: 'Merkury do Skorpiona, Wenus i Mars do Wagi, Jowisz do Bliźniąt, Saturn do Panny.' },
  ],
  kola: [
    { o: 'gdzie reszta baterii', t: 'Resztę baterii ściągnęło coś na falach. Które urządzenie w tym domu robi fale?' },
    { o: 'mikrofalówka i klucz', t: 'Zajrzyjcie do mikrofalówki. Szkatułkę otworzy koło zębate z szufladki, którą maszyna właśnie wysunęła. Włóżcie je w szczelinę i obróćcie około dwóch razy.' },
    { o: 'klapka z Księżycami', t: 'Pod bateriami w szkatułce leży płytka. Odwróćcie ją: pokazuje, jak ustawić fazy Księżyca na klapce.' },
    { o: 'jak ruszyć fazy', t: 'Małe kółka zębate z wieczka szkatułki mają magnesy. Przesuńcie nimi fazy na klapce, a potem przekręćcie pokrętło. Gdy w okienku pokaże się otwarta kłódka, podnieście klapkę za uchwyty.' },
    { o: 'które pierwiastki', t: 'Włóżcie próbkę z kapsuły do czytnika ze znakiem promieniowania. Osoba, która rozumie materię, zobaczy na telefonie, z czego jest zrobiona.' },
    { o: 'w jakiej kolejności', t: 'Wpinajcie baterie od największej masy atomowej do najmniejszej, od pierwszego gniazda. Masa to nie to samo co liczba atomowa.' },
    { o: 'rząd baterii', koniec: true, t: 'Wepnijcie po kolei: BI, HF, DY, PR, RU. SM i GD zostawcie obok.' },
  ],
  zaplon: [
    { o: 'hasło: o kim mowa', t: 'Jakiego słowa człowiek nigdy nie wpisałby jako hasła, bo zdradziłoby, kim jest?' },
    { o: 'hasło', t: 'Hasłem jest jego własne nazwisko: IKCELUG.' },
    { o: 'warunki razem', t: 'Każdy telefon ma inne warunki. Spiszcie wszystkie na jednej kartce. To nie są liczby atomowe, tylko cztery różne cyfry.' },
    { o: 'od czego zacząć', t: 'Zacznijcie od irydu: jest większy niż 3 i mniejszy niż 5.' },
    { o: 'cyfry', koniec: true, t: 'Os 9, Nb 6, Re 3, Ir 4. Kod zapłonu to 96 / 34.' },
  ],
  awaria: [
    { o: 'który pierwiastek', t: 'Szukajcie pierwiastka o liczbie atomowej 64. Osoba, która rozumie materię, ma tablicę w telefonie.' },
    { o: 'gadolin', t: 'Liczba 64 to gadolin. Ma na baterii litery GD.' },
    { o: 'gdzie wpiąć', koniec: true, t: 'Wepnijcie GD w pierwsze wolne gniazdo, zaraz za RU. Pozostałych nie ruszajcie.' },
  ],
  reaktor: [
    { o: 'list z książkami', t: 'Lista książek była w schowku pod mapą nieba. Osoba, która czyta przeszłość, zobaczy na niej właściwe tytuły.' },
    { o: 'tytuły książek', t: S => { const k = ((S.meta && S.meta.story && S.meta.story.ksiazki) || []).filter(Boolean); return k.length ? 'Zajrzyjcie między kartki tych książek: ' + k.map(x => '„' + x + '”').join(', ') + '.' : ''; } },
    { o: 'karty na płachcie', t: 'Rozłóżcie płachtę z paczki na podłodze. Na polach są te same znaki co na kartach. Kładźcie karty po jednej.' },
    { o: 'wszyscy naraz', koniec: true, t: 'Każdy kuca przy swojej karcie i trzyma telefon pół metra nad nią, aparatem w dół. Wszyscy muszą patrzeć naraz i nie odrywać telefonów, aż most się zbuduje.' },
  ],
  final: [
    { o: 'fiolka', t: 'Wyjmijcie fiolkę z rdzenia i naciśnijcie w telefonie „Mamy fiolkę”. Potem posłuchajcie.' },
    { o: 'dyplom', koniec: true, t: 'Osoba, która widzi przeszłość, niech jeszcze raz spojrzy na dyplom przez soczewkę czasu. Leżał w schowku pod mapą nieba, razem z listą książek.' },
  ],
};
const podpTekst = (p, S) => { try { return typeof p.t === 'function' ? p.t(S || {}) : p.t; } catch (e) { return ''; } };
if (typeof module !== 'undefined') module.exports = { PODPOWIEDZI };
