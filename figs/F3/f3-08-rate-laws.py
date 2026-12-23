"""F3, Chapter 8, fig:rate-laws. The two rate laws tell the two paths apart."""

from _f3_08 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two boxes side by side. The left box, headed one step, holds the rate law rate equals k times the amount of"
       " the carbon compound times the amount of the nucleophile, and below it the words both partners in the slow"
       " step and double the nucleophile, double the rate. The right box, headed two steps, holds the rate law rate"
       " equals k times the amount of the carbon compound, and below it the words only the carbon in the slow step and"
       " double the nucleophile, no change. A note under the two boxes reads measure how the speed answers to each"
       " partner, and you know the path.")


def panel(c, x, head, law, lines, head_color):
    c.path([(x - 1.7, 0.95), (x + 1.7, 0.95), (x + 1.7, 2.55), (x - 1.7, 2.55)],
           color="light", width=0.9, closed=True, fill="white")
    c.text((x, 2.3), head, pos="center", size="footnotesize", color=head_color)
    c.label((x, 1.85), law, pos="center", size="footnotesize", color="ink")
    for j, line in enumerate(lines):
        c.text((x, 1.45 - 0.3 * j), line, pos="center", size="scriptsize", color="mutedtext")


@figure("f3-08-rate-laws", size=(w(0.92), 2.4), aspect="auto", alt=ALT)
def rate_laws(c):
    panel(c, 2.0, "one step", r"\mathrm{rate}=k\,[\mathrm{C}]\,[\mathrm{Nu}]",
          ["both partners in the slow step", "double the Nu, double the rate"], "accent")
    panel(c, 5.9, "two steps", r"\mathrm{rate}=k\,[\mathrm{C}]",
          ["only the carbon in the slow step", "double the Nu, no change"], "mutedtext")
    c.text((3.95, 0.6), "measure how the speed answers each partner, and you know the path",
           pos="center", size="footnotesize", color="ink")
