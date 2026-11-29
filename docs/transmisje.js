/* REBIRTH — transmisje z przyszłości.
 * Krótkie wiadomości z 2059 na telefonach: po zalogowaniu (wstęp) i po każdej zagadce.
 * Nic wprost — fabuła składa się po kawałku, a w finale wszystko się wyjaśnia.
 * Klucz = krok gry; transmisja pojawia się, gdy ten krok zostanie rozwiązany.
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
  const KEY = () => 'rebirth-trans-' + GAME_ID + (typeof SFX !== 'undefined' ? SFX : '');
  const seen = () => { try { return JSON.parse((typeof MEM !== 'undefined' ? MEM : localStorage).getItem(KEY()) || '[]'); } catch (e) { return []; } };
  const markSeen = k => { const s = seen(); if (!s.includes(k)) s.push(k); (typeof MEM !== 'undefined' ? MEM : localStorage).setItem(KEY(), JSON.stringify(s)); };
  let queue = [], open = false, el = null, timer = null;

  function names(t, st) {
    const story = (st.meta && st.meta.story) || {};
    const nm = k => (k && ROLES[k] ? pname(k, st.meta) : null);
    return t.replace('{NAUKOWIEC}', nm(story.naukowiec) || 'Zegarmistrz').replace('{ODKRYWCA}', nm(story.odkrywca) || 'ktoś z was');
  }
  function build() {
    el = document.createElement('div');
    el.id = 'trans';
    el.style.cssText = 'position:fixed;inset:0;z-index:50;background:#060504;display:none;flex-direction:column;justify-content:center;padding:28px;color:#cfe9e2;font-family:"Courier New",monospace';
    el.innerHTML = '<style>@keyframes trflick{0%,100%{opacity:1}48%{opacity:.86}50%{opacity:.6}52%{opacity:.9}}'
      + '#trans .scan{position:absolute;inset:0;pointer-events:none;background:repeating-linear-gradient(0deg,rgba(255,255,255,.03) 0 2px,transparent 2px 4px)}'
      + '#trans .tx{animation:trflick 3s infinite;font-size:17px;line-height:1.6;white-space:pre-wrap;min-height:40vh}'
      + '#trans video{width:100%;max-height:60vh;background:#000;border-radius:8px}</style>'
      + '<div class="scan"></div><div style="font-size:12px;letter-spacing:.25em;color:#6fc3b2;margin-bottom:14px" id="tr-h"></div>'
      + '<div class="tx" id="tr-t"></div><video id="tr-v" playsinline controls style="display:none"></video>'
      + '<div style="margin-top:20px;display:flex;gap:10px"><button id="tr-close" style="display:none">Koniec transmisji</button></div>';
    document.body.appendChild(el);
    el.querySelector('#tr-close').onclick = close;
  }
  function show(k, st) {
    if (!el) build();
    open = true; el.style.display = 'flex';
    const t = TRANSMISJE[k], nr = Object.keys(TRANSMISJE).indexOf(k) + 1;
    el.querySelector('#tr-h').textContent = (t.final ? 'OSTATNIA TRANSMISJA' : 'TRANSMISJA ' + nr) + ' · 2059';
    const tx = el.querySelector('#tr-t'), v = el.querySelector('#tr-v'), btn = el.querySelector('#tr-close');
    tx.textContent = ''; btn.style.display = 'none'; v.style.display = 'none';
    if (typeof Snd !== 'undefined') Snd.chime();
    if (t.video) {
      v.src = t.video; v.style.display = 'block'; tx.style.display = 'none';
      v.onended = () => { btn.style.display = ''; }; v.onerror = () => { v.style.display = 'none'; tx.style.display = ''; type(t, st); };
      v.play().catch(() => {}); setTimeout(() => { btn.style.display = ''; }, 4000);
    } else { tx.style.display = ''; type(t, st); }
    markSeen(k);
  }
  function type(t, st) {
    const full = t.lines.map(l => names(l, st)).join('\n\n'), tx = el.querySelector('#tr-t');
    let i = 0; clearInterval(timer);
    timer = setInterval(() => {
      i += 2; tx.textContent = full.slice(0, i) + (i < full.length ? '▌' : '');
      if (i >= full.length) { clearInterval(timer); el.querySelector('#tr-close').style.display = ''; }
    }, 40);
    tx.onclick = () => { i = full.length; };   // dotknięcie tekstu = pokaż od razu całość
  }
  function close() {
    clearInterval(timer); open = false; el.style.display = 'none';
    const v = el.querySelector('#tr-v'); v.pause(); v.removeAttribute('src');
    next();
  }
  function next() { if (open || !queue.length) return; const [k, st] = queue.shift(); show(k, st); }
  // wołane przy każdym renderze gry: kolejkuje transmisje kroków rozwiązanych, a jeszcze nie obejrzanych na tym telefonie
  function check(st) {
    const s = seen();
    STEPS.forEach((p, i) => {
      if (TRANSMISJE[p.key] && stepSolved(st, i) && !s.includes(p.key) && !queue.some(q => q[0] === p.key)) queue.push([p.key, st]);
    });
    next();
  }
  return { check, get open() { return open; } };
})();
