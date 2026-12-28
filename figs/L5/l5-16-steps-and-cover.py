"""L5, Chapter 16, fig:l5-16-steps-and-cover (03-the-ground-beside-the-path.md). The cover of plants left after 25 to 700 walks
over a strip of ground, two weeks after and one year after, as a share of the cover before and corrected with strips that
nobody walked on (Cole and Bayfield 1993, Figures 2 and 5). The values were read from the published graphs, to about 3."""

from _l5_16 import DARK, w
from bhb.figlib import figure

PANELS = 3
AFTER = [{0: 100, 25: 50, 75: 25, 200: 7, 500: 3}, {0: 100, 25: 91, 75: 74, 200: 50, 500: 18}, {0: 100, 75: 100, 200: 92, 500: 62, 700: 43}]
YEAR = [{25: 85, 75: 80, 200: 55, 500: 55}, {25: 84, 75: 60, 200: 34, 500: 14}, {200: 96, 500: 96, 700: 92}]
for a, b in zip(AFTER, YEAR):
    assert set(b) <= set(a)
NAMES = ["broad-leaved herb", "low shrub", "low sedge"]


@figure("l5-16-steps-and-cover", size=(w(1), 2.45), aspect="auto", panels=3,
        alt="Three charts of the cover of plants in percent against the number of walks over the same strip, from 0 to 700. A"
            " grey line shows the cover two weeks after, a red line one year after. Broad-leaved herb: grey falls to 50 at 25"
            " walks and to 3 at 500, red lies between 85 and 55. Low shrub: grey falls to 50 at 200 and to 18 at 500, and red"
            " is lower than grey, 14 at 500. Low sedge: grey stays at 92 at 200 and falls to 43 at 700, red stays above 90.")
def three(*p):
    for k, c in enumerate(p):
        c.view(-190, 760, -38, 128)
        c.axes(0, 720, 0, 105, "", "", xticks=[0, 200, 400, 600], yticks=[50, 100], origin=(0, 0), over=0.0, zero="0")
        for data, col in ((AFTER[k], DARK), (YEAR[k], "accent")):
            pts = sorted(data.items())
            c.path(pts, color=col, width=1.4)
            for x, y in pts:
                if x:
                    c.point((x, y), color=col, r=1.7)
        c.text((330, 120), r"\strut \textbf{%s}" % NAMES[k])
        c.text((360, -30), r"\strut walks", color="mutedtext")
    p[0].text((250, 103), r"\strut cover (\%)", color="mutedtext")
    p[0].text((500, 70), r"\strut a year after", color="accent")
    p[0].text((430, 19), r"\strut two weeks after")
