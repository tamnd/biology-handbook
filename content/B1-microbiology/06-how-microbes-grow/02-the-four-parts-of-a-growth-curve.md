---
title: The four parts of a growth curve
---

A plastic plate lies in a warm box. It has 96 wells, each as wide as a pencil, and in each of eight wells sits a small drop of broth with bacteria. The box shakes the plate. Every five minutes a beam of light goes through each well, and a detector notes how much light arrives. Nobody touches the plate for a day.

María Isabel González Siso and co-workers made such runs with a harmless laboratory strain of *E. coli*, and they put all their readings on the web for anybody to use [@gonzalezsiso2026data]. The light measures cloudiness, which is called *optical density*. For thin cultures twice the cells give about twice the optical density. (Chapter 7, Counting microbes, shows where this fails.) @fig:b1-06-growth-curve shows the first six hours of the run at \qty{41}{°C}.

::: figure fig:b1-06-growth-curve {fig=b1-06-growth-curve width=1 alt="Two charts of the same readings, one every five minutes for six hours, as small points. Panel a, a plain axis: the cloudiness stays near 0.03 for about 25 minutes, rises steeply to about 0.28 at two and a half hours, and then levels off near 0.4. Panel b, the same points on an axis where each step is a doubling. Three parts are marked with brackets: lag from 0 to 0.4 hours, flat; exponential from 0.6 to 1.6 hours, where the points lie on a straight line; and stationary from 4 hours on, flat. Between exponential and stationary the points bend."}
The cloudiness of small cultures of *E. coli* at \qty{41}{°C}. Each point is the median of eight wells, with the reading of a well without cells taken off. Left on a plain axis, right on a doubling axis. Data of González Siso and co-workers [@gonzalezsiso2026data].
:::

Such a curve has a name, and so have its parts.

::: definition def:b1-06-growth-curve (Growth curve) {lean="none: a term for a kind of measurement"}
A **bacterial growth curve** is the number of cells in a closed culture, or a measure of that number, drawn against time from the moment when the cells come into fresh medium.
:::

"Closed" matters. Nothing is added after the start and nothing is taken away. The cells live with what the flask had, and with what they give off themselves.

## Part by part

A day in a closed flask goes like this:

1. *Lag.* Cells come into the fresh medium, and for a while their number stays the same. They are not asleep. They make the enzymes and the ribosomes that they need for the new food.
2. *Exponential growth.* Each cell takes up food as fast as its machines allow, grows and divides. The food is still plentiful, so the speed does not change, and the points lie on a line.
3. *Stationary.* Some food runs out, or waste builds up, or both. Division slows down and stops, and the number stays about the same.
4. *Decline.* After hours, days or weeks, depending on the species and the medium, more and more cells can no longer divide when they get new food.

::: definition def:b1-06-phases (The first three phases) {lean="none: names for parts of a curve"}
The **lag phase** is the time between the start of a culture in fresh medium and the start of steady growth. In the **exponential phase** the number of cells doubles in equal times. In the **stationary phase** the number of cells no longer rises, because growth has stopped or because as many cells are lost as are formed.
:::

Look at the real readings again. The lag lasts about 25 minutes. The line on the right is straight from about 0.6 to 1.6 hours. Then the points bend, and there is even a small step at about two and a half hours. From four hours on the curve is almost flat, near 0.4.

A drawing in a schoolbook shows four clean pieces with sharp corners. No corner is sharp here. Jacques Monod, who made growth curves into a tool, put a part of speeding up and a part of slowing down between them, and so he counted six [@monod1949]. The names are a help for speaking about the curve. The cells do not pass gates.

::: example ex:b1-06-measure-the-speed (The doubling time at 41 degrees)
Read two points on the straight part of @fig:b1-06-growth-curve. After 0.66 hours the optical density is 0.041, and after 1.57 hours it is 0.160.

*Factor.* $0.160/0.041 = 3.90$, so there were a little less than two doublings. With logarithms: $\ln 3.90/\ln 2 = 1.361/0.693 = 1.96$ doublings.

