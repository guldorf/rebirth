// REBIRTH — lepszy aparat dla MindAR 1.2.5 (wspólne dla stron AR).
// Problem: MindAR bierze wymiary obrazu z aparatu raz, przy starcie (zdarzenie loadedmetadata). Na części telefonów
// zaraz potem aparat zmienia rozdzielczość albo orientację (obrót telefonu) — wtedy klatki do rozpoznawania są
// rozciągnięte (obraz wygląda na rozciągnięty, z dziwną perspektywą) i AR prawie nic nie łapie.
// Ten moduł:
//  1) prosi o wyższą rozdzielczość (domyślnie 1280 × 720 — z wysokości stojącego człowieka duży znacznik ma więcej pikseli),
//  2) czeka, aż wymiary obrazu przestaną się zmieniać, i dopiero wtedy startuje rozpoznawanie,
//  3) gdy wymiary zmienią się w trakcie (obrót telefonu), restartuje AR z nowymi wymiarami,
//  4) ustawia prawdziwe pole widzenia aparatu (MindAR zakłada 45°, ?fov=… zmienia),
//  5) z ?diag w adresie pokazuje w rogu: rozdzielczość aparatu, rozmiar ekranu, klatki/s rozpoznawania.
// Użycie: import { lepszaKamera } from './ar-kamera.js'; lepszaKamera(mind, { szer: 1280, wys: 720 }); await mind.start();
// ?kam=640 w adresie wymusza 640 × 480 (do porównania na słabszym telefonie), ?fov=60 zmienia pole widzenia.
const QS = new URLSearchParams(location.search);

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
    d.textContent = 'aparat ' + (v ? v.videoWidth + '×' + v.videoHeight : '?') + '  AR ' + (c ? c.inputWidth + '×' + c.inputHeight : '?')
      + '\nekran ' + innerWidth + '×' + innerHeight + ' @' + devicePixelRatio + '  fov ' + FOV + '°  rozpozn. ' + fps + '/s\nwidać: ' + widac;
  }, 1000);
  void czekajNaKontroler;
}
