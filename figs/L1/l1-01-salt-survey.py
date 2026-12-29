"""L1, Chapter 1, fig:l1-01-salt-survey. The line of Kaspari, Yanoviak and Dudley (2008) for the use of salt baits, and the
distances of their 17 communities from the sea (Table 1 of the paper, data/L1/salt-survey-sites)."""

import math

from _l1_01 import CODE, frame, sites, w, words  # noqa: F401
from bhb.figlib import figure


@figure("l1-01-salt-survey", size=(w(1), 2.75), aspect="free",
        alt="A graph with the distance from the sea along the bottom, from 1 to 5,000 kilometres, and the highest use of"
            " salt up the side, from 0 to 30 percent. One curve rises from about 5 percent at 4 kilometres to about 28"
            " percent at 2,757 kilometres. Below the curve, small marks show the distances of the 17 communities: two at"
            " 4 kilometres, four between 30 and 76, seven between 389 and 676, and four between 1,920 and 2,757, marked"
            " Peru.")
def salt_survey(c):
    all_sites = sites()
    assert len(all_sites) == 17
    end = math.log10(5000)
    frame(c, (0, end), (0, 30), "distance from the sea (km)", "highest use of salt (percent of the tubes)",
          xticks=(0, 1, 2, 3), yticks=(0, 10, 20, 30), xticklabels=("1", "10", "100", "1{,}000"))
    lo, hi = math.log10(all_sites[0][0]), math.log10(all_sites[-1][0])
    c.path([(x, 3.8 * 10 ** (0.25 * x)) for x in (lo + (hi - lo) * k / 60 for k in range(61))], color="accent", width=1.6)
    seen = []
    for d, region in all_sites:
        x = math.log10(d)
        up = 0
        while any(abs(x - a) < 0.055 and up == b for a, b in seen):
            up += 1
        seen.append((x, up))
        c.point((x, 1.4 + 1.7 * up), color="ink", hollow=region != "Peru", r=2.3)
    c.text((1.75, 14.6), "the fitted line", pos="center", color="accent")
    words(c, 3.36, 8.6, "Peru")
    words(c, 0.6, 1.4, "Florida", pos="left", gap=7)
