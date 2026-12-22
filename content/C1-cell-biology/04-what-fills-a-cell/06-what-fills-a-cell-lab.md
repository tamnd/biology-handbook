---
title: Measure it yourself
---

There are two pieces of work here. In the first you measure the water in a potato with a kitchen scale, the same measurement as @ev:water-fraction but in your home. In the second you open a real table of what one cell is made of, and build the counts of this chapter for yourself. Nobody has done the first with our kit yet, so the result shown here is simulated, and its caption says so.

## How much of a potato is water?

A potato is made of cells, and those cells are mostly water, like your own. You cannot weigh the water directly. But you can weigh the potato, drive the water off, and weigh what is left. The difference is the water. @fig:c1-04-lab-setup shows the setup.

::: figure fig:c1-04-lab-setup {fig=c1-04-lab-setup width=0.9 alt="Left: a potato cut into thin slices on a board, with a knife. Middle: the slices spread out on a rack over a tray, in a warm place marked airing cupboard or oven on its lowest setting. Right: a kitchen scale with a slice on it and a notebook beside it with a column of masses falling over days."}
Left: cut thin, even slices so the water can leave quickly. Middle: dry them warm and airy, not hot enough to brown them. Right: weigh the same pieces each day until the mass stops falling.
:::

::: lab lab:potato-water (The water in a potato) {kind=home kit=kitchen number=15 hazard=1 minutes=60 days=2 replicates=5 people=none adult=true organisms="solanum-tuberosum" control="a dried piece, weighed and then dried again, to show that the mass has stopped falling"}
*Question.* What share of the mass of a potato is water?

*Your prediction.* Take out your guess from the start of the chapter. Write the share of the mass that you expect to be lost.

::: safety
An adult does the cutting and handles the oven. If you use an oven, keep it on its lowest setting, open the door a crack, and never leave it on when nobody is in the room. Do not dry the pieces so hot that they brown or smoke: a brown piece has lost more than water. Do not eat the dried pieces. Wash the board, the knife and your hands.
:::

*You need.* The kitchen: one large potato, a knife and board, a kitchen scale that reads to \qty{1}{g} or better, a rack or a plate, and a warm airy place such as an airing cupboard or an oven on its lowest setting. A notebook.

*Steps.*

1. Cut the potato into thin, even slices, about \qty{3}{mm} thick. Thin slices lose their water in a day or two; a whole potato would take a week.
2. Make five piles of a few slices each. Weigh each pile and write down its fresh mass. Keep the piles apart so you can tell them later.
3. Lay the slices out so that air reaches both sides. Put them in the warm place.
4. Once a day, weigh each pile again and write down the mass. Handle the dry slices gently, as pieces can crumble and be lost.
5. Stop when the mass of a pile is the same two days running. That is the dry mass: the water is gone.
6. For the control, take one dried pile and dry it one more day. Its mass must not fall again. If it does, nothing was truly dry yet, so keep going.

*Analysis.* For each pile, the water is the fresh mass minus the dry mass. The water share is the water divided by the fresh mass, times 100. Take the mean of your five shares, and the standard error: the standard deviation of the five, divided by $\sqrt{5}$.

*What could be wrong.* A lost crumb counts as lost water and makes the water share too high: weigh over a plate and tip the crumbs back. If a slice browns, it has lost more than water, so the share is too high. If the pieces are too thick or the place too cool, the mass is still falling when you stop, and the share is too low. The control guards against this last fault.

*Cleaning.* The dried pieces go in the kitchen waste. Wash the board and the scale.

*Next.* Do the same with a slice of apple and a slice of carrot. Which has the most water? Fruit and most vegetables are even more watery than a potato.
:::

A raw potato is about 79 percent water [@usda-fdc-potato]. So of every \qty{100}{g} of potato, about \qty{79}{g} is water and about \qty{21}{g} is dry matter, mostly starch. If your result is near this, your method worked. If it is far above, look for lost crumbs or a browned slice. If it is far below, your pieces were probably not yet dry.

