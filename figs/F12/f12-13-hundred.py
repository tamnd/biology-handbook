"""F12, Chapter 13, fig:f12-13-hundred (section 3). One hundred people with and without an antibiotic. Counts of the trial of Kaiser and others 1996 in the review of Kenealy and Arroll 2013."""

from _f12_13 import head, say, w
from bhb.figlib import figure

W, H = w(1), 2.95
STEP = 0.112
ROWS = [(1.58, "not better", "on day 5", (97 / 146, 94 / 142)), (0.22, "unwanted", "effect", (34 / 146, 7 / 142))]
COLS = [(1.28, "with the antibiotic"), (3.36, "with the empty tablet")]
COUNTS = [[round(100 * s) for s in r[3]] for r in ROWS]
assert COUNTS == [[66, 66], [23, 5]]


@figure("f12-13-hundred", size=(W, H), aspect="equal",
        alt="Four blocks of 100 dots each. Upper row, not better on day five: 66 filled dots with the antibiotic and 66 with the empty tablet. Lower row, unwanted effects: 23 filled "
            "dots with the antibiotic and 5 with the empty tablet.")
def hundred(c):
    c.view(0, W, 0, H)
    for x, name in COLS:
        head(c, x + 4.5 * STEP + 0.24, H - 0.12, name)
    for (y, one, two, _), counts in zip(ROWS, COUNTS, strict=True):
        m = y + 4.5 * STEP
        say(c, 0.02, m + 0.10, one, pos="right")
        say(c, 0.02, m - 0.10, two, pos="right")
        for (x, _), n in zip(COLS, counts, strict=True):
            for i in range(100):
                p = (x + STEP * (i % 10), y + STEP * (9 - i // 10))
                if i < n:
                    c.circle(p, 0.043, fill="accent", color="accent", width=0.6)
                else:
                    c.circle(p, 0.043, fill="white", color="muted", width=0.6)
            c.text((x + 9 * STEP + 0.14, m), r"\strut\Large\textbf{" + str(n) + "}", pos="right", color="ink")
    c.segment((0.02, 1.42), (W - 0.04, 1.42), color="light", width=0.8)
