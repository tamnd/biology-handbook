"""F2, Chapter 16, fig:agents. The reducing agent gives electrons and is itself oxidised; the oxidising agent takes
them and is itself reduced. The example is zinc and a copper ion."""

from _f2_16 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-16-agents", size=(w(1), 2.6), aspect="auto",
        alt="Two boxes joined by an arrow of electrons running left to right. The left box holds zinc metal, labelled"
            " the reducing agent: it gives electrons, so it is itself oxidised to a zinc ion. The right box holds a"
            " copper ion, labelled the oxidising agent: it takes electrons, so it is itself reduced to copper metal."
            " The electron arrow carries two electrons from the zinc to the copper ion. A line below reads an agent is"
            " named for what it does to its partner, not for what happens to itself.")
def agents(c):
    left, right = (2.3, 1.9), (7.4, 1.9)
    c.rounded_rect(0.5, 1.1, 4.1, 2.7, 0.1, color="ink", width=1.1, fill="light")
    c.rounded_rect(5.6, 1.1, 9.2, 2.7, 0.1, color="ink", width=1.1, fill="light")

    c.text((left[0], 2.45), "reducing agent", pos="center", size="footnotesize", color="accent")
    c.text((left[0], 2.05), r"\mathrm{Zn} \rightarrow \mathrm{Zn^{2+}} + 2\,\mathrm{e^-}", pos="center",
           size="footnotesize", color="ink", math=True)
    c.text((left[0], 1.55), "gives electrons", pos="center", size="footnotesize", color="mutedtext")
    c.text((left[0], 1.28), "is itself oxidised", pos="center", size="footnotesize", color="mutedtext")

    c.text((right[0], 2.45), "oxidising agent", pos="center", size="footnotesize", color="accent")
    c.text((right[0], 2.05), r"\mathrm{Cu^{2+}} + 2\,\mathrm{e^-} \rightarrow \mathrm{Cu}", pos="center",
           size="footnotesize", color="ink", math=True)
    c.text((right[0], 1.55), "takes electrons", pos="center", size="footnotesize", color="mutedtext")
    c.text((right[0], 1.28), "is itself reduced", pos="center", size="footnotesize", color="mutedtext")

    c.arrow((4.2, 1.9), (5.5, 1.9), color="accent", width=1.4)
    c.text((4.85, 2.15), r"2\,\mathrm{e^-}", pos="above", size="footnotesize", color="accent", math=True)

    c.text((4.85, 0.55), "an agent is named for what it does to its partner, not for what happens to itself",
           pos="center", size="footnotesize", color="mutedtext")
