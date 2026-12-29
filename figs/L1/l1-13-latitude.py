"""L1, Chapter 13, fig:l1-13-latitude (02-from-the-poles-to-the-tropics.md). Species of trees in the forest plots of one network against latitude."""

from _l1_13 import CODE, DRY, PLOTS, chart, w  # noqa: F401
from bhb.figlib import figure

wet = [(abs(v[0]), v[1]) for k, v in PLOTS.items() if k not in DRY]
dry = [(abs(PLOTS[k][0]), PLOTS[k][1]) for k in DRY]


@figure("l1-13-latitude", size=(w(1), 2.75), aspect="auto",
        alt="A graph of dots. The distance from the equator goes from 0 to 60 degrees along the bottom, and the number of tree species from 0 to 1,300 up the side. Near the equator the dots spread from about 200 to about 1,270. Beyond 35"
            " degrees all dots lie below 70. Two hollow squares near the bottom left mark dry places: Mudumalai with 72 species and Mpala with 22. Barro Colorado has 299 species at 9 degrees and Žofín 12 at 49 degrees.")
def latitude(c):
    chart(c, (0, 60), (0, 1300), "distance from the equator, degrees of latitude", "species of trees in one plot", (0, 10, 20, 30, 40, 50, 60), (0, 250, 500, 750, 1000, 1250),
          ylabels=["0", "250", "500", "750", "1{,}000", "1{,}250"], over=(1.5, 60))
    c.points(wet, color="accent", r=2.0)
    for x, y in dry:
        c.polygon([(x - 0.62, y - 36), (x + 0.62, y - 36), (x + 0.62, y + 36), (x - 0.62, y + 36)], fill="white", color="ink", width=1.0)
    c.text((5.3, 1225), "\\strut two forests on Borneo", pos="right", gap=6)
    c.text((12.6, 72), "\\strut dry forest", pos="right", gap=6)
    c.text((0.4, 85), "\\strut savanna", pos="right", gap=6)
    c.text((48.7, 60), "\\strut Žofín", pos="above", gap=6)
    c.segment((9.25, 275), (9.9, 195), color="ink", width=0.6)
    c.text((9.7, 180), "\\strut Barro Colorado", pos="right", gap=3)
    c.text((11.8, 540), "\\strut Bidoup, Viet Nam", pos="right", gap=0)
