"""F3, Chapter 7, fig:f3-07-right-and-wrong. A right arrow and a wrong arrow for each of the four rules."""

from _f3_kit import CODE, Mol, ball, dots, f, inch, lines, push, tick  # noqa: F401
from bhb.figlib import figure


@figure("f3-07-right-and-wrong", size=(5.29, 3.5),
        alt="Four rows, each a pair of drawings, a right arrow with a tick on the left and a wrong arrow with a"
            " cross on the right, with the reason between them. Row one, the tail: right, an arrow starts on a"
            " lone pair; wrong, an arrow starts on a positive carbon with no pair, reason a plus charge has no"
            " electrons to give. Row two, the head: right, a head lands in the gap to make a bond; wrong, a head"
            " points into empty space, reason the pair has no home. Row three, the count: right, a bond made to"
            " carbon is matched by a bond broken; wrong, a fifth bond is drawn to a carbon that keeps all four,"
            " reason carbon holds only four bonds. Row four, the charge: right, the total charge is minus one on"
            " both sides; wrong, the total is minus one on the left and minus two on the right, reason charge must"
            " balance.")
def right_and_wrong(c):
    inch(c)
    top = 1.4
    c.text((0.75, top), "right", pos="center", color="accent")
    c.text((4.35, top), "wrong", pos="center")
    rows = (("the tail", "a plus charge has no|electrons to give"), ("the head", "the pair has no home"),
            ("the count", "carbon holds only|four bonds"), ("the charge", "charge must balance"))
    ys = (0.95, 0.28, -0.42, -1.12)
    for (name, why), y in zip(rows, ys, strict=True):
        lines(c, (2.5, y), f"{name}|{why}", pos="center")
        if y < 0.9:
            c.segment((-0.1, y + 0.35), (5.1, y + 0.35), color="light", width=0.7)
        tick(c, (0.0, y), 0.075)
        tick(c, (3.45, y), 0.085, good=False)
    y = ys[0]
    for x, good in ((0.35, True), (3.8, False)):
        ball(c, (x + 0.1, y - 0.05), 0.12, "A")
        ball(c, (x + 0.8, y - 0.05), 0.12, "$\\mathrm{C}^{+}$", fill="accent", k=0.8)
        if good:
            dots(c, (x + 0.1, y + 0.13), 90, "accent")
            push(c, (x + 0.14, y + 0.18), (x + 0.75, y + 0.1), bend=0.12)
        else:
            push(c, (x + 0.75, y + 0.1), (x + 0.16, y + 0.1), bend=-0.12, color="muted")
    y = ys[1]
    for x, good in ((0.35, True), (3.8, False)):
        ball(c, (x + 0.1, y - 0.05), 0.12, "A")
        ball(c, (x + 0.8, y - 0.05), 0.12, "B", fill="dna", k=0.75)
        dots(c, (x + 0.1, y + 0.13), 90, "accent" if good else "ink")
        if good:
            push(c, (x + 0.14, y + 0.18), (x + 0.45, y - 0.02), bend=0.12)
        else:
            push(c, (x + 0.14, y + 0.18), (x + 0.5, y + 0.27), bend=0.06, color="muted")
    y = ys[2] - 0.03
    m = Mol(c, (0.35, y), "N:HO- 0,0; C:CH3 N 0 0 2.2; X C 0 - 1.35", b=0.36, width=1.2)
    q = m.lone("N", 90, color="accent")
    push(c, q + (0.03, 0.045), m["C"] + (-0.06, 0.1), bend=0.13)
    push(c, m.mid("C", "X", 0.68) + (0, 0.04), m["X"] + (0, 0.1), bend=0.1)
    m = Mol(c, (3.8, y), "N:HO- 0,0; C:CH3 N 0 0 2.2; X C 0 - 1.35", b=0.36, width=1.2)
    q = m.lone("N", 90)
    push(c, q + (0.03, 0.045), m["C"] + (-0.06, 0.1), bend=0.13, color="muted")
    y = ys[3]
    for x, right, a, b in ((0.95, "CH_3OH + X^{-}", "-1", "-1"), (4.35, "CH_3O^{-} + X^{-}", "-1", "-2")):
        c.label((x, y + 0.1), r"\mathrm{HO^{-} + CH_3X \to " + right + "}", pos="center")
        c.label((x - 0.42, y - 0.1), a, pos="center", color="accent")
        c.label((x + 0.4, y - 0.1), b, pos="center", color="accent")
