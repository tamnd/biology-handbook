---
title: Reading R across scales
---

A formula with a tilde has no size. The same small sign joins a colour to a dose of dye, and a forest to its list of species. Read each line of the table aloud, with "is modelled by" for the tilde.

| Level | Formula | What the slope says |
| --- | --- | --- |
| Molecules in a cup | `absorbance ~ spoons` | how much more light one more spoon of dye takes away |
| Cells in a flask | `log(cells) ~ hours` | how fast the cells grow, as a rate for one hour |
| One organism among others | `mass ~ flipper` | how much heavier a bird is with 1 mm more flipper |
| A tree through the years | `circumference ~ age` | how much the trunk gains in a day |
| Land and its plants | `log(species) ~ log(area)` | the power with which the number of species rises with area |

You know most of these. The cups of dye stood in Chapter 10, the cells that double in Chapter 4, Functions, and the aspen land in Chapter 5. The tree waits in the problems. In R each of them needs the same one line, with other names in it.

That is the strength of the notation, and it hides three questions. Ask them at each level.

**What is one row?** A cup, a flask, a bird, a tree on one day, a plot of land. The function `lm` treats all rows as separate witnesses. If five trees are measured seven times each, there are 35 rows and five trees, and the [[experimental-unit]] is the tree. The formula `circumference ~ age` does not say this, and the script will not warn you.

**What does the logarithm do?** In `log(cells) ~ hours` the left side is a logarithm, so the slope is a rate and not a count of cells. In R, `log` is the natural logarithm.

**What is left out?** A formula names what the author thought of. The temperature of the flask, the year of the penguins and the soil of the forest stand in no formula of the table.
