"""A2, Chapter 3, fig:a2-03-hundred-arms (04-skin-colour-and-the-sun.md). A hundred forearms, sorted by the light that they send back.

Data: data/A2/nist-skin-reflectance (ref cooksey2017). Each colour is calculated from the spectrum of one person."""

from _a2_03 import arms, say, w

from bhb.figlib import figure

W, H = w(1), 2.55


@figure("a2-03-hundred-arms", size=(W, H), aspect="equal",
        alt="Above, ten rows of ten squares, one for each of a hundred people, from brown at the top left to pale at the bottom right, with no line where one group ends and another begins. Beside it a "
            "scale from 10 to 50 percent of light sent back, with a hundred short lines. The lines stand close together from 33 to 49 percent and further apart below. The widest gap is between 15 and 18 percent.")
def hundred(c):
    c.view(0, W, 0, H)
    a = arms()
    s, x0, y1 = 0.215, 0.05, 2.42
    for k, (_, tone) in enumerate(a):
        x, y = x0 + (k % 10) * s, y1 - (k // 10 + 1) * s
        c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=tone, color=None)
    c.path([(x0, y1 - 10 * s), (x0 + 10 * s, y1 - 10 * s), (x0 + 10 * s, y1), (x0, y1), (x0, y1 - 10 * s)], color="ink", width=0.8)
    say(c, x0 + 5 * s, 0.12, "100 people, one square each")
    # the scale
    ax, y = (2.62, 5.12), 0.86
    at = lambda v: ax[0] + (v - 10) / 40 * (ax[1] - ax[0])
    for v, tone in a:
        assert 10 < 100 * v < 50
        c.path([(at(100 * v), y + 0.10), (at(100 * v), y + 0.75)], color=tone, width=1.5)
        c.path([(at(100 * v), y), (at(100 * v), y + 0.08)], color="ink", width=0.6)
    c.path([(ax[0], y), (ax[1], y)], color="ink", width=0.9)
    for v in (10, 20, 30, 40, 50):
        c.path([(at(v), y - 0.05), (at(v), y)], color="ink", width=0.9)
        say(c, at(v), y - 0.16, f"{v}")
    say(c, (ax[0] + ax[1]) / 2, y - 0.40, "visible light sent back, percent")
    say(c, (ax[0] + ax[1]) / 2, y + 1.10, "one line for each person")
    gaps = sorted(((q[0] - p[0], p[0], q[0]) for p, q in zip(a, a[1:])), reverse=True)
    assert round(100 * gaps[0][1]) == 15 and round(100 * gaps[0][2]) == 18
