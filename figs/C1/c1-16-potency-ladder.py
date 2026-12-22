"""C1, Chapter 16, fig:potency-ladder. Potency narrows from the totipotent egg down to a cell of one kind. Schematic,
not to scale."""

from bhb.figlib import figure, tint

import _c1_16 as k

CODE = "C1"

# each rung: y, half-width, name, note, the colour and kind of its cell
RUNGS = (
    (3.3, 2.2, "totipotent", "body and placenta", "accent"),
    (1.6, 1.7, "pluripotent", "every cell of the body", k.STEM),
    (-0.1, 1.2, "multipotent", "the blood family", k.STEM),
    (-1.8, 0.7, "unipotent", "one kind only", k.MATURE),
)


@figure("c1-16-potency-ladder", size=(4.0, 3.2), aspect="auto",
        alt="A ladder of four rungs, widest at the top and narrowing down. Top, totipotent: the fertilised egg, makes "
            "body and placenta. Next, pluripotent: an embryonic stem cell, makes every cell of the body. Next, "
            "multipotent: a blood stem cell, makes the blood family. Bottom, unipotent: a cell of one kind only. A "
            "downward arrow on the left is labelled differentiation; a faint upward arrow on the right is reprogramming.")
def potency_ladder(c):
    ys = [r[0] for r in RUNGS]
    hws = [r[1] for r in RUNGS]
    # the two sides of the ladder
    c.polyline([(-hws[i], ys[i]) for i in range(4)], color="muted", width=1.0)
    c.polyline([(hws[i], ys[i]) for i in range(4)], color="muted", width=1.0)
    for y, hw, name, _note, col in RUNGS:
        c.segment((-hw, y), (hw, y), color="muted", width=0.8)
    for y, hw, name, note, col in RUNGS:
        cx = -hw + 0.5
        if col == "accent":
            k.egg(c, (cx, y + 0.5), 0.32)
        else:
            k.cell(c, (cx, y + 0.5), 0.32, kind=col, seed=int(10 + y))
        c.text((cx + 0.65, y + 0.72), name, pos="right")
        c.text((cx + 0.65, y + 0.28), note, pos="right", color="muted")
    # the arrows: differentiation down the left, reprogramming up the right
    c.arrow((-3.1, 3.5), (-3.1, -1.8), color="ink", width=1.1)
    c.text((-3.25, 0.85), "differentiation", pos="left")
    c.arrow((3.7, -1.8), (3.7, 3.5), color="muted", width=0.9, dash="dashed")
    c.text((3.85, 0.85), "reprogramming (Section 6)", pos="right", color="muted")
