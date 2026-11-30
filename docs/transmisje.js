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
 * {PRZYJACIEL} / {PRZYJACIEL_M} = przyjaciel rodziny w celowniku / mianowniku (panel → Fabuła), tylko w epilogu-żarcie.
 * Ikcelug = twórca wirusa (wspominany kilka razy); w epilogu wychodzi, że to nazwisko przyjaciela czytane wspak.
 * epilog: pokazuje się tylko Graczowi 1, 3 minuty po zamknięciu ostatniej transmisji (nie jest krokiem gry).
 */
const TRANSMISJE = {
  logowanie: { video: null, img: 'img/trans/rsc.svg', audio: 'audio/01_logowanie.wav', lines: [
    '…sygnał… jeśli to odbieracie, RSC dotarł.',
    'Za wcześnie. Reaktor nie wytrzymał skoku — dziesięć lat za daleko.',
    'Dla mnie każdy dzień zaczyna się od nowa. Ten sam poranek, te same wiadomości.',
    'Nie mogę wam wszystkiego powiedzieć. Musicie sami zrozumieć, co się stało. I dlaczego.',
    'Zacznijcie od sejfu. Tarcze macie wy, ale mechanizm widzi tylko jedno z was.',
    'Słuchajcie go uważnie — on wie, co robi.' ] },
  sejf: { video: null, audio: 'audio/02_sejf.wav', lines: [
    'Sejf był jej pomysłem. Mówiła, że najcenniejsze rzeczy chowa się za cierpliwością, nie za zamkiem.',
    'Zapiszcie te cyfry. Wrócą do was jeszcze nie raz.',
    'Same liczby nic nie znaczą. Spójrzcie na papier, w który zawinąłem paczkę — każda liczba ma tam swój znak.',
    'Trzy znaki, trzy pierścienie. Maszyna otworzy się tylko przed nimi.' ] },
  pierscienie: { video: null, audio: 'audio/03_pierscienie.wav', lines: [
    'Maszyna otwarta. Pierwszy raz od dziesięciu lat ktoś zajrzał do środka.',
    'Na planszy leży mój list. Ogień zawsze zabiera tę samą część.',
    'Przeszłość nie oddaje wszystkiego od razu. Ale jedno z was zobaczy więcej niż reszta.' ] },
  list: { video: null, audio: 'audio/04_list.wav', lines: [
    'Pisałem ten list dziesiątki razy. Ogień zawsze zabiera tę samą część.',
    'Wiedziałem, że ktoś z was go odczyta.',
    'Wieża śpi zamknięta. Klucz leży w labiryncie, a list powiedział wam, gdzie go użyć.',
    'Palce tam nie sięgną. To, co wyprowadzicie, sięgnie.' ] },
  labirynt: { video: null, img: 'img/trans/dziennik.svg', audio: 'audio/05_labirynt.wav', lines: [
    'Wieża stoi. Pierwszy raz od lat ktoś ją podniósł.',
    'Kiedy uruchomiłem ją pierwszy raz, wszystkie zegary stanęły naraz.',
    'Pod wieżą zostawiłem stronę z mojego dziennika. Narzędzie trzymacie już w rękach — wieża ma jeszcze jedną tajemnicę pod śrubami.',
    'Czytajcie uważnie — nie każde słowo jest tym, czym się wydaje.' ] },
  kryptex: { video: null, img: 'img/trans/most.svg', audio: 'audio/06_kryptex.wav', lines: [
    'Pisałem dziennik w pośpiechu, ale błędy zostawiłem celowo.',
    'Obcy przeczytałby tylko zdania. Wy przeczytaliście liczby.',
    'Zdjęcie i korbę schowajcie. Przyjdzie na nie czas.',
    'Zanim pójdziecie dalej, musicie przejść na drugą stronę.',
    'Czworo podróżników, jedna latarnia i portal, który nie będzie czekał.' ] },
  most: { video: null, img: 'img/trans/zegary.svg', audio: 'audio/07_most.wav', lines: [
    'Most między czasami nie jest drogą. To struna.',
    'Można ją nastroić — albo zerwać.',
    'Właśnie postawiliście na niej pierwszy krok.',
    'W moim świecie zegary kłamią. Każdy spieszy się inaczej.',
    'Prawdziwa godzina jest ukryta pomiędzy nimi — znajdźcie ją razem.' ] },
  zegary: { video: null, audio: 'audio/08_zegary.wav', lines: [
    'Ten dzień zawsze zaczyna się o tej samej godzinie.',
    'Kawa stygnie. W radiu mówią o nowych przypadkach w szpitalach. Najpierw dziesięć. Potem setki.',
    'I znowu to samo nazwisko: doktor Ikcelug. Podobno wirus wyszedł z jego laboratorium.',
    'A potem wszystko od nowa.',
    'Wróćcie do zdjęcia z kryptexu.',
    'Czas wyssał z niego kolory, ale nie pamięć.' ] },
  zdjecie: { video: null, audio: 'audio/09_zdjecie.wav', lines: [
    'Pracownia. Jesień. Wtedy jeszcze nikt nie wiedział, co nadchodzi.',
    'Na stole leżały jej notatki. Nikt ich wtedy nie rozumiał. Nawet ja.',
    'Wiecie już, gdzie ukryłem płomień. Przyda się, gdy wieża pokaże dzień.',
    'Serce maszyny jest martwe. Ożywią je pierwiastki, które zbieracie — ktoś z was rozumie materię.' ] },
  kola: { video: null, audio: 'audio/10_kola.wav', lines: [
    'Serce maszyny bije. Słyszycie?',
    'Tak samo biło, kiedy uruchomiłem ją pierwszy raz.',
    'Korba z wieży nakręci maszynę.',
    'Ale tylko tyle razy, ile wyliczy przekładnia — ani obrotu więcej, ani mniej. Ktoś z was zna prawa fizyki.' ] },
  przekladnia: { video: null, audio: 'audio/11_przekladnia.wav', lines: [
    'Maszyna nakręcona. Teraz trzeba ją dostroić: czas, dzień i noc, niebo.',
    'Jeden fałszywy ton i paczka znów zbłądzi.',
    'Na wieży są znaki, których nikt z was nie zna.',
    'Ktoś jednak umie czytać niebo — a cyfry z sejfu wciąż macie przy sobie.' ] },
  tabliczki: { video: null, img: 'img/trans/totemy.svg', audio: 'audio/12_tabliczki.wav', lines: [
    'W tamtych latach nikt nie patrzył w gwiazdy.',
    'Wszyscy patrzyli w liczby. Zakażeni. Zmarli. Zakażeni. Zmarli.',
    'Dziewięciu na dziesięciu.',
    'Ikcelug zniknął, zanim ktokolwiek zdążył go o cokolwiek zapytać.',
    'Teraz dzień i noc. Płomień i sowa czekają, aż wieża pokaże właściwą chwilę.',
    'Wiersz wam podpowie — jeśli posłuchacie światła.' ] },
  totemy: { video: null, img: 'img/trans/niebo.svg', audio: 'audio/13_totemy.wav', lines: [
    'Dzień i noc są dla mostu jak dwa brzegi rzeki.',
    'Musieliście stanąć na obu naraz. Udało się.',
    'Zostało niebo. Pięć planet musi stanąć tak jak tamtej nocy.',
    'Ktoś z was wie, jak wtedy wyglądało niebo. Pudełko z wieży pomoże mu sobie przypomnieć.' ] },
  planety: { video: null, img: 'img/trans/fiolka.svg', audio: 'audio/14_planety.wav', lines: [
    'Niebo ustawione dokładnie tak, jak tamtej nocy, gdy pierwsza próbka zadziałała.',
    'Pamiętam, jak płakała ze szczęścia w laboratorium. Było już za późno dla tylu ludzi.',
    'Ale nie musi być za późno.',
    'Reaktor łukowy się budzi. Został już tylko rdzeń. Cztery fragmenty. Tak jak was.',
    'Ułóżcie je tak, jak każe logika, nie serce. Każdy fragment ma swoje miejsce i tylko jedno.' ] },
  fragmenty: { video: null, audio: null, final: true, lines: [
    'Struny czasu drgają równo. Rdzeń mnie wypuścił. Pierwszy raz od lat jutro będzie inne niż dziś.',
    'Dziękuję. Wyciągnęliście mnie z pętli.',
    'Nazywam się {NAUKOWIEC}. Tak — to ja, Zegarmistrz. Kiedyś usiądę przy tym samym stole co wy, tylko po drugiej stronie czasu.',
    'Za dziesięć lat wybuchnie zaraza. Tym razem antidotum będzie gotowe wcześniej. Nie ja je wymyśliłem — ja zbudowałem tylko maszynę, żeby zdążyć.',
    'Spróbujcie jeszcze raz odczytać dyplom. Teraz zobaczycie, kto je stworzył.',
    'Fiolkę oddajcie zaufanemu przyjacielowi rodziny. On będzie wiedział, co z nią zrobić. Byle nie wpadła w ręce Ikceluga.',
    'Od dziś jesteście strażnikami antidotum.' ] },
  epilog: { video: null, audio: null, epilog: true, title: 'JESZCZE JEDNA TRANSMISJA', lines: [
    '…sygnał słabnie… jeszcze jedno…',
    'Tylko nie dawajcie jej {PRZYJACIEL}.',
    'W końcu Ikcelug to {PRZYJACIEL_M} czytany wspak.',
    'To on stworzył wirusa. Chciał się zemścić na ludziach.' ] },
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
    return t.split('{NAUKOWIEC}').join(nm(story.naukowiec) || 'Zegarmistrz').split('{ODKRYWCA}').join(nm(story.odkrywca) || 'ktoś z was').split('{PRZYJACIEL_M}').join((story.przyjacielM || '').trim() || 'ktoś, kogo znacie').split('{PRZYJACIEL}').join((story.przyjaciel || '').trim() || 'nikomu obcemu');
  };
  // kto dostaje transmisję: po kolei wśród grających, z pominięciem telefonów offline
  function recipient(k, st) {
    const act = activeRoles(st.meta), idx = KEYS.indexOf(k), pl = st.players || {};
    for (let j = 0; j < act.length; j++) { const r = act[(idx + j) % act.length]; if (isOnline(pl[r])) return r; }
    return act[idx % act.length];
  }
  const EPI_MS = 180000, epiRole = () => ROLE_KEYS[0];   // funkcja: eksport.js czyta ten plik bez common.js
  const pending = st => KEYS.filter(k => { const i = stepIndex(k); return i >= 0 && stepSolved(st, i) && !(st.trans && st.trans[k]); });
  const played = st => KEYS.filter(k => st.trans && st.trans[k]);
  const nr = k => KEYS.indexOf(k) + 1;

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
      + '#trans .bt{display:flex;gap:10px;flex-wrap:wrap;margin-top:20px}</style>'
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
    openView('<div class="big">NOWA TRANSMISJA</div><div style="color:#6fc3b2;letter-spacing:.2em;font-size:12px">Z 2059 · NR ' + nr(k) + '</div>'
      + '<div class="bt"><button id="tr-go">Odtwórz</button></div>');
    el.querySelector('#tr-go').onclick = () => {
      Store.set('trans/' + k, { by: ROLE, t: Date.now() });
      logEvent(N(ROLE), 'Transmisja ' + nr(k) + ' odtworzona');
      play(k);
    };
  }
  // 2) odtwarzanie (tekst z zakłóceniami albo filmik)
  function play(k) {
    mode = 'play'; cur = k;
    const t = TRANSMISJE[k];
    openView('<div style="font-size:12px;letter-spacing:.25em;color:#6fc3b2;margin-bottom:14px">' + (t.title || (t.final ? 'OSTATNIA TRANSMISJA' : 'TRANSMISJA ' + nr(k))) + ' · 2059</div>'
      + (t.video ? '<video id="tr-v" playsinline controls></video>' : '')
      + (t.img ? '<img id="tr-img" src="' + t.img + '" alt="" style="width:100%;max-height:36vh;object-fit:contain;border-radius:8px;margin-bottom:14px;opacity:0;transition:opacity 2s">' : '')
      + '<div class="tx" id="tr-t"></div>'
      + '<div class="bt" id="tr-end" style="display:none"><button id="tr-again">Odtwórz jeszcze raz</button><button id="tr-close">Zamknij</button></div>');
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
    const tickFn = () => {
      i += 2; tx.textContent = full.slice(0, i) + (i < full.length ? '▌' : '');
      if (i >= full.length) { end(); return; }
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
      + (p.length ? p.map(k => '<button data-k="' + k + '" style="display:block;width:100%;margin:6px 0;text-align:left">Transmisja ' + nr(k) + (TRANSMISJE[k].final ? ' (ostatnia)' : '') + '</button>').join('')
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
    if (showBn) bn.textContent = 'Nowa transmisja z 2059 na telefonie: ' + N(who) + '.';
    const arch = document.getElementById('trans-arch');
    if (arch) { arch.style.display = played(lastSt).length ? '' : 'none'; arch.onclick = list; }
    // zaproszenie nieaktualne (ktoś już odtworzył albo transmisja przeszła na inny telefon)
    if (mode === 'invite' && (cur !== k || who !== ROLE)) { mode = null; cur = null; el.style.display = 'none'; }
    if (mode) return;                                    // coś już jest na ekranie
    if (k && who === ROLE) { invite(k); return; }
    // epilog-żart: 3 min po zamknięciu ostatniej transmisji, tylko u Gracza 1
    const fin = lastSt.trans && lastSt.trans.fragmenty;
    if (ROLE === epiRole() && fin && fin.done && !(lastSt.trans && lastSt.trans.epilog)) {
      const due = (fin.doneAt || fin.t || 0) + EPI_MS - Date.now();
      clearTimeout(epiTimer);
      if (due <= 0) invite('epilog'); else epiTimer = setTimeout(() => check(lastSt), due + 500);
    }
  }
  return { check };
})();
