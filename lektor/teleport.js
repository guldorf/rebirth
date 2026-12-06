// REBIRTH — teleport w wieży: komunikaty maszyny + własny syntezowany „szum przesyłu” (nie nagranie z filmu/serialu).
// Wejście: lektor/surowe/teleport_odbior.wav, teleport_dotarla.wav (lektor/teleport_tts.ps1).
// Wyjście (docs/audio/, 22 050 Hz, 16 bit, mono — DFPlayer w wieży i przeglądarka odtworzą bez problemu):
//   teleport_1_odbior.wav  „Międzyczasowa paczka. Przygotuj się na odbiór.”
//   teleport_2_przesyl.wav szum przesyłu, PRZESYL_S sekund — w tym czasie pasek LED napełnia się na zielono od dołu (pasek ładowania)
//   teleport_3_dotarla.wav dźwięk „zmaterializowania” + „Paczka dotarła.” — potem bęben się obraca i zapala się lampka
//   teleport.wav           całość po kolei (do odsłuchu w Make Rebirth i w panelu)
// Uruchom: node lektor/teleport.js
const fs = require('fs'), path = require('path');
const IN = path.join(__dirname, 'surowe'), OUT = path.join(__dirname, '../docs/audio');
const SR = 22050, PRZESYL_S = 9;

