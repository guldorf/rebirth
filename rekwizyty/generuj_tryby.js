// REBIRTH — układ trybów pod pleksą schowka z trybami (decyzja autora 2026-12-09: tryby na całej powierzchni pod pleksą,
// zegar AR naklejony na pleksę zasłania część kół).
// Widok z przodu, przez pleksę: u = wzdłuż zawiasu (0…300 mm), t = w dół skosu pleksy (0 = górna krawędź przy ściance 6,
// 177 = dolna przy blacie 1). Przekrój (ZAGADKI, „Ścianki 5 i 6”): ścianki 100 × 6, ścianka 6 pod 55°, pleksa ok. 28°;
// głębokość pod pleksą rośnie od 0 przy górnej krawędzi do ok. 41 mm nad zawiasem 5|6 (t ≈ 95) i maleje do 0 przy dolnej.
// Koła: moduł 1,5, poziom 1 tuż pod pleksą (2–6 mm), poziom 2 głębiej (6,5–10,5 mm), płyta z osiami 11–14 mm,
// silnik 28BYJ-48 za płytą w najgłębszym miejscu (t ≈ 81–109). Koła podwójne = poziom 1 + poziom 2 na jednej osi.
// Każde nowe koło zazębia się z dokładnie jednym już ustawionym (drzewo — nic się nie blokuje), z innymi ma odstęp.
// Wynik: docs/szkic-tryby.svg (rysunek) + cad/tryby_uklad.json (środki, liczby zębów — do modelu kół).
// Uruchom: node rekwizyty/generuj_tryby.js
const fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '..');

const W = 300, H = 177, M = 1.5, LUZ = 0.15;          // pleksa, moduł, luz międzyzębny (na odległość osi)
const BOK = 3;                                         // ścianka pudła z boku
// głębokość pod pleksą w punkcie t (mm): ogranicza ją ścianka 6 (góra) i dno pudła na ściance 5 (dół)
const glebokosc = t => Math.max(0, Math.min((t - 12) / 2.01, (78.7 - 0.461 * t) / 0.887));
const DNO = { 1: 7.0, 2: 11.5 };                       // potrzebna głębokość: spód koła + 1 mm
function tZakres(lv) {                                  // gdzie koło danego poziomu ma dość głębokości
  let a = 0, b = H; while (glebokosc(a) < DNO[lv]) a += 0.5; while (glebokosc(b) < DNO[lv]) b -= 0.5; return [a, b];
}
const TZ = { 1: tZakres(1), 2: tZakres(2) };
const ZEGAR = { u: 200, t: 98, r: 48 };                 // tarcza zegara AR (naklejka Ø96 na pleksie)
const SILNIK = { u: 150, t: 95 };                       // oś silnika = oś koła napędowego

let ziarno = 20261209; const los = () => ((ziarno = (ziarno * 1664525 + 1013904223) >>> 0) / 4294967296);
const R = z => M * z / 2, RO = z => R(z) + M;           // promień podziałowy, zewnętrzny
const DUZE = [64, 56, 48, 40, 36, 30, 24], MALE = [12, 14, 16, 18, 20];

// koło: { u, t, z1 (poziom 1) | null, z2 (poziom 2) | null, ojciec, poziom zazębienia, obr (prędkość względem silnika), gl (ile zazębień od silnika) }
const K = [{ u: SILNIK.u, t: SILNIK.t, z1: 40, z2: 16, ojciec: -1, obr: 1, gl: 0 }];
const zP = (k, lv) => lv === 1 ? k.z1 : k.z2;

function pasuje(n, ojc, lvZ) {
  for (const lv of [1, 2]) {
    const z = zP(n, lv); if (!z) continue;
    const ro = RO(z);
    if (n.u - ro < BOK || n.u + ro > W - BOK || n.t - ro < TZ[lv][0] || n.t + ro > TZ[lv][1]) return false;
    for (let i = 0; i < K.length; i++) {
      const k = K[i], d = Math.hypot(n.u - k.u, n.t - k.t), zk = zP(k, lv);
      if (zk) {
        if (i === ojc && lv === lvZ) continue;                       // zazębienie z ojcem
        if (d < ro + RO(zk) + 1.2) return false;                     // inne koło tego poziomu za blisko
      }
      // oś koła tylko z poziomu 1 przechodzi przez poziom 2 — nie może trafić w cudze koło poziomu 2 (i odwrotnie)
      if (lv === 2 && !k.z2 && d < ro + 3) return false;
    }
  }
  if (!n.z2) for (const k of K) if (k.z2 && Math.hypot(n.u - k.u, n.t - k.t) < RO(k.z2) + 3) return false;
  // oś nie pod silnikiem (korpus Ø28 + uszy 42 × 7 za płytą — osie kończą się na płycie, ale płyta tam zajęta mocowaniem)
  if (Math.abs(n.u - SILNIK.u) < 22 && Math.abs(n.t - SILNIK.t) < 16 && n.ojciec !== -1) return false;
  return true;
}

