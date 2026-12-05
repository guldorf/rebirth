// REBIRTH — „transmisja z przyszłości”: lektor/surowe/<krok>.wav -> docs/audio/<nr>_<krok>.wav (numer = kolejność w grze)
// Pasmo jak w starym radiu (300–3200 Hz), lekkie przesterowanie, falowanie sygnału, zaniki,
// szum, trzaski, świsty strojenia; na początku i na końcu szum ze świstem dostrajania.
// Wynik: 8 kHz, 16 bit, mono (mały plik, telefon odtworzy bez problemu).
// Uruchom: node lektor/radio.js [krok]
const fs = require('fs'), path = require('path');
const IN = path.join(__dirname, 'surowe'), OUT = path.join(__dirname, '../docs/audio');
fs.mkdirSync(OUT, { recursive: true });
// nazwa pliku wyjściowego = pole audio z docs/transmisje.js (numer = kolejność odtwarzania w grze, 00 = kurierka)
const T = new Function(fs.readFileSync(path.join(__dirname, '../docs/transmisje.js'), 'utf8') + '; return TRANSMISJE;')();
const outName = key => (T[key] && T[key].audio ? path.basename(T[key].audio) : key + '.wav');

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
  return { rate: fmt.rate, x };
}
function writeWav(file, rate, x) {
  const b = Buffer.alloc(44 + x.length * 2);
  b.write('RIFF', 0); b.writeUInt32LE(36 + x.length * 2, 4); b.write('WAVE', 8); b.write('fmt ', 12);
  b.writeUInt32LE(16, 16); b.writeUInt16LE(1, 20); b.writeUInt16LE(1, 22); b.writeUInt32LE(rate, 24);
  b.writeUInt32LE(rate * 2, 28); b.writeUInt16LE(2, 32); b.writeUInt16LE(16, 34); b.write('data', 36); b.writeUInt32LE(x.length * 2, 40);
  for (let i = 0; i < x.length; i++) b.writeInt16LE(Math.max(-32767, Math.min(32767, Math.round(x[i] * 32767))), 44 + i * 2);
  fs.writeFileSync(file, b);
}
// filtr dwubiegunowy (RBJ)
function biquad(x, rate, type, f, q = 0.707) {
  const w = 2 * Math.PI * f / rate, c = Math.cos(w), s = Math.sin(w) / (2 * q);
  let b0, b1, b2; const a0 = 1 + s, a1 = -2 * c, a2 = 1 - s;
  if (type === 'lp') { b0 = (1 - c) / 2; b1 = 1 - c; b2 = (1 - c) / 2; } else { b0 = (1 + c) / 2; b1 = -(1 + c); b2 = (1 + c) / 2; }
  const y = new Float32Array(x.length); let x1 = 0, x2 = 0, y1 = 0, y2 = 0;
  for (let i = 0; i < x.length; i++) { const v = (b0 * x[i] + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2) / a0; x2 = x1; x1 = x[i]; y2 = y1; y1 = v; y[i] = v; }
  return y;
}
const band = (x, rate, lo, hi) => biquad(biquad(biquad(biquad(x, rate, 'hp', lo), rate, 'hp', lo), rate, 'lp', hi), rate, 'lp', hi);

