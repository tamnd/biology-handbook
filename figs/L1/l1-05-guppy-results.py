"""L1, Chapter 5, fig:l1-05-guppy-results. Reznick et al. 1997, Table 1: mean age in days (standard error) of male guppies
at maturity and of females at their first litter, second generation in the laboratory."""

from _l1_05 import CODE, w  # noqa: F401
from bhb.figlib import figure

# stream, male control, male moved, female control, female moved: (mean, standard error)
TABLE = [("Aripo", "11 years", (48.6, 1.1), (58.2, 1.3), (85.6, 2.2), (93.5, 2.6)),
         ("El Cedro", "4 years", (60.6, 1.8), (72.7, 1.8), (94.1, 1.8), (95.5, 1.8)),
         ("El Cedro", "7.5 years", (47.3, 1.1), (52.5, 0.6), (75.8, 1.8), (80.4, 1.0))]


@figure("l1-05-guppy-results", size=(w(1), 2.8), panels=2, cols=2, aspect="auto", ratios=(1.35, 1),
        alt="Two panels with ages in days for three tests: Aripo after 11 years, El Cedro after 4 and after 7.5"
            " years. Hollow dots are guppies from below the waterfall, filled dots those whose ancestors were"
            " moved above it. Males at maturity: 49 against 58, 61 against 73, 47 against 53 days. Females at the"
            " first litter: 86 against 94, 94 against 96, 76 against 80 days. Bars of the standard error overlap"
            " only for the females of El Cedro after 4 years.")
def guppy_results(a, b):
    for p, x0, x1, left, step, i in ((a, 44, 78, 13.5, 10, 2), (b, 70, 100, 1.5, 10, 4)):
        p.view(x0 - left, x1 + 1, -1.1, 3.75)
        p.path([(x0, 0), (x1, 0)], color="ink", width=0.9)
        for t in range(50 if i == 2 else 70, x1 + 1, step):
            p.segment((t, 0), (t, 3.3), color="light", width=0.6)
            p.tick((t, 0), (0, 1))
            p.label((t, 0), str(t), pos="below", size="footnotesize", gap=2.6, tick=True)
        for k, row in enumerate(TABLE):
            y = 2.75 - k
            for (m, e), dy, moved in ((row[i], 0.17, False), (row[i + 1], -0.17, True)):
                colour = "accent" if moved else "ink"
                p.segment((m - e, y + dy), (m + e, y + dy), color=colour, width=1.3)
                p.point((m, y + dy), color=colour, r=2.9, hollow=not moved)
            if i == 2:
                p.text((x0 - left, y + 0.17), "\\strut " + row[0], pos="right", gap=0, size="footnotesize")
                p.text((x0 - left, y - 0.21), "\\strut " + row[1], pos="right", gap=0, size="footnotesize",
                       color="mutedtext")
        p.text(((x0 + x1) / 2, 0), "age (days)", pos="below", gap=16, color="mutedtext")
    a.point((46.4, 3.55), color="ink", r=2.9, hollow=True)
    a.text((47.0, 3.55), "\\strut stayed", pos="right", gap=2, size="footnotesize")
    a.point((62.4, 3.55), color="accent", r=2.9)
    a.text((63.0, 3.55), "\\strut moved", pos="right", gap=2, size="footnotesize")
    a.caption = "males, mature"
    b.caption = "females, first litter"
