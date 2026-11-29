// Eksport tekstów transmisji do lektor/teksty.json (dla tts.ps1). Pomija transmisje bez pola audio (np. ostatnią — ma imiona z panelu).
const fs = require('fs'), path = require('path');
const src = fs.readFileSync(path.join(__dirname, '../docs/transmisje.js'), 'utf8');
const T = new Function(src + '; return TRANSMISJE;')();
const out = Object.entries(T).filter(([k, t]) => t.audio).map(([k, t]) => ({ key: k, lines: t.lines }));
fs.writeFileSync(path.join(__dirname, 'teksty.json'), JSON.stringify(out, null, 1), 'utf8');
console.log('teksty.json:', out.length, 'transmisji');
