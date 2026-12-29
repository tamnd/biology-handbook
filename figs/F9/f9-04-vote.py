"""F9, Chapter 4, fig:f9-04-vote. (a) The ballots of 18 July 2024. (b) The two new rules on a time line."""

from _f9_04 import CODE, box, rect, w, words  # noqa: F401
from bhb.figlib import figure, tint

W = w(1)
YES, NO = 351, 205
NEEDED = 334          # the smallest whole number that is at least 0.60 of all ballots


@figure("f9-04-vote", size=(W, 3.05), panels=2, cols=1, aspect="equal", alt="Panel (a): a horizontal bar of 556 ballots, 351 yes and 205 no, with a dashed line at 334, the "
             "number needed. Panel (b): a time line with a mark at 1 January 2026. Names published before: 301 "
             "names lose the letter, other old names stay. Names published from then on: may be rejected if "
             "derogatory to a group of people.")
def vote(a, b):
    total = YES + NO
    assert NEEDED - 1 < 0.6 * total <= NEEDED
    a.view(0, W, 0.14, 1.3)
    b.view(0, W, 0.2, 1.36)

    def at(n):
        return 0.1 + n / total * (W - 0.2)

    rect(a, at(0), 0.42, at(YES), 0.92, fill=tint("accent", 0.55), color="accent", width=1.0)
    rect(a, at(YES), 0.42, at(total), 0.92, fill="white", color="muted", width=1.0)
    words(a, at(YES / 2), 0.67, ["351 yes"], color="ink")
    words(a, at(YES + NO / 2), 0.67, ["205 no"], color="ink")
    a.segment((at(NEEDED), 0.3), (at(NEEDED), 1.06), color="ink", width=1.3, dash="dashed")
    words(a, at(NEEDED), 1.17, ["334 needed"], color="ink")
    words(a, at(0), 0.25, ["0"])
    words(a, at(total) - 0.02, 0.25, ["556"], pos="left")
    a.caption = "the vote"
    mid = W / 2
    b.segment((0.1, 1.0), (mid, 1.0), color="muted", width=2.0)
    b.arrow((mid, 1.0), (W - 0.1, 1.0), color="accent", width=2.0)
    b.segment((mid, 0.88), (mid, 1.12), color="ink", width=1.6)
    words(b, mid, 1.25, ["1 January 2026"], color="ink")
    words(b, mid / 2, 1.14, ["published before"])
    words(b, 1.5 * mid + 0.1, 1.14, ["published from then on"])
    box(b, mid / 2 + 0.02, 0.5, 2.36, 0.5, ["301 names lose the letter", "other old names stay"], color="muted")
    box(b, 1.5 * mid, 0.5, 2.36, 0.5, ["may be rejected if derogatory", "to a group of people"], color="accent",
        fill=tint("accent", 0.85))
    b.caption = "the two rules"
