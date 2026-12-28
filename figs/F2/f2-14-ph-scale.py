"""F2, Chapter 14, fig:ph-scale. The pH scale with common solutions and the ten-times step."""

from _f2_14 import CODE, acid_colour, w
from bhb.figlib import figure

STEP = 0.345          # inches for one unit of pH
SOLUTIONS = [(2, 0.95, "right", "stomach acid"), (2.4, 0.75, "right", "lemon juice"), (3, 0.55, "right", "vinegar"),
             (5, 0.35, "right", "black coffee"), (7, 0.95, "right", "pure water"), (7.4, 0.75, "right", "blood"),
             (9, 0.55, "right", "baking soda"), (11, 0.35, "right", "household ammonia")]


@figure("f2-14-ph-scale", size=(w(1.0), 2.2),
        alt="A horizontal pH scale running from 0 on the left to 14 on the right, with every whole number marked. The"
            " left end is labelled acidic and the right end basic, with neutral marked at 7 in the middle. Common"
            " solutions sit at their pH: stomach acid near 2, lemon juice near 2, vinegar near 3, black coffee near 5,"
            " pure water at 7, blood at 7.4, baking soda solution near 9, and household ammonia near 11. Below the"
            " scale a note reads each step of one pH unit is a ten times change in hydrogen ions.")
def ph_scale(c):
    for i in range(56):
        a = i / 4
        c.polygon([(a * STEP, 0), ((a + 0.27) * STEP, 0), ((a + 0.27) * STEP, 0.16), (a * STEP, 0.16)],
                  fill=acid_colour(a + 0.125), color=None)
    c.polygon([(0, 0), (14.02 * STEP, 0), (14.02 * STEP, 0.16), (0, 0.16)], width=1.0)
    for ph in range(15):
        c.tick((ph * STEP, 0), (0, 1), length=3.0)
        c.text((ph * STEP, -0.04), str(ph), pos="below")
    for ph, high, pos, words in SOLUTIONS:
        c.segment((ph * STEP, 0.08), (ph * STEP, high), width=0.8)
        c.point((ph * STEP, 0.08), color="ink", r=2.0)
        c.text((ph * STEP - 0.02, high - 0.05), words, pos=pos)
    c.text((7 * STEP, -0.24), "neutral", pos="below", color="accent")
    c.arrow((5.7 * STEP, -0.33), (1.9 * STEP, -0.33), color="muted", width=1.0)
    c.arrow((8.3 * STEP, -0.33), (12.3 * STEP, -0.33), color="muted", width=1.0)
    c.text((1.8 * STEP, -0.33), "acidic", pos="left", color="accent")
    c.text((12.4 * STEP, -0.33), "basic", pos="right", color="accent")
    c.text((7 * STEP, -0.55), "each step of one pH unit is a ten times change in hydrogen ions", pos="below")
