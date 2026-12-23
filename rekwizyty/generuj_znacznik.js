// REBIRTH — obraz → znacznik MindAR (.mind), liczony w ukrytej przeglądarce Edge (biblioteka MindAR z CDN, potrzebny internet).
// Uruchom: node rekwizyty/generuj_znacznik.js <obraz.png> <wynik.mind> <katalog roboczy>
const http = require('http'), fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const [OBRAZ, WYNIK, ROB = '.'] = process.argv.slice(2).map(p => path.resolve(p));
const EDGE = 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe';
const strona = `<!doctype html><meta charset="utf-8"><script type="module">
const wyslij = (n, b) => fetch('/zapisz?n=' + n, { method: 'POST', body: b });
try {
  const { Compiler } = await import('https://cdn.jsdelivr.net/npm/mind-ar@1.2.5/dist/mindar-image.prod.js');
  const img = new Image(); img.src = '/obraz'; await img.decode();
  const k = new Compiler(), d = await k.compileImageTargets([img], () => {}); await wyslij('mind', await k.exportData());
  await wyslij('raport', img.width + ' × ' + img.height + ' px, punkty rozpoznawania ' + d[0].matchingData.reduce((a, m) => a + m.maximaPoints.length + m.minimaPoints.length, 0) + ', punkty śledzenia ' + d[0].trackingData.map(t => t.points.length));
} catch (e) { await wyslij('raport', 'BŁĄD: ' + e.message); }
await wyslij('koniec', '');
</script>`;
let edge; const koniec = k => { try { edge.kill(); } catch (e) {} process.exit(k); };
const s = http.createServer((q, r) => {
  const u = new URL(q.url, 'http://x');
  if (q.method === 'POST') { const n = u.searchParams.get('n'), cz = []; q.on('data', d => cz.push(d)); q.on('end', () => { r.end('ok'); const b = Buffer.concat(cz);
    if (n === 'koniec') koniec(0); else if (n === 'raport') console.log(b.toString()); else { fs.writeFileSync(WYNIK, b); console.log(WYNIK, b.length); } }); return; }
  if (u.pathname === '/') { r.setHeader('content-type', 'text/html; charset=utf-8'); return r.end(strona); }
  if (u.pathname === '/obraz') return r.end(fs.readFileSync(OBRAZ));
  r.statusCode = 404; r.end();
}).listen(0, '127.0.0.1', () => {
  edge = spawn(EDGE, ['--headless=new', '--user-data-dir=' + path.join(ROB, 'edge'), '--no-first-run', '--enable-unsafe-swiftshader', '--remote-debugging-port=0', 'http://127.0.0.1:' + s.address().port + '/'], { stdio: 'ignore' });
});
setTimeout(() => { console.log('za długo — przerwane'); koniec(1); }, 110000);
