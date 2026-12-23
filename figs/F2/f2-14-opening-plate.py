"""F2, Chapter 14, fig:opening-plate. The Carlsberg brewery, 1909: Sorensen names the pH scale."""

from _f2_14 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-14-opening-plate", size=(w(1), 3.1), aspect="auto",
        alt="A scene in a brewery laboratory in Copenhagen about 1909. On the left a chemist in a white coat holds a"
            " flask of pale beer mash up to the light and reads a notebook. On the right a tall vertical strip stands"
            " for the scale he is about to name, marked pH from 0 at the bottom to 14 at the top, with a few homely"
            " liquids placed along it: lemon juice low down, pure water at the middle mark of 7, and soapy water high"
            " up. A caption under the strip reads one number for how acid a liquid is, and each step stands for ten"
            " times.")
def opening_plate(c):
    # the chemist on the left
    cx = 2.0
    c.circle((cx, 2.7), 0.22, color="ink", width=0.9, fill="light")      # head
    c.path([(cx, 2.48), (cx, 1.5)], color="ink", width=0.9)               # coat body
    c.polygon([(cx - 0.45, 1.5), (cx + 0.45, 1.5), (cx + 0.3, 2.3), (cx - 0.3, 2.3)],
              color="ink", width=0.8, fill="white")
    c.path([(cx, 2.2), (cx + 0.7, 2.5)], color="ink", width=0.8)          # arm up to flask
    c.text((cx, 1.2), "Sorensen", pos="center", size="footnotesize", color="mutedtext")
    # the flask held up to the light
    fx, fy = cx + 0.95, 2.4
    c.path([(fx - 0.1, 3.0), (fx - 0.1, 2.75)], color="ink", width=0.8)
    c.path([(fx + 0.1, 3.0), (fx + 0.1, 2.75)], color="ink", width=0.8)
    c.circle((fx, 2.55), 0.3, color="ink", width=0.9, fill="light")
    c.path([(fx - 0.1, 2.75), (fx - 0.28, 2.5)], color="ink", width=0.8)
    c.path([(fx + 0.1, 2.75), (fx + 0.28, 2.5)], color="ink", width=0.8)
    # the pH strip on the right
    sx, lo, hi = 7.6, 0.6, 3.0
    c.path([(sx, lo), (sx, hi)], color="ink", width=1.2, arrow="->")
    c.label((sx, hi), r"\mathrm{pH}", pos="above", size="footnotesize", color="ink")
    for val, yy, name in [(0, lo, "0"), (7, (lo + hi) / 2, "7"), (14, hi - 0.05, "14")]:
        c.tick((sx, yy), (-1, 0), length=3.0)
        c.label((sx, yy), name, pos="left", size="footnotesize", color="mutedtext", tick=True)
    marks = [(0.95, "lemon juice", "accent"), ((lo + hi) / 2, "pure water", "ink"),
             (2.6, "soapy water", "muted")]
    for yy, name, col in marks:
        c.point((sx, yy), color=col, r=1.8)
        c.text((sx + 0.25, yy), name, pos="right", size="footnotesize", color=col)
    c.text((sx - 0.2, lo - 0.35), "one number for how acid a liquid is",
           pos="center", size="footnotesize", color="ink")
    c.text((sx - 0.2, lo - 0.62), "each step stands for ten times",
           pos="center", size="footnotesize", color="mutedtext")
