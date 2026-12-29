"""F7, Chapter 3, fig:f7-03-papers. Papers on two false lines that came out after the news."""

import csv

from _f7_03 import CODE, DATA, inch, say, tick_mark  # noqa: F401
from bhb.figlib import figure


def sheet(c, x, y, dark):
    c.polygon([(x, y), (x + 0.24, y), (x + 0.24, y + 0.26), (x + 0.16, y + 0.34), (x, y + 0.34)], fill="ink" if dark else "white", color="ink", width=0.8)
    if dark:
        tick_mark(c, x + 0.115, y + 0.16, 0.13)
    else:
        for k in range(3):
            c.segment((x + 0.05, y + 0.08 + 0.07 * k), (x + 0.19 - 0.05 * (k == 2), y + 0.08 + 0.07 * k), color="muted", width=0.6)


@figure(
    "f7-03-papers",
    size=(5.29, 2.55),
    alt=(
        "Two rows of small sheets, papers that came out after 2001. ALVA-31: 22 sheets, two of them dark with a tick. "
        "JCA-1: 18 sheets, three of them dark with a tick. A key says: dark, the paper names the mistake."
    ))
def papers(c):
    inch(c)
    with open(DATA / "papers.csv", encoding="utf-8") as f:
        n = {(r["line"], r["what"]): int(r["number"]) for r in csv.DictReader(f)}
    for line, y0 in (("ALVA-31", 1.0), ("JCA-1", 0.0)):
        total = n[line, "papers after the line was shown to be false"]
        named = n[line, "of these: name the wrong identity"]
        assert (total, named) == {"ALVA-31": (22, 2), "JCA-1": (18, 3)}[line]
        c.text((0, y0 + 0.21), r"\strut\textbf{" + line + "}", pos="right", gap=0)
        for k in range(total):
            sheet(c, 0.85 + 0.37 * (k % 11), y0 + 0.2 - 0.42 * (k // 11) + 0.04, k < named)
    sheet(c, 0.85, -0.86, True)
    say(c, 1.2, -0.69, "the paper names the mistake", pos="right", gap=0)
