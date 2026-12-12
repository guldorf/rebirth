// REBIRTH — układ trybów pod pleksą schowka z trybami.
// Decyzje autora 2026-12-09: tryby na całej powierzchni pod pleksą, zegar AR naklejony na pleksę;
// wersja 2 (ten sam dzień): **12 kół, duże, każde trochę inne (jak mechanizm sejfu w pierwszej zagadce), przeważnie
// miedziane, rozsiane po całej powierzchni, zegar ma zasłaniać jak najmniej kół**.
// Widok z przodu, przez pleksę: u = wzdłuż zawiasu (0…300 mm), t = w dół skosu pleksy (0 = górna krawędź przy ściance 6,
// 177 = dolna przy blacie 1). Przekrój (ZAGADKI, „Ścianki 5 i 6”): głębokość pod pleksą rośnie od 0 przy górnej krawędzi
// do ok. 41 mm nad zawiasem 5|6 (t ≈ 95) i maleje do 0 przy dolnej — przy krawędziach pasy za płytkie na koła (ramka).
// Koła: moduł 3 (od 2026-12-12, wcześniej 1,5 i 2,5); poziom 1 tuż pod pleksą (2–6 mm), poziom 2 głębiej (6,5–10,5 mm), płyta z osiami 11–14 mm,
// silnik 28BYJ-48 za płytą w najgłębszym miejscu. Wszystkie 12 kół na poziomie 1 — każde widoczne w całości i każde z inną liczbą zębów.
// Każde nowe koło zazębia się z dokładnie jednym już ustawionym (drzewo — nic się nie blokuje).
// Generator próbuje wielu ułożeń (ziarno, miejsce silnika, miejsce zegara) i wybiera to, w którym koła najlepiej pokrywają
// pleksę, są w każdej części pleksy, a zegar zasłania najmniej kół (zegar może zachodzić na pas ramki — tam i tak nie ma kół).
// Wynik: docs/szkic-tryby.svg (rysunek) + cad/tryby_uklad.json (środki, liczby zębów, wzór — do modelu kół).
// Uruchom: node rekwizyty/generuj_tryby.js
const fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '..');

const W = 300, H = 177, M = 3, LUZ = 0.15, BOK = 3, N_KOL = 12;   // moduł 3 (autor 2026-12-12: jeszcze większe zęby; było 1,5, potem 2,5)
const ZEGAR_R = 48;                                     // tarcza zegara AR: naklejka Ø96
const glebokosc = t => Math.max(0, Math.min((t - 12) / 2.01, (78.7 - 0.461 * t) / 0.887));
const DNO = { 1: 7.0, 2: 11.5 };
function tZakres(lv) { let a = 0, b = H; while (glebokosc(a) < DNO[lv]) a += 0.5; while (glebokosc(b) < DNO[lv]) b -= 0.5; return [a, b]; }
const TZ = { 1: tZakres(1), 2: tZakres(2) };
const R = z => M * z / 2, RO = z => R(z) + M;
const DUZE = [20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 21, 22];   // koła Ø 33–66 mm (podziałowe, moduł 3), każde inna liczba zębów, min. 11 (mniej = podcięte zęby)
const MALE = [14, 16, 18, 20];                          // zębniki kół podwójnych

