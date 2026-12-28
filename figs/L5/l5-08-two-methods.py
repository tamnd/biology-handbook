"""L5, Chapter 8, fig:l5-08-two-methods (04-walk-beat-and-sweep.md). Animals of nine groups in a sweep net and in pitfall cups in one field of soybeans in the
season of 2024: means of the table of Lu and co-workers 2026 times the 25 catches."""

from _l5_08 import CODE, MID, rect, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.45
DATA = [("True bugs", 1106, 502), ("Flies", 849, 201), ("Ants, bees, wasps", 308, 1171), ("Thrips", 223, 49), ("Beetles", 208, 177), ("Spiders", 50, 262),
        ("Grasshoppers, crickets", 42, 33), ("Springtails", 15, 668), ("Millipedes", 0, 41)]


@figure("l5-08-two-methods", size=(W, H), aspect="equal",
        alt="A bar chart with two bars for each of nine groups, animals in a sweep net and in cups in the soil. True bugs 1106 and 502. Flies 849 and 201. Ants, bees, wasps 308 and "
            "1171. Thrips 223 and 49. Beetles 208 and 177. Spiders 50 and 262. Grasshoppers, crickets 42 and 33. Springtails 15 and 668. Millipedes 0 and 41.")
def two_methods(c):
    n, row, x0, k1 = len(DATA), 0.32, 1.72, 3.05 / 1200
    c.view(0, W, 0, H)
    base = 0.27
    at = lambda v: x0 + v * k1
    for t in (0, 500, 1000):
        c.segment((at(t), base), (at(t), base + n * row + 0.03), color="light" if t else "ink", width=0.7 if t else 1.0)
        c.text((at(t), base - 0.12), str(t), size="footnotesize")
    c.segment((x0, base), (at(1200) + 0.1, base), color="ink", width=1.0)
    for k, (name, net, cup) in enumerate(DATA):
        y = base + row * (n - 0.5 - k)
        c.text((x0 - 0.06, y), r"\strut " + name, pos="left")
        for v, dy, fill, col in ((net, 0.068, MID, "ink"), (cup, -0.068, "accent", "accent")):
            rect(c, x0, y + dy - 0.055, at(max(v, 3)), y + dy + 0.055, fill=fill, color=None)
            c.text((at(v) + 0.03, y + dy), str(v), pos="right", color=col, size="footnotesize")
    y = H - 0.13
    for x, words, fill, col in ((x0, "sweep net", MID, "ink"), (x0 + 1.35, "cups in the soil", "accent", "accent")):
        rect(c, x, y - 0.055, x + 0.18, y + 0.055, fill=fill, color=None)
        c.text((x + 0.23, y), r"\strut " + words, pos="right", color=col)
