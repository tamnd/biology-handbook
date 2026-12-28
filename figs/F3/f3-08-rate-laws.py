"""F3, Chapter 8, fig:f3-08-rate-laws. The speed of the one step follows both partners; the speed of the two steps
follows the carbon compound."""

from _f3_kit import CODE, both, card, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-08-rate-laws",
    size=(4.86, 2.2),
    alt="Two boxes side by side. The left box, headed one step, holds the rate law rate equals k times the"
    " amount of the carbon compound times the amount of the nucleophile, and below it the words both"
    " partners in the slow step and double the nucleophile, double the rate. The right box, headed two"
    " steps, holds the rate law rate equals k times the amount of the carbon compound, and below it the"
    " words only the carbon in the slow step and double the nucleophile, no change. A note under the two"
    " boxes reads measure how the speed answers to each partner, and you know the path.")
def rate_laws(c):
    inch(c)
    for x, title, law, who, twice in (
        (
            0,
            "one step",
            r"rate $= k\,[\mathrm{RL}]\,[\mathrm{Nu}]$",
            "both partners|in the slow step",
            "double the Nu,|double the rate",
        ),
        (
            2.45,
            "two steps",
            r"rate $= k\,[\mathrm{RL}]$",
            "only the carbon|in the slow step",
            "double the Nu,|no change",
        ),
    ):
        card(c, x, -0.95, x + 2.35, 0.9)
        m = x + 1.175
        c.text((m, 0.73), title, pos="center")
        c.text((m, 0.38), law, pos="center", color="accent")
        lines(c, (m, -0.08), who, pos="center")
        lines(c, (m, -0.62), twice, pos="center", color="dna")
    lines(
        c,
        (2.4, -1.05),
        "measure how the speed answers to each partner,|and you know the path",
        pos="below",
        gap=0,
        color="muted",
    )
