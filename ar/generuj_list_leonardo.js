// REBIRTH — przypalony list (krok 4, AR Odtwórcy) jako szkic wieży w stylu Leonarda da Vinci.
// Część drukowana (lewa): odręczny rysunek wieży BEZ końcówek — kreskowanie, linie konstrukcyjne, wymiary, notatki pisane lustrzanie.
// 2026-12-05 (decyzja autora): wieża DZIESIĘCIOKĄTNA (szerokość między ścianami Ø 123,2 = środkowy pierścień zamka, ściana 40 mm),
// na każdej z 10 ścian jedna tabliczka. Rysunek się zmienił → list_A4.pdf wydrukować na nowo i skompilować list.mind.
// 2026-12-06 (autor, jak w docs/model.html): 9 SEGMENTÓW (kawałki ściany na całą szerokość, bez okienek) + PASEK LED na całą wysokość
// na ścianie z prawej od przedniej (w modelu ściana 1 — rysunek jest odbiciem: ściana d na rysunku = ściana (10 − d) % 10 w modelu),
// korba po lewej (model: ściana 8), otwór ze złotym kołnierzem tuż pod dachem na tylnej ścianie (z przodu go nie widać).
// Część spalona (prawa) — widać ją tylko w AR: szczyt wieży z 5 ZŁOTYMI końcówkami na co drugiej ściance (klucz na przedniej), złączone w jeden pręt
// i zachęta, żeby się jej przypatrzyć (bez labiryntu i bez zdania o antenie — decyzja 2026-12-01).
// Wynik (docs/ar): list-pelny.png (całość, dla AR), list.png (do druku i znacznik AR, prawa część spalona), list.json
// (obrys spalenia + prostokąt kw = pręt, który w AR pulsuje), rekwizyty/list_A4.pdf do druku.
// Potem skompilować list.mind z list.png (MindAR Compiler w przeglądarce, 1 obraz) i zapisać w docs/ar.
// Uruchom: node ar/generuj_list_leonardo.js   (rysuje Edge w trybie bez okna)
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const W = 1200, H = 840, OUT = path.join(__dirname, '../docs/ar'), TMP = path.join(__dirname, '../docs/_tmp');
fs.mkdirSync(TMP, { recursive: true });
let seed = 1452;   // rok urodzenia Leonarda
const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647, R = (a, b) => a + (b - a) * rnd();
const f = v => v.toFixed(1);
const INK = '#3a2412', ZL = '#d9a521';

// kreska odręczna: kilka lekko przesuniętych pociągnięć zamiast jednej linii
function kreska(x1, y1, x2, y2, w = 1.6, op = 0.85, n = 2) {
  let s = '';
  for (let i = 0; i < n; i++) {
    const j = () => R(-1.4, 1.4), mx = (x1 + x2) / 2 + R(-2, 2), my = (y1 + y2) / 2 + R(-2, 2);
    s += `<path d="M${f(x1 + j())} ${f(y1 + j())} Q${f(mx)} ${f(my)} ${f(x2 + j())} ${f(y2 + j())}" stroke="${INK}" stroke-width="${f(w * R(0.7, 1.1))}" opacity="${(op * R(0.75, 1)).toFixed(2)}" fill="none" stroke-linecap="round"/>`;
  }
  return s;
}
const lam = (pts, w, op, zam = true) => pts.map((p, i) => i < pts.length - 1 || zam ? kreska(...p, ...pts[(i + 1) % pts.length], w, op) : '').join('');
// kreskowanie Leonarda (leworęczne: kreski „\”) wewnątrz wielokąta
let nClip = 0;
function kresk(poly, gest = 7, op = 0.45, kat = 1) {
  const id = 'c' + (nClip++), xs = poly.map(p => p[0]), ys = poly.map(p => p[1]);
  const x0 = Math.min(...xs) - 60, x1 = Math.max(...xs) + 60, y0 = Math.min(...ys), y1 = Math.max(...ys);
  let s = `<clipPath id="${id}"><polygon points="${poly.map(p => p.map(f).join(',')).join(' ')}"/></clipPath><g clip-path="url(#${id})">`;
  for (let x = x0; x < x1; x += gest * R(0.8, 1.2)) s += `<line x1="${f(x)}" y1="${f(y0)}" x2="${f(x + kat * (y1 - y0) * 0.55)}" y2="${f(y1)}" stroke="${INK}" stroke-width="${f(R(0.6, 1.1))}" opacity="${(op * R(0.6, 1)).toFixed(2)}"/>`;
  return s + '</g>';
}

