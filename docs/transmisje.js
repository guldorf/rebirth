/* REBIRTH — transmisje z przyszłości.
 * Krótkie wiadomości z 2059: po zalogowaniu (wstęp) i po każdej zagadce. Każda trafia na JEDEN telefon,
 * po kolei (Gracz 1, 2, 3…; pomija telefony offline). Najpierw ekran „Nowa transmisja” — cała rodzina
 * zbiera się przy tym telefonie i ktoś naciska „Odtwórz”. Pozostali widzą, przy kim się zebrać.
 * Odtworzone: trans/{krok} = {by, t}; można je obejrzeć jeszcze raz (przycisk „Transmisje”).
 * Nic wprost — fabuła składa się po kawałku, a w finale wszystko się wyjaśnia.
 * Klucz = krok gry; transmisja czeka, gdy ten krok zostanie rozwiązany.
 * video: ścieżka do filmiku (np. 'filmy/logowanie.mp4') — gdy jest, gra film zamiast tekstu.
 * W tekstach {NAUKOWIEC} i {ODKRYWCA} = imiona z panelu (Fabuła); w repo nie ma prawdziwych imion.
 */
const TRANSMISJE = {
  logowanie: { video: null, lines: [
    '…sygnał… jeśli to odbieracie, RSC dotarł.',
    'Za wcześnie. Reaktor nie wytrzymał skoku — dziesięć lat za daleko.',
    'Dla mnie każdy dzień zaczyna się od nowa. Ten sam poranek, te same wiadomości.',
    'Nie mogę wam wszystkiego powiedzieć. Musicie sami zrozumieć, co się stało. I dlaczego.' ] },
  list: { video: null, lines: [
    'Pisałem ten list dziesiątki razy. Ogień zawsze zabiera tę samą część.',
    'Przeszłość nie oddaje wszystkiego od razu. Ale jedno z was potrafi ją przeczytać.',
    'Wiedziałem, że tak będzie.' ] },
  most: { video: null, lines: [
    'Most między czasami nie jest drogą. To struna.',
    'Można ją nastroić — albo zerwać.',
    'Właśnie postawiliście na niej pierwszy krok.' ] },
  sejf: { video: null, lines: [
    'Sejf był jej pomysłem. Mówiła, że najcenniejsze rzeczy chowa się za cierpliwością, nie za zamkiem.',
    'Zapiszcie te cyfry. Wrócą do was.' ] },
  zegary: { video: null, lines: [
    'Ten dzień zawsze zaczyna się o tej samej godzinie.',
    'Kawa stygnie. W radiu mówią o nowych przypadkach w szpitalach. Najpierw dziesięć. Potem setki.',
    'A potem wszystko od nowa.' ] },
  zdjecie: { video: null, lines: [
    'Pracownia. Jesień. Wtedy jeszcze nikt nie wiedział, co nadchodzi.',
    'Na stole leżały jej notatki. Nikt ich wtedy nie rozumiał. Nawet ja.' ] },
  kola: { video: null, lines: [
    'Serce maszyny bije. Słyszycie?',
    'Tak samo biło, kiedy uruchomiłem ją pierwszy raz. Potem wszystkie zegary stanęły naraz.' ] },
  kryptex: { video: null, lines: [
    'Pisałem dziennik w pośpiechu, ale błędy zostawiłem celowo.',
    'Obcy przeczytałby tylko zdania. Wy przeczytaliście liczby.' ] },
  przekladnia: { video: null, lines: [
    'Maszyna nakręcona. Teraz trzeba ją dostroić: czas, dzień i noc, niebo.',
    'Jeden fałszywy ton i paczka znów zbłądzi.' ] },
  tabliczki: { video: null, lines: [
    'W tamtych latach nikt nie patrzył w gwiazdy.',
    'Wszyscy patrzyli w liczby. Zakażeni. Zmarli. Zakażeni. Zmarli.',
    'Dziewięciu na dziesięciu.' ] },
  totemy: { video: null, lines: [
    'Dzień i noc są dla mostu jak dwa brzegi rzeki.',
    'Musieliście stanąć na obu naraz. Udało się.' ] },
  planety: { video: null, lines: [
    'Niebo ustawione dokładnie tak, jak tamtej nocy, gdy pierwsza próbka zadziałała.',
    'Pamiętam, jak płakała ze szczęścia w laboratorium. Było już za późno dla tylu ludzi.',
    'Ale nie musi być za późno.' ] },
  obwod: { video: null, lines: [
    'Prąd płynie. Reaktor łukowy się budzi.',
    'Został już tylko rdzeń. Cztery fragmenty. Tak jak was.' ] },
  fragmenty: { video: null, final: true, lines: [
    'Struny czasu drgają równo. Pierwszy raz od lat jutro będzie inne niż dziś.',
    'Nazywam się {NAUKOWIEC}. Tak — to ja. Kiedyś usiądę przy tym samym stole co wy, tylko po drugiej stronie czasu.',
    'Za dziesięć lat wybuchnie zaraza. Zginie dziewięciu na dziesięciu… chyba że antidotum będzie gotowe wcześniej.',
    'Nie ja je wymyśliłem. Stworzyła je moja siostra — {ODKRYWCA}. Ja zbudowałem tylko maszynę, żeby zdążyć.',
    'Musiałem wszystko ukryć, żeby fiolka nie przepadła. Wiedziałem, że sobie poradzicie.',
    'Otwórzcie rdzeń. Od dziś jesteście strażnikami antidotum.' ] },
};

