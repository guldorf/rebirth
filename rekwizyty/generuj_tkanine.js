// REBIRTH — tkanina 100 × 100 cm (blackback) z rozsypanymi glifami i numerami; zastępuje papier do pakowania z tabelką glifów.
// Gracze rozkładają ją na podłodze i szukają numerów z sejfu (te same numery co w tabelce: kod sejfu się nie zmienia).
// Tkanina jest też dużym znacznikiem AR (4 ćwiartki 50 × 50 cm) + 4 karty-znaczniki kładzione na pola (docs/tkanina.html).
// Uruchom: node rekwizyty/generuj_tkanine.js
//   → rekwizyty/tkanina_100x100.pdf (do druku 1:1), rekwizyty/tkanina_test_A4.pdf (próba na kartkach),
//     rekwizyty/karty_AR.pdf (4 karty 18 × 18 cm), docs/ar/tkanina.png, tkanina-cala.png, tkanina-q1..q4.png, karta-1..4.png (znaczniki AR).
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const ROOT = path.join(__dirname, '..');
const G = JSON.parse(fs.readFileSync(path.join(ROOT, 'cad/glify.json'), 'utf8')).glify;
const SOL = JSON.parse(fs.readFileSync(path.join(ROOT, 'cad/zamek.py'), 'utf8').match(/^SOL = (\[[^\]]*\])/m)[1]);
const EDGE = 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe';

