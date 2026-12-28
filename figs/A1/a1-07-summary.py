"""A1, Chapter 7, fig:a1-07-summary (summary.md). The four parts of a mollusc in four animals."""

from _a1_07 import CODE, MIDDLE, OUTER, SHELL, chiton, clam, dots, head, rasp, say, snailcut, squid, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.95
ROWS = [("foot", ("flat sole", "flat sole", "a wedge", "arms, funnel")), ("mantle", ("a girdle", "at the opening", "two lobes", "swims")),
        ("shell", ("eight plates", "one coil", "two valves", "a pen inside")), ("radula", ("yes", "yes", "none", "yes, and a beak"))]


@figure("a1-07-summary", size=(W, H), aspect="equal",
        alt="A table with four animals and four parts. Chiton: foot a flat sole, mantle a girdle, shell of eight plates, a radula. Snail: foot a flat sole, mantle at the opening of the shell, "
            "shell one coil, a radula. Clam: foot a wedge, mantle of two lobes, shell of two valves, no radula. Squid: foot changed into arms and funnel, a mantle that swims, a pen "
            "inside as shell, a radula and a beak. The parts have the same colours as in the first figure of the chapter.")
def summary(c):
    c.view(0, W, 0, H)
    xs = [1.37, 2.42, 3.44, 4.62]
    for x, name, draw, s in zip(xs, ("chiton", "snail", "clam", "squid"), (chiton, snailcut, clam, squid), (0.44, 0.42, 0.36, 0.49), strict=True):
        draw(c, x + (0.0 if name != "clam" else -0.05), 2.42, s)
        head(c, x, 1.92, name)
    c.segment((0.02, 1.76), (W - 0.02, 1.76), color="ink", width=0.9)
    for k, (name, cells) in enumerate(ROWS):
        y = 1.54 - 0.41 * k
        head(c, 0.30, y, name, pos="right")
        box = [(0.04, y - 0.08), (0.22, y - 0.08), (0.22, y + 0.08), (0.04, y + 0.08)]
        if name == "radula":
            rasp(c, [(0.03, y - 0.03), (0.13, y - 0.02), (0.23, y - 0.03)], n=5, long=0.09)
        else:
            c.polygon(box, fill={"foot": MIDDLE, "mantle": OUTER, "shell": SHELL}[name], color="ink", width=0.6)
        if name == "foot":
            c.stipple([(0.08, y + 0.03), (0.13, y - 0.03), (0.18, y + 0.03)], 0.02, color="series2", layer=2)
        for x, words in zip(xs, cells, strict=True):
            say(c, x, y, words)
        if k < 3:
            c.segment((0.02, y - 0.205), (W - 0.02, y - 0.205), color="muted", width=0.5)
