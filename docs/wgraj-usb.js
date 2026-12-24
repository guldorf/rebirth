// REBIRTH — wgrywanie programu testowego na ESP32-S3 kablem USB prosto ze strony (Web Serial, Chrome/Edge na komputerze).
// Pliki i adresy: docs/firmware/wersja.json (program testowy, esp32/zbuduj.ps1) i wersja_gra.json (program gry, esp32/zbuduj_gra.ps1). Pamięć ustawień ESP (sieć Wi-Fi, nazwa płytki) zostaje.
// Biblioteka: esptool-js 0.7.1 (Espressif, Apache-2.0) — docs/lib.
const WgrajUSB = (() => {
  const spij = ms => new Promise(r => setTimeout(r, ms));
  function md5(b) {                       // Uint8Array → hex (sprawdzenie, czy w ESP jest dokładnie to, co wysłane)
    const S = [7, 12, 17, 22, 5, 9, 14, 20, 4, 11, 16, 23, 6, 10, 15, 21], K = Array.from({ length: 64 }, (_, i) => Math.floor(Math.abs(Math.sin(i + 1)) * 2 ** 32) | 0);
    const n = ((b.length + 8 >> 6) + 1) * 64, m = new Uint8Array(n), v = new DataView(m.buffer); m.set(b); m[b.length] = 0x80;
    v.setUint32(n - 8, b.length * 8 >>> 0, true); v.setUint32(n - 4, Math.floor(b.length / 2 ** 29), true);
    let h = [0x67452301, 0xefcdab89 | 0, 0x98badcfe | 0, 0x10325476];
    for (let o = 0; o < n; o += 64) {
      let [A, B, C, D] = h;
      for (let i = 0; i < 64; i++) {
        const r = i >> 4, f = r === 0 ? (B & C) | (~B & D) : r === 1 ? (D & B) | (~D & C) : r === 2 ? B ^ C ^ D : C ^ (B | ~D);
        const g = r === 0 ? i : r === 1 ? (5 * i + 1) % 16 : r === 2 ? (3 * i + 5) % 16 : (7 * i) % 16;
        const x = (A + f + K[i] + v.getInt32(o + g * 4, true)) | 0, s = S[r * 4 + i % 4];
        A = D; D = C; C = B; B = (B + (x << s | x >>> 32 - s)) | 0;
      }
      h = [h[0] + A | 0, h[1] + B | 0, h[2] + C | 0, h[3] + D | 0];
    }
    return h.map(x => [0, 8, 16, 24].map(s => (x >>> s & 255).toString(16).padStart(2, '0')).join('')).join('');
  }
  async function pobierz(lista) {              // wszystkie pliki najpierw — dopiero potem cokolwiek dotyka ESP
    const j = await fetch('firmware/' + lista, { cache: 'no-store' }).then(r => { if (!r.ok) throw new Error('nie mogę pobrać firmware/' + lista + ' (' + r.status + ')'); return r.json(); });
    for (const p of j.pliki) {
      const r = await fetch('firmware/' + p.plik + '?v=' + p.md5, { cache: 'no-store' }); if (!r.ok) throw new Error('nie mogę pobrać ' + p.plik + ' (' + r.status + ')');
      p.dane = new Uint8Array(await r.arrayBuffer());
      if (p.dane.length !== p.rozmiar || md5(p.dane) !== p.md5) throw new Error('plik ' + p.plik + ' jest niepełny albo strona się właśnie odświeża — spróbuj za 10 minut');
    }
    return j;
  }
  // port: SerialPort (zamknięty); naStan(tekst, ułamek 0–1 albo null). Zwraca wersję programu.
  const restart = async tr => { await tr.setDTR(false); await tr.setRTS(true); await spij(120); await tr.setRTS(false); };   // RTS = EN, bez trybu wgrywania
  async function wgraj(port, naStan, lista = 'wersja.json') {
    naStan('pobieram program…', 0);
    const [{ ESPLoader, Transport }, fw] = await Promise.all([import('./lib/esptool-js-0.7.1.js'), pobierz(lista)]);
    const dziennik = []; const zapisz = t => { if (t && t.trim()) { dziennik.push(t.trim()); if (dziennik.length > 40) dziennik.shift(); } };
    const tr = new Transport(port, false); tr.trace = zapisz;
    try {
      naStan('łączę z ESP…', 0);
      // stała prędkość 115200: wolniej przez gniazdo COM (ok. minuty), ale bez ponownego otwierania portu w trakcie
      const l = new ESPLoader({ transport: tr, baudrate: 115200, romBaudrate: 115200, terminal: { clean() {}, writeLine: zapisz, write: zapisz } });
      try { await l.main(); } catch (e) { const b = new Error(e.message); b.polaczenie = !l.chip; throw b; }
      if (l.chip.CHIP_NAME !== fw.chip) { await restart(tr); const b = new Error('to jest ' + l.chip.CHIP_NAME + ', a program jest dla ' + fw.chip + '. Na płytce nic się nie zmieniło.'); b.zlyUklad = true; throw b; }
      const razem = fw.pliki.reduce((s, p) => s + p.rozmiar, 0);
      await l.writeFlash({
        fileArray: fw.pliki.map(p => ({ data: p.dane, address: p.adres })), flashSize: 'keep', flashMode: 'keep', flashFreq: 'keep', eraseAll: false, compress: true, calculateMD5Hash: md5,
        reportProgress: (i, n, z) => { const u = (fw.pliki.slice(0, i).reduce((s, p) => s + p.rozmiar, 0) + fw.pliki[i].rozmiar * n / z) / razem; naStan('wgrywam ' + fw.wersja + '… ' + Math.floor(u * 100) + ' % — nie odłączaj kabla', u); }
      });
      naStan('uruchamiam ESP…', 1);
      await restart(tr);
      return fw.wersja;
    } catch (e0) { const e = /MD5/.test(e0.message) ? new Error('dane w ESP nie zgadzają się z wysłanymi') : e0; e.dziennik = dziennik; throw e; } finally { try { await tr.disconnect(); } catch (e) {} }
  }
  return { wgraj, md5, wersja: (lista = 'wersja.json') => fetch('firmware/' + lista, { cache: 'no-store' }).then(r => r.json()).then(j => j.wersja) };
})();
