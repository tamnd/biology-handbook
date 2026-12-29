"""M2, Chapter 15, fig:m2-15-summary. One map and three states of one body."""

from _m2_15 import brain, inch, lines, liver
from _m2_map import metabolic_map
from bhb.figlib import figure

X = 3.72


@figure(
    "m2-15-summary",
    size=(5.35, 3.1),
    alt=(
        "On the left the small map of metabolism in grey, with glycogen, glucose, fat and ketone bodies in colour, and the words"
        " one map, several organs. On the right three rows. After a meal: an arrow from the blood into the liver. At night: an"
        " arrow of glucose from the liver to the brain. In a long fast: an arrow of glucose that is thinner and beside it an arrow"
        " of ketone bodies."
    ))
def summary(c):
    inch(c)
    metabolic_map(c, lit=["glycogen", "gluconeogenesis", "ketone", "fat-burning"], at=(0, 0.62), width=2.95, tone="accent")
    lines(c, (1.48, 0.3), "one map, several organs")
    for k, words in enumerate(("after a meal", "at night", "in a long fast")):
        y = 2.72 - 1.08 * k
        liver(c, (X, y), 0.72)
        c.text((X + 0.62, y - 0.36), words)
        if k == 0:
            c.rounded_rect(X + 0.98, y - 0.1, X + 1.5, y + 0.1, 0.09, fill="#F6D9D5", color="#A2463D", width=0.9)
            lines(c, (X + 1.24, y + 0.24), "blood")
            c.arrow((X + 0.94, y), (X + 0.38, y), color="accent", width=3.0)
            continue
        brain(c, (X + 1.24, y), 0.72)
        if k == 1:
            c.arrow((X + 0.38, y), (X + 0.98, y), color="accent", width=3.0)
        else:
            c.arrow((X + 0.38, y - 0.08), (X + 0.98, y - 0.08), color="accent", width=1.3)
            c.arrow((X + 0.38, y + 0.08), (X + 0.98, y + 0.08), color="ink", width=2.6)
    c.text((X + 0.66, 1.84), "glucose", color="accent")
    c.text((X + 0.66, 0.84), "ketone bodies")
