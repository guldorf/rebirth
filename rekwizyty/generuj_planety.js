// REBIRTH — znaki 9 planet do AR Astronoma na tabliczkach wieży (decyzja autora 2026-12-08: cyfra = miejsce od Słońca).
// Własne rysunki liniowe (pole 100 × 100, jedna grubość kreski), w stylu klasycznych znaków astronomicznych:
// Merkury ☿ 1, Wenus ♀ 2, Ziemia ⊕ 3, Mars ♂ 4, Jowisz ♃ 5, Saturn ♄ 6, Uran ⛢ 7, Neptun ♆ 8, Pluton ♇ (monogram PL) 9.
// Fibonacci 1 · 2 · 3 · 5 · 8 = Merkury, Wenus, Ziemia, Jowisz, Neptun.
// Wynik: docs/ar/planety/<klucz>.svg (sam znak, przezroczyste tło) + docs/ar/planety/arkusz.svg (podgląd z nazwami i cyframi).
// Uruchom: node rekwizyty/generuj_planety.js
const fs = require('fs'), path = require('path');
const OUT = path.join(__dirname, '..', 'docs', 'ar', 'planety');
const KOL = '#f2cf73', W = 7;

const P = [
  { k: 'merkury', n: 'Merkury', c: 1, d: `<circle cx="50" cy="47" r="14"/><path d="M37 15 A13 13 0 0 0 63 15"/><path d="M50 61 V90 M38 77 H62"/>` },
  { k: 'wenus',   n: 'Wenus',   c: 2, d: `<circle cx="50" cy="35" r="20"/><path d="M50 55 V90 M35 74 H65"/>` },
  { k: 'ziemia',  n: 'Ziemia',  c: 3, d: `<circle cx="50" cy="50" r="32"/><path d="M18 50 H82 M50 18 V82"/>` },
  { k: 'mars',    n: 'Mars',    c: 4, d: `<circle cx="41" cy="59" r="22"/><path d="M57 43 L81 19 M61 19 H81 V39"/>` },
  { k: 'jowisz',  n: 'Jowisz',  c: 5, d: `<path d="M20 30 C20 12 46 10 46 28 C46 44 30 54 20 64 H80"/><path d="M64 18 V88"/>` },
  { k: 'saturn',  n: 'Saturn',  c: 6, d: `<path d="M38 12 V66 M26 24 H50"/><path d="M38 52 C40 36 70 36 68 54 C66 68 54 74 60 90"/>` },
  { k: 'uran',    n: 'Uran',    c: 7, d: `<circle cx="50" cy="66" r="18"/><circle cx="50" cy="66" r="3.5" fill="${KOL}" stroke="none"/><path d="M50 48 V12 M38 24 L50 12 L62 24"/>` },
  { k: 'neptun',  n: 'Neptun',  c: 8, d: `<path d="M22 14 C22 52 78 52 78 14"/><path d="M50 12 V90 M36 74 H64"/><path d="M15 22 L22 12 L29 22 M43 22 L50 12 L57 22 M71 22 L78 12 L85 22"/>` },
  { k: 'pluton',  n: 'Pluton',  c: 9, d: `<path d="M32 12 V88 H68"/><path d="M32 12 H52 C72 12 72 48 52 48 H32"/>` },
];

const g = (d, kol = KOL) => `<g fill="none" stroke="${kol}" stroke-width="${W}" stroke-linecap="round" stroke-linejoin="round">${d}</g>`;
fs.mkdirSync(OUT, { recursive: true });
for (const p of P)
  fs.writeFileSync(path.join(OUT, p.k + '.svg'), `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="400" height="400">${g(p.d)}</svg>\n`);

// arkusz podglądu: 3 × 3, nazwa + cyfra (miejsce od Słońca); obramowane = hasło Fibonacciego
const FIB = [1, 2, 3, 5, 8];
let s = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 760" width="660" height="760" font-family="Georgia, serif">
<rect width="660" height="760" fill="#120f0b"/>
<text x="330" y="44" text-anchor="middle" font-size="26" fill="#c9a24a">Tabliczki wieży — znaki planet (AR Astronoma)</text>
<text x="330" y="72" text-anchor="middle" font-size="15" fill="#8f8270">cyfra = miejsce od Słońca · obramowane = Fibonacci 1 · 2 · 3 · 5 · 8</text>\n`;
P.forEach((p, i) => {
  const x = 30 + (i % 3) * 210, y = 100 + Math.floor(i / 3) * 215;
  const fib = FIB.includes(p.c);
  s += `<rect x="${x}" y="${y}" width="190" height="200" rx="14" fill="#1b1611" stroke="${fib ? '#7ff8e4' : '#3a3026'}" stroke-width="${fib ? 3 : 1.5}"/>`;
  s += `<g transform="translate(${x + 45} ${y + 18})">${g(p.d)}</g>`;
  s += `<text x="${x + 95}" y="${y + 150}" text-anchor="middle" font-size="20" fill="#e8e4dc">${p.n}</text>`;
  s += `<text x="${x + 95}" y="${y + 184}" text-anchor="middle" font-size="26" fill="${fib ? '#7ff8e4' : '#c9a24a'}">${p.c}</text>\n`;
});
s += '</svg>\n';
fs.writeFileSync(path.join(OUT, 'arkusz.svg'), s);
console.log('zapisano', P.length, 'znaków + arkusz.svg w', OUT);
