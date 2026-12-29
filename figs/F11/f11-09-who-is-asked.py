"""F11, Chapter 9, fig:f11-09-who-is-asked. The milestone: patient, farm, village, border, and who can say yes."""

from _f11_09 import CODE, box, house, hx, inch, insect, mid, plant, stand, w, words  # noqa: F401
from bhb.figlib import figure, tint

HEADS = ("one patient", "one farm", "one village", "one border")
ROWS = [("who says yes?", (("the patient",), ("the farmer,", "with a permit"), ("the village,", "in its way"), ("two states",))),
        ("who is touched too?", (("the family",), ("the neighbours",), ("those who", "said no"), ("all who", "live there"))),
        ("can it be undone?", (("often",), ("often",), ("seldom",), ("hardly ever",)))]
COL = 5.29 / 4


@figure("f11-09-who-is-asked", size=(w(1), 3.55), aspect="equal",
        alt="Four columns from left to right with a drawing at the head of each. One patient: a person beside a doctor. One "
            "farm: a farmer beside rows of plants. One village: people and houses. One border: a dashed line with a post, and "
            "an insect that crosses it. Below, three rows answer three questions. Who says yes? The patient; the farmer, with "
            "a permit; the village, in its way; two states. Who is touched too? The family; the neighbours; those who said "
            "no; all who live there. Can it be undone? Often; often; seldom; hardly ever. An arrow under all four reads: more "
            "people touched, one yes carries less.")
def who_is_asked(c):
    inch(c)
    for k, head in enumerate(HEADS):
        x = COL * k
        box(c, x, 2.32, x + COL, 3.4, fill=hx("F7F8FA"), width=0.8)
        mid(c, x + COL / 2, 3.27, head)
    g = 2.37                                                   # the ground of the drawings
    stand(c, 0.42, g, 0.41, skin="b", hair="black", cloth=0.8)
    stand(c, 0.86, g, 0.41, skin="e", hair="black", cut="bun", coat=True)
    stand(c, COL + 0.3, g, 0.41, skin="c", hair="grey", cloth=0.55, hat=True)
    for j in range(2):
        for i in range(4 - j):
            plant(c, COL + 0.6 + 0.18 * i + 0.09 * j, g + 0.32 * (1 - j), 0.42)
    x = 2 * COL
    for dx, dy, s in ((0.25, 0.42, 0.75), (0.68, 0.46, 0.75), (1.08, 0.42, 0.75)):
        house(c, x + dx, g + dy, s)
    for dx, look in ((0.2, dict(skin="d", hair="black", cloth=0.6)), (0.5, dict(skin="b", hair="grey", cloth=0.85)),
                     (0.8, dict(skin="c", hair="black", cloth=0.4, cut="bun")), (1.1, dict(skin="a", hair="brown", cloth=0.7))):
        stand(c, x + dx, g, 0.215 if dx != 0.2 else 0.2, **look)
    x = 3 * COL + COL / 2
    c.segment((x, g), (x, g + 0.76), color="ink", width=1.3, dash="dashed")
    box(c, x - 0.035, g, x + 0.035, g + 0.34, fill="white", width=0.9)
    house(c, x - 0.42, g, 0.85)
    house(c, x + 0.42, g, 0.85)
    c.spline([(x - 0.4, g + 0.46), (x - 0.2, g + 0.6), (x + 0.08, g + 0.55)], color="muted", width=0.9, dash="dashed")
    insect(c, x + 0.26, g + 0.55, 0.85)
    top = 2.32
    for q, cells in ROWS:
        high = 0.4 if max(map(len, cells)) == 2 else 0.24
        box(c, 0, top - 0.22, 5.29, top, fill=tint("ink", 0.9), width=0.8)
        words(c, 0.05, top - 0.11, q)
        for k, lines in enumerate(cells):
            box(c, COL * k, top - 0.22 - high, COL * (k + 1), top - 0.22, width=0.8)
            mid(c, COL * (k + 0.5), top - 0.22 - high / 2, lines)
        top -= 0.22 + high
    c.arrow((0.05, top - 0.13), (5.24, top - 0.13), color="ink", width=1.4)
    mid(c, 2.645, top - 0.3, "more people touched, one yes carries less")
