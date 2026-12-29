---
title: Lanes and plates by lot
---

Look at a tray of cakes from the oven. The ones at the rim are darker. Nobody gave them other dough. They had another place.

A plate with 96 wells is such a tray. It has 8 rows and 12 columns, and each well holds a small drop with cells or with a mixture of chemicals. When it stands for days in a warm cupboard, water leaves the drops. The wells at the rim have air on one side more than the wells in the middle, so they dry faster. What stays in the drop gets stronger, although nobody added anything.

This has been measured on living cells. Morva Mansoury and co-workers grew cells of one kind in plates for three days and compared the wells. In one brand of plate the outer wells had 35 percent less activity than the central ones. In another brand it was 16 percent [@mansoury2021]. They measured the activity and not the loss of water.

## The habit that does the harm

Most people put the controls in the first and the last column. That looks tidy, and it is easy to find them again. It also puts all controls at the rim.

::: example ex:f7-02-plate-edge (Water that looks like an effect)
A plate has $8 \times 12 = 96$ wells. The inner block has $6 \times 10 = 60$, so $96 - 60 = 36$ wells lie at the rim.

Suppose, as a made-up case, that a rim well loses 10 percent of its water. Then what is dissolved in it reads higher by the factor
$$ 1/0.9 = 1.11 $$
All wells hold the same solution. There is *no* effect to find.

*In order.* The controls fill columns 1 and 12, which makes 16 wells, all at the rim. They read 1.11. The samples fill the ten columns between, 80 wells, of which 20 are at the rim. Their mean is
$$ (20 \times 1.11 + 60 \times 1.00)/80 = 1.03 $$
So the samples seem to lie below the controls by $1.03/1.11 = 0.93$, about 7 percent, and it is all water.

*By lot.* Each well gets its content by lot. Now the controls have on average the same share of rim wells as the samples, $36/96 = 0.375$. Both read
$$ 0.375 \times 1.11 + 0.625 \times 1.00 = 1.04 $$
on average. The false difference is gone.
:::

@fig:f7-02-plate-edge shows both plates.

::: figure fig:f7-02-plate-edge {fig=f7-02-plate-edge width=1 alt="Two plates of 8 by 12 wells with the 36 rim wells shaded. Panel a: 16 controls fill the first and the last column; the means are 1.11 for controls and 1.03 for samples. Panel b: the controls are scattered, six of them at the rim; both means are 1.04."}
The same 96 wells twice, as an example with made-up numbers. Shaded wells lie at the rim and dry. The means under the plates come from the wells as drawn. In this draw six of the 16 controls lie at the rim, as many as the average draw has.
:::

The lot is not a cure for the water. The rim still dries, and the readings scatter more than they should. What the lot takes away is the *order* in the fault. A fault that hits all groups alike makes the answer less sharp. A fault that hits one group makes it wrong.

*What does the lot assume?* Enough wells. With four controls, one draw can still put three of them at the rim. Then you use the second tool of Volume F4, [[blocking]]. Give each group the same number of rim wells first, and draw lots within the rim and within the middle. Some people leave the rim empty. That costs 36 wells of 96, and it does not help against other slopes, such as a cupboard that is warmer at the back.

## Lanes have places too

A gel has a rim as well. The current warms it, the middle can get warmer than the sides, and bands at the sides may lag and curve. Chapter 7, Gels, comes back to this "smile". And the transfer onto a sheet can leave a pale patch where an air bubble sat.

So the plain order "all cool cultures left, all warm cultures right" has a danger. The right side may be brighter for all lanes. Mix them, for example cool, warm, warm, cool, cool, warm, as the lot falls. The authors may still sort the lanes for the printed figure, if they say so and show the whole sheet.

Time is a place, too. Samples that are read one after the other meet a lamp that ages and a column that gets dirty. If all controls go first, the ageing looks like an effect. In long runs the lot decides about the order, and one and the same mixture is measured again after every few samples. If it drifts, all drift.

*What does a reader ask to see?* A sentence in the methods: how were the samples placed, and in what order were they read? If the sentence is missing, ask.

::: check chk:f7-02-count-the-rim
A smaller plate has 4 rows and 6 columns. How many of its wells lie at the rim? Is the trouble with the rim larger or smaller than on the plate with 96 wells?
:::
