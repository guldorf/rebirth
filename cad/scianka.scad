// REBIRTH — ścianka pudełka z zawiasem (6 jednakowych sztuk)
// Druk na płasko: wierzch (z = T) to blat maty, spód to zewnętrzna strona pudełka.
// Jedna ścianka ma knykcie na obu długich krawędziach, na przemian:
// lewa krawędź segmenty parzyste, prawa nieparzyste -> dowolne dwie ścianki zazębiają się ze sobą.
// Oś zawiasu leży w połowie grubości; knykieć ma średnicę = grubość, więc po rozłożeniu blat jest równy.
// Przez knykcie przechodzi oś: filament 1,75 mm albo pręt mosiężny 2 mm.

L    = 300;   // długość ścianki (wzdłuż osi zawiasu), mm
W    = 110;   // rozstaw osi zawiasów = bok sześciokąta, mm (autor 2026-12-24: 100 → 110; = cad/wymiary.py)
T    = 6;     // grubość ścianki, mm
N    = 10;    // liczba segmentów zawiasu na długości (parzysta)
GAP  = 0.4;   // luz między segmentami wzdłuż osi
CLR  = 0.4;   // luz między knykciem a krawędzią sąsiedniej ścianki
PIN  = 2.3;   // otwór na oś (autor 2026-12-18: 2,2 → 2,3 — filament 1,75 łatwiej przechodzi przez długą ściankę)
ZASL = 5;     // zaślepka: ostatnie ZASL mm otworu w ostatnim knykciu (koniec y = L) bez otworu -> filament blokuje się z jednej strony (2026-12-05); 0 = na wylot
$fn  = 48;

R   = T / 2;
SEG = L / N;
E   = R + CLR;  // krawędź płyty odsunięta od osi

module knuckle_row(x_axis, parity, side) {
  // side = +1: płyta po prawej stronie osi (lewa krawędź ścianki), -1: po lewej (prawa krawędź)
  for (i = [0 : N - 1]) if (i % 2 == parity) {
    y0 = i * SEG + (i == 0 ? 0 : GAP / 2);
    y1 = (i + 1) * SEG - (i == N - 1 ? 0 : GAP / 2);
    translate([x_axis, y0, R]) rotate([-90, 0, 0]) cylinder(r = R, h = y1 - y0);
    translate([side > 0 ? x_axis : x_axis - E, y0, 0]) cube([E, y1 - y0, T]);
  }
}

module scianka() {
  difference() {
    union() {
      translate([E, 0, 0]) cube([W - 2 * E, L, T]);
      knuckle_row(0, 0, +1);
      knuckle_row(W, 1, -1);
    }
    // otwór osi: lewa krawędź na wylot; prawa (z ostatnim knykciem na końcu y = L) kończy się ZASL mm przed końcem.
    // Zaślepiony koniec = TYŁ pudełka (strona bez zamka) — oś szóstego szwu zawleczka wyciąga z przodu (y = 0).
    translate([0, -1, R]) rotate([-90, 0, 0]) cylinder(d = PIN, h = L + 2);
    translate([W, -1, R]) rotate([-90, 0, 0]) cylinder(d = PIN, h = L + 1 - ZASL);
    // znaczek „tył”: płytkie nacięcie 0,4 mm na czole ścianki przy zaślepionym końcu (środek szerokości)
    translate([W / 2 - 4, L - 0.4, T / 2 - 0.5]) cube([8, 1, 1]);
  }
}

scianka();
