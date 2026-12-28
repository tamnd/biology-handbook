---
title: Correlation is not causation
---

A high correlation is a strong pull on the mind. When two measurements rise together as tightly as the cricket chirps and the temperature, it feels as though one must drive the other. Sometimes one does. But the correlation coefficient and the regression line measure only that the two move together. Neither can tell you why, and reading a cause into a line is one of the most common mistakes in the whole subject.

See it with a plain case. Measure the foot length and the reading score of each child in a school, from the youngest at six to the oldest at fourteen. The two rise together, and the correlation is high: children with longer feet read better. No one believes that a longer foot makes a child read, or that reading lengthens the foot. A third thing, the age of the child, drives both: older children have both longer feet and more years of schooling. The link between foot length and reading is real in the data, and it is also empty, because the thing that moves both is neither of the two you plotted.

::: definition def:f4-14-lurking (The lurking variable)
A **lurking variable** is a third thing, often not measured, that drives two others and so makes them rise or fall together without one causing the other. When a lurking variable is at work, the correlation between the two measured things is real but tells you nothing about a cause, because the force behind the link is the third thing that neither of them is.
:::

A correlation between two measurements can come about in more than one way, and only one of them is the cause you are tempted to read. The first measurement may drive the second. The second may drive the first. A lurking variable may drive both, as age drives the feet and the reading. Or the link may be the luck of a small sample, a cloud that happens to tilt. The scatter plot and the correlation cannot tell these apart, because they look the same in the data. @fig:f4-14-lurking draws the foot-and-reading cloud twice: once as one climbing heap, and once with the children split by age into separate bunches, where inside each age the link vanishes. The split shows the age doing the work.

::: figure fig:f4-14-lurking {fig=f4-14-lurking width=1 alt="Two panels, each plotting reading score up the side against foot length along the bottom for the same twelve made-up schoolchildren. The left panel, one cloud, shows the points climbing from the lower left to the upper right: longer feet go with higher reading scores. The right panel, split by age, shows the same points as three separate bunches, a young bunch at bottom left, a middle bunch, and an older bunch at top right. The bunches are marked youngest, middle and oldest. Through each runs a short level line: inside one age, reading score does not change with foot length. The climb is only across the bunches, which the age sets."}
The same twelve made-up children, drawn twice. On the left the cloud climbs and the correlation is 0.97. On the right the children are split by age, and inside each age the line is level and the correlation is zero.
:::

::: pitfall pit:f4-14-cause
Do not write that one measurement causes the other because they correlate, however tight the line. Write that they go together. A claim of cause needs more than a correlation: either an experiment that changes the one thing and holds the rest fixed, as Chapters 1 to 3 of this volume set out, or a case so well argued that every lurking variable has been ruled out.
:::

So what does it take to earn the word cause? The chapters at the start of this volume gave the answer: change one thing on purpose, assign the units to the groups by chance, and hold the rest fixed, so that only luck, and never a habit of the units, can line up a lurking variable with the treatment. A correlation found in data that someone gathered, with nothing changed on purpose, cannot do this, because any number of lurking variables may sit behind the link. This is why a tight line from a survey is a reason to run an experiment, not a result to report as a cause.

::: check chk:f4-14-lurking
Across a set of towns, the number of storks nesting and the number of babies born in a year are positively correlated. Name a lurking variable that could drive both, and say why the correlation is no evidence that storks bring babies.
:::

None of this makes a correlation worthless. A tight link points to something worth chasing, and it can predict well even when it does not explain: the chirp rate predicts the temperature whether or not the warmth is the cause. The rule is to keep the two jobs apart. Use a correlation to predict and to find leads. Use an experiment to claim a cause. The line on the scatter plot does the first job and never the second.
