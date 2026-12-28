"""F12, Chapter 12, fig:f12-12-blood-flow (section 2). Blood flow at rest and in the hardest work, from the table of OpenStax Anatomy and Physiology."""

from _f12_12 import PALE, say, w
from bhb.figlib import figure

W, H = w(1), 3.45
FLOW = [("Muscles", 1.2, 12.5), ("Skin", 0.5, 1.9), ("Heart muscle", 0.25, 0.75), ("Brain", 0.75, 0.75), ("Stomach and gut", 1.4, 0.6), ("Kidneys", 1.1, 0.6)]
OTHER = (0.6, 0.4)
assert round(sum(a for _, a, _ in FLOW) + OTHER[0], 2) == 5.8 and round(sum(b for _, _, b in FLOW) + OTHER[1], 2) == 17.5
X0, X1 = 1.32, W - 0.42
TOPY, STEP, BAR = H - 0.62, 0.475, 0.165
K = (X1 - X0) / 12.5


@figure("f12-12-blood-flow", size=(W, H), aspect="equal",
        alt="Two bars for each of six parts of the body: blood flow at rest and in the hardest work, in litres a minute. Muscles 1.2 and 12.5. Skin 0.5 and 1.9. Heart muscle 0.25 and 0.75. "
            "Brain 0.75 and 0.75. Stomach and gut 1.4 and 0.6. Kidneys 1.1 and 0.6.")
def flow(c):
    c.view(0, W, 0, H)
    say(c, 0.02, H - 0.13, "litres a minute", pos="right")
    for x, fill, words in ((2.05, PALE, "at rest"), (3.15, "accent", "in the hardest work")):
        c.polygon([(x, H - 0.20), (x + 0.24, H - 0.20), (x + 0.24, H - 0.06), (x, H - 0.06)], fill=fill, color="ink", width=0.8)
        say(c, x + 0.30, H - 0.13, words, pos="right")
    for i, (name, a, b) in enumerate(FLOW):
        y = TOPY - STEP * i
        say(c, X0 - 0.09, y, name, pos="left")
        for v, fill, y0 in ((a, PALE, y), (b, "accent", y - BAR)):
            c.polygon([(X0, y0), (X0 + K * v, y0), (X0 + K * v, y0 + BAR), (X0, y0 + BAR)], fill=fill, color="ink", width=0.8)
            say(c, X0 + K * v + 0.06, y0 + BAR / 2, f"{v:g}", pos="right")
    c.segment((X0, TOPY + BAR + 0.06), (X0, TOPY - 5 * STEP - BAR - 0.06), color="ink", width=1.0)
