"""M2, Chapter 15, fig:m2-15-fuel-and-effort. A sprint (Cheetham and co-workers 1986) and three efforts (van Loon and
co-workers 2001)."""

from _m2_15 import bar, frame, inch, lines, table
from bhb.figlib import figure

SPRINT = [("phospho-|creatine", 36), ("ATP", 63), ("glycogen", 75)]


def sprint(c):
    at = frame(c, 0, 0, 2.1, 1.95, (), (0, 50, 100), 1, 105)
    for k, (name, left) in enumerate(SPRINT):
        x = 0.38 + 0.68 * k
        for dx, v, full in ((-0.13, 100, False), (0.13, left, True)):
            top = at(0, v)[1]
            c.polygon([(x + dx - 0.12, 0), (x + dx + 0.12, 0), (x + dx + 0.12, top), (x + dx - 0.12, top)], fill="#7C8694" if full else "white",
                      color="ink", width=0.9)
        c.label((x + 0.13, at(0, left)[1] + 0.1), f"{left}", pos="center")
        lines(c, (x, -0.24), name)
    c.text((-0.25, 2.42), "a sprint of 30 s, percent", pos="right")
    for x, words, full in ((0.0, "before", False), (0.95, "after", True)):
        c.polygon([(x, 2.12), (x + 0.12, 2.12), (x + 0.12, 2.24), (x, 2.24)], fill="#7C8694" if full else "white", color="ink", width=0.8)
        c.text((x + 0.15, 2.18), words, pos="right")


def effort(c):
    x0 = 2.7
    at = frame(c, x0, 0, 1.75, 1.95, (40, 55, 75), (0, 1, 2, 3), 80, 3.25, xmin=35)
    got = {}
    for r in table("work.csv"):
        got.setdefault(r["fuel"], []).append((float(r["percent_of_wmax"]), float(r["g_per_min"]), float(r["sem"])))
    fat = [(a[0], a[1] + b[1], 0) for a, b in zip(got["fatty acids of the blood"], got["other fat"], strict=True)]
    for pts, col, dash, hollow in ((got["glycogen of the muscles"], "series1", "solid", False), (got["glucose of the blood"], "series1", "densely dashed", True),
                                   (fat, "series3", "solid", False)):
        c.path([at(a, b) for a, b, _ in pts], color=col, width=1.6, dash=dash)
        for a, b, s in pts:
            q = at(a, b)
            if s:
                bar(c, q[0], at(a, b - s)[1], at(a, b + s)[1], color=col)
            c.circle(q, 0.038, n=24, fill="white" if hollow else col, color=col, width=1.0, layer=5)
    x = at(76.5, 0)[0]
    lines(c, (x, at(0, 3.0)[1]), "glycogen", pos="right", color="series1")
    lines(c, (x, at(0, 1.02)[1]), "glucose|of the blood", pos="right", align="left", color="series1")
    c.text((x, at(0, 0.42)[1]), "all fat", pos="right", color="series3")
    c.text((x0 - 0.12, 2.42), "a ride, grams a minute", pos="right")
    lines(c, (x0 + 0.87, -0.36), "percent of|the highest power")


@figure(
    "m2-15-fuel-and-effort",
    size=(5.2, 3.15),
    alt=(
        "Left: three pairs of columns for the muscle before and after a sprint of 30 seconds, before set to 100 percent. After it"
        " phosphocreatine is at 36, ATP at 63 and glycogen at 75. Right: grams of fuel a minute against effort at 40, 55 and 75"
        " percent of the highest power, with small error bars. Glycogen of the muscle rises from 1.1 to 1.5 to 3.0. Glucose of"
        " the blood rises from 0.33 to 0.51 to 0.90. All fat together goes from 0.68 to 0.80 and falls to 0.51."
    ))
def fuel(c):
    inch(c)
    sprint(c)
    effort(c)
