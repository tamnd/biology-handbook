"""E1, Chapter 2, fig:e1-02-storm-lizards. Anolis scriptus before and after two hurricanes (Donihue et al. 2018)."""

from _e1_02 import CODE, frame, w  # noqa: F401
from bhb.figlib import figure

EVENTS = [(6.0, ["first survey,", "71 lizards"], "ink"), (4.4, ["hurricane Irma,", "four days later"], "accent"),
          (2.8, ["hurricane Maria,", "two weeks later"], "accent"),
          (1.2, ["second survey,", "three weeks later,", "93 lizards"], "ink")]
CHANGES = [("front toepad", 9.2), ("back toepad", 6.1), ("upper arm", 1.8), ("body length", -1.4), ("thigh", -6.0)]


@figure("e1-02-storm-lizards", size=(w(1), 2.8), panels=2, cols=2, ratios=[0.72, 1.28], aspect="auto",
        alt="Two parts. On the left, a time line with four marks from top to bottom: first survey with 71 lizards,"
            " hurricane Irma four days later, hurricane Maria two weeks after that, second survey with 93 lizards three"
            " weeks after Maria. On the right, a chart of the change of the mean in percent with a vertical zero line."
            " Points lie at plus 9.2 for the front toepad, plus 6.1 for the back toepad, plus 1.8 for the upper arm,"
            " minus 1.4 for the body length and minus 6 for the thigh.")
def storm(a, b):
    a.view(0, 5, 0, 7.2)
    a.path([(0.5, 6.7), (0.5, 0.5)], color="muted", width=1.2, arrow="->")
    for y, lines, col in EVENTS:
        a.point((0.5, y), color=col, r=3.0)
        for k, line in enumerate(lines):
            a.text((0.9, y + 0.23 * (len(lines) - 1) - 0.46 * k), line, pos="right", size="footnotesize")
    a.caption = "the events"
    n = len(CHANGES)
    frame(b, -10.5, 13.5, 0.4, n + 0.6, drop=0.2, x="change of the mean (\\%)", y=None,
          xticks=[-5, 0, 5, 10], yticks=[], grid=False)
    b.segment((0, 0.4), (0, n + 0.6), color="ink", width=1.0)
    for k, (name, v) in enumerate(CHANGES):
        y = n - k
        b.text((-10.5, y), "\\strut " + name, pos="left", size="footnotesize")
        b.segment((0, y), (v, y), color="accent", width=2.4)
        b.point((v, y), color="accent", r=3.2)
        b.text((v, y), f"{v:+.1f}".replace("-", "−"), pos="right" if v > 0 else "left", size="footnotesize", gap=5)
    b.caption = "before and after"
