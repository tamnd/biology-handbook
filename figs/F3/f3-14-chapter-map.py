"""F3, Chapter 14, fig:f3-14-chapter-map. The eight stops of the chapter: four with pairs of electrons, four with
single ones."""

from _f3_14 import turning
from _f3_kit import CODE, Mol, Part, chapter_map, dots, f, hexagon, inch, push  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-14-chapter-map",
    size=(5.02, 3.3),
    alt="A path with eight stops in two rows of four. The top row, in blue and headed the two-electron world:"
    " counting the oxidation level, a carbon with its double bond to oxygen marked; oxidation and"
    " reduction, an up arrow and a down arrow; the redox steps of life, a stair with an arrow going up;"
    " the hydride currency, an H with two dots moving to a ring. The bottom row, in red and headed the"
    " one-electron world: the unpaired electron, a single dot on an atom; the radical chain, a loop of"
    " three arrows; oxygen and reactive species, an O2 with two dots; the antioxidant, a small ring inside"
    " the loop that stops it.")
def draw_chapter_map(c):
    inch(c)

    def count(p, color):
        Mol(p, (0, -0.02), "C:C 0,0; O:O C 90 =; C1 C 210; C2 C 330", b=0.2, width=1.1, hi="O C=O", tone="dna")

    def updown(p, color):
        p.arrow((-0.1, -0.18), (-0.1, 0.18), width=1.6, color="accent")
        p.arrow((0.1, 0.18), (0.1, -0.18), width=1.6, color="dna")

    def climb(p, color):
        p.polyline(
            [(-0.24, -0.16), (-0.08, -0.16), (-0.08, -0.01), (0.08, -0.01), (0.08, 0.14), (0.24, 0.14)],
            width=1.5,
            color="dna",
        )
        p.arrow((-0.18, 0.0), (0.02, 0.2), width=1.1)

    def coin(p, color):
        p.label((-0.17, 0.06), r"\mathrm{H}", pos="center", color="accent")
        dots(p, (-0.17, 0.17), 90, "accent")
        hexagon(p, (0.13, -0.08), 0.12, width=1.1)
        push(p, (-0.09, 0.13), (0.12, 0.07), bend=0.06, width=0.9)

    def alone(p, color):
        p.circle((-0.03, 0), 0.12, fill=tint("ink", 0.85), color="ink", width=1.0)
        p.point((0.15, 0), color="accent", r=2.0)

    def rounds(p, color):
        turning(p, (0, 0), 0.18, width=1.3)

    def air(p, color):
        p.label((0, -0.02), f("O2"), pos="center")
        for x in (-0.16, 0.16):
            p.point((x, 0.0), color="accent", r=1.7)

    def halt(p, color):
        turning(p, (0, 0), 0.18, color="muted", width=1.0)
        hexagon(p, (0, 0), 0.1, width=1.2, color="dna", fill=tint("dna", 0.7))

    up, down = Part(c, (0.63, 0.75)), Part(c, (0.63, -0.75))
    for y, words, col in ((1.23, "the two-electron world", "dna"), (-0.27, "the one-electron world", "accent")):
        c.text((2.51, y), words, pos="center", color=col)
    chapter_map(
        up,
        [
            ("Counting the|oxidation level", count, "dna"),
            ("Oxidation and|reduction", updown, "dna"),
            ("The redox|steps of life", climb, "dna"),
            ("The hydride|currency", coin, "dna"),
        ],
        width=5.02,
        r=0.33,
    )
    chapter_map(
        down,
        [
            ("The unpaired|electron", alone, "accent"),
            ("The radical|chain", rounds, "accent"),
            ("Oxygen and|reactive species", air, "accent"),
            ("The antioxidant", halt, "accent"),
        ],
        width=5.02,
        r=0.33,
    )
