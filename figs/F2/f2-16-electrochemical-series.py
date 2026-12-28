"""F2, Chapter 16, fig:electrochemical-series. A ranked ladder of standard electrode potentials: the strongest
oxidising agents at the top, the strongest reducing agents at the bottom. Values from flowers2019."""

from _f2_16 import CODE, w  # noqa: F401
from _f2_kit import lines
from bhb.figlib import figure

UP = 0.5          # inches for one volt
PAIRS = [
    (2.87, r"\mathrm{F_2/F^-}", "fluorine"),
    (1.23, r"\mathrm{O_2/H_2O}", "oxygen"),
    (0.77, r"\mathrm{Fe^{3+}/Fe^{2+}}", "iron"),
    (0.34, r"\mathrm{Cu^{2+}/Cu}", "copper"),
    (0.0, r"\mathrm{H^+/H_2}", "hydrogen"),
    (-0.44, r"\mathrm{Fe^{2+}/Fe}", "iron"),
    (-0.76, r"\mathrm{Zn^{2+}/Zn}", "zinc"),
    (-3.04, r"\mathrm{Li^+/Li}", "lithium"),
]


@figure("f2-16-electrochemical-series", size=(w(0.82), 3.5),
        alt="A ranked vertical ladder of couples by their standard electrode potential. From the top down: fluorine"
            " and fluoride at plus 2.87 volts, oxygen and water at plus 1.23 volts, iron three and iron two at plus"
            " 0.77 volts marked iron in haem, copper ion and copper at plus 0.34 volts, hydrogen ion and hydrogen at"
            " zero marked the reference, iron ion and iron metal at minus 0.44 volts, zinc ion and zinc at minus 0.76"
            " volts, and lithium ion and lithium at minus 3.04 volts. An arrow up the left side reads stronger"
            " oxidising agent, pulls electrons harder. An arrow down reads stronger reducing agent, gives electrons"
            " more readily.")
def electrochemical_series(c):
    c.segment((0, -3.25 * UP), (0, 3.1 * UP), width=1.0)
    for volts, pair, name in PAIRS:
        y = volts * UP
        c.segment((-0.04, y), (0.04, y), width=1.1)
        c.label((-0.05, y), f"{{+}}{volts:.2f}" if volts > 0 else f"{{-}}{-volts:.2f}" if volts else "0", pos="left")
        c.label((0.07, y), pair, pos="right")
        c.text((0.83, y), name, pos="right", color="muted")
    c.label((0, 3.1 * UP), r"E^\circ\ (\mathrm{V})", pos="above")
    c.arrow((-0.62, -3.2 * UP), (-0.62, 3.2 * UP), color="accent", width=1.6)
    lines(c, (-0.68, 2.2 * UP), r"stronger pull\\on electrons,\\better\\oxidising\\agent", pos="left", align="right",
          color="accent")
    c.arrow((1.6, 3.2 * UP), (1.6, -3.2 * UP), color="water", width=1.6)
    lines(c, (1.66, -2.2 * UP), r"gives\\electrons up,\\better\\reducing\\agent", pos="right", align="left",
          color="water")
