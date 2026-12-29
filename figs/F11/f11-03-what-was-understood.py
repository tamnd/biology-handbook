"""F11, Chapter 3, fig:what-was-understood. What participants had understood: means of many studies (Tam 2015)."""

from _f11_03 import CODE, box, mid, w  # noqa: F401
from bhb.figlib import figure, tint

BARS = [("free to leave", 75.8), ("nature of the study", 74.7), ("purpose", 69.6), ("risks", 67.0),
        ("can name one risk", 54.9), ("placebo", 53.3), ("chance decides the group", 52.1)]
X0, FULL, STEP = 1.72, 3.3, 0.3


@figure("f11-03-what-was-understood", size=(w(1), 2.65), aspect="equal",
        alt="Seven horizontal bars, the share of participants who had understood, of 100. Free to leave: 75.8. Nature of "
            "the study: 74.7. Purpose: 69.6. Risks: 67.0. Can name one risk: 54.9. Placebo: 53.3. Chance decides the "
            "group: 52.1. A dashed line stands at 100: what the form promises.")
def understood(c):
    top = 2.2
    for k, (name, share) in enumerate(BARS):
        y = top - STEP * (k + 0.5)
        x = X0 + FULL * share / 100
        box(c, X0, y - 0.095, x, y + 0.095, fill=tint("series1", 0.55), color="series1", width=1.0)
        mid(c, X0 - 0.08, y, name, pos="left")
        mid(c, x + 0.07, y, f"{share:.1f}", pos="right")
    c.segment((X0, top), (X0, top - 7 * STEP), color="ink", width=1.2)
    c.segment((X0 + FULL, top + 0.12), (X0 + FULL, top - 7 * STEP), color="ink", width=1.4, dash="dashed")
    mid(c, 5.24, top + 0.27, "what the form promises: 100", pos="left")
