// REBIRTH — podgląd i kontrola kolizji 6 ścianek
// MODE = "zamkniete" (sześciokąt), "mata" (rozłożone), "kolizja" (część wspólna dwóch sąsiednich ścianek
// w pozycji zamkniętej; pusty wynik = brak kolizji)
use <scianka.scad>

MODE = "zamkniete";
W = 100; T = 6; R = T / 2;   // muszą być takie same jak w scianka.scad

// położenie ścianki k w zamkniętym sześciokącie (oś pudełka wzdłuż Y, sześciokąt w płaszczyźnie XZ)
module na_miejscu(k) {
  a = 60 * k + 120;               // kierunek krawędzi od narożnika k do k+1
  P = [W * cos(60 * k), W * sin(60 * k)];
  e = [cos(a), sin(a)];
  n = [-sin(a), cos(a)];          // normalna do środka = wierzch ścianki
  multmatrix([[e[0], 0, n[0], P[0] - R * n[0]],
              [0,    1, 0,    0],
              [e[1], 0, n[1], P[1] - R * n[1]],
              [0,    0, 0,    1]]) children();
}

if (MODE == "zamkniete") for (k = [0 : 5]) na_miejscu(k) color(k % 2 ? "BurlyWood" : "Peru") scianka();
if (MODE == "mata") for (k = [0 : 5]) translate([k * W, 0, 0]) color(k % 2 ? "BurlyWood" : "Peru") scianka();
if (MODE == "kolizja") intersection() { na_miejscu(0) scianka(); na_miejscu(1) scianka(); }
