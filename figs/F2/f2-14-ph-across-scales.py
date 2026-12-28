"""F2, Chapter 14, fig:ph-across-scales. A pH ladder of living fluids and their surroundings."""

from _f2_14 import CODE, acid_colour, w
from _f2_kit import lines
from bhb.figlib import figure

STEP = 0.205          # inches for one unit of pH
MARKS = [(2, 2, "stomach contents"), (5, 5, "lysosome inside the cell"), (7.2, 6.4, "cell cytoplasm"), (7.4, 7.3, "blood"),
         (8, 8.2, "small intestine"), (8.1, 9.1, "ocean surface"), (8.5, 10, "pancreatic fluid")]


@figure("f2-14-ph-across-scales", size=(w(0.85), 3.4),
        alt="A vertical pH ladder from 0 at the bottom to 14 at the top, with living fluids and surroundings marked at"
            " their pH. Near the bottom, stomach contents at pH 2 and lysosome inside the cell at pH 5. In the middle,"
            " ocean surface at pH 8.1, blood at pH 7.4, and the cell cytoplasm at pH 7.2, all close together and"
            " marked as tightly held. Near the top, the small intestine at pH 8 and pancreatic fluid at pH 8.5. A"
            " bracket on the right marks the narrow band from 7 to 8 as the range of most life.")
def ph_across_scales(c):
    for i in range(56):
        a = i / 4
        c.polygon([(-0.1, a * STEP), (0.1, a * STEP), (0.1, (a + 0.27) * STEP), (-0.1, (a + 0.27) * STEP)],
                  fill=acid_colour(a + 0.125), color=None)
    c.polygon([(-0.1, 0), (0.1, 0), (0.1, 14.02 * STEP), (-0.1, 14.02 * STEP)], width=1.0)
    c.label((0, 14 * STEP + 0.03), r"\mathrm{pH}", pos="above")
    for ph in range(0, 15, 2):
        c.tick((-0.1, ph * STEP), (1, 0), length=3.0)
        c.text((-0.14, ph * STEP), str(ph), pos="left")
    for ph, high, words in MARKS:
        c.path([(0, ph * STEP), (0.16, ph * STEP), (0.42, high * STEP), (0.5, high * STEP)], width=0.8)
        c.point((0, ph * STEP), color="ink", r=2.0)
        c.text((0.54, high * STEP), str(ph), pos="right", color="accent")
        c.text((0.84, high * STEP), words, pos="right")
    c.brace((-0.42, 7 * STEP), (-0.42, 8 * STEP))
    lines(c, (-0.6, 7.5 * STEP), r"most life:\\held tightly\\from 7 to 8", pos="left")
