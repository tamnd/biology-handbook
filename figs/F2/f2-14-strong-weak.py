"""F2, Chapter 14, fig:strong-weak. The same amount of acid: strong splits fully, weak barely."""

from _f2_14 import CODE, beaker, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-14-strong-weak", size=(w(0.9), 2.8), aspect="auto", panels=2, share=False,
        alt="Two beakers side by side at the same acid concentration. The left beaker is labelled strong acid and is"
            " full of separated ions, hydrogen ions and the matching negative ions, with almost no whole molecules"
            " drawn. The right beaker is labelled weak acid and is full of whole molecules, with only a few separated"
            " ions scattered among them. A caption notes both beakers hold the same amount of acid, but the strong"
            " acid is fully split and the weak acid is barely split.")
def strong_weak(c1, c2):
    _beaker_panel(c1, "strong acid", split=True)
    _beaker_panel(c2, "weak acid", split=False)


def _beaker_panel(c, title, split):
    x0, y0, x1, y1 = beaker(c, 1.9, 0.5, half=1.1, height=2.0)
    c.text((1.9, y1 + 0.3), title, pos="center", size="footnotesize", color="ink")
    # a grid of particles inside
    import itertools
    xs = [0.7, 1.4, 2.1, 2.8]
    ys = [0.9, 1.5, 2.1]
    for i, (px, py) in enumerate(itertools.product(xs, ys)):
        if split:
            # separated ions: a plus and a minus
            if i % 2 == 0:
                c.point((px, py), color="accent", r=1.6)
                c.text((px, py + 0.2), "+", pos="center", size="scriptsize", color="accent")
            else:
                c.point((px, py), color="muted", r=1.6)
                c.text((px, py + 0.2), "-", pos="center", size="scriptsize", color="muted")
        else:
            # mostly whole molecules, a couple of ions
            if i in (3, 8):
                c.point((px, py), color="accent", r=1.6)
                c.text((px, py + 0.2), "+", pos="center", size="scriptsize", color="accent")
            else:
                c.circle((px, py), 0.12, color="ink", width=0.7, fill="light")
    note = "fully split" if split else "barely split"
    c.text((1.9, 0.2), note, pos="center", size="footnotesize", color="mutedtext")