*Time.* From 0.66 to 1.57 hours are $0.91 \times 60 = 54.6$ minutes. One doubling takes $54.6/1.96 = 27.9$ minutes.

*Growth rate.* It is $\ln 2$ divided by the doubling time: $0.693/27.9 = 0.0248$ for each minute, or 1.49 for each hour.

*From start to end.* The cloudiness rose from 0.030 to about 0.43, a factor of $0.43/0.030 = 14.3$. That is fewer than four doublings in a whole day. A plate starts with many cells and gives them little broth.
:::

## What the cells do in the lag

The word "lag" sounds like a pause. But put cells that live on one sugar into fresh medium with the same sugar, and the lag can be gone. Monod moved cells of *E. coli* that had grown on glucose. In new glucose they went on growing at once. In xylose, a sugar of wood, they waited for about two and a half hours [@monod1949]. So the lag depends on where the cells come from and where they go. Cells from an old culture have fewer ribosomes, and some are damaged. Cells with a new sugar lack the enzymes for it. They make these first, and then they divide.

## What stops them

Why does growth stop after some hours? Three ideas come to mind. The cells may have a fixed number of divisions in them. Their waste may poison them. Or something in the medium may be used up. The three ideas predict different things when you change the amount of food, and this can be tested.

::: evidence ev:b1-06-food-and-crop (Does the food set the size of the crop?)
*Question.* Why does a culture stop: is it a fixed number of divisions, poison from its own waste, or food that has run out?

*Method.* Monod grew *E. coli* in a defined medium in which one sugar, mannitol, was the only source of carbon. The flasks got different amounts of it, up to about \qty{0.2}{g} in a litre. When growth had stopped, he measured how much cell matter each flask had [@monod1949].

*Control.* All other substances were the same in each flask and were present in excess. So the flasks differed in one point, the amount of sugar.

*Result.* The crop was proportional to the sugar. Twice the sugar gave twice the cells, and the points lay on a line through zero.

*Rules out.* With a fixed number of divisions, each flask would give the same crop. With poison as the cause, growth would stop at one level of waste, and more sugar would not help. Neither fits. In these flasks growth ends because the sugar has gone.

*Open.* The line holds only while the sugar is the scarcest thing. With much more sugar something else ends the growth, such as acid that the cells make, or oxygen that comes too slowly. Which of them stopped the plate of @fig:b1-06-growth-curve is not known from the light.
:::

A closed culture is therefore a small world with a limit. The food that runs out first sets the crop, and it is called the *limiting nutrient*. You can test which one it is: add a little of one substance to a culture that has stopped, and see whether it starts again.

## The long end

A culture that no longer grows is not dead. The cells are smaller, their DNA is packed more tightly, and they stand heat and acid better than fast cells do. Give them new broth, and most start again after a lag.

But the food is gone, and the store in each cell shrinks. Elena Biselli and co-workers followed *E. coli* that starved for carbon. The number of cells that could still divide fell by the same part each day. From culture to culture that part lay between about a quarter and a little under a half, and cells that had grown slowly before died more slowly [@biselli2020]. The dead cells leak, and the living ones feed on what comes out.

@fig:b1-06-growth-curve cannot show this fourth part. A dead cell scatters light almost as a living one does, so the cloudiness stays. To see the decline you must ask each cell whether it can still divide. Chapter 7, Counting microbes, does that. After months some cells may still be there, and they are often mutants that do better in the old broth than the others.

::: check chk:b1-06-read-the-parts
On @fig:b1-06-growth-curve, panel b, find the time at which the cloudiness is 0.1 and the time at which it is 0.2. What do you get for the doubling time?
:::

::: check chk:b1-06-no-lag
A student moves cells from the middle of the exponential phase into fresh medium of the same kind and the same warmth. Will there be a long lag? What if the new medium has another sugar?
:::

::: check chk:b1-06-flat-line
Give two different stories of cells that both make a flat line in the stationary phase.
:::
