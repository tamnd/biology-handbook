"""M1, Chapter 2, fig:m1-02-summary. The chapter in three pictures."""

import numpy as np
from _m1_02 import CODE, KIND, bead, inch, panels, say, sign  # noqa: F401
from bhb.figlib import tint
from bhb.figlib import figure


@figure("m1-02-summary",
    size=(5.33, 2.55),
    alt="Three panels. The kinds: four beads, oily, polar, positive with a plus sign and negative with a minus "
    "sign, each with letters of its members. The rule: a pH line with a base group that is positive below its "
    "pKa and neutral above it, and an acid group that is neutral below its pKa and negative above it. The "
    "point: a falling curve of net charge that crosses zero at the isoelectric point, with particles that push "
    "each other apart on both sides and stick together at the point.")
def draw_summary(c):
    inch(c)

    def kinds(p):
        for j, (a, name, letters) in enumerate(
            (
                ("A", "oily", "A V L I M F W P"),
                ("S", "polar", "G S T C N Q Y"),
                ("K", "positive", "K R H"),
                ("D", "negative", "D E"),
            )
        ):
            y = 0.62 - 0.4 * j
            bead(p, (-0.66, y - 0.02), a, 0.11)
            if a in "KD":
                sign(p, (-0.53, y + 0.09), "+" if a == "K" else "-", 0.055)
            say(p, (-0.42, y + 0.07), name, pos="right", gap=0)
            p.label((-0.42, y - 0.1), r"\mathrm{" + letters.replace(" ", r"\,") + "}", pos="right", gap=0)

    def rule(p):
        p.arrow((-0.76, 0), (0.76, 0), width=1.0)
        say(p, (0.72, -0.03), "pH", pos="below", gap=0)
        p.segment((0, -0.62), (0, 0.62), color="muted", dash="dashed", width=0.8)
        p.label((0, 0.6), r"\mathrm{p}K_\mathrm{a}", pos="above", gap=1)
        for y, name, low, high in ((0.24, "base group", "+", "0"), (-0.42, "acid group", "0", "-")):
            for x, s in ((-0.4, low), (0.4, high)):
                sign(p, (x, y), s, 0.1)
        say(p, (-0.4, 0.45), "base")
        say(p, (-0.4, -0.2), "acid")

    def point(p):
        x = np.linspace(-0.72, 0.72, 80)
        p.segment((-0.76, 0.3), (0.76, 0.3), color="muted", width=0.8)
        p.path(np.stack([x, 0.3 - 0.33 * np.tanh(3.2 * x)], axis=1), color="ink", width=1.6)
        p.point((0, 0.3), r=2.8)
        say(p, (0.1, 0.45), "pI", pos="right", gap=0)
        for x, s in ((-0.52, "+"), (0.52, "-")):
            for d in (-1, 1):
                p.circle((x + 0.09 * d, -0.42), 0.07, fill=KIND["plus" if s == "+" else "minus"], width=0.7)
                p.segment((x + 0.09 * d - 0.035, -0.42), (x + 0.09 * d + 0.035, -0.42), width=0.9)
                if s == "+":
                    p.segment((x + 0.09 * d, -0.455), (x + 0.09 * d, -0.385), width=0.9)
                p.arrow((x + 0.09 * d, -0.56), (x + 0.24 * d, -0.56), color="muted", width=0.9)
        for q in ((-0.07, -0.4), (0.07, -0.4), (0.0, -0.52), (0.0, -0.29)):
            p.circle(q, 0.07, fill=tint("ink", 0.68), color="ink", width=0.7)

    panels(
        c,
        [
            ("The kinds", kinds, "20 side chains"),
            ("The rule", rule, "protons leave|above the p$K_\\mathrm{a}$"),
            ("The point", point, "net charge zero|at the pI"),
        ],
        pitch=1.77,
        high=2.5,
        middle=0.12,
    )