/* ---------- numery glifów: DOKŁADNIE jak w generuj_tabelke_glifow.js (ten sam SEED i kolejność losowań) ---------- */
let seed = 2059;
const rnd = () => (seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648;
const rings = [0, 1, 2].map(k => G.filter(g => g.pierscien === k));
const sol = [0, 1, 2].map(k => rings[k][SOL[k]]);
let solNums;
do { solNums = [0, 1, 2].map(() => 10 + Math.floor(rnd() * 90)); } while (new Set(solNums.join('')).size !== 6);
const free = [];
for (let n = 10; n <= 99; n++) if (!solNums.includes(n)) free.push(n);
for (let i = free.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [free[i], free[j]] = [free[j], free[i]]; }
const num = new Map();
sol.forEach((g, k) => num.set(g, solNums[k]));
let fi = 0;
G.forEach(g => { if (!num.has(g)) num.set(g, free[fi++]); });
const KOD = solNums.join('');

/* ---------- osobny generator losowy dla układu tkaniny ---------- */
let s2 = 3607;
const r2 = () => (s2 = (s2 * 1103515245 + 12345) % 2147483648) / 2147483648;

// glif jako ścieżka w ramce 0..100 (obrócony jak pod znacznikiem pierścienia)
function glyphPath(g) {
  const a = g.kat * Math.PI / 180, c = Math.cos(a), s = Math.sin(a);
  const rot = ([x, y]) => [x * c - y * s, -(x * s + y * c)];
  const rr = g.poly.flatMap(p => [p.zew, ...(p.dziury || [])]).map(r => r.map(rot));
  const all = rr.flat(), xs = all.map(p => p[0]), ys = all.map(p => p[1]);
  const x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
  const sc = 92 / Math.max(x1 - x0, y1 - y0), ox = 50 - (x0 + x1) / 2 * sc, oy = 50 - (y0 + y1) / 2 * sc;
  return rr.map(r => 'M' + r.map(([x, y]) => (x * sc + ox).toFixed(1) + ' ' + (y * sc + oy).toFixed(1)).join('L') + 'Z').join('');
}
function kolo(cx, cy, n, R, r) {   // koło zębate (logo Chronos Ekspres)
  const p = [];
  for (let i = 0; i < n; i++) {
    const a = (i / n) * 2 * Math.PI, st = (2 * Math.PI) / n;
    for (const [rr, aa] of [[r, a - st * 0.5], [r, a - st * 0.27], [R, a - st * 0.17], [R, a + st * 0.17], [r, a + st * 0.27]]) p.push([cx + rr * Math.sin(aa), cy - rr * Math.cos(aa)]);
  }
  return 'M' + p.map(([x, y]) => x.toFixed(2) + ' ' + y.toFixed(2)).join('L') + 'Z';
}
// logo: koło zębate + tarcza ze wskazówkami 3:35 (jak na wizytówce)
function logoSVG(cx, cy, R, ink, bg) {
  const k = R / 50, hand = (deg, len, w) => { const a = deg * Math.PI / 180; return '<line x1="' + cx + '" y1="' + cy + '" x2="' + (cx + len * k * Math.sin(a)).toFixed(2) + '" y2="' + (cy - len * k * Math.cos(a)).toFixed(2) + '" stroke="' + ink + '" stroke-width="' + (w * k).toFixed(2) + '" stroke-linecap="round"/>'; };
  const hH = (3 + 35 / 60) * 30, hM = 35 * 6;
  return '<path d="' + kolo(cx, cy, 16, 49 * k, 41 * k) + '" fill="' + ink + '"/><circle cx="' + cx + '" cy="' + cy + '" r="' + 36 * k + '" fill="' + bg + '"/>'
    + '<circle cx="' + cx + '" cy="' + cy + '" r="' + 33.5 * k + '" fill="none" stroke="' + ink + '" stroke-width="' + 1.6 * k + '"/>'
    + hand(hH, 18, 3.2) + hand(hM, 27, 2.2) + '<circle cx="' + cx + '" cy="' + cy + '" r="' + 3 * k + '" fill="' + ink + '"/>';
}

/* ---------- układ tkaniny (mm, 0..1000, oś Y w dół) ---------- */
const W = 1000, BAND = 46, INK = '#1d150c', BG = '#efe5cf', FAINT = '#cdbb94';
// pola na karty (środek tkaniny = 500,500); w AR oś Y w górę, tu w dół — tkanina.html przelicza
const POLA = [[-255, -255], [255, -255], [255, 255], [-255, 255]].map(([dx, dy]) => [500 + dx, 500 + dy]);
const KARTA = 180;                       // karta 18 × 18 cm (telefon z wysokości oczu: ok. 100 px w obrazie)
const LOGO_R = 72;
const ROG = 130;                         // ścięty róg tkaniny (lewy górny) = góra tkaniny, jak na kartach: trójkąt 13 × 13 cm
// symbole pól (każde pole inne; ten sam symbol na karcie): klepsydra, oko, atom, planeta — robocze, do ustalenia
const SYMBOLE = ['klepsydra', 'oko', 'atom', 'planeta'];
function symbol(i, ink, sw) {   // w ramce 0..100
  const st = 'fill="none" stroke="' + ink + '" stroke-width="' + sw + '" stroke-linecap="round" stroke-linejoin="round"';
  if (i === 0) return '<path ' + st + ' d="M24 10H76M24 90H76M30 10C30 38 48 44 48 50C48 56 30 62 30 90M70 10C70 38 52 44 52 50C52 56 70 62 70 90"/><path d="M36 86L64 86L50 66Z" fill="' + ink + '"/><path d="M40 30L60 30L50 44Z" fill="' + ink + '"/>';
  if (i === 1) return '<path ' + st + ' d="M6 50Q50 6 94 50Q50 94 6 50Z"/><circle cx="50" cy="50" r="16" fill="' + ink + '"/><circle cx="44" cy="44" r="5" fill="#efe5cf"/><path ' + st + ' d="M50 16V6M28 22L22 13M72 22L78 13"/>';
  if (i === 2) return [0, 60, 120].map(a => '<ellipse cx="50" cy="50" rx="44" ry="15" transform="rotate(' + a + ' 50 50)" ' + st + '/>').join('') + '<circle cx="50" cy="50" r="8" fill="' + ink + '"/>';
  return '<circle cx="50" cy="50" r="22" fill="' + ink + '"/><ellipse cx="50" cy="50" rx="46" ry="12" transform="rotate(-22 50 50)" ' + st + '/><path d="M82 14L84.5 20.5L91 23L84.5 25.5L82 32L79.5 25.5L73 23L79.5 20.5Z" fill="' + ink + '"/>';
}

// 52 pary glif + numer: losowo, potem rozpychanie (równomiernie, z dala od logo, pól i brzegu)
const pts = G.map(() => [BAND + 70 + r2() * (W - 2 * BAND - 140), BAND + 70 + r2() * (W - 2 * BAND - 140)]);
const PR = 38, ODST = 86;                 // pieczątka (para glif + numer) = kółko Ø 80 mm; odstęp środków
const obst = [[500, 500, LOGO_R + 40 + PR], [500, 500 - LOGO_R - 16, 40 + PR], ...POLA.map(([x, y]) => [x, y, KARTA * 0.72 + 6 + PR])];
for (let it = 0; it < 1500; it++) {
  const f = pts.map(() => [0, 0]);
  for (let i = 0; i < pts.length; i++) {
    for (let j = i + 1; j < pts.length; j++) {
      const dx = pts[i][0] - pts[j][0], dy = pts[i][1] - pts[j][1], d = Math.hypot(dx, dy) || 0.01;
      if (d < ODST + 12) { const k = (ODST + 12 - d) / d * 0.5; f[i][0] += dx * k; f[i][1] += dy * k; f[j][0] -= dx * k; f[j][1] -= dy * k; }
    }
    for (const [ox, oy, orr] of obst) {
      const dx = pts[i][0] - ox, dy = pts[i][1] - oy, d = Math.hypot(dx, dy) || 0.01;
      if (d < orr) { const k = (orr - d) / d; f[i][0] += dx * k; f[i][1] += dy * k; }
    }
  }
  const lo = BAND + 12 + PR, hi = W - BAND - 12 - PR;
  pts.forEach((p, i) => { p[0] = Math.min(hi, Math.max(lo, p[0] + f[i][0] * 0.35)); p[1] = Math.min(hi, Math.max(lo, p[1] + f[i][1] * 0.35)); });
}
let dmin = 1e9;
for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++) dmin = Math.min(dmin, Math.hypot(pts[i][0] - pts[j][0], pts[i][1] - pts[j][1]));