let seed = 36;
const rnd = () => (seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648;

function readWav(file) {
  const b = fs.readFileSync(file); let p = 12, fmt = null, data = null;
  while (p < b.length - 8) {
    const id = b.toString('ascii', p, p + 4), len = b.readUInt32LE(p + 4);
    if (id === 'fmt ') fmt = { ch: b.readUInt16LE(p + 10), rate: b.readUInt32LE(p + 12), bits: b.readUInt16LE(p + 22) };
    if (id === 'data') data = b.subarray(p + 8, p + 8 + len);
    p += 8 + len + (len % 2);
  }
  if (!fmt || fmt.bits !== 16) throw new Error('oczekiwany WAV 16 bit');
  const n = data.length / 2 / fmt.ch, x = new Float32Array(n);
  for (let i = 0; i < n; i++) x[i] = data.readInt16LE(i * 2 * fmt.ch) / 32768;
  // przepróbkowanie liniowe do SR
  const k = fmt.rate / SR, m = Math.floor(n / k), y = new Float32Array(m);
  for (let i = 0; i < m; i++) { const t = i * k, j = Math.floor(t), f = t - j; y[i] = x[j] * (1 - f) + (x[Math.min(j + 1, n - 1)] || 0) * f; }
  return y;
}
function writeWav(file, x) {
  const b = Buffer.alloc(44 + x.length * 2);
  b.write('RIFF', 0); b.writeUInt32LE(36 + x.length * 2, 4); b.write('WAVEfmt ', 8); b.writeUInt32LE(16, 16);
  b.writeUInt16LE(1, 20); b.writeUInt16LE(1, 22); b.writeUInt32LE(SR, 24); b.writeUInt32LE(SR * 2, 28); b.writeUInt16LE(2, 32); b.writeUInt16LE(16, 34);
  b.write('data', 36); b.writeUInt32LE(x.length * 2, 40);
  for (let i = 0; i < x.length; i++) b.writeInt16LE(Math.round(Math.max(-1, Math.min(1, x[i])) * 32767), 44 + i * 2);
  fs.writeFileSync(file, b);
  console.log(path.basename(file), (x.length / SR).toFixed(1) + ' s');
}
const norm = (x, peak) => { let m = 0; for (const v of x) m = Math.max(m, Math.abs(v)); const g = m ? peak / m : 1; for (let i = 0; i < x.length; i++) x[i] *= g; return x; };
const cat = (...a) => { const y = new Float32Array(a.reduce((s, x) => s + x.length, 0)); let o = 0; for (const x of a) { y.set(x, o); o += x.length; } return y; };
const cisza = s => new Float32Array(Math.round(s * SR));

// głos maszyny: grzebień (metaliczny pogłos 7 ms) + krótkie odbicia jak w metalowej komorze + lekkie obcięcie basu
function glosMaszyny(x) {
  const pad = Math.round(0.35 * SR), y = new Float32Array(x.length + pad);
  const d = Math.round(0.007 * SR);
  for (let i = 0; i < y.length; i++) { const s = i < x.length ? x[i] : 0; y[i] = s + (i >= d ? 0.42 * y[i - d] : 0); }
  const z = new Float32Array(y.length);
  const taps = [[0.023, 0.28], [0.041, 0.2], [0.067, 0.14], [0.103, 0.09]];
  for (let i = 0; i < y.length; i++) { let v = 0.75 * y[i] + 0.35 * (i < x.length ? x[i] : 0); for (const [t, g] of taps) { const j = i - Math.round(t * SR); if (j >= 0) v += g * y[j]; } z[i] = v; }
  let lp = 0; for (let i = 0; i < z.length; i++) { lp += 0.02 * (z[i] - lp); z[i] -= 0.8 * lp; }   // mniej basu
  return norm(z, 0.85);
}

// szum przesyłu: narastający migotliwy akord, pasmo szumu przesuwane w górę i iskierki (krótkie wysokie tony), na końcu wygaszenie
function przesyl(sek) {
  const n = Math.round(sek * SR), y = new Float32Array(n);
  const akord = [293.66, 440, 587.33, 880, 1174.66];          // D4 A4 D5 A5 D6 — kwinty, „szklane”
  const fazy = akord.map(() => rnd() * 6.28);
  let b1 = 0, b2 = 0;                                         // filtr pasmowy (stan)
  for (let i = 0; i < n; i++) {
    const t = i / SR, u = t / sek;
    const env = Math.min(1, u / 0.75) ** 1.6 * Math.min(1, (1 - u) / 0.12);
    const glis = 1 + 0.06 * u;                               // całość lekko w górę
    const trem = 0.55 + 0.45 * Math.sin(2 * Math.PI * (5 + 9 * u) * t);   // migotanie coraz szybsze
    let a = 0; akord.forEach((f, k) => { a += Math.sin(2 * Math.PI * f * glis * t + fazy[k] + 0.4 * Math.sin(2 * Math.PI * 0.3 * (k + 1) * t)) / (k + 1.5); });
    // szum w paśmie 500 → 3000 Hz
    const fc = 500 + 2500 * u, w = 2 * Math.PI * fc / SR, q = 0.08;
    const s = rnd() * 2 - 1; b1 += w * (s - b1 - q * b2); b2 += w * b1;
    y[i] = env * (0.5 * a * trem + 0.9 * b2);
  }
  // iskierki: coraz gęściej
  for (let k = 0; k < 420; k++) {
    const u = Math.sqrt(rnd()), t0 = Math.floor(u * (n - 0.15 * SR)), len = Math.round((0.04 + 0.08 * rnd()) * SR);
    const f = 1800 + 3400 * rnd() * (0.5 + 0.5 * u), g = 0.12 + 0.2 * u;
    for (let j = 0; j < len && t0 + j < n; j++) y[t0 + j] += g * Math.sin(Math.PI * j / len) ** 2 * Math.sin(2 * Math.PI * f * j / SR) * Math.min(1, (n - t0 - j) / (0.12 * SR));
  }
  return norm(y, 0.8);
}

// zmaterializowanie: miękki dzwonek (D6 + alikwoty) z krótkim wznoszącym „whoosh”
function dzwonek() {
  const n = Math.round(1.6 * SR), y = new Float32Array(n);
  for (let i = 0; i < n; i++) {
    const t = i / SR;
    let v = 0; [[1174.66, 1], [2349.3, 0.5], [3524, 0.25], [1760, 0.35]].forEach(([f, g]) => { v += g * Math.sin(2 * Math.PI * f * t) * Math.exp(-t * (2.2 + f / 1500)); });
    y[i] = v * Math.min(1, t / 0.004);
  }
  return norm(y, 0.7);
}

const odb = glosMaszyny(readWav(path.join(IN, 'teleport_odbior.wav')));
const dot = glosMaszyny(readWav(path.join(IN, 'teleport_dotarla.wav')));
const p1 = cat(cisza(0.15), odb);
const p2 = przesyl(PRZESYL_S);
const p3 = cat(dzwonek().subarray(0, Math.round(0.9 * SR)), cisza(0.1), dot);
writeWav(path.join(OUT, 'teleport_1_odbior.wav'), p1);
writeWav(path.join(OUT, 'teleport_2_przesyl.wav'), p2);
writeWav(path.join(OUT, 'teleport_3_dotarla.wav'), p3);
writeWav(path.join(OUT, 'teleport.wav'), cat(p1, cisza(0.4), p2, p3));
