"""A1, Chapter 16, fig:a1-16-hundred (03-counting-the-names.md). The named animals of the world as 100 species. The counts
are those of the table in the section, from the Catalogue of Life of 4 December 2026 (refs/col2026.yaml)."""

from _a1_16 import BLUE, BROWN, CODE, GREEN, PLUM, RED, beetle, fish, fly, snail, spider, w, worm  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.4
ALL = 1491321
COUNTS = {"beetles": 331996, "insects": 1012868 - 331996, "arthropods": 1208759 - 1012868, "molluscs": 90029, "backbone": 76719}
COUNTS["others"] = ALL - sum(COUNTS.values())

GROUPS = [
    ("beetles", 22, ["beetles"], lambda c, x, y, s: beetle(c, x, y, 0.72 * s, angle=90, width=0.5), tint(GREEN, 0.85)),
    ("insects", 46, ["other insects"], lambda c, x, y, s: fly(c, x, y, 0.8 * s, angle=90, width=0.45), "white"),
    ("arthropods", 13, ["other arthropods"], lambda c, x, y, s: spider(c, x - 0.1 * s * 0, y, 0.75 * s, angle=90, width=0.5), tint(BROWN, 0.8)),
    ("molluscs", 6, ["molluscs"], lambda c, x, y, s: snail(c, x, y + 0.03 * s, 0.75 * s, width=0.5), tint(RED, 0.88)),
    ("backbone", 5, ["with a backbone"], lambda c, x, y, s: fish(c, x, y, 0.8 * s, width=0.5), tint("accent", 0.8)),
    ("others", 8, ["all others"], lambda c, x, y, s: worm(c, x, y, 0.8 * s), tint(PLUM, 0.88)),
]
assert sum(g[1] for g in GROUPS) == 100
for name, number, *_ in GROUPS:
    assert round(100 * COUNTS[name] / ALL) == number, (name, 100 * COUNTS[name] / ALL)


@figure("a1-16-hundred", size=(W, H), aspect="equal",
        alt="A square of ten by ten small boxes; each box stands for one of 100 named animal species. 22 boxes are marked as"
            " beetles, 46 as other insects, 13 as other arthropods, 6 as molluscs, 5 as animals with a backbone and 8 as all"
            " other animals. The key on the right gives the name and the number of each group, and each group has its own small"
            " sign in the box.")
def hundred(c):
    c.view(0, W, 0, H)
    d, x0, y0 = 0.325, 0.08, 3.32
    cells = [g for g in GROUPS for _ in range(g[1])]
    for k, (_, _, _, icon, fill) in enumerate(cells):
        x, y = x0 + d * (k % 10), y0 - d * (k // 10 + 1)
        c.polygon([(x, y), (x + d, y), (x + d, y + d), (x, y + d)], fill=fill, color="muted", width=0.4)
        icon(c, x + d / 2, y + d / 2, d)
    for k, (_, number, words, icon, fill) in enumerate(GROUPS):
        y = 2.98 - 0.52 * k
        c.polygon([(3.52, y - d / 2), (3.52 + d, y - d / 2), (3.52 + d, y + d / 2), (3.52, y + d / 2)], fill=fill, color="muted", width=0.5)
        icon(c, 3.52 + d / 2, y, d)
        c.text((3.92, y + 0.085), f"\\strut\\textbf{{{number}}}", pos="right")
        c.text((3.92, y - 0.085), "\\strut " + words[0], pos="right")
