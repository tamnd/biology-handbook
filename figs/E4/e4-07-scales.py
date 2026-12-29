"""E4, Chapter 7, fig:e4-07-scales (02-small-shells-and-holes.md). Loose scales and the animal that they come from,
Halkieria, in outline after the abstract of Conway Morris and Peel 1995. Fewer scales are drawn than the fossil has."""

from _e4_07 import CODE, LIVE, SLAB, YELLOW, cap, halkieria, head, lead, leaf, paint, say, sh, slab, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.75


@figure("e4-07-scales", size=(W, H), aspect="equal",
        alt="Panel a, loose in the sieve: a broad scale like a leaf, a longer blade, a curved spine and a round shell. Panel b, on the slab: a long oval animal from above. The broad scales lie along the back, the blades along the sides, the spines at the edge, and one shell near each end.")
def scales(c):
    c.view(0, W, 0, H)
    head(c, 0.92, H - 0.13, "(a) loose in the sieve")
    head(c, 3.55, H - 0.13, "(b) on the slab")
    c.rounded_rect(0.04, 0.10, 1.80, 2.42, 0.08, fill=tint("muted", 0.88), color="muted", width=0.8)
    c.polygon(leaf((0.40, 1.52), 88, 0.56, 0.32), fill=LIVE["far"], color="ink", width=1.0)
    c.polygon(leaf((1.36, 1.46), 84, 0.68, 0.18), fill=LIVE["part"], color="ink", width=1.0)
    c.polygon(leaf((0.38, 0.48), 94, 0.56, 0.085, tip=0.22), fill=LIVE["hard"], color="ink", width=1.0)
    paint(c, cap((0, 0), 0.25), 1.36, 0.74, 1, width=1.0)
    for x, y, one in ((0.42, 1.36, "broad scale"), (1.36, 1.30, "blade"), (0.42, 0.30, "spine"), (1.36, 0.30, "shell")):
        say(c, x, y, one)
    slab(c, 2.06, 0.18, 5.18, 2.40, "halkieria", fill=tint("ink", 0.62))
    paint(c, halkieria(), 2.34, 1.28, 2.56, width=0.6)
    say(c, 2.62, 2.18, "shell")
    lead(c, (2.62, 2.08), (2.64, 1.40))
    say(c, 3.66, 2.18, "broad scales")
    lead(c, (3.66, 2.08), (3.66, 1.40))
    say(c, 4.68, 2.18, "shell")
    lead(c, (4.68, 2.08), (4.64, 1.40))
    say(c, 3.10, 0.40, "blades")
    lead(c, (3.12, 0.50), (3.20, 0.88))
    say(c, 4.24, 0.40, "spines")
    lead(c, (4.24, 0.50), (4.18, 0.79))
