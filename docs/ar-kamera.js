// REBIRTH — lepszy aparat dla MindAR 1.2.5 (wspólne dla stron AR).
// Problem: MindAR bierze wymiary obrazu z aparatu raz, przy starcie (zdarzenie loadedmetadata). Na części telefonów
// zaraz potem aparat zmienia rozdzielczość albo orientację (obrót telefonu) — wtedy klatki do rozpoznawania są
// rozciągnięte (obraz wygląda na rozciągnięty, z dziwną perspektywą) i AR prawie nic nie łapie.
// Ten moduł:
//  1) prosi o wyższą rozdzielczość (domyślnie 1280 × 720 — z wysokości stojącego człowieka duży znacznik ma więcej pikseli),
//  2) czeka, aż wymiary obrazu przestaną się zmieniać, i dopiero wtedy startuje rozpoznawanie,
//  3) gdy wymiary zmienią się w trakcie (obrót telefonu), restartuje AR z nowymi wymiarami,
//  4) ustawia prawdziwe pole widzenia aparatu (MindAR zakłada 45°, ?fov=… zmienia),
//  5) wybiera GŁÓWNY tylny aparat: część telefonów (Samsung w Chrome, iPhone z kilkoma obiektywami) na „environment”
//     włącza obiektyw ultraszerokokątny — obraz ma wtedy bardzo mocną perspektywę, a znaczniki są małe i AR słabo łapie;
//     gdy tylnych aparatów jest kilka, w rogu jest przycisk „Zmień aparat” (wybór zapamiętuje telefon),
//  6) z ?diag w adresie pokazuje w rogu: aparat, rozdzielczość, rozmiar ekranu, klatki/s rozpoznawania.
// Użycie: import { lepszaKamera } from './ar-kamera.js'; lepszaKamera(mind, { szer: 1280, wys: 720 }); await mind.start();
// ?kam=640 w adresie wymusza 640 × 480 (do porównania na słabszym telefonie), ?fov=60 zmienia pole widzenia.
const QS = new URLSearchParams(location.search);
const KLUCZ = 'rebirth-aparat';                    // deviceId wybranego aparatu (localStorage)
let tylne = [], biezacy = null, przycisk = null;

// im mniej, tym lepszy kandydat na główny aparat (nazwy: Android „camera2 0, facing back”, iPhone „Back Camera” / „Tylny aparat”)
function ocena(label, i) {
  const l = (label || '').toLowerCase(); let s = i;
  if (/ultra|szerokok|0[.,]5x|\buw\b/.test(l)) s += 100;
  if (/tele|zoom|depth|głęb|infra|\bir\b|macro|makro/.test(l)) s += 100;
  if (/dual|triple|podwójn|potrójn/.test(l)) s += 50;      // iPhone: obiektywy wirtualne, z bliska przełączają się na ultraszeroki
  const m = l.match(/camera2? ?(\d+)/); if (m) s += +m[1];
  return s;
}
async function listaTylnych() {
  const d = (await navigator.mediaDevices.enumerateDevices()).filter(x => x.kind === 'videoinput' && x.deviceId);
  const t = d.filter(x => /back|rear|environment|tył|tyln/i.test(x.label));
  return t.length ? t : d.filter(x => !/front|user|przedni/i.test(x.label));
}