/* ---------- wieża dziesięciokątna w lekkiej perspektywie ---------- */
const NB = 10;                                                      // liczba ścian wieży
const CX = 300, TOP = 150, BOT = 690, RX = 130, RY = 38;            // 255 mm wysokości : 123 mm szerokości
const OFF0 = -Math.PI / NB;                                         // ściana 0 na wprost (z przodu)
let OFF = OFF0;                                                     // obrót widoku (druga strona wieży: OFF0 + π)
const kat = k => Math.PI / 2 + OFF + k * 2 * Math.PI / NB;
const P = (k, y, s = 1) => [CX + RX * s * Math.cos(kat(k)), y + RY * s * Math.sin(kat(k))];
const widoczna = k => Math.sin((kat(k) + kat(k + 1)) / 2) > -0.05;   // ściana k..k+1 zwrócona do patrzącego
const LED = NB - 1;                                                  // ściana z paskiem LED (w modelu 1)
const KORBA = 2;                                                     // ściana z gniazdem korby (w modelu 8)
function wieza(zKoncowkami, tyl = false) {
  let s = '';
  // podstawa: sześciokąt (płyta pudełka)
  const hx = k => [CX + 175 * Math.cos(k * Math.PI / 3), BOT + 40 + 52 * Math.sin(k * Math.PI / 3)];
  s += lam([0, 1, 2, 3, 4, 5].map(hx), 1.4, 0.6);
  s += kresk([hx(0), hx(1), hx(2), [CX - 175, BOT + 40], [CX - 120, BOT + 18], [CX + 120, BOT + 18]], 9, 0.22, 1);
  // ściany
  for (let k = 0; k < NB; k++) if (widoczna(k)) {
    const a = P(k, TOP), b = P(k + 1, TOP), c = P(k + 1, BOT), d = P(k, BOT), cien = Math.cos((kat(k) + kat(k + 1)) / 2);
    if (cien < 0.2) s += kresk([a, b, c, d], cien < -0.5 ? 5 : 8, cien < -0.5 ? 0.55 : 0.35);   // ściany po lewej w cieniu (światło z prawej)
    s += kreska(...a, ...d, 2.2, 0.9, 3) + kreska(...b, ...c, 2.2, 0.9, 3) + kreska(...d, ...c, 1.8, 0.85);
    // segmenty (poziome pasy) i tabliczki
    [250, 330, 470, 560].forEach(y => { s += kreska(...P(k, y), ...P(k + 1, y), 1, 0.6); });
    const lerp = (u, y) => { const p = P(k, y), q = P(k + 1, y); return [p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u]; };
    if (k === LED) {   // pasek LED na całą wysokość ściany: wąski pas z kropkami diod
      const u0 = 0.36, u1 = 0.64;
      s += kreska(...lerp(u0, TOP + 10), ...lerp(u0, BOT - 10), 1.2, 0.8) + kreska(...lerp(u1, TOP + 10), ...lerp(u1, BOT - 10), 1.2, 0.8);
      for (let y = TOP + 22; y < BOT - 14; y += 17) { const [x, yy] = lerp(0.5, y); s += `<circle cx="${f(x)}" cy="${f(yy)}" r="2.6" fill="${INK}" opacity=".75"/>`; }
    } else {           // segment = kawałek ściany na całą szerokość (bez okienka), przesuwany w górę
      const u0 = 0.07, u1 = 0.93;
      s += lam([lerp(u0, 485), lerp(u1, 485), lerp(u1, 545), lerp(u0, 545)], 1.3, 0.8);
      s += kreska(...lerp(0.42, 478), ...lerp(0.42, 458), 0.9, 0.55, 1) + kreska(...lerp(0.58, 478), ...lerp(0.58, 458), 0.9, 0.55, 1);   // strzałki „w górę”
    }
  }
  // zegar na przedniej ścianie (szeroki bok), korba z boku — tylko w widoku z przodu
  if (!tyl) { const p = P(0, 395), q = P(1, 395), c = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2], vx = [(q[0] - p[0]) / 2, (q[1] - p[1]) / 2];
    const kol = r => { const pts = []; for (let i = 0; i < 28; i++) { const a = i / 28 * 6.283; pts.push([c[0] + vx[0] * r * Math.cos(a) * 0.62, c[1] + vx[1] * r * Math.cos(a) * 0.62 + 52 * r * Math.sin(a)]); } return pts; };
    s += lam(kol(1), 1.6, 0.85) + lam(kol(0.82), 0.9, 0.6);
    for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283, r1 = 0.7, r2 = 0.8; s += kreska(c[0] + vx[0] * r1 * Math.cos(a) * 0.62, c[1] + vx[1] * r1 * Math.cos(a) * 0.62 + 52 * r1 * Math.sin(a), c[0] + vx[0] * r2 * Math.cos(a) * 0.62, c[1] + vx[1] * r2 * Math.cos(a) * 0.62 + 52 * r2 * Math.sin(a), 0.9, 0.7, 1); }
    s += kreska(...c, c[0] - 14, c[1] - 28, 2, 0.9) + kreska(...c, c[0] + 22, c[1] - 6, 1.6, 0.9); }
  if (!tyl) { const p = P(KORBA, 560), q = P(KORBA + 1, 560), c = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2];   // korba po lewej
    s += kreska(...c, c[0] - 58, c[1] - 6, 2.4, 0.9) + kreska(c[0] - 58, c[1] - 6, c[0] - 58, c[1] + 34, 2.2, 0.9) + `<ellipse cx="${f(c[0] - 58)}" cy="${f(c[1] + 40)}" rx="7" ry="10" fill="none" stroke="${INK}" stroke-width="1.6" opacity=".8"/>`; }
  // segment z kryptexem (odsłania go serwo — bez śrub, decyzja 2026-12-02)
  for (let k = 0; k < NB; k++) if (widoczna(k)) s += kreska(...P(k, TOP + 46), ...P(k + 1, TOP + 46), 1.4, 0.8);
  // wieko: pełny dziesięciokąt
  s += lam([...Array(NB).keys()].map(k => P(k, TOP)), 2, 0.9);
  // otwór ze złotym kołnierzem: tuż pod dachem na tylnej ścianie — widać go tylko w widoku z drugiej strony
  if (tyl) { const p = P(5, TOP + 32), q = P(6, TOP + 32), x = (p[0] + q[0]) / 2, y = (p[1] + q[1]) / 2;   // w kołnierzu łeb śruby z kwadratowym gniazdem
    s += `<ellipse cx="${f(x)}" cy="${f(y)}" rx="17" ry="19" fill="${ZL}" opacity=".95"/><ellipse cx="${f(x)}" cy="${f(y)}" rx="17" ry="19" fill="none" stroke="${INK}" stroke-width="2.4"/><ellipse cx="${f(x)}" cy="${f(y)}" rx="7" ry="8" fill="${INK}" opacity=".85"/>`; s += `<rect x="${f(x - 4)}" y="${f(y - 4)}" width="8" height="8" fill="#e8d9b8" stroke="${INK}" stroke-width="1.4"/>`; }
  if (zKoncowkami) for (let k = 0; k < NB; k += 2) s += koncowka(...P(k, TOP), 1, true);
  return s;
}
// złota końcówka (iglica z gałką i magnesem na obu końcach); x,y = podstawa
function koncowka(x, y, sk = 1, zloto = true, kat = 0) {
  // segment anteny / śrubokręta (decyzja 2026-12-02): przekrój KWADRATOWY, na górze kwadratowy czop z magnesem, na dole gniazdo
  const w = 5 * sk, h = 58 * sk, d = 4 * sk, cz = 6 * sk, wc = w * 0.45;
  const tr = ([px, py]) => [x + px * Math.cos(kat) - py * Math.sin(kat), y + px * Math.sin(kat) + py * Math.cos(kat)];
  const pol = (pts, fill, op) => `<polygon points="${pts.map(tr).map(q => q.map(f).join(',')).join(' ')}" fill="${fill}" opacity="${op}"/>`;
  const przod = [[-w, 0], [w, 0], [w, -h], [-w, -h]], bok = [[w, 0], [w + d, -d], [w + d, -h - d], [w, -h]], gora = [[-w, -h], [w, -h], [w + d, -h - d], [-w + d, -h - d]];
  const czop = [[-wc + d / 2, -h - d / 2], [wc + d / 2, -h - d / 2], [wc + d / 2, -h - d / 2 - cz], [-wc + d / 2, -h - d / 2 - cz]];
  let s = zloto ? pol(przod, ZL, 0.95) + pol(bok, '#b07d16', 0.95) + pol(gora, '#f1c84d', 0.95) + pol(czop, ZL, 0.95) : '';
  s += lam(przod.map(tr), 1.3, 0.9) + lam(bok.map(tr), 1.1, 0.85) + lam(gora.map(tr), 1, 0.8) + lam(czop.map(tr), 1, 0.85);
  const m = tr([d / 2, -h - d / 2 - cz]); s += `<circle cx="${f(m[0])}" cy="${f(m[1])}" r="${f(1.8 * sk)}" fill="${INK}" opacity=".8"/>`;   // magnes w czole czopa
  for (let i = 1; i < 4; i++) { const q1 = tr([-w * 0.7, -h * i / 4]), q2 = tr([w * 0.7, -h * i / 4]); s += kreska(...q1, ...q2, 0.6, 0.4, 1); }   // kreskowanie Leonarda
  return s;
}