The table shows one simulated result, and @fig:c1-04-lab-plot draws how the mass fell.

| Simulated, one potato | Pile 1 | Pile 2 | Pile 3 | Pile 4 | Pile 5 | Mean | Standard error |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Fresh mass in g | 24 | 31 | 27 | 22 | 29 | | |
| Dry mass in g | 5.3 | 6.3 | 5.9 | 4.4 | 6.4 | | |
| Water share in percent | 78 | 80 | 78 | 80 | 78 | 79 | 0.5 |

::: figure fig:c1-04-lab-plot {fig=c1-04-lab-plot width=0.75 alt="A graph of mass against time in days for one pile of potato slices. The mass starts near 27 grams, falls steeply over the first day, more slowly over the second, and flattens on the third at about 6 grams. A dashed line marks the flat dry mass. A bracket from the start down to the dashed line is marked water, about four fifths."}
Simulated drying of one pile. The mass falls fast at first, then flattens when the water is gone. The flat part is the dry mass. The drop from the start to the flat part is the water, about four fifths of the fresh mass.
:::

How do you write such a result? "The water content of the potato was 79 percent, with an uncertainty of about 0.5 percent, from five piles of one potato." Note what was counted: five piles of one potato. To ask whether one kind of potato is more watery than another, you would need several potatoes of each kind, not several piles of one.

## What one cell is made of

The data set `ecoli-contents` holds the numbers of this chapter in one table: the dry-mass shares, the molecule counts, and the main ion concentrations, each with its condition and its paper. Build the chapter's two pictures from it, and check one count yourself.

::: lab lab:ecoli-census (Build the census) {kind=data data=ecoli-contents minutes=60}
*Question.* Can you turn a table of concentrations and masses into the counts and charts of this chapter?

*Your prediction.* Before you open the table, write down which you think there are more of in one cell: water molecules, or protein molecules. By about what factor?

*Work.*

1. Open the file `extract/ecoli-contents.csv`. Read the columns: some rows give a share of the dry mass, some give a count, some give a concentration.
2. For the rows with a concentration, use $N = c\,V\,N_A$ with $V = \qty{1e-15}{L}$ to work out the count. Check that your potassium count agrees with @est:ion-count.
3. Draw the dry-mass shares as a bar, as in @fig:c1-04-dry-mass-shares. Do the shares add up to about 100?
4. Draw the counts on a scale that climbs by factors of ten, as in @fig:c1-04-census. Which molecules are at the top, and which at the bottom?

*What could be wrong.* The counts depend on the cell volume, which the table takes as about \qty{1}{\micro m^3}. A larger cell holds more of everything. The dry-mass shares are for one growth condition, named in the column `condition`. Do not mix a share from one condition with a count from another without saying so.

*Next.* The data set gives the ribosome count as about eighteen thousand, with a range from eight thousand to seventy-two thousand across growth rates. Add a note to your census that shows this range as a bar, not a single point.
:::

::: figure fig:c1-04-data-plot {fig=c1-04-data-plot width=0.9 alt="Two small panels side by side. Left: the dry-mass bar, protein the largest part, built from the data set. Right: the census on a scale that climbs by factors of ten, water at the top and the single DNA loop at the bottom. Both are marked as built from ecoli-contents."}
The two pictures of the chapter, both built from the one data set. Left: where the dry mass is. Right: how many of each molecule there are. The same cell looks different by mass and by count.
:::

::: check chk:c1-04-potato-count
You dry \qty{50}{g} of potato and \qty{11}{g} of dry matter is left. What is the water share? Is this potato more or less watery than the 79 percent above?
:::

::: check chk:c1-04-census-check
In @lab:ecoli-census you work out the potassium count from its concentration. Which single number about the cell, if it were wrong, would throw off every count in the census at once?
:::
