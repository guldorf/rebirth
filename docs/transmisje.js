/* REBIRTH — transmisje z przyszłości.
 * Krótkie wiadomości z 2059: po zalogowaniu (wstęp) i po każdej zagadce. Każda trafia na JEDEN telefon,
 * po kolei (Gracz 1, 2, 3…; pomija telefony offline). Najpierw ekran „Nowa transmisja”, ktoś naciska
 * „Odtwórz”, wszyscy oglądają razem. Pozostałe telefony pokazują, na którym telefonie jest transmisja.
 * Odtworzone: trans/{krok} = {by, t}; można je obejrzeć jeszcze raz (przycisk „Transmisje”).
 * Nic wprost — fabuła składa się po kawałku, a w finale wszystko się wyjaśnia.
 * Klucz = krok gry; transmisja czeka, gdy ten krok zostanie rozwiązany.
 * video: ścieżka do filmiku (np. 'filmy/logowanie.mp4') — gdy jest, gra film zamiast tekstu.
 * Ostatnie zdanie każdej transmisji zapowiada (nie wprost) następną zagadkę.
 * img: obraz „z archiwum 2059” pokazywany nad tekstem (prototyp RSC albo podpowiedź do następnej zagadki).
 * audio: nagranie lektora (docs/audio/<krok>.wav) — gra razem z pisanym tekstem; gdy go brak, sam tekst.
 * {NAUKOWIEC} = imię z panelu (Fabuła). Odkrywczyni antidotum NIE pada — gracze czytają ją na dyplomie w finale.
 * {POWIERNIK} = komu gracze oddali fiolkę (celownik, przyjaciel rodziny), {PRZYJACIEL_M} = kto nie może jej dostać (imię, mianownik;
 *   jego nazwisko czytane wspak to Ikcelug) — oba z panelu (Fabuła), tylko w epilogu-żarcie. {PRZYJACIEL} = stare pole (celownik).
 * Ikcelug = twórca wirusa (wspominany kilka razy); w epilogu wychodzi, że to nazwisko przyjaciela czytane wspak.
 * epilog: pokazuje się tylko Graczowi 1, 3 minuty po zamknięciu ostatniej transmisji (nie jest krokiem gry). Nagranie epilogu
 *   czyta pole say: w miejscu imienia przyjaciela [szum] (imię jest tylko na ekranie, nie w publicznym pliku audio).
 * Artykuły z archiwum (między zagadkami): kind 'gazeta' = wycinek na pożółkłym papierze (bez lektora), kind 'radio' = serwis
 *   radiowy czytany głosem spikerki; after = po którym kroku się pojawia. Liczą się do kolejki, ale nie do numerów transmisji.
 */
