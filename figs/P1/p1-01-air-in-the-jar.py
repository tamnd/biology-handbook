"""P1, Chapter 1, fig:p1-01-air-in-the-jar (section 3). The jar of de Saussure, and its air before and after six days (desaussure1804)."""

from _p1_01 import GREY, PALE, WATER, box, head, lead, periwinkle, say, sun, taper, w
from bhb.figlib import figure, tint

W, H = w(1), 3.1
BEFORE = (4199, 1116, 431)
AFTER = (4338, 1408, 0)
assert sum(BEFORE) == sum(AFTER) == 5746
X0, LONG = 2.02, 3.18                        # the left end of the bars and the length of all the air
FILL = (PALE, tint("water", 0.55), tint("ink", 0.35))


@figure("p1-01-air-in-the-jar", size=(W, H), aspect="equal",
        alt="Left: a tall glass vessel, upside down in a dish of mercury, with leafy periwinkle shoots in a small glass of water inside and the sun above. Right: two bars of equal length for "
            "the air in cubic centimetres. Before: nitrogen 4199, oxygen 1116, carbon dioxide 431. After six days: nitrogen 4338, oxygen 1408, no carbon dioxide.")
def jar(c):
    c.view(0, W, 0, H)
    # the dish with mercury
    c.polygon([(0.14, 0.62), (0.22, 0.26), (1.62, 0.26), (1.70, 0.62)], fill="white", color="ink", width=1.1)
    c.polygon([(0.17, 0.50), (0.225, 0.275), (1.615, 0.275), (1.67, 0.50)], fill=GREY, color=None)
    # the vessel, open below
    c.spline([(0.46, 0.36), (0.46, 0.9), (0.46, 1.8), (0.52, 2.22), (0.92, 2.42), (1.32, 2.22), (1.38, 1.8), (1.38, 0.9), (1.38, 0.36)], color="ink", width=1.4, fill="white")
    c.polygon([(0.47, 0.36), (1.37, 0.36), (1.37, 0.56), (0.47, 0.56)], fill=GREY, color=None)
    # a small glass of water for the roots; the vessel is 13 cm wide and the shoots are 20 cm long, so 0.92 in go with 1.4 in
    for k, x in enumerate((0.84, 0.92, 1.00)):
        taper(c, [(x, 0.92), (x + 0.03 * (k - 1), 0.78), (x + 0.05 * (k - 1), 0.66)], 0.03)
    for pts in ([(0.86, 0.80), (0.80, 1.10), (0.72, 1.45), (0.66, 1.94)], [(0.98, 0.80), (1.04, 1.10), (1.12, 1.45), (1.18, 1.86)], [(0.92, 0.80), (0.93, 1.2), (0.91, 1.7), (0.92, 2.16)]):
        periwinkle(c, pts, s=0.15, pairs=8)
    c.polygon([(0.74, 0.60), (1.10, 0.60), (1.10, 0.82), (0.74, 0.82)], fill=WATER, color=None, opacity=0.6)
    c.path([(0.74, 0.96), (0.74, 0.58), (1.10, 0.58), (1.10, 0.96)], color="ink", width=1.0)
    sun(c, 0.30, 2.72, 0.13)
    say(c, 0.92, 0.12, "mercury")
    y = {"before": 2.02, "after": 0.86}
    for name, words, parts in (("before", "before", BEFORE), ("after", "after six days", AFTER)):
        x = X0
        head(c, X0, y[name] + 0.66, words, pos="right")
        for v, gas, num, fill in zip(parts, ("nitrogen", "oxygen", "carbon dioxide"), (f"{p:,}" for p in parts), FILL, strict=True):
            if not v:
                continue
            d = LONG * v / 5746
            box(c, x, y[name] - 0.20, x + d, y[name] + 0.20, fill=fill)
            if gas == "carbon dioxide":
                lead(c, (x + d / 2, y[name] - 0.22), (x + d / 2, y[name] - 0.32))
                say(c, X0 + LONG + 0.04, y[name] - 0.42, "carbon dioxide 431", pos="left")
            else:
                say(c, x + d / 2, y[name], num)
                say(c, x + d / 2, y[name] + 0.33, gas)
            x += d
    say(c, X0, 0.32, "air in cubic centimetres", pos="right")
