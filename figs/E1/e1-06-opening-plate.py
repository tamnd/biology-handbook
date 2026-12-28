"""E1, Chapter 6, fig:e1-06-opening-plate (index.md). Selection that moves a trait (maize of Illinois) and selection
that holds one (babies of a London hospital)."""

from _e1_06 import CODE, FAINT, PALE, box, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint


def ear(c, x, y, h, fill):
    """An ear of maize with its foot at (x, y), of the height h, with rows of grains and two leaves."""
    r = 0.2 * h

    def half(t):
        return r * (1 - max(0.0, (t - 0.45) / 0.55) ** 2.2 * 0.8) * (0.8 + 0.2 * min(1.0, t / 0.2))

    ts = [i / 24 for i in range(25)]
    edge = [(x - half(t), y + h * t) for t in ts] + [(x + half(t), y + h * t) for t in reversed(ts)]
    c.polygon(edge, fill=fill, width=1.0)
    rows = 13
    for i in range(1, rows):
        t = i / rows
        c.segment((x - half(t), y + h * t), (x + half(t), y + h * t), color="muted", width=0.5)
    for k in (-0.6, -0.2, 0.2, 0.6):
        c.path([(x + k * half(t), y + h * t) for t in ts], color="muted", width=0.5)
    c.segment((x, y), (x, y - 0.22 * h), width=2.2)
    for s in (-1, 1):
        c.spline([(x, y - 0.1 * h), (x + s * 1.45 * r, y + 0.1 * h), (x + s * 1.75 * r, y + 0.52 * h),
                  (x + s * 1.02 * r, y + 0.28 * h)], closed=True, fill="white", width=0.9)


def cells(c, x, y, n, size=0.24):
    """One hundred cells, n of them filled, with the lower left corner at (x, y)."""
    for k in range(100):
        i, j = k % 10, 9 - k // 10
        box(c, x + i * size, y + j * size, x + (i + 1) * size, y + (j + 1) * size,
            fill="accent" if k < n else "white", edge="muted", width=0.5)


def baby(c, x, y, h):
    """A newborn wrapped in a cloth, the foot at (x, y), of the height h."""
    r = 0.17 * h
    top = y + h - r
    c.spline([(x, y), (x + 0.17 * h, y + 0.06 * h), (x + 0.25 * h, y + 0.38 * h), (x + 0.21 * h, y + 0.66 * h),
              (x, y + 0.76 * h), (x - 0.21 * h, y + 0.66 * h), (x - 0.25 * h, y + 0.38 * h),
              (x - 0.17 * h, y + 0.06 * h)], closed=True, fill=PALE, width=1.0)
    c.spline([(x - 0.2 * h, y + 0.66 * h), (x + 0.02 * h, y + 0.5 * h), (x + 0.23 * h, y + 0.3 * h)], width=0.8)
    c.spline([(x + 0.2 * h, y + 0.66 * h), (x + 0.08 * h, y + 0.56 * h), (x + 0.02 * h, y + 0.5 * h)], width=0.8)
    c.spline([(x - 0.23 * h, y + 0.27 * h), (x, y + 0.2 * h), (x + 0.2 * h, y + 0.13 * h)], width=0.8)
    c.circle((x, top), r, fill="white", width=1.0)
    c.spline([(x - r, top + 0.12 * r), (x - 0.5 * r, top + 0.5 * r), (x + 0.5 * r, top + 0.5 * r),
              (x + r, top + 0.12 * r), (x + 0.62 * r, top + 0.82 * r), (x, top + 1.08 * r),
              (x - 0.62 * r, top + 0.82 * r)], closed=True, fill=PALE, width=0.9)
    for s in (-1, 1):
        c.arc((x + s * 0.38 * r, top - 0.02 * r), 0.16 * r, 200, 340, n=8, width=0.8)
    c.arc((x, top - 0.36 * r), 0.24 * r, 210, 330, n=8, width=0.8)


@figure("e1-06-opening-plate", size=(w(1), 7.8 / 2.54), aspect="equal",
        alt="A drawing in two halves. The left half shows the maize of Illinois. An ear marked 1896 stands over a square"
            " of one hundred small cells with five cells filled. An ear marked after 100 generations stands over a"
            " square with twenty cells filled. An arrow joins the two. The right half shows three newborn babies"
            " wrapped in cloth, a small one of 1.4 kilograms, a middle one of 3.6 kilograms and a large one of 4.8"
            " kilograms, with the deaths in each hundred below them: 68, 2 and 7.")
def opening_plate(c):
    assert round(4.69) == 5 and round(20.37) == 20
    assert round(100 * 47 / 69) == 68 and round(100 * 27 / 1669) == 2 and round(100 * 3 / 41) == 7
    sheet(c, 13.4, 7.8)
    words(c, 3.2, 7.45, "selection that moves a trait")
    words(c, 10.15, 7.45, "selection that holds a trait")
    c.segment((6.6, 0.3), (6.6, 7.6), color="light", width=1.0)
    ear(c, 1.45, 4.55, 2.3, FAINT)
    ear(c, 4.85, 4.55, 2.3, tint("accent", 0.55))
    c.arrow((2.5, 5.6), (3.8, 5.6), width=1.3)
    words(c, 1.45, 3.65, "1896")
    words(c, 4.85, 3.65, "100 generations later")
    cells(c, 0.25, 0.85, 5)
    cells(c, 3.65, 0.85, 20)
    words(c, 3.15, 0.4, "oil in 100 g of grain")
    for x, h, kg, dead in ((7.85, 1.75, "1.4 kg", "68"), (9.95, 2.4, "3.6 kg", "2"), (12.2, 2.75, "4.8 kg", "7")):
        baby(c, x, 4.05, h)
        words(c, x, 3.65, kg)
        c.circle((x, 2.05), 0.62, fill="white", color="accent", width=1.3)
        c.text((x, 2.05), dead, size="large", color="accent")
    words(c, 10.15, 0.4, "deaths in each hundred babies")