// labirynt (kwadrat n × n pól, korytarze z losowego drzewa), kulka Ø 3 mm w środku, wyjście z prawej strony
function labirynt(x0, y0, bok, n) {
  const c = bok / n, odw = Array.from({ length: n }, () => Array(n).fill(false));
  const sc = Array.from({ length: n }, () => Array.from({ length: n }, () => ({ p: true, d: true })));   // ściana z prawej / u dołu
  const stos = [[Math.floor(n / 2), Math.floor(n / 2)]]; odw[stos[0][1]][stos[0][0]] = true;
  while (stos.length) {
    const [x, y] = stos[stos.length - 1], sas = [[1, 0], [-1, 0], [0, 1], [0, -1]].map(([dx, dy]) => [x + dx, y + dy]).filter(([a, b]) => a >= 0 && b >= 0 && a < n && b < n && !odw[b][a]);
    if (!sas.length) { stos.pop(); continue; }
    const [a, b] = sas[Math.floor(rnd() * sas.length)]; odw[b][a] = true;
    if (a > x) sc[y][x].p = false; else if (a < x) sc[b][a].p = false; else if (b > y) sc[y][x].d = false; else sc[b][a].d = false;
    stos.push([a, b]);
  }
  const wyj = 1;
  let s = kreska(x0, y0, x0 + bok, y0, 1.8, 0.9) + kreska(x0, y0, x0, y0 + bok, 1.8, 0.9) + kreska(x0, y0 + bok, x0 + bok, y0 + bok, 1.8, 0.9)
    + kreska(x0 + bok, y0, x0 + bok, y0 + wyj * c, 1.8, 0.9) + kreska(x0 + bok, y0 + (wyj + 1) * c, x0 + bok, y0 + bok, 1.8, 0.9);
  for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
    if (sc[y][x].p && x < n - 1) s += kreska(x0 + (x + 1) * c, y0 + y * c, x0 + (x + 1) * c, y0 + (y + 1) * c, 1.2, 0.8, 1);
    if (sc[y][x].d && y < n - 1) s += kreska(x0 + x * c, y0 + (y + 1) * c, x0 + (x + 1) * c, y0 + (y + 1) * c, 1.2, 0.8, 1);
  }
  const m = Math.floor(n / 2);
  s += `<circle cx="${f(x0 + (m + 0.5) * c)}" cy="${f(y0 + (m + 0.5) * c)}" r="3.5" fill="${INK}"/>`;
  s += kreska(x0 + bok + 6, y0 + (wyj + 0.5) * c, x0 + bok + 26, y0 + (wyj + 0.5) * c, 1.2, 0.7, 1);
  return s;
}

