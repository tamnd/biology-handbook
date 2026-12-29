---
title: Algae too small to see
---

Scrape the brown film from a stone in a stream with your fingernail, and rub it between two fingers. It feels slippery, and a little like fine sand. The brown is the colour of living cells. The sand is glass, and the cells made it.

::: definition def:b1-12-diatom (Diatom) {lean="none: a name for a branch of the tree of life"}
A **diatom** is a member of a branch of single-celled algae that live in a box of silica, the material of glass. The box has two halves, and one fits over the other like the lid of a tin.
:::

Diatoms float in every sea and lake and coat wet stones and sand. The team that first read the genome of a diatom gives the estimate that they do about a fifth of all the binding of carbon dioxide on Earth [@armbrust2004]. If leaves did all this work, every fifth leaf would be a glass box.

## The box that cannot grow

Glass does not stretch. How does a cell in a glass box divide? The two halves part a little. The cell between them splits. Each daughter keeps one half and builds a second half to it, and the new half always goes *inside* the old one, as @fig:b1-12-diatom-boxes shows. So one daughter has the box of the mother. The other got the smaller half as its lid, and its box is a little narrower.

::: figure fig:b1-12-diatom-boxes {fig=b1-12-diatom-boxes width=1 alt="Panel a: glass boxes in section. One box with a wide outer half and a narrower inner half gives two daughters. One daughter is as wide as the mother and the other is narrower. The next row shows four boxes: one of full width, two one step narrower, one two steps narrower. New halves are drawn in colour. Panel b: a line of size against divisions, which falls step by step from 67 to about 42 micrometres, then jumps to about 104 micrometres after two cells have joined."}
(a) Two divisions of a diatom, with the boxes cut open. Old halves are grey and new ones coloured. (b) The size of a clone of *Thalassiosira punctigera* over many divisions, as a sketch from the measured widths. The wall in (a) is drawn far too thick, and the time axis of (b) has no scale.
:::

Now follow a family. At each division a cell has one daughter of its own size and one that is a step $d$ narrower. After $n$ divisions there are $2^n$ cells. The share that is narrower by $k$ steps is the share of families that went the small way $k$ times in $n$. You know this count from tossing coins: it is the [[binomial-distribution]]. A cell has gone the small way in half of its divisions on average, so the mean width falls by $d/2$ at each division:

$$ \bar{w}_n = w_0 - \frac{n d}{2} $$

::: example ex:b1-12-four-divisions (Four divisions of one box)
Start with one diatom of \qty{60}{\micro m}, and let the step be \qty{1}{\micro m}. Both are made-up numbers.

*Cells.* After four divisions there are $2^4 = 16$ cells.

*Widths.* One cell went the small way 0 times, four went once, six twice, four three times and one four times. So 1, 4, 6, 4 and 1 cells have widths of 60, 59, 58, 57 and 56 micrometres.

*Mean.* The rule gives $60 - 4 \times 1/2 = 58$ micrometres. The table is even on both sides of 58, so the count agrees.
:::

This rule dates from the nineteenth century. If it is true, a family of diatoms shrinks towards nothing. Something must set it back.

::: evidence ev:b1-12-shrinking-clone (Do diatoms shrink, and how do they become large again?)
*Question.* Does the width of a clone fall over many divisions, and what ends the fall?

*Method.* Victor Chepurnov and co-workers kept clones of the diatom *Thalassiosira punctigera*, each grown from one cell, and measured the boxes again and again [@chepurnov2006].

*Control.* The same clones in the time when their cells were still wide.

*Result.* One clone fell from about \qty{67}{\micro m} to between 37 and 45. Then, and not before, some of its cells turned into eggs and sperm. The fused cell left its glass, swelled in a soft skin and built a new wide box. Of 34 such first cells the widths ran from 83 to \qty{124}{\micro m}, with a mean of 104. Clones that could only divide went on shrinking and died.

*Rules out.* That the cells got narrower because the water had grown poor. The new cells were wide at once, in the same water.

*Open.* The study does not tell how a cell measures its own width.
:::

So sex has a second effect here: it gives back the size. The swollen cell is the only one that has no old box to fit into.