function uloz(ziarno, silU, silT) {
  let s = ziarno >>> 0; const los = () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
  const K = [{ u: silU, t: silT, z1: DUZE[Math.floor(los() * 4)], z2: null, ojciec: -1, lvZ: 1, obr: 1, gl: 0 }];
  const zP = (k, lv) => lv === 1 ? k.z1 : k.z2;
  function pasuje(n, ojc, lvZ) {
    for (const lv of [1, 2]) {
      const z = zP(n, lv); if (!z) continue;
      const ro = RO(z);
      if (n.u - ro < BOK || n.u + ro > W - BOK || n.t - ro < TZ[lv][0] || n.t + ro > TZ[lv][1]) return false;
      for (let i = 0; i < K.length; i++) {
        const k = K[i], d = Math.hypot(n.u - k.u, n.t - k.t), zk = zP(k, lv);
        if (zk && !(i === ojc && lv === lvZ) && d < ro + RO(zk) + 1.5) return false;
        if (lv === 2 && !k.z2 && d < ro + 3) return false;           // oś koła z poziomu 1 przechodzi przez poziom 2
      }
    }
    if (!n.z2) for (const k of K) if (k.z2 && Math.hypot(n.u - k.u, n.t - k.t) < RO(k.z2) + 3) return false;
    return true;
  }
  // ciasne pakowanie: każde nowe koło (losowe z 3 największych wolnych) stawiamy tam, gdzie najściślej przylega
  // do innych kół i brzegów (sprawdzamy każde koło-ojca i 72 kąty), z odrobiną losowości dla różnych ułożeń
  const luzOd = n => { let m = Math.min(n.u - RO(n.z1) - BOK, W - BOK - n.u - RO(n.z1), n.t - RO(n.z1) - TZ[1][0], TZ[1][1] - n.t - RO(n.z1));
    for (let j = 0; j < K.length; j++) if (j !== n.ojciec) m = Math.min(m, Math.hypot(n.u - K[j].u, n.t - K[j].t) - RO(n.z1) - RO(K[j].z1));
    return m; };
  while (K.length < N_KOL) {
    const wolne = DUZE.filter(x => !K.some(q => q.z1 === x));
    let postaw = null;
    for (const z of wolne.slice(0, 3).sort(() => los() - 0.5).concat(wolne.slice(3))) {
      let best = null;
      K.forEach((k, i) => {
        const obr = k.obr * k.z1 / z; if (obr > 2 || obr < 0.25) return;
        const d = R(k.z1) + R(z) + LUZ;
        for (let s = 0; s < 72; s++) { const a = s * Math.PI / 36;
          const n = { u: k.u + d * Math.cos(a), t: k.t + d * Math.sin(a), z1: z, z2: null, ojciec: i, lvZ: 1, obr, gl: k.gl + 1 };
          if (!pasuje(n, i, 1)) continue;
          const ocena = luzOd(n) + 6 * los();
          if (!best || ocena < best.ocena) best = { n, ocena };
        }
      });
      if (best) { postaw = best.n; break; }
    }
    if (!postaw) break;
    K.push(postaw);
  }
  return K;
}

