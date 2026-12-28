"""E1, Chapter 6, fig:e1-06-parents-and-young (05-parents-and-their-young.md). One generation of the simulated herd and
the 300 simulated families of sims/E1/breeder."""

from _e1_06 import CODE, GREY, box, frame, sheet, table, w, words  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph


@figure("e1-06-parents-and-young", size=(w(1), 7.2 / 2.54), aspect="equal",
        alt="Two graphs of simulated animals. Graph a: a histogram of the value of 500 animals, a hill around 0 from"
            " about minus 3 to 3. The 100 animals with the largest values, at the right end, are shaded as parents. Two"
            " upright lines mark the mean of all, 0, and the mean of the parents, 1.36; an arrow between them is"
            " labelled S. Graph b: a cloud of 300 points, the value of the young against the mean of its two parents,"
            " with a rising line of slope 0.54.")
def parents_and_young(c):
    herd = table("animals.csv")
    mean = sum(a["value_before"] for a in herd) / len(herd)
    kept = [a["value_before"] for a in herd if a["kept"] == 1]
    chosen = sum(kept) / len(kept)
    assert len(herd) == 500 and len(kept) == 100 and round(chosen - mean, 2) == 1.36
    sheet(c, 13.4, 7.2)
    f = frame(c, (-3.5, 3.5), (0, 110), (0.95, 1.35, 6.1, 5.95), range(-3, 4), (0, 20, 40, 60, 80, 100),
              "value of the trait", "(a) animals")
    for k in range(-7, 7):
        lo = k / 2
        inside = [a for a in herd if lo <= a["value_before"] < lo + 0.5]
        chosen_n = sum(a["kept"] == 1 for a in inside)
        (x0, y0), (x1, y1) = f(lo + 0.03, 0), f(lo + 0.47, len(inside) - chosen_n)
        if len(inside) > chosen_n:
            box(c, x0, y0, x1, y1, fill=GREY, width=0.5)
        if chosen_n:
            box(c, x0, y1, x1, f(0, len(inside))[1], fill="accent", width=0.5)
    top = 120
    for v, col in ((mean, "ink"), (chosen, "accent")):
        c.segment(f(v, 0), f(v, top), color=col, width=1.1, dash="dashed")
    c.arrow(f(mean, 115), f(chosen, 115), width=1.3, color="accent")
    c.label(f(chosen, 115), "S", pos="right", color="accent")
    words(c, *f(1.62, 70), "parents", pos="right", color="accent")

    fam = table("families.csv")
    xs, ys = [r["mean_of_parents"] for r in fam], [r["young"] for r in fam]
    fit = ph.linear_fit(xs, ys)
    slope = fit.slope
    assert len(fam) == 300 and round(slope, 2) == 0.54
    f = frame(c, (-3, 3), (-3.5, 3.5), (8.0, 1.35, 12.9, 5.95), range(-3, 4), range(-3, 4), "mean of the two parents",
              "(b) value of the young")
    for x, y in zip(xs, ys):
        if abs(x) < 3 and abs(y) < 3.5:
            f.point(x, y, color="muted", r=1.1)
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    c.segment(f(-2.6, my + slope * (-2.6 - mx)), f(2.6, my + slope * (2.6 - mx)), color="accent", width=1.6)
    words(c, *f(-2.8, 2.52), "slope 0.54", pos="right", color="accent")