const order = [...G].sort(() => r2() - 0.5);   // który glif w którym punkcie
let pary = '';
order.forEach((g, i) => {
  const [x, y] = pts[i], rot = Math.round(r2() * 360), n = num.get(g);
  pary += '<g transform="translate(' + x.toFixed(1) + ' ' + y.toFixed(1) + ') rotate(' + rot + ')">'
    + '<circle r="' + PR + '" fill="' + BG + '" stroke="' + INK + '" stroke-width="1.8"/><circle r="' + (PR - 3.5) + '" fill="none" stroke="' + INK + '" stroke-width="0.7"/>'
    + '<path transform="translate(-17 -32) scale(0.34)" d="' + glyphPath(g) + '" fill="' + INK + '" fill-rule="evenodd"/>'
    + '<text x="0" y="23" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="17" fill="' + INK + '">' + n + '</text>'
    + '<line x1="-9" y1="27" x2="9" y2="27" stroke="' + INK + '" stroke-width="1.8" stroke-linecap="round"/>'   // kreska pod numerem: wiadomo, gdzie dół (16 ≠ 91)
    + '</g>';
});

// tło: delikatne okręgi i promienie od środka, ramka z napisem, logo w rogach i w środku, pola na karty
let tlo = '<rect width="1000" height="1000" fill="' + BG + '"/>';
for (const r of [150, 260, 370, 480]) tlo += '<circle cx="500" cy="500" r="' + r + '" fill="none" stroke="' + FAINT + '" stroke-width="1.6"/>';
for (let k = 0; k < 24; k++) { const a = k * 15 * Math.PI / 180; tlo += '<line x1="' + (500 + 120 * Math.sin(a)).toFixed(1) + '" y1="' + (500 - 120 * Math.cos(a)).toFixed(1) + '" x2="' + (500 + 455 * Math.sin(a)).toFixed(1) + '" y2="' + (500 - 455 * Math.cos(a)).toFixed(1) + '" stroke="' + FAINT + '" stroke-width="' + (k % 6 ? 0.8 : 1.6) + '"/>'; }
tlo += '<rect x="' + BAND / 2 + '" y="' + BAND / 2 + '" width="' + (W - BAND) + '" height="' + (W - BAND) + '" fill="none" stroke="' + INK + '" stroke-width="' + BAND + '"/>';
tlo += '<rect x="' + (BAND + 6) + '" y="' + (BAND + 6) + '" width="' + (W - 2 * BAND - 12) + '" height="' + (W - 2 * BAND - 12) + '" fill="none" stroke="' + INK + '" stroke-width="2"/>';
const pas = ['CHRONOS EKSPRES · ZNAKI SORTOWNICZE · PRZESYŁKI MIĘDZYCZASOWE · CE-36',
  'KAŻDY ZNAK MA SWÓJ NUMER · ZNAJ NUMER, A ZNAJDZIESZ ZNAK',
  'CHRONOS EKSPRES · DORĘCZAMY NA CZAS · KAŻDY CZAS · ODDZIAŁ 2059',
  'PRZESYŁKA MIĘDZYCZASOWA · NIE ROZCINAĆ · NIE ZGINAĆ CZASU'];
