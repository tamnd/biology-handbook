"""F3, Chapter 11, fig:f3-11-reactivity-ladder. The five acyl donors as the rungs of a ladder, the strongest at the
top."""

from _f3_kit import CODE, card, chem, inch, lines  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-11-reactivity-ladder",
    size=(4.75, 3.5),
    alt="A vertical ladder of five rungs, most reactive at the top, least reactive at the bottom. Top rung,"
    " acyl chloride R-CO-Cl, marked flask only, most reactive. Next, acid anhydride R-CO-O-CO-R. Next,"
    " thioester R-CO-S-R, marked the carrier of the cell, in the accent colour. Next, ester R-CO-O-R."
    " Bottom rung, amide R-CO-NH-R, marked holds a protein together. A downward arrow on the left runs"
    " from the top rung to the bottom, marked runs downhill; an upward arrow on the right runs from bottom"
    " to top, marked needs energy. A note reads a higher rung can hand its acyl group to make a lower one.")
def reactivity_ladder(c):
    inch(c)
    rows = (
        ("acyl chloride", "flask only, most reactive", "R-CO-Cl"),
        ("acid anhydride", "", "R-CO-O-CO-R"),
        ("thioester", "the carrier of the cell", "R-CO-S-R"),
        ("ester", "", "R-CO-O-R"),
        ("amide", "holds a protein together", "R-CO-NH-R"),
    )
    x0, x1, dy = 0.78, 3.78, 0.54
    for i, (name, note, form) in enumerate(rows):
        y = -dy * i
        own = i == 2
        card(
            c,
            x0,
            y - 0.22,
            x1,
            y + 0.22,
            fill=tint("accent", 0.85) if own else None,
            color="accent" if own else "muted",
        )
        c.text((x0 + 0.12, y + (0.09 if note else 0)), name, pos="right", gap=0)
        if note:
            c.text((x0 + 0.12, y - 0.09), note, pos="right", gap=0, color="muted")
        chem(c, (x1 - 0.12, y), form, pos="left", gap=0)
    c.arrow((0.35, 0.2), (0.35, -4 * dy + 0.15), color="accent", width=1.6)
    lines(c, (0.35, -4 * dy + 0.05), "runs|downhill", pos="below", gap=0, color="accent")
    c.arrow((4.2, -4 * dy + 0.15), (4.2, 0.2), color="muted", width=1.2)
    lines(c, (4.2, -4 * dy + 0.05), "needs|energy", pos="below", gap=0, color="muted")
    c.text(
        (2.28, -4 * dy - 0.45), "a higher rung can hand its acyl group to make a lower one", pos="center", color="muted"
    )
