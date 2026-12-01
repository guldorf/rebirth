// REBIRTH — wizytówka kurierki Chronos Ekspres (85 × 55 mm, przód + tył).
// Uruchom: node rekwizyty/generuj_wizytowke.js  (wymaga pakietu qrcode: npm install qrcode)
// Wynik: rekwizyty/wizytowka.html → druk do PDF (Edge: --print-to-pdf) albo z przeglądarki w skali 100 %.
const fs = require('fs');
const path = require('path');
const QRCode = require(process.env.QRCODE_PATH || 'qrcode');

const ADRES = process.argv[2] || 'https://guldorf.github.io/rebirth/'; // QR = adres gry („śledź przesyłkę”)
const TEL = '205 920 360';                                          // numer = hasło Wi-Fi sieci Chronos_Ekspres
const ZLOTY = '#b38b2d', CZARNY = '#141414';
// godzina na logo (tarcza w kole zębatym) = godzina, którą 4. gracz ustawia korbką w zagadce z zegarami (ZEGARY.logo w docs/common.js)
const LOGO_H = 10, LOGO_M = 10;
const GODZ_A = ((LOGO_H % 12) + LOGO_M / 60) * Math.PI / 6, MIN_A = LOGO_M * Math.PI / 30;

// koło zębate: n zębów, promień zewnętrzny R, u podstawy r
function kolo(cx, cy, n, R, r) {
  const p = [];
  for (let i = 0; i < n; i++) {
    const a = (i / n) * 2 * Math.PI, s = (2 * Math.PI) / n;
    const pts = [[r, a - s * 0.5], [r, a - s * 0.27], [R, a - s * 0.17], [R, a + s * 0.17], [r, a + s * 0.27]];
    for (const [rr, aa] of pts) p.push([cx + rr * Math.sin(aa), cy - rr * Math.cos(aa)]);
  }
  return 'M' + p.map(([x, y]) => x.toFixed(2) + ' ' + y.toFixed(2)).join('L') + 'Z';
}

// logo: złote koło zębate, w środku tarcza zegara (Chronos) ze wskazówkami
function logo(size) {
  const c = 50;
  let ticks = '';
  for (let i = 0; i < 12; i++) {
    const a = (i / 12) * 2 * Math.PI, r1 = i % 3 ? 27 : 25, r2 = 30;
    ticks += `<line x1="${(c + r1 * Math.sin(a)).toFixed(2)}" y1="${(c - r1 * Math.cos(a)).toFixed(2)}" x2="${(c + r2 * Math.sin(a)).toFixed(2)}" y2="${(c - r2 * Math.cos(a)).toFixed(2)}" stroke="${CZARNY}" stroke-width="${i % 3 ? 1.2 : 2.4}" stroke-linecap="round"/>`;
  }
  return `<svg viewBox="0 0 100 100" width="${size}" height="${size}" xmlns="http://www.w3.org/2000/svg">
  <path d="${kolo(c, c, 16, 49, 41)}" fill="${ZLOTY}"/>
  <circle cx="${c}" cy="${c}" r="36" fill="#fff"/>
  <circle cx="${c}" cy="${c}" r="33.5" fill="none" stroke="${CZARNY}" stroke-width="1.6"/>
  ${ticks}
  <line x1="${c}" y1="${c}" x2="${(c + 14.2 * Math.sin(GODZ_A)).toFixed(2)}" y2="${(c - 14.2 * Math.cos(GODZ_A)).toFixed(2)}" stroke="${CZARNY}" stroke-width="3.2" stroke-linecap="round"/>
  <line x1="${c}" y1="${c}" x2="${(c + 22.7 * Math.sin(MIN_A)).toFixed(2)}" y2="${(c - 22.7 * Math.cos(MIN_A)).toFixed(2)}" stroke="${CZARNY}" stroke-width="2.2" stroke-linecap="round"/>
  <circle cx="${c}" cy="${c}" r="3" fill="${ZLOTY}" stroke="${CZARNY}" stroke-width="1"/>
</svg>`;
}

