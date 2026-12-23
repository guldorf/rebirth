// REBIRTH — 9 gwiazdozbiorów na segmentach wieży (tabliczki, decyzja autora 2026-12-06 / 2026-12-08).
// Segment = kawałek ściany ok. 37 × 40 mm. Każdy widzi tylko gwiazdozbiór; Astronom w AR widzi na segmencie znak planety,
// cyfra segmentu = miejsce planety od Słońca (Merkury 1 … Pluton 9). Fibonacci 1 · 2 · 3 · 5 · 8 = segmenty do podniesienia.
// Gwiazdozbiór jest też znacznikiem AR segmentu: żeby był wyraźny dla rozpoznawania, w tle są drobne gwiazdy
// (losowane z ziarnem = za każdym razem te same, na każdym segmencie inne).
// Kształty uproszczone (układ najjaśniejszych gwiazd), w polu 0–100.
// 2026-12-23 (autor): druk 3D dwiema dyszami — czarne tło 0,4, złote gwiazdy i linie 0,2; najmniejszy element 0,6 mm, bez półprzezroczystości.
// Z tych samych liczb (cad/segmenty_wzor.json) powstają STL-e (cad/segmenty_gwiazdy.py) i znaczniki AR (docs/ar/wieza.mind).
// Wynik: docs/ar/gwiazdozbiory/segment-<n>.svg (37 × 40 mm, do druku/naklejki) + arkusz.svg (podgląd dla mistrza gry).
// Uruchom: node rekwizyty/generuj_gwiazdozbiory.js
const fs = require('fs'), path = require('path');
const OUT = path.join(__dirname, '..', 'docs', 'ar', 'gwiazdozbiory');
const PLANETY = path.join(__dirname, '..', 'docs', 'ar', 'planety');
const TLO = '#121212', GW = '#d8a63a', LIN = GW;   // czarny i złoty filament

// gwiazdy: [x, y, jasność 1–3]; linie: pary indeksów
const G = [
  { n: 1, nazwa: 'Wielki Wóz', planeta: 'merkury',
    s: [[18, 34, 3], [20, 56, 2], [44, 62, 2], [46, 42, 1], [62, 36, 2], [76, 36, 3], [92, 52, 3]],
    l: [[0, 1], [1, 2], [2, 3], [3, 0], [3, 4], [4, 5], [5, 6]] },
  { n: 2, nazwa: 'Kasjopeja', planeta: 'wenus',
    s: [[10, 38, 2], [28, 62, 3], [48, 44, 3], [68, 64, 2], [90, 36, 2]],
    l: [[0, 1], [1, 2], [2, 3], [3, 4]] },
  { n: 3, nazwa: 'Orion', planeta: 'ziemia',
    s: [[48, 8, 1], [30, 22, 3], [68, 26, 2], [44, 52, 2], [50, 50, 2], [56, 48, 2], [36, 86, 2], [72, 82, 3]],
    l: [[0, 1], [0, 2], [1, 3], [2, 5], [3, 4], [4, 5], [3, 6], [5, 7]] },
  { n: 4, nazwa: 'Łabędź', planeta: 'mars',
    s: [[50, 8, 3], [50, 40, 2], [50, 64, 1], [50, 92, 2], [14, 28, 2], [30, 34, 1], [70, 48, 1], [88, 58, 2]],
    l: [[0, 1], [1, 2], [2, 3], [4, 5], [5, 1], [1, 6], [6, 7]] },
  { n: 5, nazwa: 'Lew', planeta: 'jowisz',
    s: [[22, 72, 3], [24, 54, 1], [38, 40, 2], [44, 24, 1], [34, 14, 1], [22, 18, 1], [68, 44, 2], [90, 64, 3], [68, 66, 1]],
    l: [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [2, 6], [6, 7], [7, 8], [8, 0], [6, 8]] },
  { n: 6, nazwa: 'Skorpion', planeta: 'saturn',
    s: [[12, 14, 2], [20, 26, 2], [12, 38, 1], [32, 34, 1], [40, 44, 3], [48, 56, 1], [52, 68, 2], [58, 80, 1], [68, 88, 2], [80, 86, 1], [87, 76, 2], [80, 66, 2]],
    l: [[0, 1], [1, 2], [1, 3], [3, 4], [4, 5], [5, 6], [6, 7], [7, 8], [8, 9], [9, 10], [10, 11]] },
  { n: 7, nazwa: 'Pegaz', planeta: 'uran',
    s: [[30, 66, 3], [32, 30, 2], [70, 28, 3], [70, 64, 2], [16, 76, 1], [6, 90, 2], [16, 20, 1], [6, 10, 1]],
    l: [[0, 1], [1, 2], [2, 3], [3, 0], [0, 4], [4, 5], [1, 6], [6, 7]] },
  { n: 8, nazwa: 'Bliźnięta', planeta: 'neptun',
    s: [[30, 10, 3], [26, 38, 1], [22, 62, 2], [16, 90, 1], [56, 16, 3], [54, 42, 1], [58, 66, 2], [64, 92, 1]],
    l: [[0, 1], [1, 2], [2, 3], [4, 5], [5, 6], [6, 7], [0, 4], [1, 5]] },
  { n: 9, nazwa: 'Lutnia', planeta: 'pluton',
    s: [[50, 10, 3], [42, 32, 1], [60, 30, 1], [44, 46, 2], [60, 48, 2], [56, 84, 2], [40, 80, 2]],
    l: [[0, 1], [0, 2], [1, 2], [1, 3], [2, 4], [3, 4], [3, 6], [4, 5], [5, 6]] },
];

