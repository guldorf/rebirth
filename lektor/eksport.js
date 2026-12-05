// Eksport tekstów transmisji do lektor/teksty.json (dla tts.ps1). Pomija transmisje bez pola audio (np. ostatnią — ma imiona z panelu).
// Lektor ma brzmieć jak ktoś przejęty i zdenerwowany: szybciej, nierówne tempo i wysokość między zdaniami,
// krótkie pauzy, czasem zająknięcie na początku słowa („ma… ma… maszyna”). Wyświetlany tekst zostaje czysty.
const fs = require('fs'), path = require('path');
const src = fs.readFileSync(path.join(__dirname, '../docs/transmisje.js'), 'utf8');
const T = new Function(src + '; return TRANSMISJE;')();

let seed = 2059;
const rnd = () => (seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648;
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const VOW = 'aeiouyąęóAEIOUYĄĘÓ';
// pierwsza sylaba słowa: spółgłoski do pierwszej samogłoski włącznie
function syl(w) { let i = 0; while (i < w.length && !VOW.includes(w[i])) i++; return w.slice(0, Math.min(i + 1, w.length)); }

function ssmlLine(line, stutter) {
  const words = line.split(' ');
  if (stutter) {
    // zająknięcie na jednym z dłuższych słów
    const cand = words.map((w, i) => i).filter(i => /^[A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż]{4,}/.test(words[i]));
    if (cand.length) {
      const i = cand[Math.floor(rnd() * cand.length)], s = syl(words[i]);
      const twice = rnd() < 0.4;
      words[i] = esc(s) + "<break time='110ms'/>" + (twice ? esc(s.toLowerCase()) + "<break time='90ms'/>" : '') + esc(s.toLowerCase() === s ? words[i] : words[i]);
      return words.map((w, j) => j === i ? w : esc(w)).join(' ');
    }
  }
  return esc(line);
}

const SPEAK = "<speak version='1.0' xmlns='http://www.w3.org/2001/10/synthesis' xml:lang='pl-PL'>";
const out = Object.entries(T).filter(([k, t]) => t.audio).map(([k, t]) => {
  const src = t.say || t.lines;   // say = wersja mówiona (np. epilog: imię przyjaciela zagłusza szum)
  if (t.kind === 'radio') {       // serwis radiowy z archiwum: spikerka, spokojnie i równo, bez zająknięć
    const ssml = SPEAK + src.map(l => "<prosody rate='+4%'>" + esc(l).replace(/…/g, "<break time='300ms'/>") + '</prosody>').join("<break time='450ms'/>") + '</speak>';
    return { key: k, voice: 'Paulina', lines: src, ssml };
  }
  let stutters = 0;
  const parts = src.map((l, i) => {
    const st = stutters < 1 && i > 0 && rnd() < 0.45; if (st) stutters++;   // najwyżej jedno zająknięcie na transmisję
    const rate = 10 + Math.round(rnd() * 14);          // +10…+24 %: pośpiech, nierówno
    const pitch = 2 + Math.round(rnd() * 8);           // +2…+10 %: napięcie w głosie
    // „…” w tekście = chwila zawahania
    // [szum] = sygnał się urywa (cisza, którą radio.js wypełnia szumem)
    if (t.mowa && t.mowa[i]) return t.mowa[i];         // linijka z własnym SSML (np. pośpieszne „Działajcie!”)
    const body = ssmlLine(l, st).replace(/…/g, "<break time='260ms'/>").replace(/\[szum\]/g, "<break time='1500ms'/>").replace(/\[pisk\]/g, "<break time='2200ms'/>");   // [pisk] = zagłuszenie (radio.js szuka pauz ≥ 1,8 s)
    return "<prosody rate='+" + rate + "%' pitch='+" + pitch + "%'>" + body + '</prosody>';
  });
  const ssml = "<speak version='1.0' xmlns='http://www.w3.org/2001/10/synthesis' xml:lang='pl-PL'>"
    + parts.join("<break time='" + (280 + Math.round(rnd() * 220)) + "ms'/>") + '</speak>';
  return { key: k, lines: src, ssml };
});
fs.writeFileSync(path.join(__dirname, 'teksty.json'), JSON.stringify(out, null, 1), 'utf8');
console.log('teksty.json:', out.length, 'transmisji');
