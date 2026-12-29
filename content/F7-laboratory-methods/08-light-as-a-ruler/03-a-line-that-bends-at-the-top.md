---
title: A line that bends at the top
---

Somebody measures yeast cells in a tube, hour by hour. The numbers go up: 0.2, 0.4, 0.8. Then they stay near 1.5. Have the cells stopped growing? Perhaps. Or the instrument has stopped following them.

An instrument prints a number for each tube, also for a tube of ink. It can go wrong in three ways.

## Too dark to count

At $A = 1$ a tenth of the light arrives. At $A = 3$ it is a thousandth, and at $A = 4$ one part in ten thousand. The detector itself makes a small current in the dark. At high absorbance this dark current is as large as the signal, and the result jumps from one reading to the next. This error is noise: you see it when you measure twice.

At the other end, near $A = 0.01$, the sample and the blank differ by two percent, and a fingerprint does that too. So the best readings lie at about 0.1 to 1.

## Light that takes a side road

The second error is worse, because it does not jump. In each instrument a little light reaches the detector without the right colour or without going through the sample. It comes from scratches, dust and edges, and it is called *stray light*. A dye that takes all red cannot take the light that never met it. So the detector never sees full darkness.

Say that stray light is 1 percent of the light of the blank. However black the sample is, the share cannot fall below about 0.01, and so the display cannot rise much above 2. @fig:f7-08-line-that-bends shows this ceiling.

::: figure fig:f7-08-line-that-bends {fig=f7-08-line-that-bends width=1 alt="A chart of the absorbance shown against the true absorbance, both from 0 to 4. A dashed straight line stands for no stray light. A curve for 0.1 percent flattens near 3, and a curve for 1 percent flattens at 2. A dot on it stands at the true value 3 and the shown value 1.96. A grey band from 0.1 to 1 is called safe to read."}
What the display shows for a true absorbance, calculated for stray light of 0.1 and 1 percent of the light of the blank. The dot is the case of the example.
:::

::: example ex:f7-08-stray-light (How a black sample shows 1.96)
A sample has the true absorbance 3, and the stray light is 1 percent of the light in the blank. Take 1 for the light that goes through the blank in the right way.

*The blank* gives $1 + 0.01 = 1.01$. *The sample* gives $10^{-3} + 0.01 = 0.011$. The instrument divides:
$$ T = \frac{0.011}{1.01} = 0.0109. $$
The display shows $-\log_{10} 0.0109 = 1.96$. It is steady, and it is wrong by a third. With the true absorbance 1 the same instrument shows 0.96.
:::

The false result has a clear sign: *the line goes flat*. The control is as cheap as water. Dilute the sample with the same liquid to one half and measure again. If the reading falls to one half, you are on the straight part. If it hardly falls, the first number was a limit of the instrument and not a property of the sample.

::: check chk:f7-08-dilute-once
A sample shows 1.9. Diluted to a tenth it shows 0.31. What is the absorbance of the undiluted sample, and what was wrong with the first reading?
:::

## A cloudy tube

Yeast cells in water have hardly any colour. Yet a tube full of them looks like milk, and the instrument shows 0.8. Where has the light gone?

It has been turned aside. A cell bends light in another way than the water round it does, and some light leaves the beam in a new direction. This is *scattering*. Almost nothing has been absorbed. The light has missed the detector, as @fig:f7-08-take-or-turn-aside shows.

::: figure fig:f7-08-take-or-turn-aside {fig=f7-08-take-or-turn-aside width=1 alt="Three cups with five parallel red rays from the left and a detector on the right. In a, dye, three rays end at dark dots and two reach the detector. In b, few cells, three rays are turned aside at cells and two reach the detector. In c, many cells, one ray goes straight, and one is turned twice and reaches the detector."}
Light that is taken and light that is turned aside. This is a drawing, and the cells are far too large. The detector cannot tell a from b. In c one ray meets a second cell and is turned back.
:::

For cells the number on the display is therefore called *optical density*, often at a wavelength of \qty{600}{nm}. For few cells it rises in proportion to their number. In a thick tube light that has left the beam can be turned back into it by a second cell, and the line bends. Most of all, the value depends on the instrument. One detector stands far behind the cuvette and catches little of the scattered light, and another one stands close and catches more. So 0.8 on one machine may be 0.5 on the next, with the same cells.

::: evidence ev:f7-08-counting-with-beads (Can laboratories agree on the number of cells?)
*Question.* Can a cheap reference turn optical density into a count of cells that other laboratories can compare?

*Method.* Jacob Beal and co-workers asked 244 teams of students to measure the same eight strains of harmless *Escherichia coli*. Each team also measured dilutions of tiny glass beads, about as large as bacteria. The number of beads was known [@beal2020].

*Control.* One strain without a green protein and one strain with a known one stood in each plate. Counts of colonies were tried beside the beads.

*Result.* With the beads, 95.5 percent of the teams' values lay within a factor of 1.2 of their own line. The colony counts differed far more from team to team.

*Rules out.* That the large differences between laboratories come mostly from careless work. The same teams agreed much better with a better reference.

*Open.* A bead is not a cell, and long cells scatter in another way.
:::

::: pitfall pit:f7-08-bigger-not-more (More optical density is not yet more cells)
A figure shows that a culture with a drug has twice the optical density of the culture without it. The author writes "the drug doubles growth". But at the same optical density a tube of small particles holds more of them than a tube of large ones [@stevenson2016]. So larger cells give this picture too, and so does a drug that is cloudy itself. Ask for a count under a microscope, and for a blank with the drug and no cells.
:::