export function lepszaKamera(mind, { szer = 1280, wys = 720, fov = 66 } = {}) {
  if (QS.get('kam') === '640') { szer = 640; wys = 480; }
  const czekaj = ms => new Promise(r => setTimeout(r, ms));
  mind._startVideo = function () {
    return new Promise(async (ok, blad) => {
      const v = this.video = document.createElement('video');
      ['autoplay', 'muted', 'playsinline'].forEach(a => v.setAttribute(a, ''));
      v.muted = true;
      Object.assign(v.style, { position: 'absolute', top: '0px', left: '0px', zIndex: '-2' });
      this.container.appendChild(v);
      if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) { blad(new Error('ta przeglądarka nie daje dostępu do aparatu')); return; }
      let s;
      try {
        s = await navigator.mediaDevices.getUserMedia({ audio: false, video: { facingMode: { ideal: 'environment' }, width: { ideal: szer }, height: { ideal: wys } } });
      } catch (e) {
        try { s = await navigator.mediaDevices.getUserMedia({ audio: false, video: { facingMode: 'environment' } }); }   // telefon nie umie tej rozdzielczości
        catch (e2) { blad(e2); return; }
      }
      // główny tylny aparat zamiast ultraszerokiego (albo ten, który gracz wybrał przyciskiem)
      try {
        tylne = await listaTylnych();
        const zap = localStorage.getItem(KLUCZ);
        let cel = tylne.find(x => x.deviceId === zap);
        if (!cel && tylne.length > 1 && tylne.some(x => x.label)) cel = tylne.map((x, i) => [ocena(x.label, i), x]).sort((a, b) => a[0] - b[0])[0][1];
        const teraz = s.getVideoTracks()[0].getSettings().deviceId;
        if (cel && cel.deviceId !== teraz) {
          const s2 = await navigator.mediaDevices.getUserMedia({ audio: false, video: { deviceId: { exact: cel.deviceId }, width: { ideal: szer }, height: { ideal: wys } } }).catch(() => null);
          if (s2) { s.getTracks().forEach(t => t.stop()); s = s2; }
        }
      } catch (e) { console.warn('wybór aparatu', e); }
      const tr = s.getVideoTracks()[0];
      biezacy = { id: tr.getSettings().deviceId, label: tr.label };
      pokazPrzycisk(mind);
      v.srcObject = s;
      await v.play().catch(() => {});
      // wymiary stabilne przez 3 kolejne odczyty co 100 ms (najwyżej 4 s)
      let w = 0, h = 0, takie = 0;
      for (let i = 0; i < 40 && takie < 3; i++) {
        await czekaj(100);
        if (v.videoWidth && v.videoWidth === w && v.videoHeight === h) takie++;
        else { takie = 0; w = v.videoWidth; h = v.videoHeight; }
      }
      v.setAttribute('width', v.videoWidth); v.setAttribute('height', v.videoHeight);
      // obrót telefonu albo zmiana rozdzielczości w trakcie → restart z nowymi wymiarami
      let restart = false;
      v.addEventListener('resize', async () => {
        const c = mind.controller;
        if (restart || !c || !v.videoWidth || (v.videoWidth === c.inputWidth && v.videoHeight === c.inputHeight)) return;
        restart = true;
        await czekaj(400);
        try { mind.stop(); await mind.start(); } catch (e) { console.warn('restart AR', e); }
      });
      ok();
    });
  };
  // Ogniskowa: MindAR zakłada 45° na pionowym boku obrazu (inputHeight). W pionowo trzymanym telefonie to
  // dłuższy bok, a prawdziwy aparat ma tam ok. 65–70°. Za długa ogniskowa psuje pozę przy patrzeniu z ukosa
  // (perspektywa się nie zgadza, śledzenie się gubi). Podmieniamy ją, zanim tracker ją dostanie (resize() idzie przed addImageTargets).
  const FOV = +QS.get('fov') || fov;               // pole widzenia wzdłuż dłuższego boku obrazu, w stopniach
  const staryResize = mind.resize;
  mind.resize = function () {
    const c = this.controller;
    if (c && c.__fov !== c) {
      c.__fov = c;
      const f = Math.max(c.inputWidth, c.inputHeight) / 2 / Math.tan(FOV * Math.PI / 360);
      c.projectionTransform = [[f, 0, c.inputWidth / 2], [0, f, c.inputHeight / 2], [0, 0, 1]];
      c.projectionMatrix = c._glProjectionMatrix({ projectionTransform: c.projectionTransform, width: c.inputWidth, height: c.inputHeight, near: 10, far: 100000 });
    }
    return staryResize.call(this);
  };
  if (QS.has('diag')) diag(mind, FOV);
  return mind;
}

function pokazPrzycisk(mind) {
  if (tylne.length < 2) { if (przycisk) przycisk.style.display = 'none'; return; }
  if (!przycisk) {
    przycisk = document.createElement('button');
    Object.assign(przycisk.style, { position: 'fixed', left: '10px', bottom: '58px', zIndex: 8, font: '13px Georgia, serif', padding: '7px 11px', borderRadius: '10px', border: '1px solid #b08d3a', background: 'rgba(42,31,18,.88)', color: '#f0d58a' });
    przycisk.onclick = async () => {
      const i = tylne.findIndex(x => biezacy && x.deviceId === biezacy.id);
      localStorage.setItem(KLUCZ, tylne[(i + 1) % tylne.length].deviceId);
      przycisk.disabled = true;
      try { mind.stop(); await mind.start(); } catch (e) { console.warn('zmiana aparatu', e); }
      przycisk.disabled = false;
    };
    document.body.appendChild(przycisk);
  }
  const i = tylne.findIndex(x => biezacy && x.deviceId === biezacy.id);
  przycisk.textContent = 'Zmień aparat (' + (i + 1) + '/' + tylne.length + ')';
  przycisk.style.display = '';
}

function diag(mind, FOV) {
  const d = document.createElement('div');
  Object.assign(d.style, { position: 'fixed', left: '6px', bottom: '6px', zIndex: 99, font: '11px/1.35 monospace', color: '#9f9', background: 'rgba(0,0,0,.65)', padding: '4px 6px', borderRadius: '6px', pointerEvents: 'none', whiteSpace: 'pre' });
  document.body.appendChild(d);
  let n = 0, t0 = performance.now(), fps = 0;
  const czekajNaKontroler = setInterval(() => {
    const c = mind.controller;
    if (!c || c.__diag) return;
    c.__diag = true;
    const stary = c.onUpdate;
    c.onUpdate = x => { if (x && x.type === 'processDone') n++; stary && stary(x); };
  }, 300);
  setInterval(() => {
    const v = mind.video, c = mind.controller, t = performance.now();
    fps = Math.round(n * 1000 / (t - t0)); n = 0; t0 = t;
    const widac = (mind.anchors || []).map((a, i) => a.visible ? i : null).filter(i => i !== null).join(',') || '-';
    d.textContent = (biezacy ? biezacy.label.slice(0, 40) + '\n' : '') + 'aparat ' + (v ? v.videoWidth + '×' + v.videoHeight : '?') + '  AR ' + (c ? c.inputWidth + '×' + c.inputHeight : '?')
      + '\nekran ' + innerWidth + '×' + innerHeight + ' @' + devicePixelRatio + '  fov ' + FOV + '°  rozpozn. ' + fps + '/s\nwidać: ' + widac;
  }, 1000);
  void czekajNaKontroler;
}
