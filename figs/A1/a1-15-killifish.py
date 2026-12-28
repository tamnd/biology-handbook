"""A1, Chapter 15, fig:a1-15-killifish (section 3). Conspicuous movements of killifish with two flukes, after Weinersmith and others 2023."""

from _a1_15 import CODE, lines, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(0.82), 2.35
ROWS = [(1.72, 1.0, None, ["sea water only"], "1"), (1.24, 1.8, (1.4, 2.3), ["\\textit{Euhaplorchis}", "on the brain"], "1.8"), (0.76, 2.5, (1.4, 4.0), ["second fluke", "in the muscles"], "2.5")]
X0, X1 = 1.42, 4.18


def px(v):
    return X0 + (X1 - X0) * v / 4.2


@figure("a1-15-killifish", size=(W, H),
        alt="Three points on a scale from 0 to 4 times the movements of fish without flukes: sea water only 1; Euhaplorchis on the brain 1.8 with a bar from 1.4 to 2.3; a second fluke in"
            " the muscles 2.5 with a bar from 1.4 to 4.0. A dashed line stands at 1.")
def chart(c):
    c.view(0, W, 0, H)
    base = 0.44
    c.segment((X0, base), (X1, base), color="ink", width=0.9)
    for v in range(5):
        c.segment((px(v), base), (px(v), base - 0.05), color="ink", width=0.9)
        say(c, px(v), base - 0.15, str(v))
    say(c, (X0 + X1) / 2, 0.10, "times the movements without flukes")
    c.segment((px(1), base), (px(1), 1.98), color="muted", width=1.0, dash="dashed")
    say(c, px(1), 2.12, "no effect")
    for y, v, bar, name, num in ROWS:
        lines(c, 1.30, y + 0.0825 * (len(name) - 1), name, pos="left")
        if bar:
            c.segment((px(bar[0]), y), (px(bar[1]), y), color="accent", width=2.2)
            for b in bar:
                c.segment((px(b), y - 0.05), (px(b), y + 0.05), color="accent", width=1.4)
        c.circle((px(v), y), 0.055, fill="accent" if bar else "white", color="accent" if bar else "ink", width=1.4)
        say(c, px(v) + (0 if bar else 0.18), y + (0.17 if bar else 0), num)