/* ---------- linie konstrukcyjne, wymiary, notatki lustrzane, papier ---------- */
function konstrukcja() {
  let s = '';
  s += `<line x1="${CX}" y1="70" x2="${CX}" y2="790" stroke="${INK}" stroke-width=".7" stroke-dasharray="14 6 3 6" opacity=".35"/>`;
  [TOP, BOT].forEach(y => { s += `<line x1="40" y1="${y}" x2="560" y2="${y}" stroke="${INK}" stroke-width=".6" opacity=".25"/>`; });
  s += kreska(110, TOP, 110, BOT, 1, 0.7, 1) + kreska(104, TOP + 10, 110, TOP, 1, 0.7, 1) + kreska(116, TOP + 10, 110, TOP, 1, 0.7, 1) + kreska(104, BOT - 10, 110, BOT, 1, 0.7, 1) + kreska(116, BOT - 10, 110, BOT, 1, 0.7, 1);
  s += `<text x="96" y="${(TOP + BOT) / 2}" font-family="Segoe Script" font-size="20" fill="${INK}" opacity=".75" transform="rotate(-90 96 ${(TOP + BOT) / 2})">255</text>`;
  s += `<circle cx="${CX}" cy="${TOP}" r="150" fill="none" stroke="${INK}" stroke-width=".6" opacity=".22"/>`;
  // widok z góry (bez końcówek); labirynt na razie usunięty (funkcja labirynt() zostaje na później)
  const pc = [528, 668], pk = k => [pc[0] + 52 * Math.cos(-Math.PI / 2 + Math.PI / NB + k * 2 * Math.PI / NB), pc[1] + 52 * Math.sin(-Math.PI / 2 + Math.PI / NB + k * 2 * Math.PI / NB)];
  s += lam([...Array(NB).keys()].map(pk), 1.4, 0.8) + `<circle cx="${pc[0]}" cy="${pc[1]}" r="20" fill="none" stroke="${INK}" stroke-width="1.1" opacity=".7"/>` + kresk([...Array(NB).keys()].map(pk), 6, 0.25, -1);
  return s;
}
function lustro(x, y, linie, rozm = 19, op = 0.6) {   // pismo lustrzane jak w notatnikach Leonarda
  return `<g transform="translate(${x} ${y}) scale(-1 1)">` + linie.map((t, i) => `<text x="0" y="${i * rozm * 1.25}" font-family="Segoe Script" font-size="${rozm}" fill="${INK}" opacity="${op}" text-anchor="start">${t}</text>`).join('') + '</g>';
}
function papier() {
  let s = `<rect width="${W}" height="${H}" fill="#e8d9b8"/><rect width="${W}" height="${H}" filter="url(#plamy)" opacity=".55"/>`;
  for (let i = 0; i < 40; i++) s += `<ellipse cx="${f(R(0, W))}" cy="${f(R(0, H))}" rx="${f(R(20, 90))}" ry="${f(R(15, 70))}" fill="#8a6a3a" opacity="${R(0.03, 0.08).toFixed(2)}"/>`;
  for (let i = 0; i < 700; i++) { const x = R(0, W), y = R(0, H), a = R(0, 6.28), l = R(4, 22); s += `<line x1="${f(x)}" y1="${f(y)}" x2="${f(x + l * Math.cos(a))}" y2="${f(y + l * Math.sin(a))}" stroke="#7a5a30" stroke-width=".8" opacity="${R(0.08, 0.2).toFixed(2)}"/>`; }
  for (let i = 0; i < 5000; i++) s += `<circle cx="${f(R(0, W))}" cy="${f(R(0, H))}" r="${R(0.4, 1.5).toFixed(1)}" fill="#5a4020" opacity="${R(0.06, 0.25).toFixed(2)}"/>`;
  return s;
}