const TRANSMISJE = {
  logowanie: { video: null, img: 'img/trans/rsc.svg', audio: 'audio/01_logowanie.wav', lines: [
    '…sygnał… jeśli to odbieracie, RSC dotarł.',
    'Za wcześnie. Reaktor nie wytrzymał skoku — dziesięć lat za daleko.',
    'Dla mnie każdy dzień zaczyna się od nowa. Ten sam poranek, te same wiadomości.',
    'Nie mogę wam wszystkiego powiedzieć. Musicie sami zrozumieć, co się stało. I dlaczego.',
    'Zacznijcie od sejfu. Tarcze macie wy, ale mechanizm widzi tylko jedno z was.',
    'Słuchajcie go uważnie — on wie, co robi.' ] },
  // zaglusz: w nagraniu w miejscu [pisk] głośny szum i pisk (lektor/radio.js), na ekranie zakłócenia zamiast słów (prośba autora — za oczywiste)
  sejf: { video: null, audio: 'audio/02_sejf.wav', zaglusz: true,
    say: ['Sejf był jej pomysłem. Mówiła, że najcenniejsze rzeczy chowa się za cierpliwością, nie za zamkiem.', 'Zapiszcie te cyfry. Otworzą wam drogę do maszyny.',
      'Same liczby nic nie znaczą. Spójrzcie na… [pisk] — każda… [pisk] swój znak.', 'Trzy znaki, trzy pierścienie. Maszyna otworzy się tylko przed nimi.'],
    lines: [
    'Sejf był jej pomysłem. Mówiła, że najcenniejsze rzeczy chowa się za cierpliwością, nie za zamkiem.',
    'Zapiszcie te cyfry. Otworzą wam drogę do maszyny.',
    'Same liczby nic nie znaczą. Spójrzcie na ▓▒░▒▓█▒░, ░▒ ▓█▒░▓ ▒▓░█▒▓▒░ ▓▒░█▒▓ — każda ▒▓█░▒▓ ▓░ ▒█▓ swój znak.',
    'Trzy znaki, trzy pierścienie. Maszyna otworzy się tylko przed nimi.' ] },
  pierscienie: { video: null, audio: 'audio/03_pierscienie.wav', lines: [
    'Maszyna otwarta. Pierwszy raz od dziesięciu lat ktoś zajrzał do środka.',
    'Wokół wieży owinięty jest mój list. Ogień zawsze zabiera tę samą część.',
    'Nie każdy go odczyta. Tylko jedno z was potrafi zajrzeć w przeszłość — reszta zobaczy zwykły, nadpalony papier.',
    'Znajdźcie tę osobę. Bez niej wieża się nie obudzi.' ] },
  list: { video: null, audio: 'audio/04_list.wav', lines: [
    'Pisałem ten list dziesiątki razy. Ogień zawsze zabiera tę samą część.',
    'Wiedziałem, że ktoś z was go odczyta.',
    'Wieża śpi zamknięta. Wszystko, czego potrzebujecie, żeby ją obudzić, macie przed oczami.',
    'Przypatrzcie się jej. Nie wszystko, co do niej przymocowane, musi na niej zostać.' ] },
  zasieg: { video: null, after: 'labirynt', title: 'SŁABY ZASIĘG', audio: 'audio/05_zasieg.wav',
    say: ['…sy… [szum] …gnał… czy… słychać mnie?', '…wieża… stoi… widzę was… ale… [szum]', '…za słaby… zasięg… nie przebiję się… [szum]', '…muszę być… wyżej… wymyślcie… coś…'],
    lines: [
    '…sy…gnał… czy… słychać mnie?',
    '…wieża… stoi… widzę was… ale…',
    '…za słaby… zasięg… nie przebiję się…',
    '…muszę być… wyżej… wymyślcie… coś…',
    '— SŁABY ZASIĘG. TRANSMISJA PRZERWANA —' ] },
  paczka: { video: null, after: 'antena', audio: 'audio/06_paczka.wav', lines: [
    'Teraz was słyszę! Wieża stoi. Pierwszy raz od lat ktoś ją podniósł.',
    'Słyszeliście wieżę? Przesłałem wam paczkę na próbę. Bez deflektora przejdą tylko drobiazgi.',
    'Przeszła tylko jedna bateria. Reszta paczki rozszczepiła się w zakłóceniach — coś na falach ją ściągnęło.',
    'Nie pytajcie jeszcze, do czego służy. Schowajcie ją dobrze.',
    'W wieży ukryłem panel. Otwierają go cztery cyfry, ale nie powiem ich na głos. Nie wiem, kto jeszcze nas słucha.',
    'Na szczęście moja maszyna potrafi mówić bez słów.',
    'Do tej pory tylko zgrzytała. Przyjrzyjcie się jej teraz.' ] },
  labirynt: { video: null, after: 'rytm', img: 'img/trans/dziennik.svg', audio: 'audio/06_panel.wav', lines: [
    'Policzyliście! Wiedziałem, że zrozumiecie mój mechanizm.',
    'Posłuchajcie mnie teraz uważnie, bo sygnał długo nie wytrzyma.',
    'Ta maszyna to nie jedno urządzenie. To dziesiątki zamków, a każdy pilnuje innej chwili.',
    'Będziecie przeprowadzać światło przez portal, zanim się zamknie — tylko tym nasyci się mój deflektor.',
    'Stare zdjęcie pokaże wam więcej, niż widać gołym okiem.',
    'Będziecie słuchać zegarów, które kłamią, i szukać prawdy pomiędzy nimi.',
    'Dzień i noc muszą wrócić na swoje miejsca. Ogień i mądrość — każde w swoim czasie.',
    'Wieża przemówi znakami, których nie znacie. Ktoś je jednak odczyta.',
    'Potem niebo. Pięciu wędrowców musi stanąć tak, jak stali tamtej nocy.',
    'A na końcu serce maszyny. Jest martwe. Ożyje dopiero, gdy podacie mu właściwą materię, we właściwej kolejności.',
    'Każde z was ma w sobie coś, czego reszta nie ma. Ja to wiem. Wy jeszcze nie.',
    'Ale najpierw dziennik. Wieża właśnie otworzyła przed wami swój panel. Za nim czeka strona z mojego dziennika i pięć pierścieni.',
    'Czytajcie uważnie — nie każde słowo jest tym, czym się wydaje.' ] },
  kryptex: { video: null, audio: 'audio/07_kryptex.wav', lines: [
    'Pisałem dziennik w pośpiechu, ale błędy zostawiłem celowo.',
    'Obcy przeczytałby tylko zdania. Wy przeczytaliście liczby.',
    'Zdjęcie schowajcie. Przyjdzie na nie czas.',
    'Zanim prześlę wam coś większego, mój deflektor musi nasycić się światłem z waszych czasów.',
    'Portal otwiera się tylko na siedemnaście minut. Mam jedną soczewkę — a światło nie lubi czekać.',
    'Policzcie fale, zanim je puścicie.' ] },
  gazeta_2029: { kind: 'gazeta', after: 'kryptex', paper: 'KRONIKA DNIA', date: 'poniedziałek, 12 marca 2029', title: 'Genialny wirusolog odchodzi z Aurelis Biomedica', lines: [
    'Doktor Ikcelug, jeden z najzdolniejszych wirusologów swojego pokolenia, odchodzi z Aurelis Biomedica w Bazylei.',
    'Przez dziewięć lat kierował tam zespołem, który pracował nad szczepionkami nowej generacji.',
    'Nieoficjalnie mówi się, że zarząd przerwał jego ostatni projekt o nazwie „Chimera”.',
    'Według naszych informatorów eksperymenty wykraczały daleko poza to, na co pozwalała komisja etyczna.',
    'Ikcelug miał łączyć ze sobą wirusy, które w naturze nigdy by się nie spotkały.',
    'Rzecznik firmy zapewnia, że rozstanie odbyło się „za porozumieniem stron”.',
    'Pracownicy laboratorium opowiadają jednak o głośnej kłótni i trzaśnięciu drzwiami.',
    'Sam naukowiec odmówił komentarza, rzucił tylko w stronę dziennikarzy: „Świat jeszcze o mnie usłyszy”.',
    'Koledzy z branży twierdzą, że od miesięcy był coraz bardziej zamknięty w sobie i nieufny.',
    'Dokąd się teraz uda i co zrobi ze swoimi notatkami, tego na razie nie wie nikt.' ] },
  most: { video: null, img: 'img/trans/zegary.svg', audio: 'audio/08_most.wav', lines: [
    'Cztery fale po drugiej stronie. Deflektor świeci — jest pełen światła.',
    'Słyszycie wieżę? Teraz mogę przesyłać naprawdę.',
    'Pierwszy przyjechał kogut. Pilnujcie go — bez niego nie będzie świtu.',
    'Wróćcie do zdjęcia z kryptexu.',
    'Czas wyssał z niego kolory, ale nie pamięć.' ] },
  radio_2033: { kind: 'radio', after: 'most', paper: 'RADIO KRONIKA', date: '27 września 2033', title: 'Laboratorium nad doliną', audio: 'audio/09_radio_2033.wav', lines: [
    'Dobry wieczór, oto serwis informacyjny Radia Kronika.',
    'Mieszkańcy małej górskiej wioski skarżą się na tajemnicze laboratorium, które powstało nad ich doliną.',
    'Budynek należy do doktora Ikceluga, wirusologa, który cztery lata temu w niejasnych okolicznościach odszedł z Aurelis Biomedica.',
    'Okoliczni rolnicy mówią o ciężarówkach przyjeżdżających nocą i o ogrodzeniu pod napięciem.',
    'Inspekcja sanitarna dwukrotnie próbowała wejść na teren laboratorium — bez skutku.',
    'Były asystent naukowca powiedział naszemu reporterowi, że Ikcelug „przestał widzieć w ludziach ludzi”.',
    'Podobno nazywał ich pasożytami, które niszczą planetę.',
    'Asystent odszedł, gdy zobaczył, co dzieje się z myszami w zamkniętej części laboratorium.',
    'Sam doktor Ikcelug od lat nie udziela wywiadów i nie pokazuje się publicznie.',
    'Sprawą ma się teraz zająć prokuratura. To wszystko w tym serwisie.' ] },
  zdjecie: { video: null, audio: 'audio/10_zdjecie.wav', lines: [
    'Nasz dom. Tu wszystko się zaczęło. Wtedy jeszcze nikt nie wiedział, co nadchodzi.',
    'Na stole leżały jej notatki. Nikt ich wtedy nie rozumiał. Nawet ja.',
    'Zanim wysłałem wieżę, przesłałem wam na próbę kilka drobiazgów. Wylądowały dawno temu, w miejscach, które pamiętam z dzieciństwa.',
    'Mój mały strażnik w zielonym płaszczu pilnował korby przez te wszystkie lata. Teraz jest wasza.',
    'W moim świecie zegary kłamią. Każdy spieszy się inaczej.',
    'Prawdziwa godzina jest ukryta pomiędzy nimi — znajdźcie ją razem.' ] },
  zegary: { video: null, img: 'img/trans/totemy.svg', audio: 'audio/11_zegary.wav', lines: [
    'Ten dzień zawsze zaczyna się o tej samej godzinie.',
    'Kawa stygnie. W radiu mówią o nowych przypadkach w szpitalach. Najpierw dziesięć. Potem setki.',
    'I znowu to samo nazwisko: doktor Ikcelug. Podobno wirus wyszedł z jego laboratorium.',
    'A potem wszystko od nowa.',
    'Czas już dostroiliście. Wysłałem wam sowę — teraz macie oboje strażników.',
    'Teraz dzień i noc. Kogut i sowa czekają, aż wieża pokaże właściwą chwilę.',
    'Wiersz wam podpowie — jeśli posłuchacie światła.' ] },
  gazeta_2036: { kind: 'gazeta', after: 'zegary', paper: 'KRONIKA DNIA', date: 'sobota, 14 czerwca 2036', title: 'Tajemnicza choroba w trzech miastach', lines: [
    'Wczoraj, w piątek trzynastego, do szpitali w trzech miastach trafiło ponad dwustu chorych z tymi samymi objawami.',
    'Wysoka gorączka, kaszel i dezorientacja pojawiają się już kilka godzin po zakażeniu.',
    'Lekarze przyznają, że nigdy wcześniej nie widzieli tak szybko rozprzestrzeniającego się wirusa.',
    'Laboratorium referencyjne nadało mu roboczą nazwę CH-36.',
    'Według nieoficjalnych informacji jego budowa przypomina projekt „Chimera”, przerwany przed laty w Aurelis Biomedica.',
    'Policja szuka doktora Ikceluga, byłego szefa tego projektu, ale jego górskie laboratorium jest puste.',
    'Na miejscu znaleziono tylko spalone dokumenty i otwartą chłodziarkę na próbki.',
    'Ministerstwo Zdrowia apeluje o spokój i unikanie dużych zgromadzeń.',
    'Naukowcy z całego świata już pracują nad lekiem, ale ostrzegają, że to potrwa.',
    'Przed nami trudne dni — piszą lekarze w otwartym liście, który publikujemy na stronie trzeciej.' ] },
  totemy: { video: null, audio: 'audio/15_totemy.wav', lines: [
    'Dzień i noc są dla mostu jak dwa brzegi rzeki.',
    'Musieliście stanąć na obu naraz. Udało się.',
    'Czas, dzień i noc już dostroiliście. Zostało niebo.',
    'Jeden fałszywy ton i paczka znów zbłądzi.',
    'Na wieży są znaki, których nikt z was nie zna. Ktoś jednak umie czytać niebo.',
    'A kolejność podpowie wam natura: każda liczba to suma dwóch poprzednich, jak w muszli ślimaka. Znajdziecie ją na blacie, obok faz Księżyca.',
    'Zacznijcie od jedynki i idźcie w górę, póki starczy znaków.' ] },
  radio_2036: { kind: 'radio', after: 'totemy', paper: 'RADIO KRONIKA', date: '3 listopada 2036', title: 'Pierwsza próbka zadziałała', audio: 'audio/13_radio_2036.wav', lines: [
    'Mówi Radio Kronika. Mamy dla państwa wiadomość, na którą czekał cały świat.',
    'W nocy z drugiego na trzeciego listopada w małym laboratorium zadziałała pierwsza próbka leku na wirusa CH-36.',
    'Odkryła go młoda badaczka, która od czerwca prawie nie wychodziła z pracowni.',
    'Jej zespół liczy dziś zaledwie cztery osoby — wszyscy pozostali zachorowali.',
    'Zamiast szukać leku w wielkich bazach danych, próbowała tego, czego nikt wcześniej nie próbował: naświetlała, napromieniowywała, zmieniała i zaczynała od nowa.',
    'Koledzy żartowali, że od tych lamp sama zaczyna świecić w ciemności.',
    'Dziś nikt się nie śmieje: zakażone komórki w probówce wróciły do zdrowia w ciągu jednej nocy.',
    'Lek otrzymał nazwę ANT-36.',
    'Do produkcji jeszcze daleko, a wirus każdego dnia zabiera tysiące ludzi.',
    'Badaczka nie chciała rozmawiać z dziennikarzami. Powiedziała tylko: „Za późno. Ale nie na zawsze”.' ] },
  tabliczki: { video: null, img: 'img/trans/niebo.svg', audio: 'audio/14_tabliczki.wav', lines: [
    'W tamtych latach nikt nie patrzył w gwiazdy.',
    'Wszyscy patrzyli w liczby. Zakażeni. Zmarli. Zakażeni. Zmarli.',
    'Dziewięciu na dziesięciu.',
    'Ikcelug zniknął, zanim ktokolwiek zdążył go o cokolwiek zapytać.',
    'Zostało niebo. Pięć planet musi stanąć tak, jak stały tej nocy, gdy zadziałała pierwsza próbka.',
    'Ktoś z was wie, jak wtedy wyglądało niebo. Karta z wieży pomoże mu sobie przypomnieć — wystarczy, że spojrzy na nią przez telefon.' ] },
  gazeta_2041: { kind: 'gazeta', after: 'tabliczki', torn: true, paper: 'KRONIKA DNIA', date: 'sobota, 15 czerwca 2041', title: 'Złoty Medal Ocalenia dla twórczyni ANT-36', lines: [
    'W piątą rocznicę wybuchu zarazy Rada Ocalenia Ludzkości wręczyła w Genewie pierwszy w historii Złoty Medal Ocalenia.',
    'Nagrodę przyznano za odkrycie ANT-36 — leku, który zatrzymał wirusa CH-36.',
    'Laureatka przyjechała skromnie, bez ochrony i bez przygotowanego przemówienia.',
    'Powiedziała tylko, że medal należy się tym, których nie zdążyła uratować.',
    'Zaraza zabrała dziewięciu na dziesięciu ludzi, zanim lek trafił do szpitali.',
    'Gdyby nie ona, nie zostałby nikt.',
    'Twórca wirusa, doktor Ikcelug, wciąż pozostaje nieuchwytny.',
    'Interpol nie wyklucza, że ukrywa się pod zmienionym nazwiskiem, gdzieś wśród zwykłych ludzi.',
    'Uroczystość odbyła się w tej samej sali, w której pięć lat temu ogłoszono stan zagrożenia.',
    'Złoty medal z rąk przewodniczącego Rady odebrała dr hab.' ] },
  // planety → baterie → zapłon (autor 2026-12-23: baterie tuż przed finałem): po planetach maszyna oddaje klucz do szkatułki z bateriami
  planety: { video: null, img: 'img/trans/fiolka.svg', audio: 'audio/17_planety.wav', lines: [
    'Niebo ustawione dokładnie tak, jak tamtej nocy, gdy pierwsza próbka zadziałała.',
    'Pamiętam, jak płakała ze szczęścia w laboratorium. Było już za późno dla tylu ludzi.',
    'Ale nie musi być za późno. Czas, dzień i noc, planety — wszystko gra.',
    'Tylko serce maszyny wciąż jest martwe. Zasilą je baterie. Jedną już macie, a resztę paczki ściągnęło coś na falach. Klucz do niej maszyna właśnie wam oddała.',
    'Każdą zrobiłem z innego pierwiastka, bo tylko tak można precyzyjnie trącić strunę czasu. Nie wszystkie są potrzebne.',
    'Maszyna oddała wam też kapsułę. Nie bójcie się znaku na niej. W środku grzechocze odłamek serca mojej maszyny — tego, które się wypaliło.',
    'Ktoś z was rozumie materię. Niech zbada próbkę — jej skład podpowie wam, z czego zbudować nowe serce.' ] },
  radio_2058: { kind: 'radio', after: 'planety', paper: 'RADIO KRONIKA', date: '9 października 2058', title: 'Zegarmistrz i struny czasu', audio: 'audio/16_radio_2058.wav', lines: [
    'Radio Kronika, wiadomości ze świata nauki.',
    'W laboratorium chronofizyki na obrzeżach miasta trwają ostatnie testy urządzenia, które jego twórca nazywa Regulatorem Strun Czasu.',
    'Konstruktor, młody fizyk nazywany przez kolegów Zegarmistrzem, pracuje nad nim od piętnastu lat.',
    'Twierdzi, że czas nie płynie jak rzeka, tylko drga jak struna — i że da się go nastroić.',
    'Środowisko naukowe jest podzielone: jedni mówią o geniuszu, inni o obsesji.',
    'Zasilanie zapewnia eksperymentalny reaktor fuzyjny, który podczas ostatniej próby odciął prąd w całej dzielnicy.',
    'Zegarmistrz nie ukrywa, skąd wzięła się jego pasja: zaraza odebrała mu wielu bliskich, gdy był jeszcze młody.',
    'Mówi, że nie chce zmieniać historii — chce tylko, żeby lek zdążył na czas.',
    'Pierwsza pełna próba zaplanowana jest na wiosnę przyszłego roku.',
    'Zapytany, czego się boi, odpowiedział: „Że utknę w jednym dniu na zawsze”.' ] },
  // baterie → zapłon (autor 2026-12-15, bez 4 fragmentów rdzenia): reaktor czeka na zapłon (hasło + zagadka Logika);
  // po zapłonie reaktor rusza i gaśnie (telefony: rozruch i blackout) → transmisja awaryjna
  kola: { video: null, audio: 'audio/12_kola.wav', lines: [
    'Serce maszyny bije. Słyszycie?',
    'Tak samo biło, kiedy uruchomiłem ją pierwszy raz.',
    'Baterie żyją. Reaktor czeka już tylko na zapłon.',
    'Zamknąłem go hasłem: jedynym słowem, którego Ikcelug nigdy by nie wpisał.',
    'Potem liczby. Ułóżcie je tak, jak każe logika, nie serce.' ] },
  zaplon: { video: null, audio: 'audio/18_zaplon.wav', title: 'TRANSMISJA AWARYJNA', lines: [
    'Kod przyjęty. Zapłon! Odpalam reaktor…',
    '…nie, nie, nie! Reaktor gaśnie!',
    'Motyla noga! Zapomniałem, zapomniałem…',
    'Na końcu był jeszcze jeden pierwiastek. Nie pamiętam jego nazwy, ale pamiętam liczbę atomową: 64.',
    'Szybko, szybko, nie mamy czasu! Bez niego reaktor nie utrzyma mostu i pętla zamknie się na zawsze.',
    'Działajcie! Działajcie!' ],
    // mowa = własne SSML dla linijki (nr od 0): dwa „Działajcie!” w pośpiechu, drugie wyżej i szybciej
    mowa: { 5: "<prosody rate='+38%' pitch='+6%'>Działajcie!</prosody><break time='160ms'/><prosody rate='+55%' pitch='+24%'>Działajcie!</prosody>" } },
  awaria: { video: null, audio: 'audio/19_most.wav', lines: [
    'Słyszycie? Reaktor znowu buczy!',
    'Ale most w czasie wciąż jest zamknięty, a rdzeń stoi pusty.',
    'Przez lata szukałem czterech fragmentów rdzenia. Myślałem, że to części, które trzeba odlać z metalu. Myliłem się.',
    'To nie są rzeczy. To wy. Każde z was ma swój dar: kto liczy, kto pamięta, kto rozumie materię i kto czyta niebo.',
    'Rozłóżcie płachtę, w którą zawinąłem paczkę. Od początku była mapą rdzenia.',
    'Cztery karty już na was czekają — po jednej dla każdego z was.',
    'Nie spuszczajcie oczu z maty. Ani na chwilę.',
    'I nie wszystko naraz — jedno po drugim. Most musi poznać każde z was osobno.',
    'Wiem, że bardzo lubicie czytać książki. Ja też… W moim czasie została mi jedna półka i te same strony, czytane w kółko.',
    'Dlatego karty schowałem tam, gdzie zawsze zaglądacie: między kartki. Których książek? List już macie. Kto czyta przeszłość, ten zobaczy.' ] },
  reaktor: { video: null, audio: null, final: true, lines: [
    'Widzę was! Most stoi. Przeszedłem. Udało się!',
    'Struny czasu drgają równo. Rdzeń mnie wypuścił. Pierwszy raz od lat jutro będzie inne niż dziś.',
    'Dziękuję. Wyciągnęliście mnie z pętli.',
    'Nazywam się {NAUKOWIEC}. Tak — to ja, Zegarmistrz. Kiedyś usiądę przy tym samym stole co wy, tylko po drugiej stronie czasu.',
    'Za dziesięć lat wybuchnie zaraza. Tym razem antidotum będzie gotowe wcześniej. Nie ja je wymyśliłem — ja zbudowałem tylko maszynę, żeby zdążyć.',
    'Spróbujcie jeszcze raz odczytać dyplom. Teraz zobaczycie, kto je stworzył.',
    'Fiolkę oddajcie zaufanemu przyjacielowi rodziny. Ta osoba będzie wiedziała, co z nią zrobić. Byle nie wpadła w ręce Ikceluga.',
    'Resztę zostawiam wam. Do zobaczenia — za dziesięć lat.' ],
    // autor 2026-12-23: transmisja czeka, aż gracze wyjmą fiolkę i minie cisza (final/fiolka; ekran w index.html: finalCisza)
    czeka: st => !!(st.final && st.final.fiolka) && !(typeof finalTrwa === 'function' && finalTrwa()) },
  epilog: { video: null, audio: 'audio/20_epilog.wav', epilog: true,
    say: ['…sygnał słabnie… jeszcze jedno…', 'Gratuluję wam jeszcze raz. Naprawdę. Pierwszy raz od lat wiem, że jutro będzie inne.', 'Cieszę się, że oddaliście fiolkę… [szum] Lepszego przyjaciela rodziny nie mogliście wybrać.', 'Mam tylko nadzieję, że [szum] …nigdy jej nie dostanie.', 'W końcu Ikcelug to jego nazwisko czytane wspak.'],
    title: 'JESZCZE JEDNA TRANSMISJA', lines: [
    '…sygnał słabnie… jeszcze jedno…',
    'Gratuluję wam jeszcze raz. Naprawdę. Pierwszy raz od lat wiem, że jutro będzie inne.',
    'Cieszę się, że oddaliście fiolkę {POWIERNIK}. Lepszego przyjaciela rodziny nie mogliście wybrać.',
    'Mam tylko nadzieję, że {PRZYJACIEL_M} nigdy jej nie dostanie.',
    'W końcu Ikcelug to jego nazwisko czytane wspak.' ] },
  // Podziękowania z 2059 (autor 2026-12-23): po epilogu każdy dostaje własne, za swój talent — JEDNO PO DRUGIM, następny telefon rusza,
  // gdy poprzedni zamknie swoje. Imię i czas gry są tylko na ekranie (say = wersja mówiona bez nich). Przy 3 graczach ktoś dostaje dwa.
  podz_logik: { video: null, audio: 'audio/21_podz_logik.wav', podz: 'logik', title: 'TYLKO DLA CIEBIE',
    say: ['Ta wiadomość jest tylko dla ciebie.', 'Kiedy wszyscy chcieli kręcić tarczami naraz, ktoś musiał powiedzieć: poczekajcie, po kolei.', 'Sejf otworzył się dzięki tobie. I zapłon, którego bałem się dziesięć lat.', 'Dziękuję za każdą policzoną cyfrę.'],
    lines: ['{GRACZ}, ta wiadomość jest tylko dla ciebie.', 'Kiedy wszyscy chcieli kręcić tarczami naraz, ktoś musiał powiedzieć: poczekajcie, po kolei.', 'Sejf otworzył się dzięki tobie. I zapłon, którego bałem się dziesięć lat.', 'Dziękuję za każdą policzoną cyfrę.', 'Twój dar: Logik.{CZAS}'] },
  podz_odtworca: { video: null, audio: 'audio/22_podz_odtworca.wav', podz: 'odtworca', title: 'TYLKO DLA CIEBIE',
    say: ['Teraz ty.', 'Ogień zabrał mój list, a czas wyblakł na zdjęciu. Myślałem, że nikt już ich nie zobaczy.', 'A jednak widzisz to, czego nie ma. Mój dom, mojego małego strażnika, półkę z książkami.', 'Dziękuję, że przeszłość znowu ma kształt.'],
    lines: ['Teraz ty, {GRACZ}.', 'Ogień zabrał mój list, a czas wyblakł na zdjęciu. Myślałem, że nikt już ich nie zobaczy.', 'A jednak widzisz to, czego nie ma. Mój dom, mojego małego strażnika, półkę z książkami.', 'Dziękuję, że przeszłość znowu ma kształt.', 'Twój dar: Odtwórca przeszłości.{CZAS}'] },
  podz_konstruktor: { video: null, audio: 'audio/23_podz_konstruktor.wav', podz: 'konstruktor', title: 'TYLKO DLA CIEBIE',
    say: ['A to dla ciebie.', 'Światło przeszło przez portal na czas. Potem pierwiastki, od najcięższego. I ten ostatni, o którym zapomniałem.', 'Sześćdziesiąt cztery. Już nigdy go nie zapomnę.', 'Dziękuję, że serce maszyny bije.'],
    lines: ['A to dla ciebie, {GRACZ}.', 'Światło przeszło przez portal na czas. Potem pierwiastki, od najcięższego. I ten ostatni, o którym zapomniałem.', 'Sześćdziesiąt cztery. Już nigdy go nie zapomnę.', 'Dziękuję, że serce maszyny bije.', 'Twój dar: Fizyk.{CZAS}'] },
  podz_astronom: { video: null, audio: 'audio/24_podz_astronom.wav', podz: 'astronom', title: 'TYLKO DLA CIEBIE',
    say: ['I jeszcze ty. Ostatnia wiadomość, jaką wysyłam.', 'W moim świecie nikt nie patrzył w gwiazdy. Zostały na wieży i czekały na kogoś, kto umie je czytać.', 'Pięć planet stanęło tak jak tamtej nocy. Ona też wtedy patrzyła w niebo.', 'Dziękuję. Kiedy dziś wieczorem wyjdziesz na dwór, spójrz w górę. Ja też popatrzę.'],
    lines: ['I jeszcze ty, {GRACZ}. Ostatnia wiadomość, jaką wysyłam.', 'W moim świecie nikt nie patrzył w gwiazdy. Zostały na wieży i czekały na kogoś, kto umie je czytać.', 'Pięć planet stanęło tak jak tamtej nocy. Ona też wtedy patrzyła w niebo.', 'Dziękuję. Kiedy dziś wieczorem wyjdziesz na dwór, spójrz w górę. Ja też popatrzę.', 'Twój dar: Astronom.{CZAS}'] },
};