// rozrost: z każdego koła po kolei próbujemy dołożyć sąsiadów (najpierw duże koła, potem małe)
// kilka przejść po wszystkich kołach, dopóki coś się jeszcze mieści
function rosnij() {
for (let przejscie = 0, ile = -1; przejscie < 6 && ile !== K.length; przejscie++) { ile = K.length;
const kolejka = K.map((_, i) => i);
while (kolejka.length && K.length < 80) {
  const i = kolejka.shift(), k = K[i];
  for (const lv of [1, 2]) {
    const zk = zP(k, lv); if (!zk) continue;
    const a0 = los() * 2 * Math.PI;
    for (let s = 0; s < 36; s++) {
      const a = a0 + s * Math.PI / 18;
      const lista = (lv === 2 ? DUZE.slice(2) : DUZE).concat(MALE);
      for (const z of lista) {
        const d = R(zk) + R(z) + LUZ, obr = k.obr * zk / z;
        if (obr > 1.2 || obr < 0.25) continue;                       // nie za szybko (siła silnika) i nie za wolno
        const n = { u: k.u + d * Math.cos(a), t: k.t + d * Math.sin(a), z1: null, z2: null, ojciec: i, lvZ: lv, obr, gl: k.gl + 1 };
        if (lv === 1) n.z1 = z; else n.z2 = z;
        // co trzecie koło podwójne: druga część na drugim poziomie
        // koło podwójne: od koła poziomu 2 zawsze próbujemy dołożyć widoczne koło poziomu 1 na tej samej osi,
        // od koła poziomu 1 — co drugi raz małe koło poziomu 2 (z niego rosną następne)
        const druga = lv === 2 ? [48, 40, 36, 30, 24, 20, 18, 16, 14, 12] : (los() < 0.5 ? [16, 14, 12] : []);
        let ok = false;
        for (const zz of druga) { if (lv === 1) n.z2 = zz; else n.z1 = zz; if (pasuje(n, i, lv)) { ok = true; break; } }
        if (!ok) { if (lv === 1) n.z2 = null; else n.z1 = null; ok = pasuje(n, i, lv); }
        if (ok) { K.push(n); kolejka.push(K.length - 1); break; }
      }
    }
  }
}
}
}
// koła podwójne: do pojedynczych kół poziomu 1 dokładamy na tej samej osi małe koło poziomu 2 (gdy się mieści),
// potem od tych małych kół rosną następne koła poziomu 2
function dopodwajaj() {
  for (let i = 1; i < K.length; i++) {
    const k = K[i]; if (!k.z1 || k.z2 || los() > 0.7) continue;
    const [x] = K.splice(i, 1);
    // sprawdzamy tylko nową część (poziom 2) — poziom 1 tego koła już stoi i zazębia się z ojcem i dziećmi
    for (const z of [20, 18, 16, 14, 12]) { if (pasuje({ u: x.u, t: x.t, z1: null, z2: z, ojciec: x.ojciec }, -2, 0)) { x.z2 = z; break; } }
    K.splice(i, 0, x);
  }
}
rosnij(); dopodwajaj(); rosnij();

// siła: każde koło ok. 0,3 mN·m tarcia na własnej osi (drukowane zęby, osie stalowe), sprawność zazębienia 0,9
const opor = K.reduce((s, k) => s + 0.3 * k.obr / Math.pow(0.9, k.gl), 0);
const podw = K.filter(k => k.z1 && k.z2).length, maxObr = Math.max(...K.map(k => k.obr)), maxGl = Math.max(...K.map(k => k.gl));
const zakryte = K.filter(k => Math.hypot(k.u - ZEGAR.u, k.t - ZEGAR.t) < ZEGAR.r).length;
console.log(`kół: ${K.length} (podwójnych ${podw}), najdłuższa droga od silnika: ${maxGl} zazębień, najszybsze koło ${maxObr.toFixed(2)}× obrotów silnika`);
console.log(`szacowany opór na silniku ok. ${opor.toFixed(1)} mN·m (28BYJ-48 przy 5 V, wolno: ok. 30 mN·m); oś pod zegarem: ${zakryte} kół`);
console.log(`poziom 1 możliwy dla t ${TZ[1][0]}…${TZ[1][1]}, poziom 2 dla t ${TZ[2][0]}…${TZ[2][1]} (reszta: za płytko — ramka na pleksie)`);