/* ---------- ekran transmisji ---------- */
const Trans = (() => {
  const KEYS = Object.keys(TRANSMISJE);
  let el = null, timer = null, mode = null, cur = null, lastSt = {};   // mode: null | 'invite' | 'play' | 'list'

  const names = (t, st) => {
    const story = (st.meta && st.meta.story) || {};
    const nm = k => (k && ROLES[k] ? pname(k, st.meta) : null);
    return t.split('{NAUKOWIEC}').join(nm(story.naukowiec) || 'Zegarmistrz').split('{ODKRYWCA}').join(nm(story.odkrywca) || 'ktoś z was');
  };
  // kto dostaje transmisję: po kolei wśród grających, z pominięciem telefonów offline
  function recipient(k, st) {
    const act = activeRoles(st.meta), idx = KEYS.indexOf(k), pl = st.players || {};
    for (let j = 0; j < act.length; j++) { const r = act[(idx + j) % act.length]; if (isOnline(pl[r])) return r; }
    return act[idx % act.length];
  }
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
    clearInterval(timer);
    const v = el.querySelector('video'); if (v) v.pause();
    el.querySelector('#tr-body').innerHTML = html;
    el.style.display = 'flex';
  }
  function close() {
    if (mode === 'play' && cur && lastSt.trans && lastSt.trans[cur] && !lastSt.trans[cur].done) Store.set('trans/' + cur + '/done', true);
    clearInterval(timer); mode = null; cur = null;
    if (el) { const v = el.querySelector('video'); if (v) v.pause(); el.style.display = 'none'; }
    check(lastSt);
  }
  // 1) zaproszenie: „Nowa transmisja” — dopiero przycisk ją uruchamia
  function invite(k) {
    mode = 'invite'; cur = k;
    if (typeof Snd !== 'undefined') Snd.chime();
    if (navigator.vibrate) try { navigator.vibrate([80, 60, 80]); } catch (e) {}
    openView('<div class="big">NOWA TRANSMISJA</div><div style="color:#6fc3b2;letter-spacing:.2em;font-size:12px">Z 2059 · NR ' + nr(k) + '</div>'
      + '<p style="font-size:16px;line-height:1.6;margin-top:18px">Zawołajcie wszystkich i zbierzcie się przy tym telefonie.</p>'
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
    openView('<div style="font-size:12px;letter-spacing:.25em;color:#6fc3b2;margin-bottom:14px">' + (t.final ? 'OSTATNIA TRANSMISJA' : 'TRANSMISJA ' + nr(k)) + ' · 2059</div>'
      + (t.video ? '<video id="tr-v" playsinline controls></video>' : '') + '<div class="tx" id="tr-t"></div>'
      + '<div class="bt" id="tr-end" style="display:none"><button id="tr-again">Odtwórz jeszcze raz</button><button id="tr-close">Zamknij</button></div>');
    el.querySelector('#tr-again').onclick = () => play(k);
    el.querySelector('#tr-close').onclick = close;
    const end = () => { el.querySelector('#tr-end').style.display = ''; };
    if (t.video) {
      const v = el.querySelector('#tr-v'); v.src = t.video; v.onended = end;
      v.onerror = () => { v.style.display = 'none'; type(t, end); };
      v.play().catch(() => {}); setTimeout(end, 4000);
    } else type(t, end);
  }
  function type(t, end) {
    const full = t.lines.map(l => names(l, lastSt)).join('\n\n'), tx = el.querySelector('#tr-t');
    let i = 0;
    timer = setInterval(() => {
      i += 2; tx.textContent = full.slice(0, i) + (i < full.length ? '▌' : '');
      if (i >= full.length) { clearInterval(timer); end(); }
    }, 40);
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
    if (showBn) bn.textContent = 'Nowa transmisja z 2059 na telefonie: ' + N(who) + '. Zbierzcie się przy nim.';
    const arch = document.getElementById('trans-arch');
    if (arch) { arch.style.display = played(lastSt).length ? '' : 'none'; arch.onclick = list; }
    // zaproszenie nieaktualne (ktoś już odtworzył albo transmisja przeszła na inny telefon)
    if (mode === 'invite' && (cur !== k || who !== ROLE)) { mode = null; cur = null; el.style.display = 'none'; }
    if (mode) return;                                    // coś już jest na ekranie
    if (k && who === ROLE) invite(k);
  }
  return { check };
})();