// ocena: pokrycie pleksy (pas, w którym mogą być koła, poza zegarem), ile kół zasłania zegar, czy koła są w każdej części
const PROBKI = []; for (let u = 2; u < W; u += 5) for (let t = TZ[1][0] + 2; t < TZ[1][1]; t += 5) PROBKI.push([u, t]);
const duze = k => RO(Math.max(k.z1 || 0, k.z2 || 0));
let naj = null;
for (let ziarno = 1; ziarno <= 500; ziarno++) {
  const silU = 40 + (ziarno * 37) % 220, silT = 86 + (ziarno * 13) % 18;
  const K = uloz(ziarno * 7919, silU, silT);
  if (K.length < N_KOL) continue;
  const kola = K.map(k => ({ u: k.u, t: k.t, r: duze(k) }));
  const kolumny = new Set(kola.map(c => Math.min(5, Math.floor(c.u / 50)))).size;
  if (kolumny < 6) continue;
  const pokryte = PROBKI.map(([u, t]) => kola.some(c => Math.hypot(u - c.u, t - c.t) < c.r));
  for (let zu = ZEGAR_R; zu <= W - ZEGAR_R; zu += 6) for (let zt = ZEGAR_R; zt <= H - ZEGAR_R; zt += 6) {
    let pokr = 0, wolne = 0;
    PROBKI.forEach(([u, t], j) => { if (Math.hypot(u - zu, t - zt) >= ZEGAR_R) { wolne++; if (pokryte[j]) pokr++; } });
    // zasłonięte: koło, które chowa się pod zegarem na więcej niż 30% promienia
    const zasl = kola.filter(c => Math.hypot(c.u - zu, c.t - zt) < ZEGAR_R + 0.7 * c.r).length;
    const dotk = kola.filter(c => Math.hypot(c.u - zu, c.t - zt) < ZEGAR_R + c.r).length;
    const wynik = pokr / wolne - 0.15 * zasl - 0.02 * dotk;
    if (!naj || wynik > naj.wynik) naj = { wynik, K, ZEGAR: { u: zu, t: zt, r: ZEGAR_R }, pokr: pokr / wolne, zasl, dotk, ziarno };
  }
}
const { K, ZEGAR } = naj;
const SILNIK = { u: K[0].u, t: K[0].t };
const podw = K.filter(k => k.z1 && k.z2).length, maxObr = Math.max(...K.map(k => k.obr)), maxGl = Math.max(...K.map(k => k.gl));
const opor = K.reduce((s, k) => s + 0.3 * k.obr / Math.pow(0.9, k.gl), 0);
const fi = K.map(k => 2 * duze(k));
console.log(`kół: ${K.length} (podwójnych ${podw}), pokrycie pleksy poza zegarem ${(100 * naj.pokr).toFixed(0)}%, zegar zasłania ${naj.zasl} kół, dotyka ${naj.dotk} (ziarno ${naj.ziarno})`);
console.log(`koła Ø ${fi.map(x => x.toFixed(0)).join(', ')} mm; najszybsze ${maxObr.toFixed(2)}× silnik, do ${maxGl} zazębień, opór ok. ${opor.toFixed(1)} mN·m`);
console.log(`silnik u ${SILNIK.u.toFixed(0)} t ${SILNIK.t.toFixed(0)}; zegar u ${ZEGAR.u} t ${ZEGAR.t}`);

