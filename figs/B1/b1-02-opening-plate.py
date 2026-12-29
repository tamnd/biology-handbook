"""B1, Chapter 2, fig:b1-02-opening-plate (index.md). The four flasks of the trial of June 1864 on a table in Paris."""

from _b1_02 import CUT, GREY, PALE, POINT, SWAN, coil, flask, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.30
TOP = 0.98      # the top of the table


@figure("b1-02-opening-plate", size=(W, H), aspect="equal",
        alt="A long table in a hall in Paris in June 1864, in front of a tall window. On it stand four glass flasks with round bodies, each about one third full "
            "of pale broth. The first has a neck that ends in a closed point, and its broth is clear. The second lies open in a dish of grey mercury, and its "
            "broth is clear. The third has a broken upright neck, and five tufts float in its broth. The fourth has a long neck bent like the neck of a swan, "
            "open at the tip, and its broth is clear.")
def plate(c):
    c.view(0, W, 0, H)
    # the wall, the window and the light on the table
    c.polygon([(0, TOP - 0.12), (W, TOP - 0.12), (W, H), (0, H)], fill=tint("muted", 0.93), color=None)
    for x0 in (0.35, 2.05, 3.75):
        c.polygon([(x0, 1.62), (x0 + 1.24, 1.62), (x0 + 1.24, H - 0.10), (x0, H - 0.10)], fill="white", color="muted", width=1.0)
        c.path([(x0 + 0.62, 1.62), (x0 + 0.62, H - 0.10)], color="light", width=1.6)
        for y in (2.16, 2.70):
            c.path([(x0, y), (x0 + 1.24, y)], color="light", width=1.6)
        c.polygon([(x0 - 0.06, 1.55), (x0 + 1.30, 1.55), (x0 + 1.30, 1.62), (x0 - 0.06, 1.62)], fill=PALE, color="muted", width=0.8)
    # the table
    c.polygon([(0, TOP - 0.10), (W, TOP - 0.10), (W, TOP + 0.02), (0, TOP + 0.02)], fill=GREY, color="ink", width=0.9)
    c.polygon([(0, 0), (W, 0), (W, TOP - 0.10), (0, TOP - 0.10)], fill="white", color=None)
    s = 0.40
    y = TOP + 0.09 + s
    for x in (0.62, 3.00, 3.98):
        c.spline(sh.blob(0.20, 0.055, rough=0) + (x, TOP + 0.065), closed=True, fill=PALE, color="ink", width=0.8)
    flask(c, 0.62, y, s, neck=POINT)
    # the second flask, mouth down in the mercury
    x = 1.82
    flask(c, x - 0.12, TOP + 0.49, s, neck=[(0, 0.985), (0, 1.2), (0, 1.46)], angle=-120, level=-0.05)
    side = 0.21
    c.polygon([(x - 0.46, TOP + 0.02), (x + 0.58, TOP + 0.02), (x + 0.58 + side * 0.34, TOP + 0.36), (x - 0.46 - side * 0.34, TOP + 0.36)], fill=GREY, color=None, opacity=0.82)
    c.path([(x - 0.46 - side * 0.42, TOP + 0.44), (x - 0.46, TOP + 0.02), (x + 0.58, TOP + 0.02), (x + 0.58 + side * 0.42, TOP + 0.44)], color="ink", width=1.0)
    # the third, with five tufts
    q = flask(c, 3.00, y, s, neck=CUT, jag=True)
    rs = sh.rng("tufts")
    for a, b in ((-0.56, -0.40), (-0.22, -0.62), (0.05, -0.38), (0.34, -0.66), (0.58, -0.42)):
        for _ in range(3):
            coil(c, *q([(a, b)])[0], 0.085, 0.035, rs.uniform(0, 180), color="accent", width=0.9)
    flask(c, 3.98, y, s, neck=SWAN)
    for x, one, two in ((0.62, "stays", "closed"), (1.80, "opened under", "mercury"), (3.00, "neck", "broken"), (4.36, "bent neck,", "always open")):
        say(c, x, 0.60, one)
        say(c, x, 0.38, two)
