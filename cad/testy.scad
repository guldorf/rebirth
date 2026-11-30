// REBIRTH — małe wydruki testowe, zanim pójdą duże części
// openscad -o stl/test_magnesy.stl   -D 'CO="magnesy"' testy.scad   — luz gniazd na magnesy
// openscad -o stl/test_trzpien_D.stl -D 'CO="trzpien"' testy.scad   — trzpień D + piasty o różnych luzach
// openscad -o stl/test_kola_para.stl -D 'CO="para"'    testy.scad   — płytka z 2 trzpieniami pod koła 1 i 2
// openscad -o stl/test_stopa_totemu.stl -D 'CO="stopa"' testy.scad  — stopa Ø44 + pole z wgłębieniem Ø46

CO = "magnesy";
$fn = 64;
D_PIN = 5.0;    // trzpień jak wałek silnika: Ø5, ścięcie 0,5 mm
FLAT  = 2.0;

module napis(t, s = 4) { linear_extrude(0.6) text(t, size = s, halign = "center", valign = "center", font = "Liberation Sans:style=Bold"); }
module dshape(d, flat) { intersection() { circle(d = d); translate([-d, -d]) square([d + flat, 2 * d]); } }

// 1) gniazda na magnesy: 3 rozmiary × 3 luzy, głębokość = grubość magnesu + 0,2
module magnesy() {
  sets = [[4, 2], [6, 3], [10, 3]];
  luz = [0.1, 0.2, 0.3];
  difference() {
    cube([100, 62, 6]);
    for (i = [0 : 2], j = [0 : 2]) let (d = sets[i][0] + luz[j], h = sets[i][1] + 0.2) {
      translate([18 + j * 30, 12 + i * 19, 6 - h]) cylinder(d = d, h = h + 0.01);
      translate([18 + j * 30 + (sets[i][0] / 2 + 5), 12 + i * 19, 5.4]) napis(str("+", luz[j]), 3);
    }
  }
}

// 2) trzpienie D drukowane + piasty z otworem D 5,2 / 5,3 / 5,4 (koło ma 5,3)
module trzpien() {
  cube([60, 20, 3]);
  for (i = [0 : 2]) translate([10 + i * 20, 10, 3]) linear_extrude(12) dshape(D_PIN, FLAT);
  for (i = [0 : 2]) translate([10 + i * 20, 40, 0]) difference() {
    cylinder(r = 9, h = 6);
    translate([0, 0, -1]) linear_extrude(8) dshape(5.2 + i * 0.1, FLAT + 0.1 + i * 0.05);
    translate([0, -6.5, 5.4]) napis(str(5.2 + i * 0.1), 3);
  }
}

// 3) para kół 1 (24 z) i 2 (36 z): trzpienie w odległości 24 + 36 = 60 mm (moduł 2)
module para() {
  difference() { translate([-30, -35, 0]) cube([120, 70, 3]); translate([30, -28, 2.4]) napis("1 <-60mm-> 2", 4); }
  for (x = [0, 60]) translate([x, 0, 3]) linear_extrude(10) dshape(D_PIN, FLAT);
}

// 4) stopa totemu Ø44 z gniazdem 10×3 i pole na blacie z wgłębieniem Ø46 × 1
module stopa() {
  difference() { cylinder(d = 44, h = 7); translate([0, 0, -0.01]) cylinder(d = 10.3, h = 3.2); }
  translate([60, 0, 0]) difference() { translate([-30, -30, 0]) cube([60, 60, 4]); translate([0, 0, 3]) cylinder(d = 46, h = 1.1); }
}

if (CO == "magnesy") magnesy();
if (CO == "trzpien") trzpien();
if (CO == "para") para();
if (CO == "stopa") stopa();