[[500, 30, 0], [970, 500, 90], [500, 970, 180], [30, 500, 270]].forEach(([x, y, a], i) => {
  tlo += '<text transform="translate(' + x + ' ' + y + ') rotate(' + a + ')" y="0" text-anchor="middle" textLength="760" lengthAdjust="spacing" font-family="Georgia, serif" font-size="16" fill="' + BG + '">' + pas[i] + '</text>';
});
for (const [x, y] of [[W - BAND / 2, BAND / 2], [W - BAND / 2, W - BAND / 2], [BAND / 2, W - BAND / 2]]) tlo += '<circle cx="' + x + '" cy="' + y + '" r="' + (BAND / 2 + 4) + '" fill="' + BG + '"/>' + logoSVG(x, y, BAND / 2 + 1, INK, BG);
// ścięty róg: czarny trójkąt (jak na karcie AR) + przerywana linia cięcia na przeciwprostokątnej; logo z tego rogu zdjęte
tlo += '<path d="M0 0 L' + ROG + ' 0 L0 ' + ROG + ' Z" fill="' + INK + '"/>';
tlo += '<line x1="' + (ROG - 6) + '" y1="3" x2="3" y2="' + (ROG - 6) + '" stroke="' + BG + '" stroke-width="1.6" stroke-dasharray="7 5"/>';
tlo += '<text transform="translate(' + (ROG / 2 - 12) + ' ' + (ROG / 2 - 12) + ') rotate(-45)" text-anchor="middle" font-family="Georgia, serif" font-size="11" letter-spacing="2" fill="' + BG + '">✂ CIĄĆ · GÓRA</text>';
tlo += logoSVG(500, 500, LOGO_R, INK, BG);
// (nazwa firmy jest w ramce; w środku tylko logo i CE-36)
tlo += '<text x="500" y="' + (500 - LOGO_R - 18) + '" text-anchor="middle" font-family="Georgia, serif" font-size="15" letter-spacing="4" fill="' + INK + '">CE-36</text>';
// pola na karty: przerywany kwadrat (lekko większy od karty), kropki w rogach, w środku symbol pola
POLA.forEach(([x, y], i) => {
  const h = KARTA / 2 + 7;
  tlo += '<g transform="translate(' + (x - 55) + ' ' + (y - 55) + ') scale(1.1)">' + symbol(i, INK, 4) + '</g>';
  tlo += '<rect x="' + (x - h) + '" y="' + (y - h) + '" width="' + 2 * h + '" height="' + 2 * h + '" rx="6" fill="none" stroke="' + INK + '" stroke-width="2.2" stroke-dasharray="9 6"/>';
  for (const [sx, sy] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) tlo += '<circle cx="' + (x + sx * h) + '" cy="' + (y + sy * h) + '" r="5" fill="' + INK + '"/>';
});

