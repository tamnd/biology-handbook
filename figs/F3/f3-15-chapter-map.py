"""F3, Chapter 15, fig:f3-15-chapter-map. The six stops of the chapter, from the one plan to the four families."""

from _f3_15 import lipid, pent, ring
from _f3_kit import CODE, Mol, chapter_map, f, inch  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-15-chapter-map", size=(5.02, 1.8),
        alt="A path with six stops, left to right. The plan, a single unit joining to a chain with a water"
            " molecule leaving. Carbohydrates, two sugar rings joined through an oxygen. Lipids, a fatty acid tail"
            " and an ester, with a short bilayer drawn beside it. Proteins, two amino acids joined at a"
            " carbon-to-nitrogen bond. Nucleic acids, a sugar-phosphate backbone with two bases. The last stop,"
            " the four families on one small table. Each stop is labelled, and the plan at the start is drawn a"
            " little larger.")
def draw_chapter_map(c):
    inch(c)
    def plan(p, color):
        for x in (-0.15, 0.07):
            p.circle((x, -0.06), 0.09, fill=tint("protein", 0.6), color="ink", width=0.9)
        p.segment((-0.06, -0.06), (-0.02, -0.06), color="accent", width=1.5)
        p.label((0.08, 0.17), f("H2O"), pos="center", color="water")

    def rings(p, color):
        p.path([(-0.06, -0.02), (0, -0.09), (0.06, -0.02)], color="accent", width=1.4)
        for x in (-0.15, 0.15):
            ring(p, (x, 0.0), 0.1)
        p.point((0, -0.09), color="accent", r=1.6)

    def fats(p, color):
        for i in range(4):
            x = -0.165 + 0.11 * i
            lipid(p, (x, 0.17), 90, s=0.62, n=5)
            lipid(p, (x, -0.17), 270, s=0.62, n=5)

    def peptide(p, color):
        Mol(p, (-0.07, -0.04), "C:C 0,0; O:O C 90 =; N:N C 0 - 1.1; C1 C 210", b=0.17, width=1.1, hi="C-N")

    def strand(p, color):
        for y in (0.13, -0.13):
            pent(p, (-0.05, y), 0.08)
            p.rounded_rect(0.07, y - 0.045, 0.2, y + 0.045, 0.02, fill=tint("rna", 0.75), color="ink", width=0.7)
            p.segment((0.025, y), (0.07, y), width=0.9)
        p.polyline([(-0.12, 0.15), (-0.18, 0.02), (-0.12, -0.11)], color="accent", width=1.3)
        p.circle((-0.18, 0.02), 0.045, fill=tint("energy", 0.6), color="ink", width=0.7)

    def table(p, color):
        p.rounded_rect(-0.19, -0.17, 0.19, 0.17, 0.02, color=color, width=1.1)
        for y in (-0.085, 0, 0.085):
            p.segment((-0.19, y), (0.19, y), color=color, width=0.8)
        p.segment((-0.04, -0.17), (-0.04, 0.17), color=color, width=0.8)

    chapter_map(c, [("The plan", plan), ("Carbo-|hydrates", rings), ("Lipids", fats), ("Proteins", peptide), ("Nucleic|acids", strand), ("The four|families", table)], width=5.02, r=0.33)
