// REBIRTH — tabelka glifów do kroku 3 (papier do pakowania z paczki Chronos Ekspres).
// Każdy z 52 glifów pierścieni zamka dostaje liczbę dwucyfrową. Liczby 3 właściwych glifów (SOL w cad/zamek.py)
// dają 6 RÓŻNYCH cyfr = stały kod sejfu (SAFE.KOD w docs/common.js; od 2026-12-08 segmenty wieży mają własny kod SAFE.WIEZA).
// Uruchom: node rekwizyty/generuj_tabelke_glifow.js  → rekwizyty/tabelka_glifow.html (+ PDF przez Edge)
// Zmiana rozwiązania zamka albo SEED = nowa tabelka i nowy kod (wpisać w SAFE.KOD).
const fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '..');
const G = JSON.parse(fs.readFileSync(path.join(ROOT, 'cad/glify.json'), 'utf8')).glify;
const SOL = JSON.parse(fs.readFileSync(path.join(ROOT, 'cad/zamek.py'), 'utf8').match(/^SOL = (\[[^\]]*\])/m)[1]);
const SEED = 2059;

let seed = SEED;
const rnd = () => (seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648;
const rings = [0, 1, 2].map(k => G.filter(g => g.pierscien === k));   // kolejność jak w zamek.py (od góry, zgodnie z zegarem)
const sol = [0, 1, 2].map(k => rings[k][SOL[k]]);

// 1) liczby właściwych glifów: dwucyfrowe, bez zera na początku, razem 6 różnych cyfr
let solNums;
do {
  solNums = [0, 1, 2].map(() => 10 + Math.floor(rnd() * 90));
} while (new Set(solNums.join('')).size !== 6);
// 2) pozostałe glify: inne liczby 10–99, losowo
const free = [];
for (let n = 10; n <= 99; n++) if (!solNums.includes(n)) free.push(n);
for (let i = free.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [free[i], free[j]] = [free[j], free[i]]; }
const num = new Map();
sol.forEach((g, k) => num.set(g, solNums[k]));
let fi = 0;
G.forEach(g => { if (!num.has(g)) num.set(g, free[fi++]); });
const KOD = solNums.map(n => String(n)).join('');

// glif obrócony tak, jak stoi pod znacznikiem (na górze pierścienia), jako ścieżka SVG w ramce 0..100
function glyphSVG(g) {
  const a = g.kat * Math.PI / 180, c = Math.cos(a), s = Math.sin(a);
  const rot = ([x, y]) => [x * c - y * s, -(x * s + y * c)];   // obrót do góry + oś Y w dół (SVG)
  const rings2 = g.poly.flatMap(p => [p.zew, ...(p.dziury || [])]).map(r => r.map(rot));
  const all = rings2.flat(), xs = all.map(p => p[0]), ys = all.map(p => p[1]);
  const x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
  const sc = 84 / Math.max(x1 - x0, y1 - y0), ox = 50 - (x0 + x1) / 2 * sc, oy = 50 - (y0 + y1) / 2 * sc;
  const d = rings2.map(r => 'M' + r.map(([x, y]) => (x * sc + ox).toFixed(1) + ' ' + (y * sc + oy).toFixed(1)).join('L') + 'Z').join('');
  return '<svg viewBox="0 0 100 100"><path d="' + d + '" fill="#111" fill-rule="evenodd"/></svg>';
}

function kolo(cx, cy, n, R, r) {   // koło zębate logo (jak na wizytówce)
  const p = [];
  for (let i = 0; i < n; i++) {
    const a = (i / n) * 2 * Math.PI, st = (2 * Math.PI) / n;
    for (const [rr, aa] of [[r, a - st * 0.5], [r, a - st * 0.27], [R, a - st * 0.17], [R, a + st * 0.17], [r, a + st * 0.27]]) p.push([cx + rr * Math.sin(aa), cy - rr * Math.cos(aa)]);
  }
  return 'M' + p.map(([x, y]) => x.toFixed(2) + ' ' + y.toFixed(2)).join('L') + 'Z';
}
const logo = '<svg viewBox="0 0 100 100" width="16mm" height="16mm"><path d="' + kolo(50, 50, 16, 49, 41) + '" fill="#111"/><circle cx="50" cy="50" r="36" fill="#fff"/><circle cx="50" cy="50" r="33.5" fill="none" stroke="#111" stroke-width="1.6"/><line x1="50" y1="50" x2="39" y2="41" stroke="#111" stroke-width="3.2" stroke-linecap="round"/><line x1="50" y1="50" x2="65" y2="33" stroke="#111" stroke-width="2.2" stroke-linecap="round"/><circle cx="50" cy="50" r="3" fill="#111"/></svg>';

const cells = [...G].sort((a, b) => num.get(a) - num.get(b)).map(g => '<div class="c">' + glyphSVG(g) + '<b>' + num.get(g) + '</b></div>').join('');
const html = `<!doctype html>
<html lang="pl"><head><meta charset="utf-8"><title>Chronos Ekspres — znaki sortownicze</title>
<style>
  @page { size: A4 landscape; margin: 10mm; }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { font-family: 'Segoe UI', Arial, sans-serif; color: #111; }
  .top { display: flex; align-items: center; gap: 5mm; border-bottom: 1.2mm solid #111; padding-bottom: 3mm; margin-bottom: 4mm; }
  .top h1 { font-size: 22pt; letter-spacing: 3pt; line-height: 1; }
  .top span { display: block; font-size: 9pt; letter-spacing: 4pt; margin-top: 1.2mm; }
  .top .r { margin-left: auto; text-align: right; font-size: 8.5pt; line-height: 1.5; }
  .g { display: grid; grid-template-columns: repeat(13, 1fr); border-top: .3mm solid #111; border-left: .3mm solid #111; }
  .c { border-right: .3mm solid #111; border-bottom: .3mm solid #111; padding: 6mm 1mm 3mm; text-align: center; }
  .c svg { width: 17.5mm; height: 17.5mm; display: block; margin: 0 auto 3mm; }
  .c b { font-size: 16pt; letter-spacing: 1pt; }
  .foot { margin-top: 3mm; font-size: 8pt; display: flex; justify-content: space-between; letter-spacing: .5pt; }
</style></head><body>
<div class="top">${logo}<div><h1>CHRONOS EKSPRES</h1><span>ZNAKI SORTOWNICZE · PRZESYŁKI MIĘDZYCZASOWE</span></div>
<div class="r">Każdy znak ma swój numer.<br>Znaj numer, a znajdziesz znak.</div></div>
<div class="g">${cells}</div>
<div class="foot"><span>Formularz CE-36 · nie wyrzucać razem z opakowaniem</span><span>Doręczamy na czas. Każdy czas.</span></div>
</body></html>`;
fs.writeFileSync(path.join(__dirname, 'tabelka_glifow.html'), html);
// dla panelu mistrza gry: numer → kształt glifu (ścieżka SVG w ramce 0..100) — docs/glify.js
const mapa = {};
G.forEach(g => { mapa[num.get(g)] = glyphSVG(g).match(/ d="([^"]+)"/)[1]; });
const JS_GLIFY = [
  '// REBIRTH — glify pierścieni zamka: numer z tabelki/tkaniny → ścieżka SVG (viewBox 0 0 100 100, glif jak pod znacznikiem).',
  '// Wygenerowane przez rekwizyty/generuj_tabelke_glifow.js — nie edytować ręcznie.',
  'const GLIFY = ' + JSON.stringify(mapa) + ';',
  `const glifSVG = (n, rozm = 44) => GLIFY[n] ? '<svg viewBox="0 0 100 100" width="' + rozm + '" height="' + rozm + '"><path d="' + GLIFY[n] + '" fill="currentColor" fill-rule="evenodd"/></svg>' : '';`,
];
fs.writeFileSync(path.join(ROOT, 'docs', 'glify.js'), JS_GLIFY.join(String.fromCharCode(10)) + String.fromCharCode(10));
console.log('KOD sejfu:', KOD, '| właściwe glify (zew., środ., wewn.):', solNums.join(' · '), '| SOL', JSON.stringify(SOL));