const TK = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="VB" width="WW" height="HH">' + tlo + pary + '</svg>';
const tk = (vb, w, h) => TK.replace('VB', vb).replace('WW', w).replace('HH', h);

/* ---------- karty-znaczniki (18 × 18 cm): każda inna, dużo szczegółów dla AR; w środku symbol jej pola ---------- */
const RZYM = ['I', 'II', 'III', 'IV'];
function kartaSVG(i, w, h) {
  let s3 = 101 + i * 977; const r3 = () => (s3 = (s3 * 1103515245 + 12345) % 2147483648) / 2147483648;
  let b = '<rect width="100" height="100" fill="' + BG + '"/><rect x="2.5" y="2.5" width="95" height="95" fill="none" stroke="' + INK + '" stroke-width="5"/>';
  b += '<path d="M2.5 2.5 L22 2.5 L2.5 22 Z" fill="' + INK + '"/>';            // ścięty róg = góra karty
  const zeby = [10, 14, 18, 22][i];
  b += '<path d="' + kolo(50, 50, zeby, 30, 25) + '" fill="' + INK + '"/><circle cx="50" cy="50" r="21" fill="' + BG + '"/>';
  b += '<g transform="translate(35 35) scale(0.3)">' + symbol(i, INK, 6) + '</g>';
  const gl = [...G].sort(() => r3() - 0.5).slice(0, 7);                       // drobne glify wokół koła
  gl.forEach((g, k) => {
    const a = k / gl.length * 2 * Math.PI + r3(), rr = 40, x = 50 + rr * Math.sin(a), y = 50 - rr * Math.cos(a);
    if (x < 26 && y < 26) return;
    b += '<path transform="translate(' + (x - 6).toFixed(1) + ' ' + (y - 6).toFixed(1) + ') rotate(' + Math.round(r3() * 360) + ' 6 6) scale(0.12)" d="' + glyphPath(g) + '" fill="' + INK + '" fill-rule="evenodd"/>';
  });
  for (let k = 0; k < 9; k++) b += '<circle cx="' + (12 + r3() * 76).toFixed(1) + '" cy="' + (12 + r3() * 76).toFixed(1) + '" r="' + (0.8 + r3() * 1.6).toFixed(1) + '" fill="' + INK + '"/>';
  return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="' + w + '" height="' + h + '">' + b + '</svg>';
}

