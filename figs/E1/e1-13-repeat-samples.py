"""E1, Chapter 13, fig:e1-13-repeat-samples (06-how-sure-is-a-branch.md). Left, how a repeated sample is made, with places 92 to 101
of the kappa-casein gene. Right, the shares of 1,000 samples from data/E1/hippo-whale-genes/fetch.py --repeat."""

from _e1_13 import say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.05
COLS = {92: "TCCT", 93: "AAAA", 94: "GGGG", 95: "CCCC", 96: "TTTT", 97: "GGGG", 98: "TTCC", 99: "AAAA", 100: "CTCC", 101: "CCTT"}
DRAWN = [92, 92, 93, 95, 95, 96, 98, 99, 99, 100]
PAIR = {92: "series2", 98: "series1", 101: "series1"}
S = 0.205


def columns(c, x0, y, places):
    for k, p in enumerate(places):
        x = x0 + S * (k + 0.5)
        col = PAIR.get(p)
        c.rounded_rect(x - 0.09, y - 0.36, x + 0.09, y + 0.36, 0.04, color=col or tint("muted", 0.4), width=1.2 if col else 0.7,
                       fill=tint(col, 0.75) if col else "white")
        for r, ch in enumerate(COLS[p]):
            c.text((x, y + 0.255 - 0.17 * r), r"\strut " + ch, color="ink" if col else "mutedtext")


@figure("e1-13-repeat-samples", size=(W, H), aspect="equal",
        alt="Left, a strip of the method: a row of columns of letters, then a new row in which some columns stand twice "
            "and some are missing, then a count of votes. Right, bars for four tests of the pair hippopotamus and whale "
            "in 1,000 repeated samples. Against the pig: kappa-casein 88 per cent, BRCA1 more than 99 per cent. Against "
            "the cow: kappa-casein 56 per cent, BRCA1 61 per cent. A dashed line stands at 95 per cent.")
def repeat_samples(c):
    c.view(0, W, 0, H)
    x0 = 0.03
    mid = x0 + S * 5
    columns(c, x0, 2.62, list(COLS))
    c.arrow((x0 + 0.12, 2.20), (x0 + 0.12, 1.80), color="ink", width=1.3)
    say(c, x0 + 0.24, 2.0, "draw ten, put each back", pos="right")
    columns(c, x0, 1.38, DRAWN)
    c.arrow((x0 + 0.12, 0.96), (x0 + 0.12, 0.60), color="ink", width=1.3)
    say(c, x0 + 0.24, 0.78, "count the votes", pos="right")
    say(c, x0, 0.40, "pig and hippo: 2", pos="right", color="series2")
    say(c, x0, 0.17, "hippo and whale: 1", pos="right", color="series1")
    del mid
    a, b = 3.38, 4.80
    at = lambda v: a + (b - a) * v / 100  # noqa: E731
    say(c, 2.45, 2.88, "hippo and whale in front", pos="right")
    rows = [("against the pig", None, 2.60), ("kappa-casein", 88, 2.33), ("BRCA1", 99.6, 2.03), ("against the cow", None, 1.66),
            ("kappa-casein", 56, 1.39), ("BRCA1", 61, 1.09)]
    for name, v, y in rows:
        if v is None:
            say(c, 2.45, y, name, pos="right", color="mutedtext")
            continue
        say(c, a - 0.03, y, r"\textit{BRCA1}" if name == "BRCA1" else name, pos="left")
        c.polygon([(a, y - 0.09), (at(v), y - 0.09), (at(v), y + 0.09), (a, y + 0.09)], fill="series1", color=None, width=0)
        say(c, b + 0.04, y, r"$>99$" if v > 99 else str(v), pos="right")
    c.segment((a, 0.90), (a, 2.50), color="ink", width=1.0)
    c.segment((a, 0.90), (b, 0.90), color="ink", width=1.0)
    c.segment((at(95), 0.90), (at(95), 2.50), color="ink", width=1.1, dash="dashed")
    for v in (0, 50, 95):
        c.segment((at(v), 0.90), (at(v), 0.85), color="ink", width=1.0)
        say(c, at(v), 0.74, str(v))
    say(c, (a + b) / 2, 0.50, "per cent of 1,000 samples")
