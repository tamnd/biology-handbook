"""F9, Chapter 13, fig:f9-13-four-lanes (01-sanger-reads-the-letters.md). From a growing chain to a film, in four panels. Not to scale."""

from _f9_13 import FAINT, GREY, PHIX, RED, SOFT, film, rect, say, w
from bhb.figlib import figure

PANELS = 4           # one panel for each step of mech:f9-13-four-lanes

W, H = w(1), 2.2
VW, VH = 1.24, 1.72


def strand(c, y, n=10):
    """The strand to read, with its bases."""
    c.segment((0.06, y), (1.18, y), color="ink", width=2.4)
    for i in range(n):
        x = 0.12 + 1.0 * i / (n - 1)
        c.segment((x, y), (x, y + 0.12), color="ink", width=1.4)


def chain(c, y, m, n=10):
    """The new chain up to base m; the first three are the primer."""
    x = lambda i: 0.12 + 1.0 * i / (n - 1)  # noqa: E731
    for i in range(m):
        c.segment((x(i), y), (x(i), y - 0.12), color="ink" if i < 3 else "accent", width=1.4)
    c.segment((0.06, y), (x(2) + 0.04, y), color="ink", width=2.4)
    c.segment((x(2) + 0.04, y), (x(m - 1) + 0.02, y), color="accent", width=2.4)
    return x(m - 1)


@figure("f9-13-four-lanes", size=(W, H), aspect="equal", panels=4, cols=4,
        alt="Four panels. In the first a short primer lies on a long strand and an arrow shows the direction of growth. In the second a chain ends with a grey "
        "block marked stop. In the third four tubes marked A, C, G and T hold chains of different lengths. In the fourth a film has four lanes with twelve bars"
        " at twelve heights; an arrow beside it points up. From the bottom the bars stand in the lanes G, A, G, T, T, T, T, A, T, C, G, C.")
def four_lanes(a, b, d, e):
    for c in (a, b, d, e):
        c.view(0, VW, 0, VH)
    strand(a, 0.62)
    x = chain(a, 0.90, 5)
    a.arrow((x + 0.12, 0.90), (x + 0.50, 0.90), color="accent", width=1.4)
    say(a, 0.24, 1.08, "primer")
    say(a, 0.62, 0.44, "strand to read")
    a.caption = "growth"
    strand(b, 0.62)
    x = chain(b, 0.90, 7)
    rect(b, x - 0.05, 0.76, x + 0.09, 0.98, fill=GREY, color="ink", width=1.0)
    say(b, x + 0.02, 1.14, "stop")
    say(b, 0.62, 0.44, "strand to read")
    b.caption = "a false base"
    for k, base in enumerate("ACGT"):
        x = 0.20 + 0.28 * k
        d.path([(x - 0.11, 1.36), (x - 0.11, 0.22), (x - 0.08, 0.13), (x, 0.10), (x + 0.08, 0.13), (x + 0.11, 0.22), (x + 0.11, 1.36)], color="ink", width=1.1, fill=FAINT)
        say(d, x, 1.50, base)
        ends = [i + 1 for i, q in enumerate(PHIX) if q == base]
        for j, n in enumerate(ends):
            u = x + (j - (len(ends) - 1) / 2) * 0.042
            d.segment((u, 0.24), (u, 0.24 + 0.082 * n), color="accent", width=1.3)
            d.circle((u, 0.24 + 0.082 * n), 0.016, fill="ink", color=None)
    d.caption = "four tubes"
    film(e, 0.10, 0.12, 0.92, 1.26, letters=0.12)
    e.arrow((1.12, 0.20), (1.12, 1.30), color="accent", width=1.4)
    e.caption = "a film"