/* ---------- pliki ---------- */
const OUT = __dirname, AR = path.join(ROOT, 'docs/ar'), TMP = path.join(OUT, '_tmp_tkanina');
fs.mkdirSync(TMP, { recursive: true });
const page = (css, body) => '<!doctype html><html lang="pl"><head><meta charset="utf-8"><style>' + css + '</style></head><body>' + body + '</body></html>';
const edge = args => execFileSync(EDGE, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--no-pdf-header-footer', '--force-device-scale-factor=1', ...args], { stdio: 'ignore' });
const url = f => 'file:///' + f.replace(/\\/g, '/');
function png(name, svg, w, h) {
  const f = path.join(TMP, name + '.html');
  fs.writeFileSync(f, page('html,body{margin:0;background:#fff;overflow:hidden}svg{display:block}', svg));
  edge(['--window-size=' + w + ',' + h, '--screenshot=' + path.join(AR, name + '.png'), url(f)]);
}
function pdf(name, css, body) {
  const f = path.join(TMP, name + '.html');
  fs.writeFileSync(f, page(css, body));
  edge(['--print-to-pdf=' + path.join(OUT, name + '.pdf'), url(f)]);
}

// znaczniki AR (PNG): cała tkanina (podgląd) + 4 ćwiartki (q1 = lewa górna, q2 = prawa górna, q3 = prawa dolna, q4 = lewa dolna)
png('tkanina', tk('0 0 1000 1000', 2000, 2000), 2000, 2000);
png('tkanina-cala', tk('0 0 1000 1000', 1024, 1024), 1024, 1024);   // cała tkanina jako 9. znacznik: łapie się z daleka, z wysokości stojącego
[['q1', 0, 0], ['q2', 500, 0], ['q3', 500, 500], ['q4', 0, 500]].forEach(([q, x, y]) => png('tkanina-' + q, tk(x + ' ' + y + ' 500 500', 1024, 1024), 1024, 1024));
for (let i = 0; i < 4; i++) png('karta-' + (i + 1), kartaSVG(i, 512, 512), 512, 512);

// do druku: tkanina 1:1, karty 9 cm, próba na kartkach A4 (skala 0,38: ćwiartka 19 cm, karta 3,4 cm)
pdf('tkanina_100x100', '@page{size:1000mm 1000mm;margin:0}html,body{margin:0}svg{display:block}', tk('0 0 1000 1000', '1000mm', '1000mm'));
pdf('karty_AR', '@page{size:A4;margin:12mm}body{margin:0;font-family:Georgia,serif}.k{page-break-after:always;text-align:center;font-size:10pt}.k svg{display:block;margin:0 auto 4mm}',
  [0, 1, 2, 3].map(i => '<div class="k"><p style="margin:0 0 6mm">REBIRTH — karta-znacznik AR ' + RZYM[i] + ' (' + SYMBOLE[i] + '), 18 × 18 cm, drukować w skali 100 %. Ścięty róg = góra karty.</p>' + kartaSVG(i, '180mm', '180mm') + '</div>').join(''));
const S = 0.38;
pdf('tkanina_test_A4', '@page{size:A4;margin:10mm}body{margin:0;font-family:Georgia,serif;font-size:10pt}.p{page-break-after:always}svg{display:block}',
  [['q1', 0, 0, 'lewa górna'], ['q2', 500, 0, 'prawa górna'], ['q4', 0, 500, 'lewa dolna'], ['q3', 500, 500, 'prawa dolna']].map(([q, x, y, n]) =>
    '<div class="p"><p>Próba tkaniny (skala 0,38) — ćwiartka ' + n + '. Złóż 4 kartki w kwadrat 2 × 2 (bez marginesów, przytnij).</p>' + tk(x + ' ' + y + ' 500 500', (500 * S) + 'mm', (500 * S) + 'mm') + '</div>').join('')
  + '<div><p>Karty w skali próby (' + (KARTA * S / 10).toFixed(1).replace('.', ',') + ' cm). Wytnij i połóż na polach.</p>'
  + [0, 1, 2, 3].map(i => '<div style="display:inline-block;margin:0 8mm 8mm 0">' + kartaSVG(i, (KARTA * S) + 'mm', (KARTA * S) + 'mm') + '</div>').join('') + '</div>');

fs.rmSync(TMP, { recursive: true, force: true });
for (const f of ['tkanina_test_A4.pdf', 'karty_AR.pdf']) fs.copyFileSync(path.join(OUT, f), path.join(AR, f));   // linki w piaskownicy (tkanina.html?pokaz=1)
// pola na karty w układzie AR tkaniny: cm od środka, oś Y w górę
const polaCm = POLA.map(([x, y]) => [(x - 500) / 10, (500 - y) / 10]);
console.log('KOD sejfu:', KOD, '(musi się zgadzać z SAFE.KOD) | min. odstęp par:', dmin.toFixed(0), 'mm | pola na karty (cm, Y w górę):', JSON.stringify(polaCm));
