"""L5, Chapter 15, fig:l5-15-two-records (01-four-parts-of-a-record.md). A record with its parts marked, and a message beside it. Made-up data."""

from _l5_15 import CODE, FAINT, LIGHTLEAF, PAPER, box, head, mark, orange_tip, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.55
LINES = ["orange-tip, male, sure", "Garden 1, hedge, within 25 m", "2026-04-14, 10:20", "An"]
NOTE = ["butterfly,", "orange and white", "", "the other day", ""]


@figure("l5-15-two-records", size=(W, H), aspect="equal",
        alt="Two drawn cards. The left card, a record, has five numbered lines. 1 what: orange-tip, male, sure. 2 where: Garden 1, hedge, within 25 metres. 3 when: "
            "2026-04-14, 10:20. 4 who: An. 5 evidence: a small picture of a white butterfly whose front wings have orange tips. The right card, a message, has: butterfly, "
            "orange and white; where, a question mark; the other day; who, a question mark; no picture.")
def two_records(c):
    c.view(0, W, 0, H)
    head(c, 0.04, H - 0.12, "a record", pos="right")
    x0, x1, top = 0.02, 3.30, H - 0.28
    c.polygon(box(x0, 0.03, x1, top), fill=PAPER, color="ink", width=1.0)
    for k, words in enumerate(LINES):
        y = top - 0.24 - 0.35 * k
        mark(c, x0 + 0.17, y, k + 1)
        say(c, x0 + 0.34, y, words, pos="right")
        if k < 2:
            c.segment((x0 + 0.36, y - 0.15), (x1 - 0.12, y - 0.15), color="muted", width=0.6)
        else:
            c.segment((x0 + 0.36, y - 0.15), (x0 + 1.72, y - 0.15), color="muted", width=0.6)
    px0, px1, py0, py1 = 2.02, 3.18, 0.14, 1.30
    c.polygon(box(px0, py0, px1, py1), fill=LIGHTLEAF, color="ink", width=1.0)
    orange_tip(c, (px0 + px1) / 2, (py0 + py1) / 2 - 0.03, 0.98, 0.18)
    y = top - 0.24 - 0.35 * 4
    mark(c, x0 + 0.17, y, 5)
    say(c, x0 + 0.34, y, "a picture", pos="right")
    c.arrow((x0 + 1.30, y), (px0 - 0.05, y), color="ink", width=1.2)

    m0, m1 = 3.52, W - 0.02
    head(c, m0 + 0.02, H - 0.12, "a message", pos="right")
    c.rounded_rect(m0, 0.03, m1, top, 0.10, color="ink", width=1.0, fill=FAINT)
    say(c, m0 + 0.14, top - 0.18, "butterfly,", pos="right")
    say(c, m0 + 0.14, top - 0.37, "orange and white", pos="right")
    say(c, m0 + 0.14, top - 1.08, "the other day", pos="right")
    for y in (top - 0.73, top - 1.44):
        c.rounded_rect(m0 + 0.14, y - 0.13, m0 + 0.98, y + 0.13, 0.03, color="accent", width=1.0, dash="dashed")
        say(c, m0 + 0.56, y, r"\textbf{?}", color="accent")
    say(c, m0 + 0.14, top - 1.82, "no picture", pos="right")
