"""F2, Chapter 16, fig:electron-transfer. Sodium gives an electron and chlorine takes it: oxidation and reduction
are two halves of one move."""

from _f2_16 import CODE, electron, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-16-electron-transfer", size=(w(0.9), 2.5), aspect="auto",
        alt="Two atoms with a single electron moving between them. On the left a sodium atom holds one loose outer"
            " electron, drawn as a small filled dot on its edge. A curved arrow carries that electron across to a"
            " chlorine atom on the right. Under the sodium a label reads loses an electron, oxidation, and it becomes a"
            " sodium ion with a plus charge. Under the chlorine a label reads gains an electron, reduction, and it"
            " becomes a chloride ion with a minus charge. A bracket over the whole move reads one electron transferred,"
            " one redox reaction.")
def electron_transfer(c):
    na, cl = (2.0, 1.6), (6.6, 1.6)
    c.circle(na, 0.5, color="ink", width=1.2, fill="light")
    c.text(na, r"\mathrm{Na}", pos="center", color="ink", math=True)
    electron(c, na[0] + 0.5, na[1])
    c.circle(cl, 0.5, color="ink", width=1.2, fill="light")
    c.text(cl, r"\mathrm{Cl}", pos="center", color="ink", math=True)

    # the electron crosses from sodium to chlorine
    c.arrow((na[0] + 0.62, na[1] + 0.12), (cl[0] - 0.55, cl[1] + 0.12), color="accent", width=1.3)
    c.text(((na[0] + cl[0]) / 2, cl[1] + 0.55), "one electron", pos="above", size="footnotesize", color="accent")

    c.text((na[0], na[1] - 0.75), "loses an electron", pos="below", size="footnotesize", color="ink")
    c.text((na[0], na[1] - 1.05), "oxidation", pos="below", size="footnotesize", color="accent")
    c.text((na[0], na[1] - 1.4), r"\mathrm{Na} \rightarrow \mathrm{Na^+}", pos="below", size="footnotesize", math=True)

    c.text((cl[0], cl[1] - 0.75), "gains an electron", pos="below", size="footnotesize", color="ink")
    c.text((cl[0], cl[1] - 1.05), "reduction", pos="below", size="footnotesize", color="accent")
    c.text((cl[0], cl[1] - 1.4), r"\mathrm{Cl} \rightarrow \mathrm{Cl^-}", pos="below", size="footnotesize", math=True)
