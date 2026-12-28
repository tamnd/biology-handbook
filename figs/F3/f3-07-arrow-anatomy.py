"""F3, Chapter 7, fig:f3-07-arrow-anatomy. The four moves of a curved arrow: from a lone pair or a bond, to an atom or a
gap."""

from _f3_kit import CODE, ball, dots, inch, lines, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-07-arrow-anatomy", size=(5.02, 1.6),
        alt="Four small drawings of a curved arrow in a row. First, an arrow whose tail is on a lone pair of two"
            " dots on an atom and whose head points to a separate atom, labelled lone pair to atom, makes a new"
            " lone pair. Second, an arrow whose tail is on a lone pair and whose head points to the gap next to an"
            " atom, labelled lone pair to a gap, makes a new bond. Third, an arrow whose tail is on a bond line"
            " and whose head points to one of the two atoms, labelled bond to atom, makes a new lone pair and"
            " breaks the bond. Fourth, an arrow whose tail is on a bond and whose head points to a neighbouring"
            " gap, labelled bond to a gap, makes a new bond. A note reads the tail is always on electrons, the"
            " head always on their new home.")
def arrow_anatomy(c):
    inch(c)
    w1 = 1.27
    for i, (top, foot) in enumerate((("lone pair|to atom", "a new|lone pair"), ("lone pair|to a gap", "a new|bond"),
                                     ("bond|to atom", "a new lone pair,|the bond breaks"), ("bond|to a gap", "a new bond"))):
        x = w1 * i
        lines(c, (x + 0.36, 0.75), top, pos="center")
        lines(c, (x + 0.36, -0.42), foot, pos="center", color="accent")
        if i < 2:
            ball(c, (x, 0), 0.12, "A")
            ball(c, (x + 0.72, 0), 0.12, "B", fill="dna", k=0.75)
            dots(c, (x, 0.18), 90, "accent")
            if i:
                push(c, (x + 0.03, 0.23), (x + 0.36, 0.03), bend=0.13)
            else:
                push(c, (x + 0.03, 0.23), (x + 0.69, 0.15), bend=0.15)
        elif i == 2:
            c.segment((x + 0.12, 0), (x + 0.6, 0), width=1.3)
            ball(c, (x, 0), 0.12, "A")
            ball(c, (x + 0.72, 0), 0.12, "B", fill="dna", k=0.75)
            push(c, (x + 0.33, 0.04), (x + 0.69, 0.15), bend=0.12)
        else:
            x -= 0.09
            for s in (-0.025, 0.025):
                c.segment((x + 0.12, s), (x + 0.33, s), width=1.3)
            ball(c, (x, 0), 0.12, "A")
            ball(c, (x + 0.45, 0), 0.12, "B", fill="dna", k=0.75)
            ball(c, (x + 0.9, 0), 0.12, "C", fill="energy", k=0.75)
            push(c, (x + 0.22, 0.06), (x + 0.675, 0.03), bend=0.21)
    c.text((2.28, -0.82), "the tail is always on electrons, the head always on their new home", pos="center", color="muted")
