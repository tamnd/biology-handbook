"""M1, Chapter 1, fig:m1-01-iron (section 2). The masses that the iron of haemoglobin allows, and the mass from the osmotic pressure."""

from _m1_01 import oval, say, tint, w
from bhb.figlib import figure

W, H = w(1), 2.75
STEP = 16.7


def blob(c, x, y, n, u=0.17):
    """A molecule of n equal pieces, each with one iron: a sign and no shape."""
    places = {1: [(0, 0)], 2: [(-1, 0), (1, 0)], 3: [(-1, -0.8), (1, -0.8), (0, 0.8)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)]}[n]
    q = [(x + a * u * 0.92, y + b * u * 0.92) for a, b in places]
    for a, b in q:
        c.polygon(oval(a, b, u), fill=tint("protein", 0.65), color="protein", width=0.8)
    for a, b in q:
        c.circle((a, b), 0.045, fill="ink", color=None)


@figure("m1-01-iron", size=(W, H), aspect="auto", panels=2, cols=2, ratios=(2, 3),
        alt="On the left four drawings of a molecule with one, two, three and four dark dots of iron, each a multiple of the same piece. On the right a chart with the number "
            "of iron atoms on the horizontal axis and the molar mass in thousands of grams per mole on the vertical axis. Four points stand at 16.7, 33.4, 50.1 and 66.8. "
            "A dashed horizontal line at 67, marked as the mass from osmotic pressure, passes through the point for four iron atoms.")
def iron(a, b):
    a.view(0, 1.96, 0, 2.38)
    for n, x, y in ((1, 0.48, 1.75), (2, 1.45, 1.75), (3, 0.48, 0.72), (4, 1.45, 0.72)):
        blob(a, x, y, n)
        say(a, x, y - 0.50, f"{n}~Fe")
    a.caption = "one to four atoms of iron"
    b.view(-0.75, 5.1, -21, 92)
    b.axes(0, 4.4, 0, 80, xlabel="", ylabel="", xticks=(1, 2, 3, 4), yticks=range(0, 81, 20), over=0)
    b.path([(0, 67), (4.7, 67)], color="ink", width=1.0, dash="dashed")
    for n in (1, 2, 3, 4):
        b.path([(n, 0), (n, STEP * n)], color="light", width=0.6)
        b.point((n, STEP * n), color="protein", r=3.0)
    for n in (1, 2, 3):
        say(b, n + 0.12, STEP * n - 1, f"{STEP * n:.1f}", pos="right")
    say(b, 4.12, 59, "66.8", pos="right")
    say(b, 0.12, 73.5, "from osmotic pressure", pos="right")
    say(b, -0.70, 88, "thousand g/mol", pos="right")
    say(b, 2.4, -17, "iron atoms in one molecule")
    b.caption = "the masses that they allow"