/* ---------- część spalona: szczyt z końcówkami, pręt, tekst ---------- */
const PR = { x: 735, y: 395, n: 5, dl: 84 };   // pręt złożony z 5 końcówek
// 2026-12-05 (autor): 5 końcówek na CO DRUGIEJ ŚCIANCE dziesięciokąta (na środku górnej krawędzi ścian 0, 2, 4, 6, 8),
// klucz (szerszy) na przedniej ścianie 0; środek dachu pusty — tam potem wchodzi cała antena.
const SCIANY = [0, 2, 4, 6, 8], KLUCZ = 0;
function ukryte() {
  const po = seed; seed = 2059;
  let s = '';
  const c = [950, 230], pk = k => [c[0] + 135 * Math.cos(kat(k)), c[1] + 42 * Math.sin(kat(k))];
  for (let k = 0; k < NB; k++) if (widoczna(k)) { const a = pk(k), b = pk(k + 1); s += kreska(...a, a[0], a[1] + 60, 1.6, 0.8) + kreska(...b, b[0], b[1] + 60, 1.6, 0.8); }
  s += lam([...Array(NB).keys()].map(pk), 2, 0.9);
  // kolejność rysowania od tyłu do przodu: narożniki z tyłu, środek, narożniki z przodu
  const sr = k => { const a = pk(k), b = pk(k + 1), m = 0.86; return [c[0] + ((a[0] + b[0]) / 2 - c[0]) * m, c[1] + ((a[1] + b[1]) / 2 - c[1]) * m]; };   // środek górnej krawędzi ściany k (trochę do środka dachu)
  const sinS = k => Math.sin((kat(k) + kat(k + 1)) / 2);
  s += `<ellipse cx="${c[0]}" cy="${c[1]}" rx="11" ry="4" fill="none" stroke="${INK}" stroke-width="1.3" opacity=".8"/>`;   // puste gniazdo anteny na środku dachu
  SCIANY.filter(k => sinS(k) < 0).concat(SCIANY.filter(k => sinS(k) >= 0)).forEach(k => { s += koncowka(...sr(k), k === KLUCZ ? 1.45 : 1.05, true); });   // od tyłu do przodu
  s += `<text x="${c[0] + 150}" y="${c[1] - 70}" font-family="Ink Free" font-size="34" fill="${INK}">5</text>` + kreska(c[0] + 140, c[1] - 80, c[0] + 90, c[1] - 60, 1.2, 0.7, 1);
  // strzałka w dół: zdjąć i połączyć
  s += kreska(950, 300, 950, 352, 1.6, 0.8) + kreska(940, 340, 950, 354, 1.6, 0.8, 1) + kreska(960, 340, 950, 354, 1.6, 0.8, 1);
  // pręt: 4 jednakowe końcówki + klucz na końcu (szerszy)
  for (let i = 0; i < PR.n; i++) s += koncowka(PR.x + i * PR.dl, PR.y, i === PR.n - 1 ? 1.45 : 1.3, true, Math.PI / 2);
  for (let i = 1; i < PR.n; i++) s += `<circle cx="${PR.x + i * PR.dl}" cy="${PR.y}" r="6" fill="none" stroke="${INK}" stroke-width="1.4" opacity=".9"/>`;
  s += `<text x="${PR.x + PR.n * PR.dl / 2 - 30}" y="${PR.y + 50}" font-family="Ink Free" font-size="30" fill="${INK}">5 → 1</text>`;
  const linie = ['Przypatrzcie się jej dobrze.'];
  linie.forEach((t, i) => { s += `<text x="${770 + R(-4, 4)}" y="${540 + i * 58 + R(-3, 3)}" font-family="Ink Free" font-size="33" fill="${INK}" opacity=".95">${t}</text>`; });
  s += lustro(1150, 760, ['cinque punte, una chiave'], 17, 0.5);
  seed = po;
  return s;
}
/* ---------- linia spalenia ---------- */
const edge = [];
for (let y = -20; y <= 860; y += 10) edge.push([700 - 0.08 * y + 22 * Math.sin(y / 61) + 9 * Math.sin(y / 17) + R(-9, 9), y]);
const minX = Math.round(Math.min(...edge.map(p => p[0])));
const poly = edge.concat([[1230, 860], [1230, -20]]);
const kw = [PR.x - 12, PR.y - 22, (PR.n - 1) * PR.dl + 84, 44];   // prostokąt pręta (pulsuje w AR)

