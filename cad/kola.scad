// REBIRTH — 6 kół zębatych do schowka (krok 9)
// Zęby ewolwentowe, moduł 2 mm, kąt przyporu 20°. Liczba zębów = średnica podziałowa / 2,
// więc odległość osi sąsiednich trzpieni = suma promieni podziałowych (patrz TRZPIENIE niżej).
// Każde koło ma inne ożebrowanie, żeby gracze (i AR Konstruktora) mogli je rozpoznać.
// Otwór w kształcie D (trzpień ze ściętą stroną): koło wchodzi na trzpień tylko w jednej pozycji.
// Od spodu, w stałym miejscu obok osi (po stronie ścięcia), gniazdo na magnes 4×2 mm —
// gdy trzpień stoi w pozycji startowej, magnes trafia dokładnie nad czujnik Halla w ściance.
// Na wierzchu piasty wgłębiony trójkącik pokazuje, gdzie jest ścięcie.
// Koło 6 ma na wierzchu bolec-krzywkę, który po obrotach zwalnia zatrzask skrytki.
//
// WYCOFANE z gry (pierwiastki zamiast kół); STL usunięte 2026-12-02, w razie potrzeby wygenerować od nowa:
// Eksport jednego koła:  openscad -o stl/kolo_3.stl -D NR=3 kola.scad
// Podgląd układu:        openscad -o podglad/kola_uklad.png -D NR=0 kola.scad

NR   = 0;        // 1..6 = jedno koło do druku, 0 = układ wszystkich na ściance schowka
M    = 2;        // moduł
PA   = 20;       // kąt przyporu
T    = 6;        // grubość koła
BL   = 0.25;     // luz międzyzębny (mm na obwodzie podziałowym, razem na parę)
BORE = 5.3;      // otwór na trzpień Ø 5 mm (D: ścięcie 0,5 mm, jak wałek silnika)
FLAT = 2.15;     // odległość ścięcia od osi (wałek 2,0 + luz)
MAG_D = 4.3;     // gniazdo magnesu 4×2 mm
MAG_H = 2.2;
MAG_R = 6.2;     // odległość magnesu od osi (po stronie ścięcia)
HUB  = 9.8;      // promień piasty
$fn  = 64;

// liczba zębów, wzór ożebrowania — kolejność jak na trzpieniach 1..6
Z    = [24, 36, 20, 40, 28, 32];
WZOR = ["3 szprychy", "4 szprychy", "5 łukowych", "6 cienkich", "5 otworów", "3 okna"];

// położenie trzpieni na ukośnej ściance schowka [d, y] w mm (d = w górę ścianki, y = wzdłuż)
TRZPIENIE = [[50, 35], [98, 71], [54, 105.6], [90, 153.6], [50, 208.6], [94, 249.4]];

function invr(a) = tan(a) - a * PI / 180;                       // ewolwenta, a w stopniach, wynik w radianach
function th(rho, rb, half) = (half + invr(PA) - invr(acos(rb / rho))) * 180 / PI;

module gear2d(z) {
  r = M * z / 2; rb = r * cos(PA); ra = r + M; rf = r - 1.25 * M;
  half = PI / (2 * z) - BL / (4 * r);                           // połowa grubości zęba (kąt) na kole podziałowym
  rs = max(rb, rf);
  n = 8;
  rhos = [for (i = [0 : n]) rs + (ra - rs) * i / n];
  union() {
    circle(r = rf, $fn = z * 4);
    for (k = [0 : z - 1]) rotate(k * 360 / z) polygon(concat(
      [[(rf - 0.4) * cos(-th(rs, rb, half)), (rf - 0.4) * sin(-th(rs, rb, half))]],
      [for (rho = rhos) [rho * cos(-th(rho, rb, half)), rho * sin(-th(rho, rb, half))]],
      [for (i = [n : -1 : 0]) let(rho = rhos[i]) [rho * cos(th(rho, rb, half)), rho * sin(th(rho, rb, half))]],
      [[(rf - 0.4) * cos(th(rs, rb, half)), (rf - 0.4) * sin(th(rs, rb, half))]]));
  }
}

// wycięcia w tarczy koła między piastą a wieńcem
module okna(wzor, rin) {
  ring = rin - HUB;
  if (wzor == "3 szprychy" || wzor == "4 szprychy" || wzor == "6 cienkich") {
    ns = wzor == "3 szprychy" ? 3 : wzor == "4 szprychy" ? 4 : 6;
    w  = wzor == "6 cienkich" ? 2.4 : 4.5;
    difference() {
      circle(r = rin);
      circle(r = HUB);
      for (k = [0 : ns - 1]) rotate(k * 360 / ns) translate([0, -w / 2]) square([rin + 1, w]);
    }
  } else if (wzor == "5 łukowych") {
    difference() {
      circle(r = rin);
      circle(r = HUB);
      for (k = [0 : 4]) rotate(k * 72)
        for (j = [0 : 5]) hull() {
          for (q = [j, j + 1]) let(rr = HUB - 1 + (rin - HUB + 2) * q / 6, aa = 55 * q / 6)
            translate([rr * cos(aa), rr * sin(aa)]) circle(d = 3.6, $fn = 16);
        }
    }
  } else if (wzor == "5 otworów") {
    for (k = [0 : 4]) rotate(k * 72) translate([HUB + ring / 2, 0]) circle(d = ring * 0.8);
  } else if (wzor == "3 okna") {
    for (k = [0 : 2]) rotate(k * 120) hull() {
      translate([HUB + 2.5, 0]) circle(d = 2.5, $fn = 16);
      rotate(-38) translate([rin - 1.5, 0]) circle(d = 2.5, $fn = 16);
      rotate(38) translate([rin - 1.5, 0]) circle(d = 2.5, $fn = 16);
    }
  }
}

// otwór w kształcie D: okrąg ze ścięciem po stronie +x
module dhole() { intersection() { circle(d = BORE, $fn = 40); translate([-BORE, -BORE]) square([BORE + FLAT, 2 * BORE]); } }

module kolo(i) {
  z = Z[i - 1]; r = M * z / 2; rf = r - 1.25 * M; rin = rf - 3.5;
  difference() {
    linear_extrude(T) difference() { gear2d(z); okna(WZOR[i - 1], rin); }
    translate([0, 0, -1]) linear_extrude(T + 2) dhole();                       // otwór D
    translate([MAG_R, 0, -0.01]) cylinder(d = MAG_D, h = MAG_H, $fn = 32);       // magnes od spodu
    translate([0, 0, T - 0.6]) linear_extrude(1) translate([HUB - 3.2, 0]) polygon([[2, 0], [-1, 1.6], [-1, -1.6]]); // znak ścięcia

  }
  if (i == 6) translate([0.6 * r, 0, T]) cylinder(d = 6, h = 7);  // krzywka
}

if (NR >= 1 && NR <= 6) kolo(NR);
else {
  // układ na ściance (widok z przodu), z kątem obrotu tak, żeby zęby się zazębiały
  color("BurlyWood", 0.35) translate([0, 0, -3]) linear_extrude(3)
    polygon([[0, 0], [300, 0], [300, 173.2], [0, 173.2]]);
  for (i = [1 : 6]) {
    p = TRZPIENIE[i - 1];
    translate([p[1], p[0], 0]) rotate(i % 2 ? 0 : 180 / Z[i - 1] + (i == 2 ? 5 : 0))
      color(i % 2 ? "Goldenrod" : "DarkGoldenrod") kolo(i);
  }
}
