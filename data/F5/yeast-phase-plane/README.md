# Twelve mixed yeast cultures in the phase plane

Cultures of baker's yeast (*Saccharomyces cerevisiae*) with two kinds of cells: makers, which carry the gene *SUC2* and split the sugar of the medium outside the cell, and takers, which do not. Each day a small part of each culture went into fresh medium. The numbers are read from the vector drawing of Figure S2 of Sanchez and Gore (2013) (`CITATION.md`), in which each arrow is one day of one culture.

- `raw/arrows.csv`: the two ends of each of the 156 arrows, in points of the page, as they stand in the file of the figure. `fetch.py` cuts them out.
- `extract/paths.csv`: one line for each culture and day, 168 lines. `fetch.py` makes it from the raw file with the marks of the two axes.

| Column | Meaning | Unit |
| --- | --- | --- |
| `set` | `sudden`: the dilution rose in one step from 667 times to 1,739 times. `slow`: it rose first to 1,333 times and later to 1,739 times | |
| `culture` | the number of the culture in its set, 1 to 6, in the order of the drawing | |
| `day` | the number of the arrow; day 0 is the start of the first arrow | day |
| `density` | cells of both kinds in one microlitre at the end of a day | cells per microlitre |
| `makers` | the share of the cells that are makers; empty when the density is 0 | |

## What the numbers say

- All twelve cultures start between 54,200 and 65,100 cells per microlitre, with 6 to 8 makers in 100 cells.
- After the sudden step, five of six cultures have no cells that the drawing can show on day 13. Culture 6 falls to 12,710 on day 2 and comes back to 59,030 on day 7.
- After the slow steps, all six cultures have between 38,440 and 54,530 cells per microlitre on day 13.

## Limits

- The numbers are read from a drawing, not from a table of the authors. The marks of the axes are read to about 0.1 point, which is about 25 cells per microlitre. A density below 25 is written as 0.
- In the slow set the drawing does not say on which day the second step comes. The caption of Figure 4 puts the two steps on days 2 and 12 of the experiment, ten days apart. All six densities fall together on day 10 here, which agrees.
- The number of a day counts arrows. The paper shows the same cultures against time in its Figure 4.
- For all seven cultures that live, the drawing has the same share of makers on day 10 as on day 8. That share is perhaps not a new measurement, and the paper does not speak of it.
- The share of makers in a culture with few cells rests on few counted cells.
