"""L5, Chapter 15, fig:l5-15-year-end (04-errors-that-travel.md). Records of the orange-tip in the United Kingdom, by month and about New Year.
The numbers come from data/L5/records-near-home/extract/orange-tip-days.csv."""

import csv
from pathlib import Path

from _l5_15 import CODE, GREY, MID, box, say, w  # noqa: F401
from bhb.figlib import figure

ROOT = Path(__file__).resolve().parents[2]
with open(ROOT / "data/L5/records-near-home/extract/orange-tip-days.csv", encoding="utf8", newline="") as f:
    ROWS = [(r["month"], r["day"], int(r["records"])) for r in csv.DictReader(f)]
MONTHS = [sum(n for m, _, n in ROWS if m == str(k)) for k in range(1, 13)]
DAY = {(int(m), int(d)): n for m, d, n in ROWS if m.isdigit() and d.isdigit()}
DAYS = [(12, d) for d in range(17, 32)] + [(1, d) for d in range(1, 15)]
VALUES = [DAY[d] for d in DAYS]
assert MONTHS[3:6] == [228683, 431410, 70811] and DAY[12, 31] == 1097 and DAY[1, 1] == 136
assert max(n for d, n in zip(DAYS, VALUES, strict=True) if d not in ((12, 31), (1, 1))) == 2

W, H = w(1), 2.75
LOW, TOP = 0.52, H - 0.62


@figure("l5-15-year-end", size=(W, H), aspect="equal",
        alt="Two bar charts of records of the orange-tip in the United Kingdom. (a) By month: April 228,683, May 431,410 and June 70,811 are tall bars, the other months are too "
            "small to see well. (b) By day from 17 December to 14 January: 31 December has 1,097 records and 1 January 136, and no other day has more than 2.")
def year_end(c):
    c.view(0, W, 0, H)
    say(c, 0.02, H - 0.12, r"(a) \textbf{by month}", pos="right")
    x0, x1 = 0.10, 2.34
    step = (x1 - x0) / 12
    for k, n in enumerate(MONTHS):
        a, h = x0 + step * k, (TOP - LOW) * n / 440000
        c.polygon(box(a + 0.02, LOW, a + step - 0.02, LOW + h), fill=MID, color="ink", width=0.7)
        if k % 3 == 0 or k == 11:
            say(c, a + step / 2, LOW - 0.14, str(k + 1))
    for k, words, dx, pos in ((3, "228,683", -0.02, "center"), (4, "431,410", 0.05, "center"), (5, "70,811", 0.14, "center")):
        y = LOW + (TOP - LOW) * MONTHS[k] / 440000 + 0.12
        x = x0 + step * (k + 0.5) + dx
        if k == 3:
            x -= 0.18
        if k == 5:
            x += 0.10
        say(c, x, y, words, pos=pos)
    c.segment((x0, LOW), (x1, LOW), color="ink", width=1.2)
    say(c, (x0 + x1) / 2, 0.14, "month")

    b0, b1 = 2.80, W - 0.05
    say(c, 2.72, H - 0.12, r"(b) \textbf{by day about New Year}", pos="right")
    step = (b1 - b0) / len(DAYS)
    for k, (d, n) in enumerate(zip(DAYS, VALUES, strict=True)):
        a, h = b0 + step * k, (TOP - LOW) * n / 1100
        if n > 2:
            c.polygon(box(a + 0.008, LOW, a + step - 0.008, LOW + h), fill="accent", color="ink", width=0.7)
        if d in ((12, 17), (12, 24), (12, 31), (1, 7), (1, 14)):
            c.segment((a + step / 2, LOW), (a + step / 2, LOW - 0.05), color="ink", width=0.9)
            say(c, a + step / 2, LOW - 0.15, str(d[1]))
    k = DAYS.index((12, 31))
    say(c, b0 + step * k - 0.05, TOP - 0.10, "1,097 on", pos="left")
    say(c, b0 + step * k - 0.05, TOP - 0.28, "31 December", pos="left")
    say(c, b0 + step * (k + 2) + 0.06, LOW + 0.24, "136 on 1 January", pos="right")
    c.segment((b0, LOW), (b1, LOW), color="ink", width=1.2)
    cut = b0 + step * (k + 1)
    c.segment((cut, 0.06), (cut, 0.24), color="muted", width=0.9)
    say(c, cut - 0.08, 0.14, "December", pos="left")
    say(c, cut + 0.08, 0.14, "January", pos="right")
