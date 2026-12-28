"""F12, Chapter 15, fig:f12-15-sixteen-families (section 1). 64 children drawn by lot, in 16 families of four."""

from _f12_15 import FAINT, families, say, w
from bhb.figlib import figure

W, H = w(1), 2.62
FAM = families(1)
CW, CH, X0 = 0.90, 0.60, 0.06


@figure("f12-15-sixteen-families", size=(W, H), aspect="equal",
        alt="Sixteen boxes in four rows, each with four circles for four children. A filled circle with a cross means two dry cards. Six boxes have none, five have one, four have two and one has "
            "three. In all, 16 of the 64 circles are filled. A list on the right gives these counts.")
def families_plot(c):
    c.view(0, W, 0, H)
    for i, fam in enumerate(FAM):
        x = X0 + CW * (i % 4)
        y = H - 0.10 - CH * (i // 4) - 0.50
        c.rounded_rect(x, y, x + 0.80, y + 0.48, 0.07, color="muted", width=0.8, fill=FAINT)
        for j, dry in enumerate(fam):
            p = (x + 0.13 + 0.18 * j, y + 0.24)
            c.circle(p, 0.075, fill="accent" if dry else "white", color="ink", width=1.0)
            if dry:
                for m in (-1, 1):
                    c.segment((p[0] - 0.045, p[1] - 0.045 * m), (p[0] + 0.045, p[1] + 0.045 * m), color="white", width=1.1)
    x = 3.90
    say(c, x, H - 0.20, "dry children", pos="right")
    say(c, x, H - 0.40, "in a family", pos="right")
    c.segment((x, H - 0.55), (W - 0.04, H - 0.55), color="ink", width=0.9)
    n = [sum(f) for f in FAM]
    words = ("none: 6 families", "one: 5 families", "two: 4 families", "three: 1 family", "four: no family")
    assert [n.count(k) for k in range(5)] == [6, 5, 4, 1, 0] and sum(n) == 16
    for k, t in enumerate(words):
        say(c, x, H - 0.74 - 0.27 * k, t, pos="right")
    c.segment((x, H - 1.98), (W - 0.04, H - 1.98), color="ink", width=0.9)
    say(c, x, H - 2.16, "16 of 64", pos="right")
    say(c, x, H - 2.36, "children", pos="right")