function svg(spalony) {
  let s = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">`
    + `<defs><filter id="plamy"><feTurbulence type="fractalNoise" baseFrequency=".012" numOctaves="4" seed="7"/><feColorMatrix values="0 0 0 0 .45  0 0 0 0 .33  0 0 0 0 .15  0 0 0 -1.6 1.1"/></filter>`
    + `<filter id="drzenie" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="turbulence" baseFrequency=".035" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="2.6"/></filter></defs>`;
  s += papier();
  s += `<g filter="url(#drzenie)">` + konstrukcja() + wieza(false) + '<g transform="translate(382 172) scale(.5)">' + (() => { OFF = OFF0 + Math.PI; const t = wieza(false, true); OFF = OFF0; return t; })() + '</g>' + ukryte() + '</g>';
  s += `<text x="452" y="236" font-family="Ink Free" font-size="21" fill="${INK}" opacity=".8">z drugiej strony</text>`;
  s += lustro(590, 70, ['torre del tempo', 'dieci lati, una sola anima'], 21, 0.6);
  s += lustro(420, 800, ['chi guarda bene, vede'], 19, 0.55);
  s += `<text x="40" y="58" font-family="Ink Free" font-size="30" fill="${INK}" opacity=".85">Wieża — szkic, 2059</text>`;
  if (spalony) {
    const e = edge.map(p => p.map(f).join(',')).join(' ');
    s += `<polyline points="${e}" fill="none" stroke="rgb(78,30,8)" stroke-opacity=".47" stroke-width="76" stroke-linejoin="round"/>`
      + `<polyline points="${e}" fill="none" stroke="rgb(40,20,8)" stroke-opacity=".7" stroke-width="44" stroke-linejoin="round"/>`
      + `<polygon points="${poly.map(p => p.map(f).join(',')).join(' ')}" fill="#fff"/>`
      + `<polyline points="${e}" fill="none" stroke="rgb(24,14,8)" stroke-width="5" stroke-linejoin="round"/>`;
  }
  return s + '</svg>';
}

