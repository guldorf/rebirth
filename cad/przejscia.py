# REBIRTH — przejścia przewodów przez długie zawiasy blatu 1|2 i 2|3 (2027-01-01, pytanie autora: „nie mam tam żadnych wycięć na kable”).
#   2|3: serwo klapy nieba (3 żyły)  — otwór Ø5 w wierzchu segmentu 3 pod klapą → wnęka segmentu 3 → zawias → segment 2 → wieża
#   1|2: zasilanie schowka z trybami (5 V i GND) — wieża → segment 2 → zawias → korytarz segmentu 1 → zawias 1|5 → schowek
# Ostatni knykieć (y 270…300) przy krawędzi x = W ma okno Y_P na wysokości osi; przewód zgina się wokół osi, więc przy składaniu (0…60°)
# się nie naciąga. Otwarty do góry jest tylko wąski wycinek za osią (od strony blatu); z zewnątrz pudełka nic nie widać.
# Oś (filament) kończy się na y = OS_K, dalej jest zaślepka. Na gotowym wydruku: wiertło Ø3,5 poziomo od krawędzi, z = 3.
import manifold3d as m3
from wymiary import W
T, PAS = 6.0, 6.4
Y_P = (281.5, 287.5)                     # okno: y od–do
Z_P = (1.6, 4.4)                         # wysokość = wnęka segmentów
OS_K = 279.5
OTW_SERWA = (96.0, 60.0, 2.5)            # otwór Ø5 w wierzchu segmentu 3, pod klapą nieba (x, y, r)


def pudlo(x0, x1, y0, y1, z0, z1): return m3.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def okno_knykcia(gleb):                  # krawędź x = W: od osi „gleb” mm w głąb + wycinek 0…60° za osią
    m = pudlo(W - gleb, W + 0.01, *Y_P, *Z_P)
    s = [pudlo(0, 6, *Y_P, Z_P[0] - T / 2, Z_P[1] - T / 2).rotate([0, -k, 0]) for k in range(0, 64, 3)]
    return m + m3.Manifold.batch_boolean(s, m3.OpType.Add).translate([W, 0, T / 2])


def zaslepka():                          # za końcem osi
    return m3.Manifold.cylinder(Y_P[0] - OS_K, 1.3, 1.3, 24).rotate([-90, 0, 0]).translate([W, OS_K, T / 2])


def okno_krawedzi(gleb): return pudlo(-1, gleb, *Y_P, *Z_P)          # krawędź x = 0 (sąsiad nie ma tu knykcia)


def kanal_seg2():                        # segment 2, prawy tył: z okna 2|3 obok języczka wierzchu do wnęki
    return okno_knykcia(10.8) + pudlo(W - 10.8, W - PAS, 262.0, Y_P[1], *Z_P)


def wiazka(kat, gleb=12.0, w=4.4, h=2.1):
    """przewody (3 × Ø1,3 obok siebie albo 2 × Ø2,1) przez zawias na x = W złożony o kąt"""
    y0 = sum(Y_P) / 2 - w / 2
    k = lambda x: m3.Manifold.cylinder(w, h / 2, h / 2, 24).rotate([-90, 0, 0]).translate([x, y0, 0])
    a = m3.Manifold.batch_hull([k(-9.0), k(0)]); b = m3.Manifold.batch_hull([k(0), k(gleb)]).rotate([0, -kat, 0])
    return (a + b).translate([W, 0, T / 2])


def zloz(m, kat): return m.translate([0, 0, -T / 2]).rotate([0, -kat, 0]).translate([W, 0, T / 2])   # segment po prawej złożony do środka
