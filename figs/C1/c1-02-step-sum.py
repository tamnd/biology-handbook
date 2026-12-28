"""C1, Chapter 2, fig:step-sum. Two coin steps: the mean of the squared ends is the number of steps."""

from bhb.figlib import WIDE, figure

from _c1_02 import CODE, KEY  # noqa: F401

# (first step, second step) for the four equal results of two coin steps
WALKS = [(1, 1), (1, -1), (-1, 1), (-1, -1)]


@figure("c1-02-step-sum", size=(WIDE, 2.8), aspect="auto",
        alt="A table of pictures with four rows, one for each result of two coin steps. Right right ends at 2, "
            "right left at 0, left right at 0, left left at minus 2. The squares of the ends are 4, 0, 0 and 4, "
            "and their mean is 2.")
def step_sum(c):
    ends = [a + b for a, b in WALKS]
    squares = [e * e for e in ends]
    assert ends == [2, 0, 0, -2]
    assert squares == [4, 0, 0, 4]
    assert sum(squares) / len(squares) == 2
    for r, (s1, s2) in enumerate(WALKS):
        y = -3.0 * r
        c.path([(-2.4, y), (2.4, y)], color="muted", width=0.7, arrow="<->")
        for x in range(-2, 3):
            c.tick((x, y), (0, 1), length=3.0)
        c.label((2, y), "2", pos="below", size="footnotesize", tick=True)
        c.label((-2, y), "-2", pos="below", size="footnotesize", tick=True)
        c.label((0, y), "0", pos="below", size="footnotesize", tick=True)
        c.arrow((0, y + 0.55), (s1, y + 0.55), color="ink", width=0.9)
        c.arrow((s1, y + 1.2), (s1 + s2, y + 1.2), color="ink", width=0.9)
        end = s1 + s2
        c.point((end, y), color=KEY, r=2.2)
        c.label((2.72, y + 0.3), rf"\mathrm{{end}} = {end}", pos="right", color=KEY, size="footnotesize")
        c.label((2.72, y - 0.5), rf"\mathrm{{square}} = {end * end}", pos="right", size="footnotesize")
    c.text((0.3, -10.6), "mean of the squares = 2", pos="center", color=KEY)
