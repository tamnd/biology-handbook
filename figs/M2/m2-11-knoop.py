"""M2, Chapter 11, fig:m2-11-knoop. Knoop's test of 1904: a ring as a mark at the far end of the chain."""

from _m2_11 import benzene, carbon, card, inch, lines
from bhb.figlib import figure

S = 0.27


def acid(c, x, y, n, cuts=(), hot=()):
    benzene(c, (x, y))
    c.segment((x + 0.17, y), (x + 0.17 + n * S, y), width=1.1, layer=2)
    for k in range(n):
        carbon(c, (x + 0.17 + (k + 1) * S, y), n - k, n - k in hot)
    for m in cuts:  # between carbon m and carbon m + 1
        a = x + 0.17 + (n - m + 0.5) * S
        c.segment((a, y - 0.2), (a, y + 0.2), color="accent", width=1.4, dash="densely dashed", layer=6)


@figure(
    "m2-11-knoop",
    size=(5.35, 2.75),
    alt=(
        "A table of drawings with two rows. Upper row: a benzene ring with a chain of five carbon atoms, two cuts after carbon 2 and after"
        " carbon 4, and what is left: the ring with one carbon atom, found in the urine as hippuric acid. Lower row: a ring with a"
        " chain of four carbon atoms, one cut after carbon 2, and what is left: the ring with two carbon atoms, found in the urine as"
        " phenaceturic acid. The last column has the other idea, one carbon at a time: the ring with one carbon atom in both rows."
    ))
def knoop(c):
    inch(c)
    for x, w in ((0.72, "in the food"), (2.62, "left over"), (4.42, "one by one?")):
        c.text((x, 0.62), r"\textbf{" + w + "}")
    lines(c, (4.42, 0.4), "prediction")
    lines(c, (2.62, 0.4), "in the urine")
    for k, (n, cuts, left, name, say) in enumerate([(5, (2, 4), 1, "hippuric acid", "five carbons"), (4, (2,), 2, "phenaceturic acid", "four carbons")]):
        y = -0.02 - 1.12 * k
        acid(c, 0.05, y, n, cuts)
        c.text((0.8, y - 0.37), say)
        c.arrow((1.82, y), (2.12, y), width=1.4)
        acid(c, 2.45 - 0.13 * (left - 1), y, left)
        c.text((2.62, y - 0.37), name)
        acid(c, 4.25, y, 1)
        c.text((4.42, y - 0.37), "hippuric acid")
        c.text((3.52, y), "agrees" if k == 0 else "differs", color="ink")
    c.segment((3.93, -1.7), (3.93, 0.72), color="muted", width=0.8, dash="densely dashed")
    c.segment((-0.15, -0.62), (5.05, -0.62), color="muted", width=0.6)
