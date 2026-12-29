"""E4, Chapter 16, fig:e4-16-marine-curve (03-the-curve-counted-twice.md). The genera of sea animals in twelve periods, counted in two ways."""

from _e4_16 import box, era, line, say, table, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 3.6
# the name of each period: how far its middle moves to the side of the bar, and its row
NAMES = {"Cambrian": (0.04, 0), "Ordovician": (0.02, 1), "Silurian": (0.0, 0), "Devonian": (0.09, 1), "Carboniferous": (-0.05, 0), "Permian": (0.0, 1), "Triassic": (0.0, 0), "Jurassic": (0.0, 1),
         "Cretaceous": (-0.02, 0), "Paleogene": (-0.13, 1), "Neogene": (0.0, 2), "Quaternary": (0.05, 0)}


@figure("e4-16-marine-curve", size=(W, H), aspect="equal",
        alt="Two panels over the same axis of time, from 539 million years ago to today, with bars as wide as each period. Panel a, all finds: the bars range from 2,876 genera in the Silurian to "
            "6,761 in the Paleogene, and the last tall three stand well above the rest. Panel b, 10,000 finds from each period: the bars lie between 1,498 in the Silurian and 2,422 in the Neogene, "
            "and the rise is much smaller.")
def marine_curve(c):
    c.view(0, W, 0, H)
    rows = [(r["period"], float(r["start_ma"]), float(r["end_ma"]), float(r["genera"]), float(r["genera_in_10000"])) for r in table("periods")]
    assert min(r[3] for r in rows) == 2876 and max(r[3] for r in rows) == 6761 and round(min(r[4] for r in rows)) == 1498 and round(max(r[4] for r in rows)) == 2422
    left, right = 0.56, 4.50
    a = ph.Frame(c, (-540, 0), (0, 7000), box=(left, 2.28, right, 3.30))
    b = ph.Frame(c, (-540, 0), (0, 2500), box=(left, 0.48, right, 1.50))
    for f, col, ticks, words in ((a, 3, (0, 2000, 4000, 6000), "(a)~~all finds: number of genera"), (b, 4, (0, 1000, 2000), "(b)~~10,000 finds from each period: number of genera")):
        for r in rows:
            p, q = f(-r[1], 0), f(-r[2], r[col])
            box(c, p[0], p[1], q[0], q[1], era(r[1] - 0.01, 0.55), width=0.5)
        base = f(-540, 0)
        line(c, (base[0], f(0, f.yr[1])[1]), tuple(base), (right, base[1]), width=0.9)
        for t in ticks:
            y = f(0, t)[1]
            line(c, (left - 0.04, y), (left, y), width=0.7)
            say(c, left - 0.03, y, f"{t:,}", pos="left")
        say(c, left, f.box[3] + 0.14, words, pos="right")
    for r in rows:
        dx, row = NAMES[r[0]]
        x = float(a(-(r[1] + r[2]) / 2, 0)[0])
        y = 2.12 - 0.165 * row
        if r[0] == "Quaternary":
            line(c, (x, 2.265), (x + 0.08, 2.17), color="muted", width=0.5)
        if row:
            line(c, (x, 2.265), (x, y + 0.075), color="muted", width=0.5)
        say(c, x + dx, y, r[0], pos="right" if r[0] == "Quaternary" else "center")
    for t in (500, 400, 300, 200, 100, 0):
        p = b(-t, 0)
        line(c, tuple(p), (p[0], p[1] - 0.04), width=0.7)
        c.label((p[0], p[1] - 0.02), str(t), pos="below", tick=True)
    say(c, (left + right) / 2, 0.16, "million years ago")
