"""F9, Chapter 4, fig:f9-04-chapter-map. The six stops of the chapter with their questions. Not to scale."""

from _f9_04 import CODE, bars, rect, w, words  # noqa: F401
from bhb.figlib import figure, tint

W = w(1)


def two_words(c, x, y):
    for dx in (-0.24, 0.24):
        rect(c, x + dx - 0.2, y - 0.1, x + dx + 0.2, y + 0.1, fill="white" if dx < 0 else tint("accent", 0.6))
        c.segment((x + dx - 0.12, y), (x + dx + 0.12, y), color="muted" if dx < 0 else "accent", width=2.0)


def insect(c, x, y):
    """A caterpillar and a pupa on a twig."""
    c.segment((x - 0.42, y - 0.12), (x + 0.42, y - 0.12), color="ink", width=1.2)
    for k in range(6):
        c.circle((x - 0.33 + 0.075 * k, y - 0.055), 0.055, color="ink", width=0.7, fill=tint("accent", 0.6))
    c.spline([(x + 0.29, y - 0.12), (x + 0.23, y + 0.0), (x + 0.29, y + 0.14), (x + 0.35, y + 0.0)], color="ink",
             width=0.8, closed=True, fill=tint("ink", 0.7))


def tree(c, x, y):
    c.segment((x, y - 0.2), (x, y + 0.02), color="ink", width=2.0)
    for dx, dy, r in ((-0.13, 0.04, 0.12), (0.13, 0.04, 0.12), (0, 0.13, 0.14)):
        c.circle((x + dx, y + dy), r, color="ink", width=0.8, fill=tint("accent", 0.6))


def signed_page(c, x, y):
    rect(c, x - 0.2, y - 0.23, x + 0.2, y + 0.25)
    bars(c, x - 0.14, x + 0.14, y + 0.17, 4, width=1.6)
    c.spline([(x - 0.13, y - 0.15), (x - 0.08, y - 0.08), (x - 0.04, y - 0.16), (x + 0.01, y - 0.08), (x + 0.05, y - 0.16),
              (x + 0.14, y - 0.11)], color="accent", width=1.1)


def ship_box(c, x, y):
    c.polygon([(x - 0.4, y - 0.04), (x + 0.4, y - 0.04), (x + 0.28, y - 0.2), (x - 0.3, y - 0.2)], fill="white",
              width=0.9)
    c.segment((x - 0.05, y - 0.04), (x - 0.05, y + 0.28), color="ink", width=1.0)
    c.polygon([(x - 0.02, y + 0.26), (x + 0.24, y + 0.04), (x - 0.02, y + 0.04)], fill="white", width=0.8)
    rect(c, x - 0.33, y - 0.04, x - 0.13, y + 0.11, fill=tint("accent", 0.6), width=0.8)


def ballot(c, x, y):
    rect(c, x - 0.25, y - 0.22, x + 0.25, y + 0.08)
    c.segment((x - 0.13, y + 0.08), (x + 0.13, y + 0.08), color="ink", width=2.2)
    rect(c, x - 0.09, y + 0.08, x + 0.09, y + 0.26, fill=tint("accent", 0.6))


STOPS = [("Stockholm, 1753", "two words", two_words),
         ("Surinam, 1699 to 1701", "who told Merian?", insect),
         ("Surinam, 1730 to 1787", "Quassi and a tree", tree),
         ("Cochin, 1675", "Itty Achudan signs", signed_page),
         ("ships and boxes", "who carried?", ship_box),
         ("Madrid, 2024", "names to change", ballot)]


@figure("f9-04-chapter-map", size=(W, 2.75), aspect="equal", alt="A path with six stops. One: Stockholm 1753, two words. Two: Surinam 1699 to 1701, who told Merian? "
             "Three: Surinam 1730 to 1787, Quassi and a tree. Four: Cochin 1675, Itty Achudan signs. Five: ships "
             "and boxes, who carried? Six: Madrid 2024, names to change. A dashed arrow leads from stop six back "
             "to stop one.")
def chapter_map(c):
    c.view(0, W, 0, 2.75)
    xs = (0.86, W / 2, W - 0.86)
    at = [(x, 1.98) for x in xs] + [(x, 0.72) for x in reversed(xs)]
    r = 0.115
    for a, b in zip(at, at[1:]):
        if a[1] == b[1]:
            s = 1 if b[0] > a[0] else -1
            c.arrow((a[0] + s * (r + 0.03), a[1]), (b[0] - s * (r + 0.03), b[1]), color="muted", width=1.2)
    x = at[2][0]
    c.path([(x + r + 0.03, 1.98), (W - 0.06, 1.98), (W - 0.06, 0.72), (x + r + 0.03, 0.72)], color="muted", width=1.2,
           arrow="->")
    c.path([(at[5][0] - r - 0.03, 0.72), (0.06, 0.72), (0.06, 1.98), (at[0][0] - r - 0.03, 1.98)], color="accent",
           width=1.2, dash="dashed", arrow="->")
    for k, ((x, y), (place, question, icon)) in enumerate(zip(at, STOPS)):
        c.circle((x, y), r, color="ink", width=1.0, fill="white")
        c.text((x, y), str(k + 1), pos="center", size="footnotesize", color="ink")
        icon(c, x, y + 0.45)
        words(c, x, y - 0.32, [place, question], color="ink")