/* ---------- rysunek ---------- */
const S = 2, X0 = 40, Y0 = 70;                          // 2 px / mm
const X = u => (X0 + S * u).toFixed(1), Y = t => (Y0 + S * t).toFixed(1);
function kolo(k, z, lv, nr) {
  const r = R(z), ro = r + M, rr = r - 1.25 * M, cx = X0 + S * k.u, cy = Y0 + S * k.t;
  let d = '';
  for (let i = 0; i < z; i++) {
    const a = 2 * Math.PI * i / z, p = Math.PI / z;
    const pts = [[rr, a - p * 0.62], [ro, a - p * 0.32], [ro, a + p * 0.32], [rr, a + p * 0.62]];
    pts.forEach(([rad, b], j) => { d += (i === 0 && j === 0 ? 'M' : 'L') + (cx + S * rad * Math.cos(b)).toFixed(1) + ' ' + (cy + S * rad * Math.sin(b)).toFixed(1) + ' '; });
  }
  d += 'Z';
  const kol = lv === 1 ? ['#d9b24c', '#7a5a16'] : ['#c9ccd0', '#5d6166'];
  let s = `<path d="${d}" fill="${kol[0]}" stroke="${kol[1]}" stroke-width="0.8"/>`;
  // ażur: każde koło inny wzór (szprychy albo otwory), tylko gdy koło duże
  const rw = rr * 0.78;
  if (z >= 30) {
    const wz = nr % 3, n = 4 + (nr % 4);
    if (wz === 0) for (let i = 0; i < n; i++) { const a = 2 * Math.PI * (i + 0.5) / n, rc = (rw + r * 0.32) / 2;
      s += `<circle cx="${(cx + S * rc * Math.cos(a)).toFixed(1)}" cy="${(cy + S * rc * Math.sin(a)).toFixed(1)}" r="${(S * (rw - r * 0.32) * 0.42).toFixed(1)}" fill="#1b1611" stroke="${kol[1]}" stroke-width="0.6"/>`; }
    else { const w = wz === 1 ? 0.55 : 0.3;
      for (let i = 0; i < n; i++) { const a0 = 2 * Math.PI * i / n + w / 2, a1 = 2 * Math.PI * (i + 1) / n - w / 2, r0 = r * 0.34;
        s += `<path d="M${(cx + S * r0 * Math.cos(a0)).toFixed(1)} ${(cy + S * r0 * Math.sin(a0)).toFixed(1)} L${(cx + S * rw * Math.cos(a0)).toFixed(1)} ${(cy + S * rw * Math.sin(a0)).toFixed(1)} A${(S * rw).toFixed(1)} ${(S * rw).toFixed(1)} 0 0 1 ${(cx + S * rw * Math.cos(a1)).toFixed(1)} ${(cy + S * rw * Math.sin(a1)).toFixed(1)} L${(cx + S * r0 * Math.cos(a1)).toFixed(1)} ${(cy + S * r0 * Math.sin(a1)).toFixed(1)} A${(S * r0).toFixed(1)} ${(S * r0).toFixed(1)} 0 0 0 ${(cx + S * r0 * Math.cos(a0)).toFixed(1)} ${(cy + S * r0 * Math.sin(a0)).toFixed(1)} Z" fill="#1b1611" stroke="${kol[1]}" stroke-width="0.6"/>`; } }
  }
  return s;
}
const SW = 2 * X0 + S * W, SH = Y0 + S * H + 110;
let svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${SW} ${SH}" width="${SW}" height="${SH}" font-family="Segoe UI, Arial, sans-serif">
<rect width="${SW}" height="${SH}" fill="#fff"/>
<text x="${SW / 2}" y="28" font-size="20" font-weight="bold" text-anchor="middle" fill="#222">Schowek z trybami — widok przez pleksę (${W} × ${H} mm)</text>
<text x="${SW / 2}" y="50" font-size="13" text-anchor="middle" fill="#666">${K.length} kół (${podw} podwójnych) · zegar AR naklejony na pleksę zasłania część z nich</text>
<rect x="${X(0)}" y="${Y(0)}" width="${S * W}" height="${S * H}" fill="#1b1611"/>\n`;
K.forEach((k, i) => { if (k.z2) svg += kolo(k, k.z2, 2, i) + '\n'; });
K.forEach((k, i) => { if (k.z1) svg += kolo(k, k.z1, 1, i) + '\n'; });
K.forEach(k => { svg += `<circle cx="${X(k.u)}" cy="${Y(k.t)}" r="${(k.z1 && k.z1 < 24) || (!k.z1) ? 2.2 : 3.2}" fill="#2a2a2a" stroke="#888" stroke-width="0.5"/>`; });
// pasy za płytko na koła (ramka na pleksie)
const pas = (t0, t1) => `<rect x="${X(0)}" y="${Y(t0)}" width="${S * W}" height="${S * (t1 - t0)}" fill="#3a3026"/><rect x="${X(0)}" y="${Y(t0)}" width="${S * W}" height="${S * (t1 - t0)}" fill="url(#kr)"/>`;
svg = svg.replace('<rect width=', `<defs><pattern id="kr" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="8" stroke="#6b5a44" stroke-width="2"/></pattern></defs><rect width=`);
svg += pas(0, TZ[1][0]) + pas(TZ[1][1], H) + '\n';
// silnik za płytą (obrys)
svg += `<rect x="${X(SILNIK.u - 21)}" y="${Y(SILNIK.t - 3.5)}" width="${S * 42}" height="${S * 7}" fill="none" stroke="#e8e8e8" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="${X(SILNIK.u)}" cy="${Y(SILNIK.t)}" r="${S * 14}" fill="none" stroke="#e8e8e8" stroke-width="1.2" stroke-dasharray="5 4"/>\n`;
// zegar AR: matowa naklejka na pleksie (tarcza bez wskazówek)
{ const cx = X0 + S * ZEGAR.u, cy = Y0 + S * ZEGAR.t, r = S * ZEGAR.r;
  svg += `<circle cx="${cx}" cy="${cy}" r="${r}" fill="#efe3c4" stroke="#4a3818" stroke-width="3"/><circle cx="${cx}" cy="${cy}" r="${r - 8}" fill="none" stroke="#b8913f" stroke-width="1.5"/>`;
  const RZ = ['XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI'];
  for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6;
    svg += `<line x1="${(cx + (r - 8) * Math.sin(a)).toFixed(1)}" y1="${(cy - (r - 8) * Math.cos(a)).toFixed(1)}" x2="${(cx + (r - 18) * Math.sin(a)).toFixed(1)}" y2="${(cy - (r - 18) * Math.cos(a)).toFixed(1)}" stroke="#3a2c14" stroke-width="${i % 3 ? 2 : 4}"/>`;
    svg += `<text x="${(cx + (r - 32) * Math.sin(a)).toFixed(1)}" y="${(cy - (r - 32) * Math.cos(a)).toFixed(1)}" font-family="Georgia, serif" font-size="12" text-anchor="middle" dominant-baseline="central" fill="#3a2c14">${RZ[i]}</text>`; }
  svg += `<circle cx="${cx}" cy="${cy}" r="5" fill="#4a3818"/>\n`; }
svg += `<rect x="${X(0)}" y="${Y(0)}" width="${S * W}" height="${S * H}" fill="none" stroke="#2f8fd8" stroke-width="4"/>\n`;
// opisy
const yL = Y0 + S * H + 26;
svg += `<text x="${X(0)}" y="${Y0 - 8}" font-size="12" fill="#555">góra pleksy — ścianka 6</text><text x="${X(W)}" y="${Y0 + S * H + 14}" font-size="12" text-anchor="end" fill="#555">dół pleksy — blat 1</text>
<rect x="${X0}" y="${yL}" width="16" height="12" fill="#d9b24c" stroke="#7a5a16"/><text x="${X0 + 22}" y="${yL + 10}" font-size="12" fill="#333">poziom 1 (2–6 mm pod pleksą)</text>
<rect x="${X0 + 210}" y="${yL}" width="16" height="12" fill="#c9ccd0" stroke="#5d6166"/><text x="${X0 + 232}" y="${yL + 10}" font-size="12" fill="#333">poziom 2 (6,5–10,5 mm)</text>
<rect x="${X0 + 390}" y="${yL}" width="16" height="12" fill="url(#kr)" stroke="#6b5a44"/><text x="${X0 + 412}" y="${yL + 10}" font-size="12" fill="#333">za płytko na koła — ramka na pleksie</text>
<rect x="${X0}" y="${yL + 22}" width="16" height="12" fill="none" stroke="#999" stroke-dasharray="4 3"/><text x="${X0 + 22}" y="${yL + 32}" font-size="12" fill="#333">silnik 28BYJ-48 za płytą (napęd koła w środku)</text>
<text x="${X0}" y="${yL + 56}" font-size="12" fill="#333">moduł 1,5 · najszybsze koło ${maxObr.toFixed(1)}× silnik · do ${maxGl} zazębień od silnika · opór ok. ${opor.toFixed(0)} mN·m (silnik ok. 30)</text>
</svg>\n`;
fs.writeFileSync(path.join(ROOT, 'docs', 'szkic-tryby.svg'), svg);
fs.writeFileSync(path.join(ROOT, 'cad', 'tryby_uklad.json'), JSON.stringify({ modul: M, pleksa: [W, H], zegar: ZEGAR, silnik: SILNIK,
  kola: K.map((k, i) => ({ nr: i, u: +k.u.toFixed(2), t: +k.t.toFixed(2), z1: k.z1, z2: k.z2, ojciec: k.ojciec, obroty: +k.obr.toFixed(3) })) }, null, 1) + '\n');
console.log('zapisano docs/szkic-tryby.svg i cad/tryby_uklad.json');
