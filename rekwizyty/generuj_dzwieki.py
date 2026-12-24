# REBIRTH — dźwięki na kartę microSD do DFPlayera w wieży → rekwizyty/karta_sd/mp3/0001.mp3 … 0013.mp3
# Numery jak enum Dzwiek w esp32/rebirth_gra/gra.h. Na kartę (FAT32) skopiować cały folder „mp3”.
# Wszystko jest syntezą (bez cudzych nagrań); 5–7 to istniejący głos teleportu z docs/audio.
# Uruchomienie: pip install numpy lameenc, potem  python rekwizyty/generuj_dzwieki.py
import os, wave, numpy as np, lameenc
TU = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(TU, 'karta_sd', 'mp3'); AUD = os.path.join(TU, '..', 'docs', 'audio')
SR = 44100; rng = np.random.default_rng(5)
t_ = lambda s: np.arange(int(SR * s)) / SR
def pas(x, lo, hi):                                   # filtr pasmowy (FFT)
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f > hi)] = 0; return np.fft.irfft(X, len(x))
def dzwon(f, s, wsp=((1, 1, 1), (2.01, .5, .7), (2.76, .35, .5), (5.4, .15, .25)), tau=.45):
    t = t_(s); return sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t / (tau * d)) for k, a, d in wsp)
def razem(s, *czesci):                                # (początek w s, próbki, głośność)
    x = np.zeros(int(SR * s))
    for od, y, g in czesci:
        i = int(od * SR); n = min(len(y), len(x) - i)
        if n > 0: x[i:i + n] += g * y[:n]
    return x
def ton(f, s):                                        # ton o zmiennej częstotliwości (tablica albo liczba)
    return np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, int(SR * s))) / SR)
def brzeg(x, a=.01, z=.05):
    n, m = int(SR * a), int(SR * z); x = x.copy(); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m); return x
def stuk(f, s=.09): t = t_(s); return (np.sin(2 * np.pi * f * t) + .7 * pas(rng.normal(size=len(t)), f, f * 5)) * np.exp(-t / .013)
def wav(n):
    w = wave.open(os.path.join(AUD, n)); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; k = SR / w.getframerate(); w.close()
    return np.interp(np.arange(int(len(x) * k)) / k, np.arange(len(x)), x)
def buczenie(s, f=55):
    t = t_(s); return (ton(f, s) + .6 * ton(f * 2.003, s) + .35 * ton(f * 3.01, s) + .25 * pas(rng.normal(size=len(t)), 60, 400)) * (.8 + .2 * np.sin(2 * np.pi * t / 1.6))
def kogut():                                          # „ku-ku-ry-kuu”: cztery sylaby z bogatymi alikwotami i chrypką
    x = np.zeros(int(SR * 3.1)); od = 0
    for f0, f1, f2, s, p in ((520, 760, 700, .22, .06), (640, 900, 820, .24, .05), (800, 1080, 980, .34, .05), (900, 1120, 520, 1.35, 0)):
        n = int(SR * s); u = np.linspace(0, 1, n); f = np.where(u < .25, f0 + (f1 - f0) * u / .25, f1 + (f2 - f1) * ((u - .25) / .75) ** 2.2)
        f = f * (1 + .012 * np.sin(2 * np.pi * 28 * u * s)); faza = 2 * np.pi * np.cumsum(f) / SR
        y = sum(np.sin(faza * k) * w for k, w in ((1, .5), (2, 1), (3, .8), (4, .45), (5, .3), (6, .15))) * (1 + .25 * pas(rng.normal(size=n), 20, 200) * 3)
        i = int(od * SR); x[i:i + n] += brzeg(y * np.sin(np.pi * u ** .6) ** .5, .015, .06); od += s + p
    return x
def serce():
    def b(f, s, g): t = t_(s); return g * np.sin(2 * np.pi * (f * t + 18 * (1 - np.exp(-t / .03)) * .03)) * np.exp(-t / .09)
    return razem(.9, (0, b(58, .4, 1), 1), (.24, b(48, .45, .8), 1), (0, stuk(110, .06), .25))
def rozruch():                                        # 3,4 s narasta, potem przygaśnięcia jak światło i cisza (razem 5,6 s)
    x = np.zeros(int(SR * 5.6)); n = int(SR * 3.4); u = np.linspace(0, 1, n)
    x[:n] = (ton(45 + 75 * u ** 2, 3.4) + .5 * ton(90 + 330 * u ** 2, 3.4) + .3 * pas(rng.normal(size=n), 80, 900)) * u ** 1.3
    m = len(x) - n; v = np.linspace(0, 1, m); y = (ton(120 * (1 - v) ** 1.6 + 25, m / SR) + .4 * ton(410 * (1 - v) ** 2 + 30, m / SR)) * (1 - v) ** 1.4
    tt = np.arange(m) / SR; moc = np.select([tt < .22, tt < .52, tt < .7, tt < 1.05, tt < 1.25, tt < 1.7], [.3, 1, .25, .9, .2, .6], .25)
    moc = np.convolve(moc, np.ones(800) / 800, 'same'); x[n:n + len(y)] = (y * moc[:len(y)]); return razem(5.6, (0, x, 1), (3.4, stuk(70, .3), .9))
D = {
    1: ('gong', brzeg(dzwon(523, .95, tau=.3)), .5), 2: ('błąd', brzeg(sum(ton(f, .85) + .33 * ton(3 * f, .85) + .2 * ton(5 * f, .85) for f in (110, 117))), .6),
    3: ('mechanizm', razem(1, (0, stuk(420), .8), (.16, pas(rng.normal(size=int(SR * .5)), 300, 2500) * np.sin(2 * np.pi * 21 * t_(.5)) ** 2, .35), (.72, stuk(180, .2), 1)), .7),
    4: ('krok zaliczony', brzeg(razem(1.9, (0, stuk(160, .2), .8), (.01, dzwon(196, 1.8, tau=.6), 1))), .7),
    5: ('teleport: odbiór', wav('teleport_1_odbior.wav'), .9), 6: ('teleport: przesył', wav('teleport_2_przesyl.wav'), .8), 7: ('teleport: dotarła', wav('teleport_3_dotarla.wav'), .9),
    8: ('pianie koguta', kogut(), .7), 9: ('klik korby', stuk(1400, .07), .5), 10: ('rozruch i awaria', brzeg(rozruch()), .85), 11: ('awaria (zapas)', brzeg(rozruch()[int(SR * 3.4):]), .8),
    12: ('reaktor buczy', brzeg(buczenie(6), .8, 1.5), .7), 13: ('uderzenie serca', brzeg(serce(), .002), .95),
}
os.makedirs(OUT, exist_ok=True)
for nr, (co, x, g) in D.items():
    x = x / np.abs(x).max() * g; e = lameenc.Encoder(); e.set_bit_rate(96); e.set_in_sample_rate(SR); e.set_channels(1); e.set_quality(3); e.silence()
    d = bytes(e.encode((x * 32767).astype(np.int16).tobytes()) + e.flush()); open(os.path.join(OUT, f'{nr:04d}.mp3'), 'wb').write(d)
    print(f'{nr:04d}.mp3  {len(x) / SR:5.2f} s  {len(d) // 1024:4d} kB  {co}')