function radio(key, seed) {
  let r = seed; const rnd = () => (r = (r * 1103515245 + 12345) % 2147483648) / 2147483648;
  const { rate, x: voice } = readWav(path.join(IN, key + '.wav'));
  const pre = Math.round(rate * 1.2), post = Math.round(rate * 0.9), n = pre + voice.length + post;
  // głos: pasmo radiowe + lekkie przesterowanie
  let v = band(voice, rate, 300, 3200);
  let peak = 0; for (const s of v) peak = Math.max(peak, Math.abs(s));
  v = v.map(s => Math.tanh(2.2 * s / (peak || 1)) / Math.tanh(2.2));
  // zaniki sygnału (3–5 krótkich przygaśnięć)
  const dips = Array.from({ length: 3 + Math.floor(rnd() * 3) }, () => ({ t: rnd() * voice.length, len: rate * (0.12 + rnd() * 0.25), depth: 0.25 + rnd() * 0.4 }));
  const out = new Float32Array(n);
  for (let i = 0; i < voice.length; i++) {
    const t = i / rate;
    let g = 0.82 + 0.12 * Math.sin(2 * Math.PI * 0.37 * t) + 0.06 * Math.sin(2 * Math.PI * 1.9 * t + 1.3);   // falowanie
    for (const d of dips) { const u = (i - d.t) / d.len; if (u > 0 && u < 1) g *= 1 - d.depth * Math.sin(Math.PI * u); }
    out[pre + i] = v[i] * g * 0.8;
  }
  // szum (pasmowy) — głośniejszy na początku i końcu
  let noise = new Float32Array(n); for (let i = 0; i < n; i++) noise[i] = rnd() * 2 - 1;
  noise = band(noise, rate, 400, 3600);
  for (let i = 0; i < n; i++) {
    const edge = i < pre ? 1 - i / pre * 0.6 : i > n - post ? 0.4 + 0.6 * (i - (n - post)) / post : 0.4;
    out[i] += noise[i] * 0.11 * edge;
  }
  // trzaski
  const crackles = Math.floor(n / rate * 7);
  for (let k = 0; k < crackles; k++) {
    const at = Math.floor(rnd() * n), amp = (0.15 + rnd() * 0.45) * (rnd() < 0.5 ? -1 : 1), len = Math.floor(rate * (0.001 + rnd() * 0.004));
    for (let j = 0; j < len && at + j < n; j++) out[at + j] += amp * Math.exp(-j / (len / 3 + 1)) * (rnd() * 2 - 1);
  }
  // świsty: dostrajanie na początku i końcu + 2–4 w trakcie
  const whistle = (start, dur, f0, f1, amp) => {
    let ph = 0; const len = Math.floor(dur * rate);
    for (let j = 0; j < len && start + j < n; j++) {
      const u = j / len, f = f0 + (f1 - f0) * u + 40 * Math.sin(2 * Math.PI * 6 * j / rate);
      ph += 2 * Math.PI * f / rate; out[start + j] += amp * Math.sin(ph) * Math.sin(Math.PI * u);
    }
  };
  whistle(0, 1.1, 2600, 700, 0.09);
  whistle(n - post, 0.8, 900, 2300, 0.07);
  for (let k = 0, m = 2 + Math.floor(rnd() * 3); k < m; k++) whistle(pre + Math.floor(rnd() * voice.length), 0.35 + rnd() * 0.6, 1000 + rnd() * 900, 1300 + rnd() * 1200, 0.025 + rnd() * 0.03);
  // ZAGŁUSZENIE (transmisja z polem zaglusz): długie pauzy w głosie (≥ 1,8 s, z [pisk] w say) wypełnia głośny szum i pisk
  if (T[key] && T[key].zaglusz) {
    const okno = Math.round(rate * 0.03); let pk = 0; for (const s of voice) pk = Math.max(pk, Math.abs(s));
    const cicho = []; let st = -1, acc = 0;
    for (let i = 0; i < voice.length; i++) {
      acc += Math.abs(voice[i]); if (i >= okno) acc -= Math.abs(voice[i - okno]);
      const c = acc / okno < pk * 0.02;
      if (c && st < 0) st = i;
      if ((!c || i === voice.length - 1) && st >= 0) { if (i - st > rate * 1.8) cicho.push([st, i]); st = -1; }
    }
    for (const [a, b] of cicho) {
      const s0 = pre + a + Math.round(rate * 0.05), len = b - a - Math.round(rate * 0.1);
      let ph = 0;
      for (let j = 0; j < len; j++) {
        const u = j / len, env = Math.min(1, j / (rate * 0.04), (len - j) / (rate * 0.06));
        const f = 2400 + 900 * Math.sin(2 * Math.PI * 3.1 * j / rate) + 500 * Math.sin(2 * Math.PI * 0.7 * j / rate + u * 6);
        ph += 2 * Math.PI * f / rate;
        out[s0 + j] += env * ((rnd() * 2 - 1) * 0.75 + 0.42 * Math.sin(ph) + (rnd() < 0.004 ? (rnd() * 2 - 1) * 0.9 : 0));
      }
    }
    console.log('  zagłuszenia:', cicho.map(([a, b]) => ((b - a) / rate).toFixed(1) + ' s').join(', ') || 'brak');
  }
  // normalizacja, potem 8 kHz (co drugą próbkę po filtrze 3,6 kHz)
  let mx = 0; for (const s of out) mx = Math.max(mx, Math.abs(s));
  const f = band(out.map(s => s * 0.9 / (mx || 1)), rate, 120, 3600);
  const step = Math.round(rate / 8000), y = new Float32Array(Math.floor(f.length / step));
  for (let i = 0; i < y.length; i++) y[i] = f[i * step];
  writeWav(path.join(OUT, outName(key)), Math.round(rate / step), y);
  return (y.length / (rate / step)).toFixed(1);
}

const only = process.argv[2];
const keys = fs.readdirSync(IN).filter(f => f.endsWith('.wav')).map(f => f.slice(0, -4)).filter(k => !only || k === only);
keys.forEach((k, i) => console.log(k, radio(k, 7919 * (i + 3)), 's'));
