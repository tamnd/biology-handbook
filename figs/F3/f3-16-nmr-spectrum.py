"""F3, Chapter 16, fig:f3-16-nmr-spectrum. The NMR spectrum of ethanol: a quartet, a single line and a triplet, with
their areas."""

from _f3_16 import SHIFT, axis, scale, signals
from _f3_kit import CODE, f, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-16-nmr-spectrum",
    size=(5.02, 3.1),
    alt="A nuclear magnetic resonance spectrum on an axis marked shift in parts per million, running from 5"
    " on the left down to 0 on the right, with a small reference line at 0 labelled TMS. Three signals"
    " stand up from the baseline. A quartet of four lines near 3.7 is labelled CH2, next to oxygen, area"
    " 2. A single line near 2.5 is labelled OH, area 1. A triplet of three lines near 1.2 is labelled CH3,"
    " area 3. Above each signal a small step shows its area, in the ratio 2 to 1 to 3. A caption reads the"
    " areas count the hydrogens; the splitting is drawn wider than it is.")
def nmr_spectrum(c):
    inch(c)
    at = scale(0.0, 4.7, 5, 0)
    axis(c, 0, 4.85, 0, at, (5, 4, 3, 2, 1, 0), SHIFT)
    signals(
        c, at, 0.02, 0.72, ((3.7, 4, 2), (2.5, 1, 1), (1.2, 3, 3), (0, 1, 0.35)), gap=0.065, sharp=0.007, span=(0, 4.85)
    )
    c.text((at(0), 0.32), "TMS", pos="above", gap=0, color="muted")
    for p, area, name, more in ((3.7, 2, "CH2", "next to oxygen"), (2.5, 1, "OH", ""), (1.2, 3, "CH3", "")):
        x, y = at(p), 1.27
        c.polyline(
            [(x - 0.3, y), (x - 0.06, y), (x + 0.06, y + 0.09 * area), (x + 0.3, y + 0.09 * area)],
            color="accent",
            width=1.3,
        )
        c.text((x, 1.63), f"area {area}", pos="above", gap=0, color="accent")
        c.label((x, 1.84), f(name), pos="above", gap=0)
        if more:
            c.text((x, 2.03), more, pos="above", gap=0)
    c.text(
        (2.4, -0.6),
        "the areas count the hydrogens; the splitting is drawn wider than it is",
        pos="center",
        color="muted",
    )
