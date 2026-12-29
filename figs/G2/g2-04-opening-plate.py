"""G2, Chapter 4, fig:g2-04-opening-plate. The fingerprints of haemoglobin A and S, calculated from the sequences: across
the charge for the size of a piece, upwards the mean oily share of its side chains."""

import numpy as np
from _g2_04 import ALPHA, BETA, CODE, HOT, PAPER, SPOT, charge, cut, head, inch, mass, oil, spot  # noqa: F401
from bhb.figlib import BACK, figure

W, H = 2.5, 2.55


def place(piece):
    """The place on a sheet, in inches from its lower left corner."""
    across = charge(piece) / mass(piece) ** 0.45 * 21
    return W / 2 + across * 0.5, 1.6 + 0.55 * oil(piece) * (0.66 if oil(piece) < -1.2 else 1)


def apart(pieces):
    """The places of the purple spots, moved a little until none covers another or a place of the orange spot."""
    at = {p: np.array(place(p)) for p in pieces}
    fixed = [np.array(place(p)) for p in ("VHLTPEEK", "VHLTPVEK")]
    for _ in range(200):
        for p in pieces:
            for q in [*(at[o] for o in pieces if o != p), *fixed]:
                d = (at[p] - q) * (1, 1.35)
                far = np.linalg.norm(d)
                if far < 0.215:
                    at[p] = at[p] + 0.1 * (0.215 - far) * d / max(far, 1e-6)
    return at


@figure(
    "g2-04-opening-plate",
    size=(5.3, 3.1),
    alt=(
        "Two sheets of filter paper side by side with the same cloud of purple spots. One spot is orange. On the left sheet, "
        "haemoglobin A, it lies left of the middle. On the right sheet, haemoglobin S, it lies right of the middle, and a dashed "
        "ring shows the place that it has left."
    ))
def opening_plate(c):
    inch(c)
    at = apart(sorted({*cut(ALPHA), *cut(BETA)[1:]}, key=lambda p: (-len(p), p)))
    for x0, name, first in ((0, "haemoglobin A", "VHLTPEEK"), (W + 0.25, "haemoglobin S", "VHLTPVEK")):
        c.rounded_rect(x0, 0, x0 + W, H, 0.03, fill=PAPER, color="muted", width=0.9, layer=BACK)
        head(c, x0 + W / 2, H + 0.16, name)
        for p, (x, y) in at.items():
            size = 0.062 + 0.0022 * len(p)
            spot(c, x0 + x, y, 1.25 * size, 0.9 * size)
        x, y = place(first)
        if first != "VHLTPEEK":
            u, v = place("VHLTPEEK")
            c.circle((x0 + u, v), 0.1, color=HOT, width=1.0, dash="dashed")
        spot(c, x0 + x, y, 0.1, 0.075, color=HOT, k=0)
