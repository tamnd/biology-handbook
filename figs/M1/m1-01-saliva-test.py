"""M1, Chapter 1, fig:m1-01-saliva-test (section 5). Three tests of the claim that amylase thins a starch paste: a drawing of the design."""

from _m1_01 import Inch, head, np, say, sh, tint, w
from bhb.figlib import figure

W, H = w(1), 3.3
ROWS = [("starch paste", "+ saliva", True, ("does saliva", "thin starch?")), ("starch paste", "+ water", False, ("is it", "the water?")), ("xanthan paste", "+ saliva", False, ("does saliva thin", "every paste?"))]
X = (0.62, 1.95, 3.28, 4.55)


def spoon(c, x, y, heap, runs):
    """A spoon from the side with a heap of paste, or with paste that runs off its tip."""
    fill = tint("rna", 0.66) if heap == "starch" else tint("series3", 0.70)
    edge = "rna" if heap == "starch" else "series3"
    bowl = sh.spline([(x - 0.33, y), (x - 0.24, y - 0.11), (x, y - 0.15), (x + 0.18, y - 0.09), (x + 0.26, y)], 10)
    if runs:
        q = sh.spline([(x + 0.24, y), (x + 0.10, y + 0.035), (x - 0.15, y + 0.03), (x - 0.33, y + 0.01), (x - 0.385, y - 0.10), (x - 0.38, y - 0.26), (x - 0.345, y - 0.27), (x - 0.33, y - 0.12), (x - 0.29, y - 0.02)], 8)
        c.polygon(np.vstack([q, [(x + 0.24, y - 0.01)]]), fill=fill, color=edge, width=0.9)
        for v in (0.34, 0.42):
            c.circle((x - 0.36, y - v), 0.028, n=36, fill=fill, color=edge, width=0.8)
    else:
        q = sh.spline([(x - 0.30, y), (x - 0.22, y + 0.13), (x - 0.10, y + 0.24), (x + 0.03, y + 0.25), (x + 0.15, y + 0.13), (x + 0.23, y)], 10)
        c.polygon(q, fill=fill, color=edge, width=0.9)
    c.polygon(bowl, fill=tint("ink", 0.62), color="ink", width=0.9)
    c.path([(x + 0.25, y - 0.01), (x + 0.36, y + 0.05), (x + 0.56, y + 0.09)], color="ink", width=2.6)


@figure("m1-01-saliva-test", size=(W, H), aspect="equal",
        alt="Three rows, each with a spoon of paste before and after a test. Row one: starch paste with saliva; before, a steep heap on the spoon; after, the paste runs off the "
            "spoon in drops. Row two: starch paste with water; the heap stays. Row three: xanthan paste with saliva; the heap stays. At the right of each row stands what it "
            "tests: does saliva thin starch; is it the water; does saliva thin every paste.")
def saliva_test(c):
    c.view(0, W, 0, H)
    p = Inch(c, 1.0)
    for x, words in zip(X[1:], ("before", "after", "what it tests"), strict=True):
        head(p, x, H - 0.13, words)
    for k, (paste, added, runs, asks) in enumerate(ROWS):
        y = 2.45 - 0.98 * k
        p.path([(0, y + 0.50), (W, y + 0.50)], color="light", width=0.7)
        say(p, X[0], y + 0.10, paste)
        say(p, X[0], y - 0.10, added)
        kind = paste.split()[0]
        spoon(p, X[1], y, kind, False)
        c.arrow((X[1] + 0.62, y), (X[2] - 0.50, y), color="ink", width=1.4)
        spoon(p, X[2], y, kind, runs)
        say(p, X[3], y + 0.10, asks[0])
        say(p, X[3], y - 0.10, asks[1])