function los(z) { let s = z >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }
const R = [0, 0.9, 1.35, 1.9];          // promień gwiazdy w mm (wg jasności)

// segment 37 × 40 mm; gwiazdozbiór w polu 31 × 34 mm na środku; tło: drobne gwiazdy Ø0,6–1,0 z odstępem min. 0,8 mm od wszystkiego
const W = 37, H = 40, M = 3, SZER = 0.5, DROBNE = 24, ODST = 0.8;
const doOdc = (x, y, [a, b, c, d]) => { const k = Math.max(0, Math.min(1, ((x - a) * (c - a) + (y - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2))); return Math.hypot(x - a - k * (c - a), y - b - k * (d - b)); };
function wzor(g) {
  const sx = (W - 2 * M) / 100, sy = (H - 2 * M) / 100, z = v => +v.toFixed(2);
  const gw = g.s.map(([x, y, j]) => [z(M + x * sx), z(M + y * sy), R[j]]);
  const lin = g.l.map(([a, b]) => [gw[a][0], gw[a][1], gw[b][0], gw[b][1]]);
  const r = los(g.n * 7919), tlo = [];
  for (let n = 0; n < 5000 && tlo.length < DROBNE; n++) {
    const p = 0.3 + r() * 0.2, x = 1 + p + r() * (W - 2 - 2 * p), y = 1 + p + r() * (H - 2 - 2 * p);
    if (gw.concat(tlo).some(q => Math.hypot(q[0] - x, q[1] - y) < q[2] + p + ODST) || lin.some(l => doOdc(x, y, l) < SZER / 2 + p + ODST)) continue;
    tlo.push([z(x), z(y), z(p)]);
  }
  return { n: g.n, nazwa: g.nazwa, planeta: g.planeta, gwiazdy: gw, linie: lin, tlo };
}
function segment(g) {
  const w = wzor(g), kol = ([x, y, p]) => `<circle cx="${x}" cy="${y}" r="${p}"/>`;
  return `<rect width="${W}" height="${H}" fill="${TLO}"/><g stroke="${LIN}" stroke-width="${SZER}" stroke-linecap="round">${w.linie.map(([a, b, c, d]) => `<line x1="${a}" y1="${b}" x2="${c}" y2="${d}"/>`).join('')}</g><g fill="${GW}">${w.gwiazdy.concat(w.tlo).map(kol).join('')}</g>`;
}

fs.mkdirSync(OUT, { recursive: true });
for (const g of G)
  fs.writeFileSync(path.join(OUT, `segment-${g.n}.svg`),
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 37 40" width="37mm" height="40mm">${segment(g)}</svg>\n`);

fs.writeFileSync(path.join(__dirname, '..', 'cad', 'segmenty_wzor.json'), JSON.stringify({ szer: SZER, segmenty: G.map(wzor) }).replace(/\{"n"/g, '\n{"n"') + '\n');

// arkusz dla mistrza gry: segment, nazwa, znak planety (to widzi Astronom w AR), cyfra
const znak = k => { const s = fs.readFileSync(path.join(PLANETY, k + '.svg'), 'utf8'); return s.slice(s.indexOf('<g'), s.lastIndexOf('</svg>')); };
const FIB = [1, 2, 3, 5, 8];
let a = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 900" width="780" height="900" font-family="Georgia, serif">
<rect width="780" height="900" fill="#120f0b"/>
<text x="390" y="42" text-anchor="middle" font-size="26" fill="#c9a24a">Segmenty wieży — gwiazdozbiory i planety Astronoma</text>
<text x="390" y="68" text-anchor="middle" font-size="14" fill="#8f8270">gwiazdozbiór widzą wszyscy · znak planety tylko Astronom (AR) · obramowane = Fibonacci</text>\n`;
G.forEach((g, i) => {
  const x = 24 + (i % 3) * 250, y = 92 + Math.floor(i / 3) * 268, fib = FIB.includes(g.n);
  a += `<rect x="${x}" y="${y}" width="234" height="252" rx="14" fill="#1b1611" stroke="${fib ? '#7ff8e4' : '#3a3026'}" stroke-width="${fib ? 3 : 1.5}"/>`;
  a += `<g transform="translate(${x + 14} ${y + 14}) scale(4.4)">${segment(g)}</g>`;
  a += `<g transform="translate(${x + 180} ${y + 22}) scale(0.42)">${znak(g.planeta)}</g>`;
  a += `<text x="${x + 201}" y="${y + 92}" text-anchor="middle" font-size="26" fill="${fib ? '#7ff8e4' : '#c9a24a'}">${g.n}</text>`;
  a += `<text x="${x + 14}" y="${y + 214}" font-size="19" fill="#e8e4dc">${g.nazwa}</text>`;
  a += `<text x="${x + 14}" y="${y + 238}" font-size="14" fill="#8f8270">${g.planeta[0].toUpperCase() + g.planeta.slice(1)} · segment ${g.n}</text>\n`;
});
a += '</svg>\n';
fs.writeFileSync(path.join(OUT, 'arkusz.svg'), a);
console.log('zapisano', G.length, 'segmentów + arkusz.svg w', OUT);
