"""F11, Chapter 10, fig:summary. Five cases of the chapter: what somebody took, what was missing, and what came after
[@hoodiacase2008; @us5401504; @epot0416; @nagoyaparties2026; @carbonbrief2026; @teaika2025; @carroll2020].
"""

from _f11_10 import CODE, box, w, words  # noqa: F401
from bhb.figlib import figure, tint

ROWS = [
    (("hoodia, 1997",), ("the name and the", "yes of the San"), ("an agreement, 2003",)),
    (("turmeric and neem",), ("novelty, and an", "inventive step"), ("the patents fell,", "1997 to 2005")),
    (("leaves and seeds",), ("a rule across", "borders"), ("the protocol,", "143 parties")),
    (("sequences in a file",), ("a gate and a share",), ("a fund, nearly", "empty in 2026")),
    (("data on a treasure",), ("a say",), ("the CARE principles",)),
]
X = (0.08, 1.85, 3.6)
STEP = 0.46


@figure("f11-10-summary", size=(w(1), 3.2), aspect="equal",
        alt="A table of five rows and three columns: what somebody took, what was missing, what came after. Hoodia, 1997: the "
            "name and the yes of the San; an agreement, 2003. Turmeric and neem: novelty and an inventive step; the "
            "patents fell, 1997 to 2005. Leaves and seeds: a rule across borders; the protocol, 143 parties. Sequences "
            "in a file: a gate and a share; a fund, nearly empty in 2026. Data on a treasure: a say; the CARE "
            "principles. A line below reads: ask first, agree on terms, share, write it down.")
def summary(c):
    base = 0.45
    top = base + len(ROWS) * STEP
    box(c, 0, top, 5.29, top + 0.32, fill=tint("ink", 0.9), width=1.0)
    for x, head in zip(X, ("what somebody took", "what was missing", "what came after")):
        words(c, x, top + 0.16, head)
    for k, row in enumerate(ROWS):
        y = top - STEP * (k + 0.5)
        box(c, 0, y - STEP / 2, 5.29, y + STEP / 2, color="muted", width=0.7)
        for j, lines in enumerate(row):
            words(c, X[j], y + 0.085 * (len(lines) - 1), lines, color="accent" if j == 1 else "ink", step=0.17)
    c.text((2.645, 0.16), "ask first, agree on terms, share, write it down", pos="center", size="small")
