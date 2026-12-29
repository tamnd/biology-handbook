"""F11, Chapter 15, fig:plan-page. The invented plan "Lamps by the marsh" as a scene with six numbers."""

import _f11_table as t
from _f11_15 import CODE, GREY, SAND, badge, box, house, lamp, mid, reed, w, walker, words  # noqa: F401
from _f11_table import hx
from bhb.figlib import figure, tint

NOTES = [("1  the wristband", "2  the saliva that is kept", "3  the children"),
         ("4  the mice", "5  the marsh and its village", "6  shares in the lamp firm")]
GROUND = 1.0


@figure("f11-15-plan-page", size=(w(1), 3.2), aspect="equal",
        alt="An invented village at night. Left a house with a person who wears a wristband, and a child. "
            "In the middle street lamps along a marsh with reed, a person with a bundle of reed, and small "
            "yellow points for fireflies. Right a laboratory with mouse cages under a lamp and a freezer "
            "with tubes. Six numbers: the wristband, the saliva, the children, the mice, the marsh, the "
            "shares in the lamp firm.")
def plan_page(c):
    box(c, 0.02, 0.72, 5.27, 3.17, fill=hx("CBD4E2"), color="ink", width=0.8)
    c.circle((3.45, 2.86), 0.14, color="ink", width=0.7, fill=hx("FFFDF0"))
    box(c, 0.02, 0.72, 5.27, GROUND, fill=hx("EDE6D8"), color="ink", width=0.6)
    # the village
    house(c, 0.62, GROUND, 0.98, (True, False))
    walker(c, 1.28, GROUND - 0.12, 1.0, 0.75)
    c.segment((1.38, GROUND + 0.2), (1.47, GROUND + 0.2), color="ink", width=2.6)
    walker(c, 0.5, GROUND - 0.16, 0.72, 0.4)
    badge(c, 1.5, GROUND + 0.62, 1)
    badge(c, 0.76, GROUND - 0.1, 3)
    # the marsh
    c.path([(1.72, 0.76), (3.42, 0.76), (3.3, GROUND + 0.02), (1.86, GROUND + 0.02)], closed=True, color="ink",
           width=0.7, fill=hx("C9DDE6"))
    lamp(c, 1.78, GROUND, 1.45)
    lamp(c, 3.46, GROUND, 1.45, side=-1)
    for k, x in enumerate((2.3, 2.38, 2.47, 2.55, 3.14, 3.22, 2.22, 2.06)):
        reed(c, x, 0.86 + 0.02 * (k % 3), 0.44 + 0.05 * (k % 3))
    walker(c, 2.82, 0.84, 0.95, 0.55)
    for d in (-0.05, 0.0, 0.05, 0.1):                                       # a bundle of reed under one arm
        c.segment((2.58, 1.14 + d * 0.6), (3.12, 1.2 + d), color="series3", width=1.4)
    c.segment((2.85, 1.12), (2.85, 1.24), color="ink", width=1.2)
    for x, y in ((2.2, 1.62), (2.36, 1.86), (2.55, 1.55), (2.68, 1.95), (2.92, 1.78), (3.06, 1.6), (2.5, 2.12)):
        c.circle((x, y), 0.032, color="ink", width=0.4, fill=hx("F7D749"))
    badge(c, 2.62, 2.42, 5)
    badge(c, 1.62, 2.62, 6)
    # the laboratory
    box(c, 3.82, GROUND, 5.18, 2.62, fill="white")
    box(c, 3.74, 2.62, 5.25, 2.76, fill=GREY)
    for y in (1.62, 2.08):
        box(c, 3.92, y, 4.62, y + 0.32, fill=hx("F7F4EC"), width=0.8)
        t.mouse(c, 4.24, y + 0.02, 0.72)
        c.segment((3.88, y - 0.03), (4.66, y - 0.03), color="ink", width=1.6)
    c.segment((4.27, 2.62), (4.27, 2.55), color="ink", width=1.2)
    c.path([(4.13, 2.48), (4.41, 2.48), (4.34, 2.56), (4.2, 2.56)], closed=True, color="ink", width=0.7, fill=SAND)
    badge(c, 4.04, 1.28, 4)
    box(c, 4.72, GROUND, 5.12, 1.95, fill=hx("E3EEF3"))
    for y in (1.2, 1.5):
        for x in (4.81, 4.92, 5.03):
            c.rounded_rect(x - 0.03, y, x + 0.03, y + 0.2, 0.025, color="ink", width=0.6, fill=tint("series1", 0.7))
        c.segment((4.76, y - 0.02), (5.08, y - 0.02), color="ink", width=0.8)
    badge(c, 4.92, 2.14, 2)
    for x, lines in zip((0.12, 2.75), NOTES):
        words(c, x, 0.52, lines, step=0.19)
