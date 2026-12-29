"""E4, Chapter 12, fig:e4-12-two-clocks (03-fire-in-siberia.md). Dates of zircons from Siberia (burgess2015, burgess2017) and from
the ash beds of Meishan (burgess2014), in millions of years with the range of the measuring. The dates are on the axis with
a minus sign, so that the past lies at the left."""

from bhb.figlib import figure, tint

SIBERIA = [("lowest lavas", 252.24, 0.12), ("first sheets below ground", 251.907, 0.067), ("ash between lavas", 251.901, 0.061),
           ("last dated ash", 251.483, 0.088), ("youngest dated sheet", 251.354, 0.088)]
MEISHAN = [("Bed 22", 252.104, 0.060), ("Bed 25", 251.941, 0.037), ("Bed 28", 251.880, 0.031), ("Bed 33", 251.583, 0.086), ("Bed 34", 251.495, 0.064)]


@figure("e4-12-two-clocks", size=(5.29, 3.55), aspect="auto",
        alt="A chart with time across, from 252.4 to 251.2 million years ago. Dates are dots with bars, five from Siberia above and five from Meishan "
            "below. A shaded band marks the loss. The first sheets below ground lie at the band, and the lowest lavas about 300 thousand years before it.")
def two_clocks(c):
    c.view(-252.47, -251.03, -1.75, 12.6)
    c.polygon([(-251.941, 0), (-251.880, 0), (-251.880, 11.6), (-251.941, 11.6)], fill=tint("accent", 0.75), color=None, width=0)
    ticks = [-252.4, -252.2, -252.0, -251.8, -251.6, -251.4, -251.2]
    c.axes(-252.4, -251.2, 0, 11.6, xlabel="", ylabel="", xticks=ticks, yticks=(), xticklabels=["252.4", "252.2", "252.0", "251.8", "251.6", "251.4", "251.2"], origin=(-252.4, 0), over=0)
    c.text((-251.91, 12.15), "the loss", color="accent")
    c.text((-251.75, -1.35), "million years ago")
    c.path([(-252.4, 5.35), (-251.2, 5.35)], color="muted", width=0.5, dash="dotted")
    c.text((-252.38, 11.1), r"\textbf{Siberia}", pos="right", color="energy")
    c.text((-252.38, 4.75), r"\textbf{Meishan}", pos="right", color="water")
    for rows, top, color in ((SIBERIA, 10.1, "energy"), (MEISHAN, 4.4, "water")):
        for k, (words, age, err) in enumerate(rows):
            y = top - 0.95 * k
            c.path([(-age - err, y), (-age + err, y)], color=color, width=1.6)
            for e in (-err, err):
                c.path([(-age + e, y - 0.2), (-age + e, y + 0.2)], color=color, width=1.2)
            c.point((-age, y), color=color, r=2.6)
            if age > 252:                          # beside the bar the words would touch the band
                c.text((-age, y - 0.62), "\\strut " + words)
                continue
            left = -age > -251.7
            c.text((-age + (-err - 0.015 if left else err + 0.015), y), "\\strut " + words, pos="left" if left else "right")
