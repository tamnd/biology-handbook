---
title: Cells on a grid
---

Look at a counting chamber in your hand and you see a thick piece of glass, with two raised ledges and a polished floor between them. Lay a flat cover glass over the ledges. Between the cover and the floor there is now a room, \qty{0.1}{mm} high and open at two sides. Touch its edge with a drop, and the water runs in by itself.

Under the microscope the floor shows a net of fine lines, cut into the glass. The lines are the whole secret. They turn a look into a measurement, for they tell you *how much water* you are looking at.

## A box with a known volume

A common pattern is the improved Neubauer grid. One of its squares, the one in panel (b) of @fig:b1-07-grid, has a side of \qty{0.2}{mm}, and lines divide it into 16 small squares [@marienfeldgrids]. Over it stands a box of water with this floor and a height of \qty{0.1}{mm}. Its volume is
$$ 0.2 \times 0.2 \times 0.1 = \qty{0.004}{mm^3}, $$
and a cubic millimetre is a microlitre. So whatever you count in this square was swimming in 0.004 microlitres, four millionths of a millilitre.

::: figure fig:b1-07-grid {fig=b1-07-grid width=1 alt="Two panels. Panel a, a cut through the counting chamber from the side: a thick glass with two ledges, a cover glass that lies on them, and a thin layer of water between floor and cover, marked 0.1 millimetres. Dots for cells float in the water. Panel b, one square of the grid from above, marked 0.2 millimetres wide and divided into 16 small squares. Twenty filled yeast cells are counted: 17 inside, 2 on the bottom line and 1 on the right line. Two open cells on the top line and the left line are not counted."}
A counting chamber. (a) The chamber cut through from the side. Its height is drawn too large. (b) One square of the grid from above, with drawn yeast cells, each \qty{5}{\micro m} wide, in true proportion to the lines. Filled cells count and open cells do not. The number of cells is made up.
:::

Cells on the outer lines need a rule. Count all of them, and the box takes in cells that belong to its neighbours. Leave all of them out, and it loses some of its own. The brewer W. S. Gosset, whom you will meet in section 3, counted a cell that touched the bottom line or the right-hand line as inside, and left out one that touched the top or the left [@student1907]. Then each cell of the floor belongs to one square and no cell to two. @fig:b1-07-grid shows the rule at work.

::: example ex:b1-07-from-square-to-cup (From a square to a millilitre)
In panel (b) you count 20 yeast cells, in a drawing with made-up numbers. How many cells are in a millilitre?

*The volume.* They were in \qty{0.004}{\micro L}, so a microlitre holds
$$ 20/0.004 = 5000 $$
cells.

*The unit.* A millilitre is 1,000 microlitres. That gives $5000 \times 1000 = 5\,000\,000$ cells in a millilitre.

*A check by eye.* Twenty cells in this square look sparse, and still a teaspoon of the water holds 25 million.
:::

## The first answer for our cup

Now take a cup of pond water of our own. Its numbers are made up, with Razumov's pond as the model, and it will stay with us through the chapter. Bacteria are smaller than yeast, and in a room \qty{0.1}{mm} high many of them float above or below the sharp plane. So people use a shallower chamber, or they do what Razumov did: catch the cells of a known volume on a filter, stain them, and count fields of known size. The arithmetic is the same.

Suppose the fields that you count belong to one ten-thousandth of a millilitre, and you count 120 cells. Then the cup holds
$$ 120 \times 10\,000 = 1\,200\,000 $$
cells in each millilitre. This is the *total count*, and it is our first answer.

What did it count? Everything that has the look of a cell. Under a plain stain a cell that died last week looks like one that divided this morning. Razumov saw this in tap water. The waterworks had treated the water with chlorine. The count on plates fell to nearly a tenth, and the count under the microscope hardly changed [@razumov1932]. The chlorine had stopped the cells from growing, and they were still there to be seen.

What did it miss? Whatever does not show. In 1977 John Hobbie, R. J. Daley and S. Jasper counted the bacteria of lakes and of the sea on two kinds of filter. A filter with a flat surface gave twice as many as a filter that is a tangle of threads. In the tangle half of the cells had slipped inside, where nobody could see them [@hobbie1977]. So even "I counted what is there" depends on the filter.

## Two dyes for one question

Is a cell whole? Dyes can help. One green dye gets into every cell and lights up on its DNA. A red one is kept out by a whole membrane and enters where the membrane is torn. Give both to the cup, and look with a microscope that shows glowing dyes ([[fluorescence-microscopy>]], in Volume F13). Whole cells glow green, and torn ones red.

In our made-up cup 78 of the 120 cells are green and 42 are red. So
$$ 78/120 = 0.65 $$
of the cells have a whole membrane, which makes $0.65 \times 1\,200\,000 = 780\,000$ cells in a millilitre. That is our second answer.

Take care with the words. "Whole membrane" is what the dyes show, and "alive" is what we would like to know. When Michael Berney and co-workers followed bacteria that were being harmed in several ways, they found cells between green and red, with a damaged outer membrane and an inner one that still held [@berney2007]. And a cell can have a whole membrane and still never divide again.

## Counting without tired eyes

A person counts a few hundred cells and needs a break. A *flow cytometer* does not. It sends the stained cells one behind the other through a beam of light, thousands in a second. Each cell gives a flash, and the machine notes how bright it was, in which colour, and how much light it threw to the side. A pump measures the water, so flashes turn into cells in a millilitre.

The machine sees no picture of the cell, only flashes. Two cells that stick together give one flash. A grain of dust can give one too, if it takes up the dye. So someone still has to look at some of the sample with a microscope and decide which flashes are cells.

::: check chk:b1-07-three-squares
You count three squares of \qty{0.2}{mm} side in a chamber \qty{0.1}{mm} high and find 18, 25 and 17 yeast cells. How many cells are in a millilitre?
:::

The grid counts cells one by one, dead or living. The next way counts only those that can show that they live, by making more of themselves.
