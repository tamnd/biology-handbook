---
title: The common fault
---

Now name the fault. It happens when you take the looks at one unit, the technical replicates, and count them as if each were a unit of its own. You pool the hundred cells of each mouse into one heap of three hundred, and you run your test as though you had three hundred independent tries. The test believes you. It reports a spread and a p value built on three hundred, and both are far smaller than the truth, because most of those three hundred are the same few animals seen again and again.

::: definition def:f4-04-pseudoreplication (Pseudoreplication)
**Pseudoreplication** is treating repeat looks at one unit as if they were independent units, so that the count of units is inflated and the spread is understated. The study reports more replicates than it ran. The name says it plainly: the extra replicates are not real, they are a copy of units you already had.
:::

The fault is easy to fall into because the inflated study looks better in every way that catches the eye. It has a bigger n. Its error bars are shorter. Its p value is smaller. A reader skimming the figure sees a tight, sure result. Every one of those marks of strength is produced by the miscount, not by the biology. The drug is no more likely to work on the next mouse than the three honest mice already said. The sureness is borrowed from cells that were never free to disagree.

::: misconception mis:f4-04-more-measurements
A reader thinks that measuring more cells per mouse makes the study stronger, because more numbers must mean more evidence. More numbers about the same mice is more detail about those mice, not more mice. Beyond the few looks it takes to pin down each animal's value, extra cells add almost nothing to your confidence that the drug works in mice, because they tell you nothing about a mouse you have not yet seen. The evidence for the claim grows with the number of animals, not with the number of looks. See @sec:why-it-fools-you for why the extra looks stop helping so soon.
:::

Pseudoreplication wears many coats, and it helps to know the common ones. The nested kind is the mouse study: many measurements inside each unit, pooled as if flat. The repeated kind measures one unit again and again over time, the same plant each week, and counts each week as a fresh plant. The shared kind puts all the treated units in one place and all the controls in another, one tank, one shelf, one incubator, so that everything the place does rides with the treatment and the true unit is the place, not the animal. In each case the honest count is the number of independent units, and the trap is to count the looks.

::: example ex:f4-04-one-incubator (The two incubators)
A study grows treated cells in one incubator and control cells in a second, then counts each dish as a unit, twelve against twelve. But the treatment is tangled with the incubator: if the treated incubator runs a touch warmer, every treated dish grows faster for the warmth, not the treatment. The true unit is the incubator, and the study has one on each side. Twelve dishes in one incubator are twelve looks at one setting, not twelve tries of the treatment. This is the shared coat of the same fault.
:::

Lazic and colleagues read a sample of studies that used cells and animals and asked, in each, what the authors had counted as n. In nearly half, the count was the looks and not the units, so the reported confidence was larger than the data earned [@lazic2018]. The fault is not a mark of careless workers. It is easy to make, easy to miss in review, and rewarded by the tighter figure it produces. The guard against it is to name the unit first, every time, before you count.

::: check chk:f4-04-spot-it
A paper gives a drug to two rats and a placebo to two rats, records the heart rate of each rat once a minute for an hour, and reports that the drug changed the heart rate with a p value of 0.001, based on n of 120 per group. Name the fault, say what the true n is, and say what the 120 counts.
:::

::: check chk:f4-04-which-coat
A grower tests a fertiliser by putting all the fed plants on a sunny bench and all the unfed plants on a shaded bench, with thirty plants on each, and counts n as thirty. Which coat of pseudoreplication is this, and what is the true unit?
:::
