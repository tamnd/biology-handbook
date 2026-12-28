"""L5, Chapter 1, fig:l5-01-dangers (05-dangers-in-order.md). Deaths in the world in a year, for all people. Sources: roads
CDC 2025 (1.19 million, data of 2021); heat Zhao and others 2021 (489,075); drowning Peden and others 2025 (300,000 in 2021);
snakes (100,000), dogs (40,000) and dengue (52,677 in 2023) Ritchie, Our World in Data."""

from _l5_01 import BLUE, BROWN, CODE, GREEN, RED, w  # noqa: F401
from bhb.figlib import figure, tint

BARS = [("road traffic", 1_190_000), ("heat", 490_000), ("drowning", 300_000), ("snakes", 100_000), ("dengue", 53_000), ("dogs, by rabies", 40_000)]


@figure("l5-01-dangers", size=(w(1), 2.45), aspect="auto",
        alt="Six horizontal bars for deaths in the world in a year. Road traffic about 1,190,000. Heat about 490,000. Drowning about"
            " 300,000. Snakes about 100,000. Dengue about 53,000. Dogs, by rabies, about 40,000.")
def dangers(c):
    c.view(-430, 1480, -0.75, 6.35)
    c.segment((0, -0.1), (0, 6.1), color="ink", width=0.9)
    for k, (name, n) in enumerate(BARS):
        y = 5.5 - k
        c.polygon([(0, y - 0.3), (n / 1000, y - 0.3), (n / 1000, y + 0.3), (0, y + 0.3)], fill=tint(RED, 0.35) if k else tint(RED, 0.05), color="ink", width=0.7)
        c.text((-22, y), "\\strut " + name, pos="left", color="ink")
        c.text((n / 1000 + 18, y), f"\\strut {n:,}", pos="right", color="ink")
    c.text((0, -0.45), "\\strut deaths in the world in a year", pos="right", color="mutedtext")