QRCode.toString(ADRES, { type: 'svg', errorCorrectionLevel: 'M', margin: 0, color: { dark: CZARNY, light: '#ffffff' } }).then(qr => {
  qr = qr.replace('<svg ', '<svg width="100%" height="100%" ');
  const html = `<!doctype html>
<html lang="pl"><head><meta charset="utf-8"><title>Chronos Ekspres — wizytówka</title>
<style>
  @page { size: 85mm 55mm; margin: 0; }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { font-family: 'Segoe UI', Arial, sans-serif; color: ${CZARNY}; background: #fff; }
  .karta { width: 85mm; height: 55mm; position: relative; overflow: hidden; page-break-after: always; background: #fff; }
  @media screen { body { background: #ddd; padding: 10mm; } .karta { margin-bottom: 8mm; box-shadow: 0 1px 6px rgba(0,0,0,.3); } }
  .pasek { position: absolute; left: 0; right: 0; bottom: 0; height: 2.2mm; background: ${CZARNY}; }
  .pasek::before { content: ''; position: absolute; left: 0; right: 0; top: -0.8mm; height: 0.8mm; background: ${ZLOTY}; }
  /* przód */
  .logo { position: absolute; left: 5mm; top: 5mm; }
  .nazwa { position: absolute; left: 25mm; top: 6.2mm; }
  .nazwa b { display: block; font-size: 15pt; letter-spacing: 1.6pt; font-weight: 700; line-height: 1; }
  .nazwa span { display: block; font-size: 7.4pt; letter-spacing: 5.2pt; color: ${ZLOTY}; font-weight: 600; margin-top: 1.3mm; }
  .motto { position: absolute; left: 5mm; top: 26mm; font-size: 6.6pt; font-style: italic; color: #555; }
  .tel { position: absolute; left: 5mm; top: 33mm; font-size: 6pt; color: #555; letter-spacing: .4pt; }
  .tel b { display: block; font-size: 12pt; color: ${CZARNY}; letter-spacing: 1.2pt; margin-top: .6mm; }
  .qr { position: absolute; right: 5mm; top: 19mm; width: 23mm; height: 23mm; }
  .qrpod { position: absolute; right: 5mm; top: 43.2mm; width: 23mm; text-align: center; font-size: 5.2pt; letter-spacing: .3pt; color: #555; }
  /* tył */
  /* tył: układ pionowy (55 × 85 mm obrócone na kartce) — duży zegar, pod nim nazwa */
  .tyl .pion { position: absolute; width: 55mm; height: 85mm; left: 15mm; top: -15mm; transform: rotate(-90deg); display: flex; flex-direction: column; align-items: center; justify-content: center; padding-bottom: 6mm; }
  .tyl .pion b { font-size: 15pt; letter-spacing: 3pt; margin-top: 4mm; line-height: 1; }
  .tyl .pion span { font-size: 7pt; letter-spacing: 4.2pt; color: ${ZLOTY}; font-weight: 600; margin-top: 1.6mm; padding-left: 4.2pt; }
</style></head><body>
<div class="karta">
  <div class="logo">${logo('17mm')}</div>
  <div class="nazwa"><b>CHRONOS</b><span>EKSPRES</span></div>
  <div class="motto">Doręczamy na czas. Każdy czas.</div>
  <div class="tel">pytania o przesyłkę<b>${TEL}</b></div>
  <div class="qr">${qr}</div>
  <div class="qrpod">śledź przesyłkę</div>
  <div class="pasek"></div>
</div>
<div class="karta tyl">
  <div class="pion">
    ${logo('40mm')}
    <b>CHRONOS</b><span>EKSPRES</span>
    <div class="pasek"></div>
  </div>
</div>
</body></html>`;
  const out = path.join(__dirname, 'wizytowka.html');
  fs.writeFileSync(out, html);
  console.log('zapisano', out, '| QR:', ADRES);
});
