"""F9, Chapter 14, fig:f9-14-two-fish. Four animals sorted by the way of life and by descent."""

from _f9_14 import CODE, w, words  # noqa: F401
from bhb.figlib import figure, tint


def body(c, x, y, tail):
    """A swimmer: head at the left. tail = "up" for an upright tail fin, "flat" for a horizontal one."""
    c.spline([(x - 1.0, y), (x - 0.55, y + 0.3), (x + 0.1, y + 0.28), (x + 0.7, y + 0.07), (x + 0.7, y - 0.07), (x + 0.1, y - 0.28),
              (x - 0.55, y - 0.28)], closed=True, fill=tint("muted", 0.55), color="ink", width=1.1)
    fin = [(x + 0.65, y), (x + 1.05, y + 0.4), (x + 0.92, y), (x + 1.05, y - 0.4)] if tail == "up" else \
        [(x + 0.65, y + 0.06), (x + 1.2, y + 0.2), (x + 1.02, y), (x + 1.2, y - 0.14), (x + 0.65, y - 0.06)]
    c.polygon(fin, fill=tint("muted", 0.55), color="ink", width=1.1)
    c.circle((x - 0.7, y + 0.06), 0.045, color="ink", width=0.8, fill="ink")


def shark(c, x, y):
    body(c, x, y, "up")
    c.polygon([(x - 0.15, y + 0.27), (x + 0.2, y + 0.65), (x + 0.25, y + 0.25)], fill=tint("muted", 0.55), color="ink", width=1.1)


def salmon(c, x, y):
    body(c, x, y, "up")
    c.polygon([(x - 0.1, y + 0.28), (x + 0.0, y + 0.44), (x + 0.3, y + 0.4), (x + 0.3, y + 0.22)], fill="white", color="ink", width=1.0)


def whale(c, x, y):
    c.spline([(x - 1.05, y - 0.02), (x - 0.95, y + 0.4), (x - 0.3, y + 0.42), (x + 0.35, y + 0.18), (x + 0.75, y + 0.06), (x + 0.75, y - 0.08),
              (x + 0.3, y - 0.24), (x - 0.4, y - 0.36), (x - 0.95, y - 0.26)], closed=True, fill=tint("accent", 0.7), color="accent", width=1.3)
    c.polygon([(x + 0.72, y + 0.05), (x + 1.25, y + 0.22), (x + 1.05, y), (x + 1.25, y - 0.16), (x + 0.72, y - 0.07)], fill=tint("accent", 0.7), color="accent", width=1.2)
    c.circle((x - 0.68, y - 0.02), 0.05, color="ink", width=0.8, fill="ink")
    c.segment((x - 0.65, y + 0.47), (x - 0.65, y + 0.75), color="accent", width=1.4)
    for s in (-1, 1):
        c.spline([(x - 0.65, y + 0.75), (x - 0.65 + 0.16 * s, y + 0.86), (x - 0.65 + 0.3 * s, y + 0.7)], color="accent", width=1.4)


def cow(c, x, y):
    c.rounded_rect(x - 0.45, y - 0.12, x + 0.75, y + 0.42, 0.12, color="ink", width=1.1, fill=tint("muted", 0.55))
    for dx in (-0.33, -0.12, 0.45, 0.66):
        c.segment((x + dx, y - 0.12), (x + dx, y - 0.55), color="ink", width=2.0)
    c.polygon([(x - 0.42, y + 0.38), (x - 0.55, y + 0.6), (x - 0.85, y + 0.56), (x - 1.05, y + 0.18), (x - 0.88, y + 0.08), (x - 0.42, y + 0.1)],
              fill=tint("muted", 0.55), color="ink", width=1.1)
    c.segment((x - 0.6, y + 0.6), (x - 0.5, y + 0.8), color="ink", width=1.2)
    c.segment((x + 0.75, y + 0.35), (x + 0.95, y - 0.2), color="ink", width=1.1)


DRAW = {"shark": shark, "salmon": salmon, "whale": whale, "cow": cow}


@figure("f9-14-two-fish", size=(w(1), 2.4), panels=2, cols=2, aspect="equal",
        alt="Two panels. Panel a: a frame named fish holds a shark, a salmon and a whale; a cow stands outside. "
            "Panel b: a tree from which the shark splits first, then the salmon, and last the whale and the cow.")
def two_fish(a, b):
    a.view(0, 7.8, 0, 6.2)
    b.view(0, 7.8, 0, 6.2)
    a.rounded_rect(0.15, 0.2, 4.9, 5.5, 0.3, color="ink", width=1.3)
    words(a, 2.5, 5.85, ["fish"], color="ink", size="small")
    for k, name in enumerate(("shark", "salmon", "whale")):
        y = 4.55 - 1.65 * k
        DRAW[name](a, 1.6, y)
        words(a, 3.85, y, [name], color="ink")
    cow(a, 6.4, 2.95)
    words(a, 6.4, 1.95, ["cow"], color="ink")
    a.caption = "By the way of life"
    ys = {"shark": 5.35, "salmon": 3.85, "whale": 2.3, "cow": 0.8}
    x_tip, n1, n2, n3 = 3.4, 0.7, 1.55, 2.5
    y3 = (ys["whale"] + ys["cow"]) / 2
    y2 = (ys["salmon"] + y3) / 2
    y1 = (ys["shark"] + y2) / 2
    for pts, col in (([(0.15, y1), (n1, y1)], "ink"), ([(x_tip, ys["shark"]), (n1, ys["shark"]), (n1, y2), (n2, y2)], "ink"),
                     ([(x_tip, ys["salmon"]), (n2, ys["salmon"]), (n2, y3), (n3, y3)], "ink"),
                     ([(x_tip, ys["whale"]), (n3, ys["whale"]), (n3, ys["cow"]), (x_tip, ys["cow"])], "ink")):
        b.path(pts, color=col, width=1.5)
    for name, y in ys.items():
        DRAW[name](b, 4.75, y)
        words(b, 6.95, y, [name], color="ink")
    b.caption = "By descent"
