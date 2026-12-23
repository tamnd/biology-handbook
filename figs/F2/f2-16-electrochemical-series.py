"""F2, Chapter 16, fig:electrochemical-series. A ranked ladder of standard electrode potentials: the strongest
oxidising agents at the top, the strongest reducing agents at the bottom. Values from flowers2019."""

from _f2_16 import CODE, w  # noqa: F401
from bhb.figlib import figure

# (standard electrode potential in volts, the couple, a note), strongest oxidiser first
COUPLES = [
    (+2.87, r"\mathrm{F_2} / \mathrm{F^-}", "fluorine"),
    (+1.23, r"\mathrm{O_2} / \mathrm{H_2O}", "oxygen"),
    (+0.77, r"\mathrm{Fe^{3+}} / \mathrm{Fe^{2+}}", "iron, in haem"),
    (+0.34, r"\mathrm{Cu^{2+}} / \mathrm{Cu}", "copper"),
    (0.00, r"\mathrm{H^+} / \mathrm{H_2}", "the reference, zero"),
    (-0.44, r"\mathrm{Fe^{2+}} / \mathrm{Fe}", "iron metal"),
    (-0.76, r"\mathrm{Zn^{2+}} / \mathrm{Zn}", "zinc"),
    (-3.04, r"\mathrm{Li^+} / \mathrm{Li}", "lithium"),
]


@figure("f2-16-electrochemical-series", size=(w(0.9), 3.4), aspect="auto",
        alt="A ranked vertical ladder of couples by their standard electrode potential. From the top down: fluorine"
            " and fluoride at plus 2.87 volts, oxygen and water at plus 1.23 volts, iron three and iron two at plus"
            " 0.77 volts marked iron in haem, copper ion and copper at plus 0.34 volts, hydrogen ion and hydrogen at"
            " zero marked the reference, iron ion and iron metal at minus 0.44 volts, zinc ion and zinc at minus 0.76"
            " volts, and lithium ion and lithium at minus 3.04 volts. An arrow up the left side reads stronger"
            " oxidising agent, pulls electrons harder. An arrow down reads stronger reducing agent, gives electrons"
            " more readily.")
def electrochemical_series(c):
    x = 3.1
    ys = [0.8 + i * (6.4 / (len(COUPLES) - 1)) for i in range(len(COUPLES))]
    ys = ys[::-1]   # top rung is the first couple
    c.path([(x, 0.5), (x, 7.5)], color="ink", width=1.1)
    for (e, couple, note), y in zip(COUPLES, ys):
        c.tick((x, y), direction=(1, 0), length=4.0, color="ink")
        c.text((x - 0.25, y), f"{e:+.2f}" + r"\ \mathrm{V}", pos="left", size="footnotesize", math=True, color="ink")
        c.text((x + 0.35, y), couple, pos="right", size="footnotesize", color="ink", math=True)
        c.text((x + 2.2, y), note, pos="right", size="footnotesize", color="mutedtext")

    c.arrow((0.6, 3.0), (0.6, 7.0), color="accent", width=1.2)
    c.text((0.6, 7.2), "stronger", pos="above", size="footnotesize", color="accent")
    c.text((0.6, 5.0), "oxidising", pos="left", size="footnotesize", color="accent")
    c.arrow((1.15, 5.0), (1.15, 1.0), color="muted", width=1.2)
    c.text((1.15, 3.0), "reducing", pos="right", size="footnotesize", color="mutedtext")
