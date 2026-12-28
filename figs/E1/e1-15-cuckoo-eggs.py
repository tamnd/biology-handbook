"""E1, Chapter 15, fig:e1-15-cuckoo-eggs (03-hosts-and-their-parasites.md). Share of foreign eggs that a host throws out,
and features of the pattern on the cuckoo egg that match. Data: Stoddard and Stevens 2010, ref stoddard2010."""

from _e1_15 import CODE, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph

HOSTS = (("dunnock", 2, 1, "right"), ("meadow pipit", 18, 2, "above"), ("reed warbler", 31, 2, "right"),
         ("garden warbler", 67, 3, "above"), ("great reed warbler", 88, 3, ""), ("pied wagtail", 91, 3, ""),
         ("red-backed shrike", 100, 3, ""), ("brambling", 90, 5, "left"))
W, H = w(0.95), 3.1


@figure("e1-15-cuckoo-eggs", size=(W, H), aspect="equal",
        alt="Eight hosts of the cuckoo. The share of foreign eggs thrown out rises from 2 percent for the dunnock to 100 for the"
            " red-backed shrike, and the matching features rise from 1 to 3, with 5 for the brambling.")
def cuckoo_eggs(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (0, 104), (0, 5.3), box=(0.42, 0.55, W - 0.2, 2.72))
    f.axes("", "", xticks=range(0, 101, 20), yticks=range(6), grid=False, over=(0.1, 0.08))
    for v in range(1, 6):
        c.segment(f(0, v), f(104, v), color="light", width=0.5)
    c.text((0.05, 2.95), "features of the cuckoo egg that match", pos="right")
    c.text((0.5 * (0.42 + W - 0.2), 0.14), "foreign eggs thrown out (percent)")
    for name, x, y, pos in HOSTS:
        c.point(f(x, y), r=3, color="accent")
        if pos:
            c.text(f(x, y), "\\strut " + name, pos=pos, gap=5, halo=True)
    for name, x, low in (("great reed warbler", 88, 2.4), ("pied wagtail", 91, 1.55), ("red-backed shrike", 100, 0.5)):
        c.segment(f(x, 3) - (0, 0.06), f(x, low), color="muted", width=0.6)
        c.text(f(x, low), "\\strut " + name, pos="left", gap=3)