The rule is a model. In 2024 Diede de Haan and co-workers followed another species, *Stephanopyxis turris*, for two years and through thousands of cells. The large cells shrank as the rule says. But below a certain width they stopped, and stayed the same for many divisions. Parts of their wall turned out to be elastic, so a new half can be as wide as the old one [@dehaan2024]. The rule holds where the box is stiff.

## Test the rule with a coin

::: lab lab:b1-12-boxes-that-shrink (Twenty families of boxes) {kind=home kit=kitchen hazard=0 minutes=40 days=1 replicates=20 people=none organisms="none" control="a line that always keeps the wide half, and a line that always keeps the narrow half"}
*Question.* How much narrower is a diatom after ten divisions, and how much do the lines differ?

*Your prediction.* The box starts at \qty{40}{mm} and each narrow half is \qty{1}{mm} smaller. Write down the mean width after ten divisions, and the narrowest box that you expect among twenty.

::: safety
There is no living material and nothing sharp in this lab. The paper goes to the waste paper.
:::

*You need.* A coin, squared paper with squares of about \qty{5}{mm}, a pencil and two colours.

*Steps.*

1. Draw an axis for the division, 0 to 10, and one for the width, 30 to 40.
2. *The controls.* Draw the line that always keeps the wide half. It stays at 40. Draw the line that always keeps the narrow half. It ends at 30. Every other line must run between these two. If one does not, you have made a mistake.
3. Follow one daughter. Toss the coin. Heads means that she got the wide half, and the width stays. Tails means the narrow half, and the width falls by one.
4. Toss ten times and draw the line.
5. Do this for twenty lines.
6. Count how many lines end at each width, and draw the counts as bars. Calculate their mean.

*From lines to an answer.* The model gives a mean of 35. With twenty lines your mean should lie within about 0.7 of it in most trials. Compare the shape of the bars with the numbers 1, 4, 6, 4, 1 of the example.

*What could be wrong.* In a real family the lines share their first divisions, so sisters are alike. And a cell that got a narrow half may divide later than its sister. The coin says nothing of that.
:::

## The smallest with a nucleus

*Ostreococcus tauri*, a green alga from a French lagoon, is a flat bean between one and two micrometres wide. Gregory Henderson, Lu Gan and Grant Jensen froze whole cells in a flash and turned them in the beam of an electron microscope. Their mean volume was \qty{0.91}{\micro m^3} [@henderson2007].

That is less than the volume of one *E. coli*. Still there is a nucleus in it, one chloroplast that fills about half of the cell, one mitochondrion and one Golgi body. The genome has 12.6 million base pairs, about that of baker's yeast [@derelle2006]. So "eukaryote" does not mean "large". One of each part is enough for a living.

Between these two lie thousands of kinds. Some cover themselves with round plates of lime, such as *Emiliania huxleyi*. Its blooms turn the sea milky over hundreds of thousands of square kilometres, and satellites see them [@read2013]. The plates of its relatives sank for millions of years and became chalk. You can write with them on a blackboard.

## Not small plants

[[phytoplankton>|Phytoplankton]] is everything that drifts and lives on light. Together these cells bind about as much carbon in a year as all plants on land [@field1998]. Some make substances that are poisonous for fish and people. So public services test shellfish and close beaches when such a bloom comes.

Are they plants? *Ostreococcus* is a cousin of the plants, for both come from the same first meal: an ancestor that swallowed a blue-green bacterium and kept it (Volume C1 called this [[endosymbiosis]]). A diatom is not. Its ancestors had no chloroplast. One of them swallowed an *alga* and kept that, chloroplast and all. So "alga" is like "yeast". It names a way of living, reached on several roads [@burki2020]. The oldest makers of oxygen, the cyanobacteria, are bacteria (Chapter 11).

::: check chk:b1-12-which-daughter
A diatom divides. Which of the two daughters has the width of the mother: the one that got the outer half, or the one that got the inner half? Why?
:::

::: check chk:b1-12-a-wide-stranger
In a clone whose boxes are all between 38 and \qty{42}{\micro m} wide you find one box of \qty{101}{\micro m}. What has probably happened?
:::

::: check chk:b1-12-coin-and-cell
The coin gave you a mean width that falls for ever. Which finding of 2024 does the coin leave out?
:::
