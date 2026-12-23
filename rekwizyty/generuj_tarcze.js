// REBIRTH — DOCELOWA tarcza zegara na pleksę schowka z trybami (autor 2026-12-23: „opracuj”).
// To ten sam mechanizm, który telefon rysuje w AR (docs/zegar.html), tylko nieruchomy i BEZ WSKAZÓWEK — w aparacie obraz „ożywa”.
// Kod rysowania bierze wprost z docs/zegar.html (od „const W = 1200” do końca frame()), w 2 × większej rozdzielczości (508 dpi przy 120 mm).
// Wynik: docs/ar/zegar.png (1200 px, znacznik i podgląd), docs/ar/zegar.mind (znacznik MindAR), <katalog>/tarcza_2400.png (do PDF).
// Uruchom: node rekwizyty/generuj_tarcze.js <katalog roboczy>   (potrzebna przeglądarka Edge i internet: biblioteka MindAR z CDN)
//          potem: python rekwizyty/tarcza_pdf.py <katalog roboczy>/tarcza_2400.png
const http = require('http'), fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const DOCS = path.join(__dirname, '..', 'docs'), ROB = path.resolve(process.argv[2] || '.');
const EDGE = 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe';
const src = fs.readFileSync(path.join(DOCS, 'zegar.html'), 'utf8').replace(/\r\n/g, '\n');
let kod = src.slice(src.indexOf('const W = 1200, CW'), src.indexOf('/* ---------- korbka: jeden pełny obrót'));
const zam = (a, b) => { if (!kod.includes(a)) throw new Error('zmienił się zegar.html, brak: ' + a); kod = kod.split(a).join(b); };
zam('CW = 800', 'CW = 2400');
zam("const off = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h || w; return c; };", 'const off = OFF;');
zam('g.shadowBlur = 16; g.shadowOffsetX = 8; g.shadowOffsetY = 11;', 'g.shadowBlur = 32; g.shadowOffsetX = 16; g.shadowOffsetY = 22;');
zam('  drawHand(HANDS.h, aHr, 1, true); drawHand(HANDS.m, aMin, 1, true);\n', '');
const strona = `<!doctype html><meta charset="utf-8"><body><script type="module">
const Q = 2, P0 = CanvasRenderingContext2D.prototype, dI = P0.drawImage, cP = P0.createPattern, gI = P0.getImageData;
// płótna robocze 2 × gęstsze, ale kod rysuje na nich w starych jednostkach
const OFF = (w, h) => { h = h || w; w = Math.round(w); h = Math.round(h); const c = document.createElement('canvas'); c.width = w * Q; c.height = h * Q; c.getContext('2d', { willReadFrequently: true }).scale(Q, Q); c._q = [w, h];
  Object.defineProperty(c, 'width', { get: () => w }); Object.defineProperty(c, 'height', { get: () => h }); return c; };
P0.drawImage = function (im, x, y, ...r) { return im._q && !r.length ? dI.call(this, im, x, y, im._q[0], im._q[1]) : dI.call(this, im, x, y, ...r); };
P0.createPattern = function (im, k) { const p = cP.call(this, im, k), s = p.setTransform.bind(p); if (im._q) p.setTransform = m => s(m.scale(1 / Q)); return p; };
P0.getImageData = function (x, y, w, h) { if (!this.canvas._q) return gI.call(this, x, y, w, h); const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); dI.call(g, this.canvas, 0, 0, w, h); return gI.call(g, 0, 0, w, h); };
const wrap = m => ((m % 720) + 720) % 720, LOGO = () => 0, X = () => 0; let M = 0;
${kod}
frame(0);
// obręcz poza polem AR (promień 538…590): złoto, moletowanie, drobny napis
const out = document.createElement('canvas'); out.width = out.height = 2400; const o = out.getContext('2d');
o.fillStyle = '#fff'; o.fillRect(0, 0, 2400, 2400); o.scale(2, 2);
const zl = o.createConicGradient(0.6, C0, C0); [[0, '#f7dd8f'], [.12, '#a87a2c'], [.27, '#f0cd75'], [.42, '#8f6420'], [.58, '#f3d27a'], [.74, '#a87a2c'], [.88, '#e8c56a'], [1, '#f7dd8f']].forEach(([a, c]) => zl.addColorStop(a, c));
o.beginPath(); o.arc(C0, C0, 596, 0, 7); o.fillStyle = zl; o.fill();
o.strokeStyle = '#3a2810'; for (let i = 0; i < 240; i++) { const [x0, y0] = P(584, i * 1.5), [x1, y1] = P(596, i * 1.5); o.lineWidth = 2; o.beginPath(); o.moveTo(C0 + x0, C0 + y0); o.lineTo(C0 + x1, C0 + y1); o.stroke(); }
for (const [r, w] of [[595, 2.5], [583, 2], [540, 3]]) { o.lineWidth = w; o.beginPath(); o.arc(C0, C0, r, 0, 7); o.stroke(); }
const napis = (t, sr, wew) => { o.font = 'bold 25px Georgia'; o.textAlign = 'center'; o.textBaseline = 'middle'; o.fillStyle = '#2a1d0e'; const szer = [...t].map(c => o.measureText(c).width + 5), suma = szer.reduce((a, b) => a + b); let a = -suma / 2;
  [...t].forEach((c, i) => { const s = (a + szer[i] / 2) / 561.5, k = wew ? Math.PI + sr - s : sr + s; o.save(); o.translate(C0 + 561.5 * Math.sin(k), C0 - 561.5 * Math.cos(k)); o.rotate(wew ? k + Math.PI : k); o.fillText(c, 0, 1); o.restore(); a += szer[i]; }); return suma / 561.5; };
const s1 = napis('CHRONOS', 0, false), s2 = napis('Nº 36', 0, true);
for (let i = 0; i < 60; i++) { const k = i * 6 + 3, d = Math.min(k, 360 - k), e = Math.abs(k - 180); if (d < s1 * 29 + 4 || e < s2 * 29 + 4) continue;       // rowki w obręczy, nierówne — pomagają śledzeniu
  const r1 = [574, 566, 577, 560, 571][(i * 7) % 5]; const [x0, y0] = P(549, k), [x1, y1] = P(r1, k); o.lineWidth = i % 3 ? 2.5 : 5; o.lineCap = 'round'; o.beginPath(); o.moveTo(C0 + x0, C0 + y0); o.lineTo(C0 + x1, C0 + y1); o.stroke(); }
o.save(); o.beginPath(); o.arc(C0, C0, 538, 0, 7); o.clip(); o.drawImage(cv, 0, 0, 1200, 1200); o.restore();
const wyslij = (n, b) => fetch('/zapisz?n=' + n, { method: 'POST', body: b });
const blob = c => new Promise(r => c.toBlob(r, 'image/png'));
await wyslij('tarcza_2400.png', await blob(out));
const ma = document.createElement('canvas'); ma.width = ma.height = 1200; const mg = ma.getContext('2d'); mg.imageSmoothingQuality = 'high'; mg.drawImage(out, 0, 0, 1200, 1200); await wyslij('zegar.png', await blob(ma));
try {
  const { Compiler } = await import('https://cdn.jsdelivr.net/npm/mind-ar@1.2.5/dist/mindar-image.prod.js');
  const licz = async s => { const img = new Image(); img.src = s; await img.decode(); const k = new Compiler(), d = await k.compileImageTargets([img], () => {}); return [k, d[0].matchingData.reduce((a, m) => a + m.maximaPoints.length + m.minimaPoints.length, 0), d[0].trackingData.map(t => t.points.length)]; };
  const [k, pkt, sl] = await licz(ma.toDataURL()); await wyslij('zegar.mind', await k.exportData());
  const [, pkt0, sl0] = await licz('/ar/zegar-test.png').catch(() => [0, '-', '-']);
  await wyslij('raport.txt', 'punkty rozpoznawania ' + pkt + ' (testowa ' + pkt0 + '), punkty śledzenia ' + sl + ' (testowa ' + sl0 + ')');
} catch (e) { await wyslij('raport.txt', 'BŁĄD znacznika: ' + e.message); }
await wyslij('koniec', '');
</script>`;
let edge; const koniec = k => { try { edge.kill(); } catch (e) {} process.exit(k); };
const s = http.createServer((q, r) => {
  const u = new URL(q.url, 'http://x');
  if (q.method === 'POST') { const n = path.basename(u.searchParams.get('n')), cz = []; q.on('data', d => cz.push(d)); q.on('end', () => { r.end('ok'); if (n === 'koniec') return koniec(0);
    const b = Buffer.concat(cz); if (n === 'raport.txt') console.log(b.toString()); else { const f = path.join(n === 'tarcza_2400.png' ? ROB : path.join(DOCS, 'ar'), n); fs.writeFileSync(f, b); console.log(f, b.length); } }); return; }
  if (u.pathname === '/') { r.setHeader('content-type', 'text/html; charset=utf-8'); return r.end(strona); }
  const f = path.join(DOCS, path.normalize(u.pathname)); fs.readFile(f, (e, d) => { if (e) { r.statusCode = 404; return r.end(); } r.end(d); });
}).listen(0, '127.0.0.1', () => {
  edge = spawn(EDGE, ['--headless=new', '--user-data-dir=' + path.join(ROB, 'edge'), '--no-first-run', '--enable-unsafe-swiftshader', '--remote-debugging-port=0', 'http://127.0.0.1:' + s.address().port + '/'], { stdio: 'ignore' });
});
setTimeout(() => { console.log('za długo — przerwane'); koniec(1); }, 100000);
