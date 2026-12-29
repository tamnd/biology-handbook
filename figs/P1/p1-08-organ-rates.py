"""P1, Chapter 8, fig:p1-08-organ-rates (section 1). Respiration rates of parts of plants at 20 °C (gross2016)."""

from _p1_08 import LEAF, box, say, w
from bhb.figlib import figure

W, H = w(1), 2.60
RATES = (("onion", "bulb", 8), ("potato", "stem tuber", 22), ("head lettuce", "leaves", 56), ("mango", "fruit", 113), ("green beans", "pods", 130), ("asparagus", "stem tip", 270),
         ("garden peas", "seeds", 271), ("ripe banana", "fruit", 280))
X0, X1 = 2.02, 4.80
STEP = 0.268


@figure("p1-08-organ-rates", size=(W, H), aspect="equal",
        alt="Horizontal bars for the respiration rate in milligrams of carbon dioxide for each kilogram and hour. Onion 8, potato 22, head of lettuce 56, mango 113, green bean "
            "pods 130, asparagus 270, garden peas 271, ripe banana 280. A small word beside each name gives the organ: bulb, stem tuber, leaves, fruit, pods, stem tip, "
            "seeds, fruit.")
def rates(c):
    c.view(0, W, 0, H)
    say(c, 0.02, H - 0.13, "carbon dioxide in mg for each kilogram and hour, at 20 °C", pos="right")
    top = H - 0.46
    for k, (name, organ, rate) in enumerate(RATES):
        y = top - STEP * k
        x = X0 + rate / 280 * (X1 - X0)
        say(c, 0.02, y, name, pos="right")
        say(c, X0 - 0.08, y, organ, pos="left", color="muted")
        box(c, X0, y - 0.095, x, y + 0.095, fill=LEAF)
        say(c, x + 0.06, y, str(rate), pos="right")
    c.segment((X0, top + 0.16), (X0, top - STEP * (len(RATES) - 1) - 0.16), color="ink", width=1.0)
