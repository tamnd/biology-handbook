"""F2, Chapter 16, fig:half-reactions. One redox reaction split into two half-reactions that add back up; the
electrons cancel because as many are given as are taken."""

from _f2_16 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-16-half-reactions", size=(w(0.9), 2.4), aspect="auto",
        alt="Two half-reactions written one above the other, then added like a sum. The top line, the oxidation half,"
            " reads zinc gives two electrons to become a zinc ion. The second line, the reduction half, reads a copper"
            " ion takes two electrons to become copper metal. A horizontal rule sits below, as under a sum. The line"
            " under the rule is the whole reaction, zinc plus a copper ion gives a zinc ion plus copper, with no"
            " electrons left over. A note on the right reads two electrons given, two taken, so they cancel.")
def half_reactions(c):
    x = 0.7
    c.text((x, 2.3), "oxidation:", pos="right", size="footnotesize", color="accent")
    c.text((x + 1.6, 2.3), r"\mathrm{Zn} \rightarrow \mathrm{Zn^{2+}} + 2\,\mathrm{e^-}", pos="right",
           size="footnotesize", color="ink", math=True)
    c.text((x, 1.75), "reduction:", pos="right", size="footnotesize", color="accent")
    c.text((x + 1.6, 1.75), r"\mathrm{Cu^{2+}} + 2\,\mathrm{e^-} \rightarrow \mathrm{Cu}", pos="right",
           size="footnotesize", color="ink", math=True)
    c.path([(x, 1.42), (6.9, 1.42)], color="ink", width=1.0)
    c.text((x + 1.6, 1.1), r"\mathrm{Zn} + \mathrm{Cu^{2+}} \rightarrow \mathrm{Zn^{2+}} + \mathrm{Cu}",
           pos="right", size="footnotesize", color="ink", math=True)
    c.text((x + 0.4, 1.1), "sum:", pos="right", size="footnotesize", color="mutedtext")
    c.text((5.2, 0.6), "two electrons given, two taken, so they cancel", pos="center", size="footnotesize",
           color="mutedtext")
