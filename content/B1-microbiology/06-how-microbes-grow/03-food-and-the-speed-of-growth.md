---
title: Food and the speed of growth
---

Put a spoon of sugar into a glass of water, and it is sweet. Put the same spoon into a bath, and you taste nothing. The sugar is there, but it is thin. A bacterium in a lake or in the sea lives in the bath. Does it matter to the cell how thin the food is, as long as there is some?

In Section 2 the food set the size of the crop. This section asks another question: what does the food do to the *speed*? The two are easy to mix up. A long road needs much fuel, and a fast car needs a strong engine. One is about how far, and the other about how fast.

## Doors with a limit

Sugar does not go through a membrane without help, as Chapter 6 of Volume C1 showed. A sugar molecule has to meet a protein in the membrane that lets it in or pumps it in. Think of a hall with a hundred doors.

- When few people stand outside, most doors wait. Twice as many people means that twice as many come in each minute.
- When a crowd stands outside, each door is busy the whole time. More people outside do not bring more people in.

So with thin food the speed goes up in step with the concentration, and with thick food it stays at a ceiling. Between the two it bends. Monod measured the growth rate of *E. coli* at many concentrations of glucose, and his points had this form [@monod1949]. He described them with a short formula.

Let $c$ be the concentration of the food that is scarcest. Let $\mu_\mathrm{max}$ be the growth rate at the ceiling, and let $K_\mathrm{s}$ be the concentration at which the cells grow at half of that rate.

::: principle prin:b1-06-monod (Monod's relation) {scope="steady growth of one kind of cell with one scarce food and all others in excess" evidence=ev:b1-06-old-and-new}
The growth rate rises with the concentration of the scarce food and comes near a ceiling:
$$ \mu = \mu_\mathrm{max}\, \frac{c}{K_\mathrm{s} + c}. $$
:::

Try three values, and you see what the formula and the curve in @fig:b1-06-monod-curve say. If $c$ is much smaller than $K_\mathrm{s}$, the lower line is about $K_\mathrm{s}$, and the rate is proportional to $c$. If $c = K_\mathrm{s}$, the fraction is one half. If $c$ is much larger than $K_\mathrm{s}$, the fraction is almost 1, and the cells grow at the ceiling.

::: figure fig:b1-06-monod-curve {fig=b1-06-monod-curve width=1 alt="A chart with the concentration of glucose from 0 to 200 micromoles in a litre across and the growth rate from 0 to 1.5 doublings in an hour up. A curve rises steeply from zero, bends, and comes near a dashed ceiling at 1.35. Two helper lines mark the half: at 22 micromoles in a litre the rate is 0.675. Two small drawings of a cell wall with doors stand at the two ends: at the left few sugar molecules and open doors that wait, at the right many sugar molecules and all doors busy."}
Monod's curve for *E. coli* on glucose, drawn from the two numbers that he gave: a ceiling of 1.35 doublings in an hour, and half of it at \qty{22}{\micro mol/L} [@monod1949]. The curve is his formula, and his points are not shown. The doors are a drawing.
:::

The same form came up for enzymes, where Volume M1 treats it. There it can be derived from the way one enzyme works. For a whole cell it is a rule that fits the points. Monod wrote so himself: several other formulas would fit his points as well [@monod1949].

::: example ex:b1-06-when-it-matters (How much sugar is much?)
A flask starts with \qty{1}{g} of glucose in a litre, which is a fifth of a level teaspoon and about \qty{5550}{\micro mol/L}. Take Monod's numbers.

*At the start:* $5550/(22 + 5550) = 0.996$ of the ceiling.

*When 90 of 100 parts have gone:* $555/(22 + 555) = 0.962$. The cells hardly notice.

*When 99 of 100 parts have gone:* $55.5/(22 + 55.5) = 0.716$.

*When 999 of 1,000 parts have gone:* $5.55/(22 + 5.55) = 0.201$.

So the cells keep almost full speed until nearly all of the sugar is eaten, and then the speed falls at once.
:::

## The last half hour

This explains the sharp end of the exponential phase, together with a second fact about doubling. The food that is eaten goes with the number of new cells. In one doubling time as many new cells come as there were in all. So the last doubling uses about as much food as all the doublings before it together.

A culture that has eaten half of its sugar after ten hours, with a doubling time of half an hour, is not in the middle of its feast. It has about half an hour left. That is the answer to your second prediction. Growth that doubles gives little warning.

How sharp is the end? Anat Bren and co-workers measured it in *E. coli* K-12 with a reading every few minutes.

::: evidence ev:b1-06-old-and-new (Is the end sharp, as the formula says?)
*Question.* Do cells slow down gradually over many hours as the food goes down, or do they keep their speed almost to the end?

*Method.* Bren and co-workers grew a K-12 strain in a defined medium at \qty{37}{°C} with little glucose, and followed the growth rate with many small cultures and readings a few minutes apart [@bren2013].

*Control.* Other cultures had enough of every nutrient, so that something else than food ended their growth. A third kind ran out of nitrogen instead of glucose.

*Result.* With plenty of food the cells doubled in \qty{59}{min}. When the glucose ran out, growth went from full speed to zero in about \qty{30}{min}, half of a doubling time. The rate was at half its height at \qty{5}{\micro mol/L} of glucose. With too little nitrogen the end was sharp too. The cultures with enough of every nutrient slowed down gradually.

*Rules out.* A speed that falls in step with the food does not fit. Then the cells would have slowed down from the first hour. A bend at a low concentration fits, as in Monod's relation.

*Open.* Monod had found the half at \qty{22}{\micro mol/L}, and other studies found still other values. Strain, history and method all differ. So $K_\mathrm{s}$ is a number for one strain under stated conditions, and not a constant of nature. Cells that lack certain proteins for the control of their uptake do not stop so sharply, so the formula does not hold the whole story.
:::

::: simulation sim:b1-06-growth (Cells that double until the sugar is gone) {sim=growth}
The program `growth` follows *E. coli* K-12 in a flask, second by second. The cells wait for 60 minutes. Then they double, and each new cell uses up its share of the glucose. The speed follows Monod's relation [@monod1949], with a doubling time of 60 minutes and half speed at 5 micromoles in a litre, close to values measured for a K-12 strain [@bren2013]. The other numbers are made up. The culture goes from 1 million cells in a millilitre to 251 million. The line through the natural logarithms has the slope 0.01149 for each minute, and $\ln 2/60 = 0.01155$. So the line gives a doubling time of 60.3 minutes. The first half of the glucose lasts 422 minutes. After 60 minutes more, 99 of 100 parts are gone. The results are in `sims/B1/growth/out/`.

*What it leaves out.* The cells begin to grow all at once. No waste and no lack of oxygen slows them, and none of them dies. They use no food to stay alive.

*What to change.* In the folder `sims`, run `go run ./B1/growth -sugar 2000`. Before you look, say how much later the end comes with twice the glucose. Then run it with `-double 30`. The slope becomes 0.02297, twice as large, and the crop stays the same.
:::

::: check chk:b1-06-crop-or-speed
A flask gets twice as much glucose as another, \qty{4}{g} instead of \qty{2}{g} in a litre. What changes: the speed at the start, the size of the crop, or both?
:::

::: check chk:b1-06-one-more-doubling
A culture with a doubling time of 40 minutes has used a quarter of its food. About how long will the rest last? (Think in doublings.)
:::

::: check chk:b1-06-lake
In a clean lake there is about \qty{1}{\micro mol/L} of a certain sugar. A cell has $K_\mathrm{s} = \qty{5}{\micro mol/L}$ for it. At which part of its top speed does it grow?
:::
