"""F3, Chapter 8, fig:f3-08-inversion. The three other bonds of the carbon swing over, as an umbrella in the wind."""

from _f3_08 import umbrella
from _f3_kit import CODE, inch, lines, turned  # noqa: F401
from bhb.figlib import figure


@figure("f3-08-inversion", size=(5.29, 2.0),
        alt="Five panels in a row showing one carbon turning inside out, like an umbrella. Panel 1: a carbon with"
            " three bonds drawn as an open umbrella pointing left, and a leaving group L on a handle to the right;"
            " a nucleophile Nu sits to the left. Panel 2: the Nu moves in from the left and the three ribs begin"
            " to flatten. Panel 3: the three bonds stand straight across, Nu is part bonded on the left and L is"
            " part bonded on the right by dashed lines, labelled the flat transition state. Panel 4: the three"
            " ribs swing through to the right and L leaves. Panel 5: the umbrella is open to the right, with Nu on"
            " a handle to the left, labelled the carbon is turned over. A note under the strip reads the cartoon"
            " shows the change of shape, not the electrons.")
def inversion(c):
    inch(c)
    rows = (((122, 214, 252), 0.58, 0.32), ((106, 230, 268), 0.5, 0.34), ((90, 250, 290), 0.42, 0.42),
            ((74, -50, -88), 0.34, 0.54), ((58, -34, -72), 0.32, None))
    xs = (0.55, 1.62, 2.65, 3.6, 4.72)
    for i, ((ribs, nu, lg), x) in enumerate(zip(rows, xs, strict=True)):
        umbrella(c, (x, 0), ribs, nu, lg, dash=i == 2)
    for x in (1.085, 2.135, 3.125, 4.16):
        c.arrow((x - 0.09, -0.62), (x + 0.09, -0.62), color="muted", width=0.9)
    for x, n in zip(xs, "12345", strict=True):
        c.text((x, -0.62), n, pos="center", color="muted")
    lines(c, (2.65, 0.52), "the flat|transition state", pos="above", gap=0, color="accent")
    lines(c, (4.72, 0.52), "the carbon is|turned over", pos="above", gap=0, color="accent")
    c.text((2.55, -0.92), "the cartoon shows the change of shape, not the electrons", pos="center", color="muted")