/* ---------- rysunek: każde koło inny wzór (typy jak w sejfie), przeważnie miedź ---------- */
const S = 2, X0 = 40, Y0 = 70;
const MAT = {
  miedz: { f: '#b8693a', d: '#4a2412', l: '#e8a070' }, miedz2: { f: '#a55a2e', d: '#3e1d0d', l: '#d98a5a' },
  mosiadz: { f: '#c9a24a', d: '#4a3818', l: '#f2d98a' }, braz: { f: '#8c6a3a', d: '#3a2c14', l: '#c9a46a' },
  srebro: { f: '#c9ccd0', d: '#4a4c50', l: '#f2f4f6' },
};
const KOL_MAT = ['miedz', 'miedz2', 'mosiadz', 'miedz', 'braz', 'miedz2', 'miedz', 'mosiadz', 'miedz2', 'miedz', 'braz', 'miedz'];
const CIEMNO = '#16110c';
const P = (r, a) => [(r * Math.sin(a)).toFixed(1), (-r * Math.cos(a)).toFixed(1)];
function zeby(z, r) {
  const ro = S * (r + M), rr = S * (r - 1.25 * M); let p = '';
  for (let i = 0; i < z; i++) { const a = k => (i + k) / z * 2 * Math.PI;
    p += (i ? 'L' : 'M') + P(rr, a(0)) + 'L' + P(ro, a(0.18)) + 'L' + P(ro, a(0.42)) + 'L' + P(rr, a(0.6)); }
  return p + 'Z';
}
function wzor(typ, wariant, r, m) {                     // ażur (r w mm); typy jak w sejfie, wariant zmienia liczbę okien/szprych
  const R1 = S * (r - 1.25 * M) * 0.84, Rh = S * Math.max(5, r * 0.22);
  let h = '';
  if (typ === 0) {                                      // okrągłe okna + obręcz
    const n = 5 + wariant, rc = (R1 + Rh) / 2, ro = Math.min((R1 - Rh) * 0.4, rc * Math.sin(Math.PI / n) - S * 1.2);   // okna się nie stykają (jak w cad/tryby.py)
    h += `<circle r="${R1.toFixed(1)}" fill="none" stroke="${m.l}" stroke-width="1" opacity=".6"/>`;
    for (let s = 0; s < n; s++) { const [x, y] = P(rc, (s + 0.5) * 2 * Math.PI / n); h += `<circle cx="${x}" cy="${y}" r="${ro.toFixed(1)}" fill="${CIEMNO}" stroke="${m.d}"/>`; }
  } else if (typ === 1) {                               // łukowe szprychy
    const n = 5 + wariant;
    for (let s = 0; s < n; s++) {
      const a0 = s * 2 * Math.PI / n, a1 = a0 + 2 * Math.PI / n * 0.62;
      const [x0, y0] = P(R1, a0), [x1, y1] = P(R1, a1), [x2, y2] = P(Rh * 1.15, a1 + 0.5), [x3, y3] = P(Rh * 1.15, a0 + 0.5);
      h += `<path d="M${x0},${y0} A${R1.toFixed(1)},${R1.toFixed(1)} 0 0 1 ${x1},${y1} Q${P((R1 + Rh) / 2, a1 + 0.1).join(',')} ${x2},${y2} A${(Rh * 1.15).toFixed(1)},${(Rh * 1.15).toFixed(1)} 0 0 0 ${x3},${y3} Q${P((R1 + Rh) / 2, a0 + 0.1).join(',')} ${x0},${y0}Z" fill="${CIEMNO}" stroke="${m.d}" stroke-width=".8"/>`;
    }
  } else if (typ === 2) {                               // gwiazda wycięta w tarczy
    const n = 5 + wariant; let st = '';
    for (let s = 0; s < 2 * n; s++) { const [x, y] = P(s % 2 ? R1 * 0.42 : R1 * 0.95, s * Math.PI / n); st += (s ? 'L' : 'M') + x + ',' + y; }
    h += `<path d="${st}Z" fill="${CIEMNO}" stroke="${m.d}"/><circle r="${(R1 * 1.02).toFixed(1)}" fill="none" stroke="${m.d}" stroke-width="1.4" stroke-dasharray="2 3"/>`;
  } else if (typ === 3) {                               // korona: pierścień otworów + kwiat
    const n = 10 + 2 * wariant;
    for (let s = 0; s < n; s++) { const [x, y] = P(R1 * 0.86, s * 2 * Math.PI / n); h += `<circle cx="${x}" cy="${y}" r="${(R1 * 0.09).toFixed(1)}" fill="${CIEMNO}"/>`; }
    for (let s = 0; s < 6; s++) { const a = s * Math.PI / 3, [x, y] = P(R1 * 0.48, a); h += `<ellipse cx="${x}" cy="${y}" rx="${(R1 * 0.11).toFixed(1)}" ry="${(R1 * 0.22).toFixed(1)}" transform="rotate(${s * 60} ${x} ${y})" fill="${CIEMNO}" stroke="${m.d}" stroke-width=".6"/>`; }
  } else if (typ === 4) {                               // wewnętrzny wieniec zębaty (ozdobny)
    const ri = R1 * 0.86, n = 18 + 4 * wariant; let p = '';
    for (let i = 0; i < n; i++) { const a = k => (i + k) / n * 2 * Math.PI; p += (i ? 'L' : 'M') + P(ri, a(0)) + 'L' + P(ri - 7, a(0.2)) + 'L' + P(ri - 7, a(0.45)) + 'L' + P(ri, a(0.65)); }
    h += `<circle r="${ri.toFixed(1)}" fill="${CIEMNO}"/><path d="${p}Z" fill="${m.f}" stroke="${m.d}" stroke-width=".6"/><circle r="${(ri * 0.45).toFixed(1)}" fill="${m.f}" stroke="${m.d}"/>`;
  } else {                                              // proste szprychy
    const n = 3 + wariant, w = 2 * Math.PI / n;
    for (let s = 0; s < n; s++) { const a0 = s * w + 0.16, a1 = (s + 1) * w - 0.16, [x0, y0] = P(R1, a0), [x1, y1] = P(R1, a1), [x2, y2] = P(Rh * 1.3, a1 - 0.1), [x3, y3] = P(Rh * 1.3, a0 + 0.1);
      h += `<path d="M${x0},${y0} A${R1.toFixed(1)},${R1.toFixed(1)} 0 0 1 ${x1},${y1} L${x2},${y2} A${(Rh * 1.3).toFixed(1)},${(Rh * 1.3).toFixed(1)} 0 0 0 ${x3},${y3}Z" fill="${CIEMNO}" stroke="${m.d}" stroke-width=".8"/>`; }
  }
  for (let s = 0; s < 8; s++) { const [x, y] = P(Rh * 0.72, s * Math.PI / 4); h += `<circle cx="${x}" cy="${y}" r="1.6" fill="${m.d}"/>`; }   // nity na piaście
  return h + `<circle r="${(Rh * 0.32).toFixed(1)}" fill="#2a2a2a" stroke="#888" stroke-width=".6"/>`;
}
const SW = 2 * X0 + S * W, SH = Y0 + S * H + 96;
const X = u => (X0 + S * u).toFixed(1), Y = t => (Y0 + S * t).toFixed(1);
const zaslTxt = naj.zasl === 0 ? 'tylko brzegi kół' : naj.zasl + ' ' + (naj.zasl === 1 ? 'koło' : 'koła');
let svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${SW} ${SH}" width="${SW}" height="${SH}" font-family="Segoe UI, Arial, sans-serif">
<defs><pattern id="kr" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="8" stroke="#6b5a44" stroke-width="2"/></pattern></defs>
<rect width="${SW}" height="${SH}" fill="#fff"/>
<text x="${SW / 2}" y="28" font-size="20" font-weight="bold" text-anchor="middle" fill="#222">Schowek z trybami — widok przez pleksę (${W} × ${H} mm)</text>
<text x="${SW / 2}" y="50" font-size="13" text-anchor="middle" fill="#666">${K.length} kół, każde z innym wzorem · zegar AR naklejony na pleksę zasłania ${zaslTxt}</text>
<rect x="${X(0)}" y="${Y(0)}" width="${S * W}" height="${S * H}" fill="#1b1611"/>\n`;
const typy = [0, 1, 2, 3, 4, 5, 1, 0, 3, 2, 5, 4], warianty = [0, 1, 0, 1, 0, 1, 2, 2, 2, 2, 2, 2];
const rysuj = (k, i, z, zebnik) => {
  const m = zebnik ? MAT.srebro : MAT[KOL_MAT[i % KOL_MAT.length]];
  let h = `<g transform="translate(${X(k.u)} ${Y(k.t)})"><path d="${zeby(z, R(z))}" fill="${m.f}" stroke="${m.d}" stroke-width="1"/>`;
  h += zebnik ? `<circle r="${(S * R(z) * 0.45).toFixed(1)}" fill="none" stroke="${m.d}" stroke-width=".8"/><circle r="3" fill="#2a2a2a"/>` : wzor(typy[i % 12], warianty[i % 12], R(z), m);
  return h + '</g>\n';
};
K.forEach((k, i) => { if (k.z2) svg += rysuj(k, i, k.z2, !!k.z1 && k.z2 < k.z1); });
K.forEach((k, i) => { if (k.z1) svg += rysuj(k, i, k.z1, !!k.z2 && k.z1 < k.z2); });
const pas = (t0, t1) => `<rect x="${X(0)}" y="${Y(t0)}" width="${S * W}" height="${S * (t1 - t0)}" fill="#3a3026"/><rect x="${X(0)}" y="${Y(t0)}" width="${S * W}" height="${S * (t1 - t0)}" fill="url(#kr)"/>`;
svg += pas(0, TZ[1][0]) + pas(TZ[1][1], H) + '\n';
svg += `<rect x="${X(SILNIK.u - 21)}" y="${Y(SILNIK.t - 3.5)}" width="${S * 42}" height="${S * 7}" fill="none" stroke="#e8e8e8" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="${X(SILNIK.u)}" cy="${Y(SILNIK.t)}" r="${S * 14}" fill="none" stroke="#e8e8e8" stroke-width="1.2" stroke-dasharray="5 4"/>\n`;
{ const cx = X0 + S * ZEGAR.u, cy = Y0 + S * ZEGAR.t, r = S * ZEGAR.r;
  svg += `<circle cx="${cx}" cy="${cy}" r="${r}" fill="#efe3c4" stroke="#4a3818" stroke-width="3"/><circle cx="${cx}" cy="${cy}" r="${r - 8}" fill="none" stroke="#b8913f" stroke-width="1.5"/>`;
  const RZ = ['XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI'];
  for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6;
    svg += `<line x1="${(cx + (r - 8) * Math.sin(a)).toFixed(1)}" y1="${(cy - (r - 8) * Math.cos(a)).toFixed(1)}" x2="${(cx + (r - 18) * Math.sin(a)).toFixed(1)}" y2="${(cy - (r - 18) * Math.cos(a)).toFixed(1)}" stroke="#3a2c14" stroke-width="${i % 3 ? 2 : 4}"/>`;
    svg += `<text x="${(cx + (r - 32) * Math.sin(a)).toFixed(1)}" y="${(cy - (r - 32) * Math.cos(a)).toFixed(1)}" font-family="Georgia, serif" font-size="12" text-anchor="middle" dominant-baseline="central" fill="#3a2c14">${RZ[i]}</text>`; }
  svg += `<circle cx="${cx}" cy="${cy}" r="5" fill="#4a3818"/>\n`; }
svg += `<rect x="${X(0)}" y="${Y(0)}" width="${S * W}" height="${S * H}" fill="none" stroke="#2f8fd8" stroke-width="4"/>\n`;
const yL = Y0 + S * H + 26;
svg += `<text x="${X(0)}" y="${Y0 - 8}" font-size="12" fill="#555">góra pleksy — ścianka 6</text><text x="${X(W)}" y="${Y0 + S * H + 14}" font-size="12" text-anchor="end" fill="#555">dół pleksy — blat 1</text>
<rect x="${X0}" y="${yL}" width="16" height="12" fill="${MAT.miedz.f}" stroke="${MAT.miedz.d}"/><text x="${X0 + 22}" y="${yL + 10}" font-size="12" fill="#333">duże koła (miedź, mosiądz, brąz)</text>
<rect x="${X0 + 260}" y="${yL}" width="16" height="12" fill="url(#kr)" stroke="#6b5a44"/><text x="${X0 + 282}" y="${yL + 10}" font-size="12" fill="#333">ramka (za płytko)</text>
<text x="${X0}" y="${yL + 34}" font-size="12" fill="#333">moduł 1,5 · koła Ø ${Math.min(...fi).toFixed(0)}–${Math.max(...fi).toFixed(0)} mm · najszybsze ${maxObr.toFixed(1)}× silnik · opór ok. ${opor.toFixed(0)} mN·m (silnik ok. 30) · przerywane = silnik za płytą</text>
</svg>\n`;
fs.writeFileSync(path.join(ROOT, 'docs', 'szkic-tryby.svg'), svg);
fs.writeFileSync(path.join(ROOT, 'cad', 'tryby_uklad.json'), JSON.stringify({ modul: M, pleksa: [W, H], zegar: ZEGAR, silnik: SILNIK,
  kola: K.map((k, i) => ({ nr: i, u: +k.u.toFixed(2), t: +k.t.toFixed(2), z1: k.z1, z2: k.z2, ojciec: k.ojciec, obroty: +k.obr.toFixed(3), wzor: typy[i % 12], wariant: warianty[i % 12] })) }, null, 1) + '\n');
console.log('zapisano docs/szkic-tryby.svg i cad/tryby_uklad.json');
