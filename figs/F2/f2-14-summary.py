"""F2, Chapter 14, fig:summary. The chapter in one picture: proton handover, the pH scale, strong against weak."""

from _f2_14 import CODE, proton, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-14-summary", size=(w(0.95), 2.6), aspect="auto", panels=3, share=False,
        alt="Three panels. The left panel, a proton changing hands, shows one molecule passing a small circle marked H"
            " plus to another, with the giver labelled acid and the taker labelled base. The middle panel, the pH"
            " scale, shows a short ruler from 0 to 14 with a bracket spanning one unit labelled ten times the hydrogen"
            " ions. The right panel, strong against weak, shows two beakers at the same level, one full of separated"
            " ions and one full of whole molecules with a few ions.")
def summary(c1, c2, c3):
    # panel 1: a proton changing hands
    c1.circle((1.0, 1.8), 0.3, color="ink", width=0.9, fill="light")
    c1.circle((3.0, 1.8), 0.3, color="ink", width=0.9, fill="light")
    proton(c1, 2.0, 2.3)
    c1.arrow((1.3, 2.2), (2.7, 2.2), color="accent", width=0.9)
    c1.text((1.0, 1.2), "acid", pos="center", size="footnotesize", color="accent")
    c1.text((3.0, 1.2), "base", pos="center", size="footnotesize", color="muted")
    c1.text((2.0, 3.0), "a proton changes hands", pos="above", size="footnotesize", color="ink")
    # panel 2: the pH scale with a one-unit bracket
    y = 1.8
    c2.path([(0.4, y), (4.0, y)], color="ink", width=1.1)
    for i, ph in enumerate((0, 7, 14)):
        x = 0.4 + ph / 14 * 3.6
        c2.tick((x, y), (0, 1), length=3.0)
        c2.label((x, y), str(ph), pos="below", size="footnotesize", color="mutedtext", tick=True)
    xa = 0.4 + 5 / 14 * 3.6
    xb = 0.4 + 6 / 14 * 3.6
    c2.brace((xb, y + 0.2), (xa, y + 0.2), color="accent", amplitude=4.0)
    c2.text((2.2, y + 0.95), "ten times the H+", pos="center", size="footnotesize", color="accent")
    c2.text((2.2, 3.0), "the pH scale", pos="above", size="footnotesize", color="ink")
    # panel 3: strong against weak
    import itertools
    for k, (bx, split) in enumerate([(1.0, True), (3.0, False)]):
        c3.path([(bx - 0.5, 2.6), (bx - 0.5, 1.0), (bx + 0.5, 1.0), (bx + 0.5, 2.6)], color="ink", width=0.9)
        for i, (px, py) in enumerate(itertools.product((bx - 0.25, bx + 0.25), (1.3, 1.8, 2.3))):
            if split:
                col = "accent" if i % 2 == 0 else "muted"
                c3.point((px, py), color=col, r=1.5)
            else:
                if i == 2:
                    c3.point((px, py), color="accent", r=1.5)
                else:
                    c3.circle((px, py), 0.1, color="ink", width=0.6, fill="light")
    c3.text((1.0, 0.75), "strong", pos="center", size="footnotesize", color="ink")
    c3.text((3.0, 0.75), "weak", pos="center", size="footnotesize", color="ink")
    c3.text((2.0, 3.0), "strong against weak", pos="above", size="footnotesize", color="ink")
