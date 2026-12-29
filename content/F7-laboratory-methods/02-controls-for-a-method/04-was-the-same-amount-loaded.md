---
title: Was the same amount loaded?
---

You weigh two bags of apples, and one is three times as heavy. Has this tree borne three times as much? Only if both bags hold the harvest of one tree each. A gel has the same question. A band of X grows when a cell makes more X. It also grows when you put more cells into the lane.

It is easy to put in more. A drop hangs on the tip, or a few cells stay closed.

## A second band as a witness

::: definition def:f7-02-loading-control (The loading control) {lean="none: a term of laboratory practice"}
A **loading control** is a signal from the same lane that should depend on the amount of sample in the lane and not on the treatment. The band of interest is divided by it.
:::

The lie that it catches: *there is more of X here*, when there is more of everything. In our case the witness is Pgk1, an enzyme that breaks down sugar. Each yeast cell has much of it. With 44.7 kDa it runs far away from X.

::: example ex:f7-02-loading (The weakest band has the most)
The example with made-up numbers, three cultures at each temperature:

| Culture | X | Pgk1 | X divided by Pgk1 |
| --- | --- | --- | --- |
| 25 °C, 1 | 100 | 100 | 1.00 |
| 25 °C, 2 | 84 | 105 | 0.80 |
| 25 °C, 3 | 114 | 95 | 1.20 |
| 37 °C, 1 | 297 | 110 | 2.70 |
| 37 °C, 2 | 289 | 85 | 3.40 |
| 37 °C, 3 | 319 | 110 | 2.90 |

Look at 37 °C. Culture 2 has the weakest band of X, 289. But its lane also has the least Pgk1, 85, so less of the sample went into it. The division gives
$$ 297/110 = 2.70, \quad 289/85 = 3.40, \quad 319/110 = 2.90 $$
and culture 2 comes out with the most X for each unit of Pgk1.

The means are
$$ (1.00 + 0.80 + 1.20)/3 = 1.0, \quad (2.70 + 3.40 + 2.90)/3 = 3.0 $$
So X rises threefold, from 1.0 to 3.0.
:::

@fig:f7-02-loading draws the six lanes before and after the division. Here is the answer to the second question of Predict. Yes, the weakest band can belong to the culture with the most.

::: figure fig:f7-02-loading {fig=f7-02-loading width=1 alt="Two strips of a blot with three cool and three warm lanes: X weak and then strong, Pgk1 even but for a weaker fifth band. Below, two charts. Left, X as measured, with warm culture 2 the lowest warm point at 289. Right, X divided by Pgk1, with warm culture 2 the highest at 3.40."}
The same six lanes before and after the division, as an example with made-up numbers. Warm culture 2 is in orange. It goes from the lowest of its group to the highest.
:::

## The division has a price

The raw bands of X at 37 °C lie close together, and the divided ones lie further apart. Has the division made things worse?

It may have. Each band of Pgk1 is a measurement too, with its own error. When you divide, this error comes along. If the lanes were loaded evenly, the division adds noise and takes nothing away. If they were loaded unevenly, it takes away more than it adds. You must not choose afterwards the way that gives the nicer picture. Decide before the gel is run, and show both.

There is a second trap. A band can be so strong that the sheet or the camera cannot show more. In a study of such blots, the signal of a much used witness no longer grew in step with the amount, even below ten micrograms of protein in the lane [@eaton2013]. A witness that shines at full strength in all lanes looks perfectly even. It would look so with twice the load as well. So a reader asks: was the band of the witness in the range where more sample gives more light?

## When the witness moves

The whole idea stands on one sentence: the witness does not answer to the treatment. Who has checked it?

::: example ex:f7-02-moving-witness (A witness that doubles)
Suppose warmth made the cells hold twice as much Pgk1. This case is made up. X rises threefold as before. In arbitrary units, X goes from 100 to 300 and Pgk1 from 100 to 200, with the same number of cells in each lane. The division gives
$$ (300/200)/(100/100) = 1.5 $$
The true rise of 3 has shrunk to 1.5, and the gel looks as neat as ever.

It also works the other way. If Pgk1 fell to 50, an unchanged X of 100 would give $100/50 = 2$, a rise that never took place.
:::

This is more than a play with numbers. Peter Piper and co-workers moved yeast from 25 °C to 38 °C and followed the RNA from which the cell makes this enzyme. For a time it rose six to seven times, and the cells went on making the enzyme [@piper1986]. More RNA need not mean much more protein, for the cell has a large store of Pgk1 already. But somebody has to look whether the witness moves. For other witnesses this has been measured.

::: evidence ev:f7-02-total-protein (Do the usual witnesses keep still?)
*Question.* Do two much used loading controls stay the same between healthy and sick tissue?

*Method.* Samantha Eaton and co-workers took spinal cord of healthy mice and of mice with an inherited disease of the nerves. They loaded equal amounts and measured actin and tubulin, two proteins of the cell skeleton. They also stained all the protein in each lane with a dye [@eaton2013].

*Control.* The stain of all protein is the witness for the witnesses. It does not depend on one gene.

*Result.* In the sick mice actin was lower by 19.3 percent and tubulin by 7.3 percent. The sum of all protein differed by 1.8 percent.

*Rules out.* That actin is a fixed measure in this comparison. A protein that is the same in both would look higher in the sick mice after division by actin, by the factor $1/0.807 = 1.24$.

*Open.* Which witness holds in your cells and with your treatment. One study in one tissue cannot tell.
:::

So what do you do when a single witness is in doubt? You ask all of them. The whole lane is stained, and the sum of its light is the measure of the load. @fig:f7-02-moving-control shows why this helps. When a few proteins among thousands move, the sum stays nearly the same.

::: figure fig:f7-02-moving-control {fig=f7-02-moving-control width=1 alt="Two lanes, cool and warm, with many grey bands. In the warm lane X is three times and Pgk1 twice as strong, and the rest is the same. A chart gives the rise of X: per cell 3.0, divided by Pgk1 1.5, divided by all bands 2.9."}
A lane as a crowd of witnesses. Pgk1 doubles here, as a made-up case, and spoils the division by Pgk1. The sum of all bands rises by only four hundredths.
:::

In the made-up lane of the figure all bands together have 10,000 units of light at 25 °C. At 37 °C X goes up by 200 of them, from 100, and Pgk1 by 200 as well. So the sum rises by the factor $10400/10000 = 1.04$, and X divided by the sum rises by $3/1.04 = 2.9$.

The sum has its own assumption: most proteins keep still. From one cell type to another this can fail as well. Then the best measure is outside the gel. Count the cells that go into each tube, or add a known amount of a foreign protein to each tube, as with the spike in @sec:a-sample-that-must-say-yes.

::: check chk:f7-02-divide-it
Two more lanes, with made-up numbers: lane P has X = 240 and Pgk1 = 80, lane Q has X = 270 and Pgk1 = 108. Which lane has more X for each unit of Pgk1, and by which factor?
:::

::: check chk:f7-02-even-witness
In a figure the six bands of the loading control are all broad, black and alike. Give one good and one bad reason for this look. What would you ask the authors to show?
:::
