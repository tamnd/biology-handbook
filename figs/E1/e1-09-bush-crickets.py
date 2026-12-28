"""E1, Chapter 9, fig:e1-09-bush-crickets (03-who-is-in-short-supply.md). Calling males and refused females of a bush-cricket
with much and with little pollen. Data: Hare and Simmons 2022."""

from _e1_09 import CODE, PALE, WARM, bar_axis, box, sheet, w, words  # noqa: F401
from bhb.figlib import figure

DATA = [("males that call", "males on a night", 12, 2, (9.65, 7.41), 0.05, "{:.2f}"),
        ("females refused", "ready females on a night", 0.6, 0.1, (0.19, 0.51), 0.01, "{:.2f}")]


@figure("e1-09-bush-crickets", size=(w(1), 2.6), panels=2, cols=2,
        alt="Two bar charts, each with two bars. Calling males on a night: 9.65 with much pollen and 7.41 with little. Ready"
            " females refused on a night: 0.19 with much pollen and 0.51 with little. Each bar has a short error bar.")
def crickets(*panels):
    for a, (cap, name, top, step, values, se, form) in zip(panels, DATA, strict=True):
        sheet(a, 6.5, 5.5)
        a.caption = cap
        h = bar_axis(a, (0.9, 0.75, 6.2, 4.7), top, step, name)
        for i, v in enumerate(values):
            x = 2.25 + 2.6 * i
            box(a, x - 0.65, h(0), x + 0.65, h(v), fill=WARM if i == 0 else PALE)
            a.segment((x, h(v - se)), (x, h(v + se)), color="ink", width=0.9)
            for s in (-1, 1):
                a.segment((x - 0.14, h(v + s * se)), (x + 0.14, h(v + s * se)), color="ink", width=0.9)
            words(a, x, h(v) + 0.35, form.format(v))
            words(a, x, 0.35, ("much pollen", "little pollen")[i])