/* ---------- ekran transmisji ---------- */
const Trans = (() => {
  const KEYS = Object.keys(TRANSMISJE);
  let el = null, timer = null, mode = null, cur = null, lastSt = {}, snd = null, epiTimer = null;
  const stopSnd = () => { if (snd) { snd.pause(); snd = null; } };
  // nagrania pobierane z góry (raz, przy wejściu do gry), żeby transmisja ruszała od razu
  const pre = {}; let preloaded = false;
  function preload() { if (preloaded) return; preloaded = true; KEYS.forEach(k => { const a = TRANSMISJE[k].audio; if (a) { const el = new Audio(); el.preload = 'auto'; el.src = a; pre[k] = el; } }); }   // mode: null | 'invite' | 'play' | 'list'

  const names = (t, st) => {
    const story = (st.meta && st.meta.story) || {};
    const nm = k => (k && ROLES[k] ? pname(k, st.meta) : null);
    const cz = typeof zegarGry === 'function' ? zegarGry(st) : null;
    return t.split('{GRACZ}').join(pname(ROLE, st.meta)).split('{CZAS}').join(cz ? ' Czas gry: ' + cz.tekst + '.' : '').split('{NAUKOWIEC}').join(nm(story.naukowiec) || 'Zegarmistrz').split('{ODKRYWCA}').join(nm(story.odkrywca) || 'ktoś z was').split('{POWIERNIK}').join((story.powiernik || '').trim() || 'przyjacielowi rodziny').split('{PRZYJACIEL_M}').join((story.przyjacielM || '').trim() || 'ktoś, kogo znacie').split('{PRZYJACIEL}').join((story.przyjaciel || '').trim() || 'nikomu obcemu');
  };
  // kto dostaje transmisję: po kolei wśród grających, z pominięciem telefonów offline
  function recipient(k, st) {
    const act = activeRoles(st.meta), idx = KEYS.indexOf(k), pl = st.players || {};
    for (let j = 0; j < act.length; j++) { const r = act[(idx + j) % act.length]; if (isOnline(pl[r])) return r; }
    return act[idx % act.length];
  }
  const epiMs = () => canSkip() ? 8000 : 180000, epiRole = () => ROLE_KEYS[0];   // funkcja: eksport.js czyta ten plik bez common.js
  // artykuły z archiwum (kind: 'gazeta' | 'radio') czekają na krok z pola after; transmisje — na swój krok
  const pending = st => KEYS.filter(k => { const i = stepIndex(TRANSMISJE[k].after || k); return i >= 0 && stepSolved(st, i) && !(st.trans && st.trans[k]) && !(TRANSMISJE[k].czeka && !TRANSMISJE[k].czeka(st)); });
  const played = st => KEYS.filter(k => st.trans && st.trans[k]);
  const TKEYS = KEYS.filter(k => !TRANSMISJE[k].kind);
  const nr = k => TKEYS.indexOf(k) + 1;
  const label = k => { const t = TRANSMISJE[k]; return t.podz ? 'Podziękowanie · ' + TALENTS[t.podz].name : t.epilog ? 'Jeszcze jedna transmisja' : t.kind === 'gazeta' ? 'Wycinek z gazety · ' + t.date : t.kind === 'radio' ? 'Nagranie z radia · ' + t.date : 'Transmisja ' + nr(k) + (t.final ? ' (ostatnia)' : ''); };

  function build() {
    el = document.createElement('div');
    el.id = 'trans';
    el.style.cssText = 'position:fixed;inset:0;z-index:50;background:#060504;display:none;flex-direction:column;justify-content:center;padding:28px;color:#cfe9e2;font-family:"Courier New",monospace;overflow:auto';
    el.innerHTML = '<style>@keyframes trflick{0%,100%{opacity:1}48%{opacity:.86}50%{opacity:.6}52%{opacity:.9}}'
      + '@keyframes trpulse{0%,100%{opacity:1}50%{opacity:.35}}'
      + '#trans .scan{position:fixed;inset:0;pointer-events:none;background:repeating-linear-gradient(0deg,rgba(255,255,255,.03) 0 2px,transparent 2px 4px)}'
      + '#trans .tx{animation:trflick 3s infinite;font-size:17px;line-height:1.6;white-space:pre-wrap;min-height:40vh}'
      + '#trans video{width:100%;max-height:60vh;background:#000;border-radius:8px}'
      + '#trans .big{font-size:26px;letter-spacing:.12em;color:#9fe8d8;animation:trpulse 1.6s infinite;margin-bottom:10px}'
      + '#trans .bt{display:flex;gap:10px;flex-wrap:wrap;margin-top:20px}'
      // 2026-12-07 (prośba autora): zniekształcone litery — co ok. 16. litera ma swój krótki „błąd sygnału” (gaśnie, rozjeżdża się
      // w kolorach, podskakuje, rozmywa), przez większość czasu czytelna; całe słowa ukryte celowo (▓▒░) zostają ukryte
      + '#trans .art{position:relative}'
      + '#trans .a0{animation:tra0 3.7s steps(1) infinite}#trans .a1{animation:tra1 4.3s steps(1) infinite}#trans .a2{animation:tra2 5.1s steps(1) infinite}#trans .a3{animation:tra3 3.1s steps(1) infinite}'
      + '@keyframes tra0{0%{opacity:1}6%{opacity:.15}9%{opacity:.7}12%{opacity:1}}'
      + '@keyframes tra1{0%{text-shadow:none;left:0}5%{text-shadow:-3px 0 rgba(255,60,90,.8),3px 0 rgba(60,210,255,.8);left:1px}11%{text-shadow:none;left:0}}'
      + '@keyframes tra2{0%{top:0;filter:none}4%{top:-4px;filter:blur(1.2px)}8%{top:2px;filter:none}12%{top:0}}'
      + '@keyframes tra3{0%{opacity:1;color:inherit}7%{opacity:.4;color:#7fffe0;left:-2px}10%{opacity:1;color:inherit;left:0}}'
      + '#trans .scan::after{content:"";position:absolute;left:0;right:0;height:3px;background:rgba(160,255,235,.07);box-shadow:0 0 8px rgba(160,255,235,.12);animation:trband 7s linear infinite}'
      + '@keyframes trband{0%{top:-5%}100%{top:105%}}</style>'
      + '<div class="scan"></div><div id="tr-body"></div>';
    document.body.appendChild(el);
  }
  function openView(html) {
    if (!el) build();
    clearTimeout(timer);
    const v = el.querySelector('video'); if (v) v.pause();
    el.querySelector('#tr-body').innerHTML = html;
    el.style.display = 'flex';
  }
  function close() {
    stopSnd();
    if (mode === 'play' && cur && lastSt.trans && lastSt.trans[cur] && !lastSt.trans[cur].done) Store.update('trans/' + cur, { done: true, doneAt: Date.now() });
    clearTimeout(timer); mode = null; cur = null;
    if (el) { const v = el.querySelector('video'); if (v) v.pause(); el.style.display = 'none'; }
    check(lastSt);
  }
  // 1) zaproszenie: „Nowa transmisja” — dopiero przycisk ją uruchamia
  function invite(k) {
    mode = 'invite'; cur = k;
    if (typeof Snd !== 'undefined') Snd.chime();
    if (navigator.vibrate) try { navigator.vibrate([80, 60, 80]); } catch (e) {}
    const t = TRANSMISJE[k];
    const head = t.kind ? '<div class="big">' + (t.kind === 'gazeta' ? 'WYCINEK Z ARCHIWUM' : 'NAGRANIE Z ARCHIWUM') + '</div><div style="color:#6fc3b2;letter-spacing:.2em;font-size:12px">' + esc(t.paper + ' · ' + t.date).toUpperCase() + '</div>'
      : '<div class="big">NOWA TRANSMISJA</div><div style="color:#6fc3b2;letter-spacing:.2em;font-size:12px">Z 2059 · ' + (t.podz ? 'TYLKO DLA CIEBIE' : 'NR ' + nr(k)) + '</div>';
    openView(head
      + '<div class="bt"><button id="tr-go">Odtwórz</button></div>');
    el.querySelector('#tr-go').onclick = () => {
      Store.set('trans/' + k, { by: ROLE, t: Date.now() });
      logEvent(N(ROLE), label(k) + ' — odtworzone');
      play(k);
    };
  }
  // w testach (panel testowy, piaskownica) transmisję można przerwać od razu
  const canSkip = () => /[?&]slot=/.test(location.search) || GAME_ID === 'piaskownica' || GAME_ID === 'test';
  // 2) odtwarzanie (tekst z zakłóceniami albo filmik)
  // wycinek z gazety: pożółkły papier, od razu cały tekst (bez lektora)
  function clipping(k) {
    const t = TRANSMISJE[k];
    const tear = t.torn ? 'clip-path:polygon(0 0,100% 0,100% 93%,94% 97%,88% 92%,80% 98%,71% 93%,63% 99%,55% 94%,46% 98%,38% 92%,29% 97%,20% 93%,12% 99%,5% 94%,0 97%);padding-bottom:34px;' : '';
    openView('<div style="background:#e8dcc0;color:#2b2218;font-family:Georgia,\'Times New Roman\',serif;padding:18px 18px 22px;border-radius:2px;transform:rotate(-1deg);box-shadow:0 6px 24px rgba(0,0,0,.6);' + tear + 'background-image:radial-gradient(circle at 20% 15%,rgba(120,90,40,.18),transparent 40%),radial-gradient(circle at 85% 80%,rgba(120,90,40,.22),transparent 45%)">'
      + '<div style="text-align:center;font-weight:700;letter-spacing:.3em;font-size:20px;border-bottom:3px double #2b2218;padding-bottom:4px">' + esc(t.paper) + '</div>'
      + '<div style="text-align:center;font-size:11px;letter-spacing:.12em;margin:4px 0 12px;font-style:italic">' + esc(t.date) + '</div>'
      + '<div style="font-size:22px;font-weight:700;line-height:1.15;margin-bottom:10px">' + esc(t.title) + '</div>'
      + '<div style="font-size:14.5px;line-height:1.5;text-align:justify;hyphens:auto;column-width:15em;column-gap:18px">' + t.lines.map(l => esc(names(l, lastSt))).join(' ') + '</div></div>'
      + '<div class="bt"><button id="tr-close">Zamknij</button></div>');
    el.querySelector('#tr-close').onclick = close;
  }
  function play(k) {
    mode = 'play'; cur = k;
    const t = TRANSMISJE[k];
    if (t.kind === 'gazeta') { stopSnd(); clipping(k); return; }
    const top = t.kind === 'radio' ? esc(t.paper + ' · ' + t.date).toUpperCase() + ' · ARCHIWUM</div><div style="font-size:19px;color:#e8dcc0;margin:-6px 0 14px">' + esc(t.title)
      : (t.title || (t.final ? 'OSTATNIA TRANSMISJA' : 'TRANSMISJA ' + nr(k))) + ' · 2059';
    openView('<div style="font-size:12px;letter-spacing:.25em;color:#6fc3b2;margin-bottom:14px">' + top + '</div>'
      + (t.video ? '<video id="tr-v" playsinline controls></video>' : '')
      + (t.img ? '<img id="tr-img" src="' + t.img + '" alt="" style="width:100%;max-height:36vh;object-fit:contain;border-radius:8px;margin-bottom:14px;opacity:0;transition:opacity 2s">' : '')
      + '<div class="tx" id="tr-t"></div>'
      + '<div class="bt" id="tr-end" style="display:none"><button id="tr-again">Odtwórz jeszcze raz</button><button id="tr-close">Zamknij</button></div>'
      + (canSkip() ? '<button id="tr-skip" style="position:fixed;top:12px;right:12px;font-size:13px;padding:6px 12px">Pomiń ⏭</button>' : ''));
    if (canSkip()) el.querySelector('#tr-skip').onclick = close;
    el.querySelector('#tr-again').onclick = () => { stopSnd(); play(k); };
    const im = el.querySelector('#tr-img'); if (im) setTimeout(() => { im.style.opacity = '.92'; }, 400);   // obraz wyłania się z szumu
    el.querySelector('#tr-close').onclick = close;
    const end = () => { el.querySelector('#tr-end').style.display = ''; };
    if (t.video) {
      const v = el.querySelector('#tr-v'); v.src = t.video; v.onended = end;
      v.onerror = () => { v.style.display = 'none'; };
      v.play().catch(() => {}); type(t, end);
    } else {
      stopSnd();
      if (t.audio) { snd = pre[k] || new Audio(t.audio); try { snd.currentTime = 0; } catch (e) {} snd.play().catch(() => {}); }   // lektor z szumami; brak pliku = sam tekst
      type(t, end);
    }
  }
  // tekst pisany literka po literce; gdy gra lektor, tempo dopasowane do długości nagrania
  function type(t, end) {
    const full = t.lines.map(l => names(l, lastSt)).join('\n\n'), tx = el.querySelector('#tr-t');
    let i = 0, delay = 40, startAt = 0;
    const fit = () => { if (snd && isFinite(snd.duration) && snd.duration > 3) { delay = Math.max(20, (snd.duration * 1000 - 2600) / (full.length / 2)); startAt = 1200; } };
    if (snd) { fit(); snd.addEventListener('loadedmetadata', fit); }
    // dopisywanie po kawałku (bez przepisywania całości — animacje liter się nie restartują); wybrane litery w <span class="art aN">
    tx.textContent = ''; const kur = document.createElement('span'); kur.textContent = '▌'; tx.appendChild(kur);
    const los = n => { const x = Math.sin(n * 12.9898 + full.length * 78.233) * 43758.5453; return x - Math.floor(x); };
    let pisane = 0;
    const dopisz = doI => {
      for (; pisane < doI && pisane < full.length; pisane++) {
        const c = full[pisane], r = los(pisane);
        if (r < 0.06 && !/[\s▓▒░█…—.,;:!?-]/.test(c)) {
          const sp = document.createElement('span'); sp.className = 'art a' + Math.floor(r / 0.06 * 4); sp.textContent = c;
          sp.style.animationDelay = (-los(pisane + 7) * 5).toFixed(2) + 's'; tx.insertBefore(sp, kur);
        } else { const p = kur.previousSibling; if (p && p.nodeType === 3) p.data += c; else tx.insertBefore(document.createTextNode(c), kur); }
      }
    };
    const tickFn = () => {
      i += 2; dopisz(i);
      if (i >= full.length) { kur.remove(); end(); return; }
      timer = setTimeout(tickFn, delay);
    };
    clearTimeout(timer); timer = setTimeout(tickFn, startAt || (snd ? 1200 : 0));
    tx.onclick = () => { i = full.length; };   // dotknięcie tekstu = od razu całość
  }
  // 3) archiwum: odtworzone transmisje, każdą można obejrzeć jeszcze raz
  function list() {
    mode = 'list';
    const p = played(lastSt);
    openView('<div style="font-size:12px;letter-spacing:.25em;color:#6fc3b2;margin-bottom:14px">TRANSMISJE Z 2059</div>'
      + (p.length ? p.map(k => '<button data-k="' + k + '" style="display:block;width:100%;margin:6px 0;text-align:left">' + esc(label(k)) + '</button>').join('')
        : '<p>Jeszcze żadnej.</p>')
      + '<div class="bt"><button id="tr-close">Zamknij</button></div>');
    el.querySelectorAll('[data-k]').forEach(b => { b.onclick = () => play(b.dataset.k); });
    el.querySelector('#tr-close').onclick = close;
  }
  // wołane przy każdym renderze gry
  function check(st) {
    lastSt = st || {};
    preload();
    // następna czeka, aż poprzednia zostanie obejrzana do końca i zamknięta (najwyżej 3 min)
    const busy = played(lastSt).some(x => !lastSt.trans[x].done && Date.now() - lastSt.trans[x].t < 180000);
    const p = busy ? [] : pending(lastSt), k = p[0];
    const who = k ? recipient(k, lastSt) : null;
    // baner na pozostałych telefonach: przy kim się zebrać
    let bn = document.getElementById('trans-banner');
    if (!bn) {
      bn = document.createElement('div'); bn.id = 'trans-banner'; bn.className = 'card';
      bn.style.cssText = 'display:none;border-color:#4e9a8e;color:#9fe8d8;font-family:"Courier New",monospace';
      const sa = document.getElementById('step-area'); sa.parentNode.insertBefore(bn, sa);
    }
    const showBn = k && who !== ROLE;
    bn.style.display = showBn ? '' : 'none';
    if (showBn) bn.textContent = (TRANSMISJE[k].kind === 'gazeta' ? 'Wycinek z gazety z archiwum' : TRANSMISJE[k].kind === 'radio' ? 'Nagranie z archiwum radia' : 'Nowa transmisja z 2059') + ' na telefonie: ' + N(who) + '.';
    const arch = document.getElementById('trans-arch');
    if (arch) { arch.style.display = played(lastSt).length ? '' : 'none'; arch.onclick = list; }
    // zaproszenie nieaktualne (ktoś już odtworzył albo transmisja przeszła na inny telefon)
    if (mode === 'invite' && (cur !== k || who !== ROLE)) { mode = null; cur = null; el.style.display = 'none'; }
    if (mode) return;                                    // coś już jest na ekranie
    if (k && who === ROLE) { invite(k); return; }
    // epilog-żart: 3 min po zamknięciu ostatniej transmisji, tylko u Gracza 1
    const fin = lastSt.trans && lastSt.trans.reaktor;   // ostatnia transmisja (po otwarciu mostu w czasie)
    if (ROLE === epiRole() && fin && fin.done && !(lastSt.trans && lastSt.trans.epilog)) {
      const due = (fin.doneAt || fin.t || 0) + epiMs() - Date.now();
      clearTimeout(epiTimer);
      if (due <= 0) invite('epilog'); else epiTimer = setTimeout(() => check(lastSt), due + 500);
    }
    // podziękowania: po zamknięciu epilogu, jedno po drugim (nikt nie dostaje swojego, dopóki poprzednie jest otwarte — najwyżej 3 min)
    const epi = lastSt.trans && lastSt.trans.epilog, wolne = x => x && (x.done || Date.now() - x.t > 180000);
    if (wolne(epi)) {
      const n = KEYS.find(q => TRANSMISJE[q].podz && !lastSt.trans[q]), poprz = KEYS.filter(q => TRANSMISJE[q].podz && lastSt.trans[q]);
      if (n && poprz.every(q => wolne(lastSt.trans[q])) && whoHas(TRANSMISJE[n].podz, lastSt.meta) === ROLE) { invite(n); return; }
      if (!poprz.every(q => wolne(lastSt.trans[q]))) { clearTimeout(epiTimer); epiTimer = setTimeout(() => check(lastSt), 15000); }
    }
  }
  return { check };
})();
