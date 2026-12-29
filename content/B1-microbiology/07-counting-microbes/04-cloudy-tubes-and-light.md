---
title: Cloudy tubes and light
---

Drop one drop of milk into a glass of water and hold it against a window. The water turns cloudy, with a light veil. Nothing in it is grey. The droplets of fat are nearly clear, and so is the water between them. But light bends when it passes from water into fat and out again. So each droplet throws a little of the light out of its way.

A culture of bacteria does the same. At nine in the morning the flask is clear, at noon it has a veil, and in the afternoon you can no longer read a newspaper through it. The light is a counter that needs no waiting.

## How a beam counts

::: definition def:b1-07-turbidity (Turbidity) {lean="none: a term of optics and of the laboratory"}
**Turbidity** is the cloudiness of a liquid: the particles in it throw light out of its way. The measure in the laboratory is the *optical density* (OD). If a beam of the strength $I_0$ goes in and $I$ arrives straight behind the tube, then
$$ \text{OD} = \log_{10}(I_0/I). $$
:::

At OD 1 a tenth of the light arrives, at OD 2 a hundredth. The rest has not vanished in the cells. Most of it left the tube at the side, as panel (a) of @fig:b1-07-cloudy shows. That is why the reading depends on the machine: a wide detector close to the tube catches some light that was bent a little, and a narrow one far away does not.

As long as the liquid is thin, twice as many cells throw out twice as much, and the OD doubles. So one culture that you have counted on a grid gives you the factor for all later readings. Orange light with a wavelength of \qty{600}{nm} is the custom, and the reading is then called OD600.

::: figure fig:b1-07-cloudy {fig=b1-07-cloudy width=1 alt="Two panels. Panel a: a lamp on the left sends five parallel rays into a tube with rods. Two rays pass between the cells and reach a detector on the right. Three rays hit cells and leave the tube at an angle, up or down, past the detector. Panel b, a graph: the horizontal axis is the volume of one cell in femtolitres, from 1 to 5, and the vertical axis the number of cells in a millilitre at an optical density of 1, in units of one hundred million, from 0 to 30. Ten dots with error bars fall from about 22 at 1.5 femtolitres to about 8 at 4.4. A curve for equal total volume runs through them."}
What a cloudy tube tells. (a) Light that meets a cell leaves its way and misses the detector. (b) How many cells of *E. coli* make an OD of 1, in ten ways of growing [@volkmer2011]. The error bars are standard deviations. The curve joins points with the same volume of all cells together, 3.6 microlitres in a millilitre.
:::

## The same cloud from fewer cells

Is the factor always the same? This question has been put to one harmless laboratory strain with care.

::: evidence ev:b1-07-size-of-a-cloud (Does an OD of 1 always mean the same number?)
*Question.* Does the OD count the cells, or does it measure something else that goes along with the number?

*Method.* Benjamin Volkmer and Matthias Heinemann grew *E. coli* in many ways: with rich food, with one sugar, with poor food, and in cultures that had stopped growing. For each they read the OD, counted the cells in a known volume, and measured the volume of single cells [@volkmer2011].

*Control.* The bacterium and the instruments stayed the same, so only the way of growing changed.

*Result.* In the rich broth called LB, OD 1 was 780 million cells in a millilitre. With a poor food, pyruvate, it was 2,100 million. The cells in the broth were large, 4.4 femtolitres each, and those on pyruvate small, 2.1 femtolitres.

*Rules out.* That one factor from cells to OD serves for a species. Between these two flasks it changes by $2100/780 = 2.7$.

*Open.* The volume of all cells together changed less than their number and was about 3.6 microlitres in a millilitre at OD 1. How the shape and the inside of a cell change the light is not in this table.
:::

So the light sees neither numbers nor names. It comes closer to seeing how much cell material is in the way. In a culture that runs out of food, cells still divide for a while and get smaller. The number goes up, and the OD hardly follows.

## Too thin and too thick

::: example ex:b1-07-invisible-million (How many bacteria are invisible?)
*A million.* In a tube with 1,000,000 cells of *E. coli* in a millilitre, grown in broth, the OD is
$$ 10^6 / (7.8 \times 10^8) = 0.0013. $$
Of 1,000 parts of light $1000 \times 10^{-0.0013} = 997$ arrive. No eye sees that three are missing.

*The machine.* A simple instrument shows steps of 0.01. One step is $0.01 \times 7.8 \times 10^8 = 7.8$ million cells in a millilitre.

*Our cup.* It has 1,200,000 cells in a millilitre, most of them smaller than *E. coli* in broth. The display shows 0.00. So our fourth answer is: fewer than about 10,000,000.
:::

That is an answer, in the form of a limit. It also settles the second prediction: a million bacteria in a millilitre leave water as clear as before. Clear is not empty.

The other end has a trap as well. In a thick culture the light meets a second cell and a third, and some of it is thrown back into its old direction. More light arrives than should, and the reading is too low. Keiran Stevenson and co-workers found that the OD follows the number in a straight line only up to about 0.2 [@stevenson2016]. Above that the line bends. The cure is simple: dilute, read, and multiply. Say that a thick culture reads 1.20, and one part of it with nine parts of clear broth reads 0.18 (made-up numbers). Then $0.18 \times 10 = 1.80$ is the better number, and the direct reading lost a third.

Two laboratories can still disagree, for each instrument has its own lamp, its own path and its own detector. A study with 244 teams tried ways to bring the numbers together. What worked best was cheap: read the OD of tiny silica beads whose number is known, and give the culture as "so many beads" [@beal2020].

The light also counts what is no cell and what is no longer alive. Dust, clay and dead cells scatter as well. So turbidity serves for a pure culture in clear broth, followed from hour to hour, and it is of little use for a cup from a pond. Chapter 6, "How microbes grow", uses it for its curves.

::: check chk:b1-07-od-half
The OD goes from 0.05 to 0.10. What has probably happened to the number of cells? Which observation would make you doubt it?
:::

::: check chk:b1-07-which-factor
You know that OD 1 is 780 million cells for *E. coli* in broth. A friend uses this factor for cells that have starved for three days. Is the friend's number of cells too high or too low?
:::

The five answers for our cup have begun to look like a story: 1,200,000 seen, 780,000 whole, 4,000 grown, and too few for the light. The gap between the second and the third is the largest. Who are the missing ones?