const edgeExe = ['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', 'C:/Program Files/Microsoft/Edge/Application/msedge.exe'].find(p => fs.existsSync(p));
for (const [nazwa, spalony] of [['list-pelny', false], ['list', true]]) {
  seed = 1452; nClip = 0;   // to samo losowanie w obu wersjach → identyczny rysunek
  const html = path.join(TMP, nazwa + '.html');
  fs.writeFileSync(html, `<!doctype html><html><head><meta charset="utf-8"></head><body style="margin:0;overflow:hidden">${svg(spalony)}</body></html>`);
  execFileSync(edgeExe, ['--headless', '--user-data-dir=' + path.join(TMP, 'edge-' + nazwa), '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1', `--window-size=${W},${H}`, '--screenshot=' + path.join(OUT, nazwa + '.png'), 'file:///' + html.replace(/\\/g, '/')], { stdio: 'ignore' });
}
// wersja do druku: A4 poziomo, wektorowo (ostrzejsza niż PNG), ta sama grafika co znacznik
{ seed = 1452; nClip = 0; const html = path.join(TMP, 'list-druk.html');
  fs.writeFileSync(html, '<!doctype html><html><head><meta charset="utf-8"><style>@page{size:A4 landscape;margin:0}body{margin:0}svg{width:297mm;height:auto;display:block}</style></head><body>' + svg(true) + '</body></html>');
  execFileSync(edgeExe, ['--headless', '--user-data-dir=' + path.join(TMP, 'edge-profil'), '--disable-gpu', '--no-pdf-header-footer', '--print-to-pdf=' + path.join(__dirname, '../rekwizyty/list_A4.pdf'), 'file:///' + html.replace(/\\/g, '/')], { stdio: 'ignore' }); }
fs.writeFileSync(path.join(OUT, 'list.json'), JSON.stringify({ w: W, h: H, minX, kw: kw.map(Math.round), poly: poly.map(p => p.map(v => Math.round(v * 10) / 10)) }));
console.log('OK: list.png, list-pelny.png, list.json, rekwizyty/list_A4.pdf; minX', minX, 'kw', kw.map(Math.round).join(','));
