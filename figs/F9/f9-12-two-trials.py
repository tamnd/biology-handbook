"""F9, Chapter 12, fig:f9-12-two-trials (05-malaria-work-in-vietnam.md). Deaths in two trials of severe malaria, from the abstracts of the papers."""

from _f9_12 import GREY, head, rect, say, w
from bhb.figlib import figure

W, H = w(1), 2.75
X0, X1 = 1.12, 3.72
TRIALS = [("Vietnam, 1996", [("quinine", 47, 276), ("artemether", 36, 284)], ["could be luck,", "$P = 0.16$"], 2.08),
          ("four countries, 2005", [("quinine", 164, 731), ("artesunate", 107, 730)], ["hardly luck,", "$P = 0.0002$"], 0.98)]


def X(v):
    return X0 + v * (X1 - X0) / 25


@figure("f9-12-two-trials", size=(W, H), aspect="equal",
        alt="Two pairs of horizontal bars with one scale from 0 to 25 deaths of every 100 patients. Vietnam, 1996: quinine 17.0, from 47 of 276; artemether 12.7, from 36 of "
        "284. Four countries, 2005: quinine 22.4, from 164 of 731; artesunate 14.7, from 107 of 730. Beside the first pair stand the words: could be luck, P = 0.16. Beside "
        "the second: hardly luck, P = 0.0002.")
def two_trials(c):
    c.view(0, W, 0, H)
    c.segment((X0, 0.50), (X0, 2.52), color="ink", width=1.1)
    c.segment((X0, 0.50), (X1, 0.50), color="ink", width=1.1)
    for v in range(0, 26, 5):
        c.segment((X(v), 0.50), (X(v), 0.45), color="ink", width=1.0)
        say(c, X(v), 0.33, str(v))
    say(c, (X0 + X1) / 2, 0.11, "deaths of every 100 patients")
    for name, bars, luck, y in TRIALS:
        head(c, X0 + 0.06, y + 0.42, name, pos="right")
        for k, (drug, died, n) in enumerate(bars):
            v = y + 0.15 - 0.33 * k
            share = 100 * died / n
            rect(c, X0, v - 0.12, X(share), v + 0.12, fill=GREY if k == 0 else "accent", color="ink", width=0.8)
            say(c, X0 - 0.08, v, drug, pos="left")
            say(c, X(share) + 0.05, v, f"{share:.1f}", pos="right")
        for k, t in enumerate(luck):
            say(c, 4.16, y + 0.07 - 0.18 * k, t, pos="right")
