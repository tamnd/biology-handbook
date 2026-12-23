"""F2, Chapter 16, fig:opening-plate. Rust, a browning apple and the haem of blood: three faces of one chemistry,
the move of electrons."""

from _f2_16 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-16-opening-plate", size=(w(1), 3.0), aspect="auto",
        alt="Three scenes in a row, each framed, joined below by one question. On the left, an iron bar with orange"
            " flakes of rust along its top, labelled iron rusts in the air. In the middle, an apple cut in half with a"
            " brown patch spreading across the pale cut face, labelled a cut apple browns. On the right, a flat haem"
            " ring with an iron atom at its centre and a small oxygen molecule bound just above it, labelled iron"
            " carries oxygen in blood. A line under all three reads what do they share? electrons that move from one"
            " substance to another.")
def opening_plate(c):
    # left: an iron bar with rust flakes
    c.rounded_rect(0.4, 1.4, 3.0, 2.0, 0.08, color="ink", width=1.2, fill="light")
    for x0 in (0.7, 1.2, 1.7, 2.2, 2.6):
        c.region([(x0, 2.0), (x0 + 0.35, 2.0), (x0 + 0.25, 2.25), (x0 - 0.05, 2.22)], color="accent", k=0.55)
    c.text((1.7, 1.15), "iron rusts in the air", pos="below", size="footnotesize", color="ink")

    # middle: a cut apple with a browning face
    c.circle((4.9, 1.9), 0.62, color="ink", width=1.2, fill="white")
    c.region([(4.9, 1.9), (5.3, 2.35), (5.52, 1.9), (5.3, 1.45)], color="accent", k=0.5)
    c.path([(4.9, 2.52), (4.95, 2.72)], color="muted", width=1.0)      # the stalk
    c.text((4.9, 1.15), "a cut apple browns", pos="below", size="footnotesize", color="ink")

    # right: the haem ring with iron and bound oxygen
    cx, cy = 8.3, 1.95
    c.polygon([(cx - 0.6, cy), (cx, cy + 0.6), (cx + 0.6, cy), (cx, cy - 0.6)], color="ink", width=1.1)
    c.circle((cx, cy), 0.18, color="accent", width=1.0, fill="accent")
    c.text((cx + 0.33, cy - 0.02), r"\mathrm{Fe}", pos="right", size="footnotesize", color="ink", math=True)
    c.circle((cx - 0.08, cy + 0.78), 0.1, color="ink", width=0.8, fill="muted")
    c.circle((cx + 0.08, cy + 0.78), 0.1, color="ink", width=0.8, fill="muted")
    c.path([(cx, cy + 0.18), (cx, cy + 0.68)], color="ink", width=0.8)
    c.text((cx + 0.3, cy + 0.82), r"\mathrm{O_2}", pos="right", size="footnotesize", color="ink", math=True)
    c.text((cx, 1.15), "iron carries oxygen in blood", pos="below", size="footnotesize", color="ink")

    # the shared question
    c.text((5.0, 0.55), "what do they share? electrons that move from one substance to another",
           pos="center", size="footnotesize", color="mutedtext")
