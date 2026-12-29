---
title: Did the change come first?
---

A tube of *E. coli* is cloudy with cells. Someone adds a virus that attacks bacteria, a *bacteriophage*, or *phage* for short. In a few hours the tube is clear: the cells have burst. Look again the next morning, and it is cloudy once more. Some cells were resistant, and their daughters have filled the tube.

People who watched this about 1940 had two explanations. Either the phage had caused a few cells to become resistant, or a few resistant cells had been there all the time. Volume G1 told how Salvador Luria and Max Delbrück tested the two, and what followed for all of life: a mutation does not aim. Here you see the counts from which they concluded it, and then a second test that needs no arithmetic at all.

## Twenty cultures and one culture

First the predictions. Let many small cultures grow, each from a few cells and each on its own. Then put a sample of each on a plate covered with phage, and count the colonies that survive.

If the phage causes the change, each cell on each plate has the same small chance at the same moment. The counts then behave like raindrops on equal tiles: for a Poisson count the variance is about equal to the mean.

If the change comes earlier, during growth, it matters *when* it came. A mutant that arises in the last hour leaves one or two daughters. A mutant that arises early leaves a whole family. So most cultures give few colonies or none, and here and there one gives a flood.

::: evidence ev:b1-09-real-counts (The counts of Luria and Delbrück)
*Question.* Does resistance to a phage arise when the cells meet it, or before?

*Method.* Twenty cultures of *E. coli* grew side by side, each from a few cells. A sample from each went on its own plate with phage [@luria1943].

*Control.* Ten samples were taken from one single culture, in another experiment of the same series, and put on ten plates with phage. This shows how much the count varies by the sampling itself. @fig:b1-09-fluctuation has both series.

*Result.* The twenty cultures gave 1, 0, 3, 0, 0, 5, 0, 5, 0, 6, 107, 0, 0, 0, 1, 0, 0, 64, 0 and 35 colonies. The ten samples of one culture gave 14, 15, 13, 21, 15, 14, 26, 16, 20 and 13.

*Rules out.* If the phage caused the change, the twenty cultures would vary no more than the ten samples. They vary far more. So the resistant cells were there before the phage.

*Open.* The counts do not tell what the change is in the DNA, and they speak for this trait only. In 1988 John Cairns and co-workers asked whether starving cells might be different [@cairns1988]. Volume G1 told how that question went on.
:::

::: figure fig:b1-09-fluctuation {fig=b1-09-fluctuation width=1 alt="Two bar charts with the same scale of colonies from 0 to 110. Panel a, twenty cultures with one sample each: eleven bars are zero, six bars are between 1 and 6, and three are tall, 107, 64 and 35. Panel b, one culture with ten samples: ten bars between 13 and 26."}
Colonies of resistant cells. In panel (a) each bar is one culture that grew by itself. In panel (b) each bar is one sample from the same culture. Drawn from the counts in the paper [@luria1943].
:::

::: example ex:b1-09-variance-by-hand (The two variances)
*One culture, ten samples.* The mean is $167/10 = 16.7$. The sample variance, the sum of the squared distances from the mean divided by nine, is $164.1/9 = 18.2$. That is close to the mean, as chance gives.

*Twenty cultures.* The mean is $227/20 = 11.35$. The sample variance is $14290.55/19 = 752$, so it is 66 times the mean.

*Who makes the difference?* The culture with 107 colonies adds $(107 - 11.35)^2 = 9149$ to the sum of squares. This is 64 percent of the whole sum. One early mutant in one tube carries most of the result.
:::

Do not throw the 107 away as a mistake. Here the wild value is what one of the two ideas predicted.

## A velvet stamp

In 1952 Joshua and Esther Lederberg found a test that you can see with your eyes. They pressed a plate full of colonies on a piece of velvet. The fibres of the cloth picked up some cells of each colony, at its place. Then they pressed fresh plates on the same velvet, one after the other. Each fresh plate was a print of the first one.

::: evidence ev:b1-09-velvet (Resistant cells that never met the phage)
*Question.* Are resistant colonies there before the phage, at fixed places on the plate?

*Method.* A plate with many colonies and no phage was the master. With velvet it was printed on several plates that were covered with phage [@lederberg1952].

*Control.* The prints were made from one master. If the phage makes cells resistant by chance, each print should have its few colonies at other places.

*Result.* The few resistant colonies stood at the same places on the prints. Then the Lederbergs went back to those places on the master, whose cells had never met the phage, and there they found resistant cells.

*Rules out.* The phage cannot have caused a change in cells that it never touched. It only showed which cells had it.

*Open.* The test works for a change that is there already. It cannot show how often such changes arise. We know the paper from its summary and later accounts, so we give no counts.
:::

So the plate with phage is a sieve. It holds back most cells and lets through those that already fit. This is [[natural-selection>]] seen in a dish, and Volume E1 builds on it.

## How much can mutation do?

Copying errors are rare, but microbes are many. In *E. coli* about one cell in a thousand gets a new mutation each time it divides [@lee2012].

::: estimate est:b1-09-mutants-in-a-spoon (New mutations in a millilitre)
*What is known.* A cloudy culture of *E. coli* has about $10^9$ cells in a millilitre [@milo2015]. About one division in a thousand brings a new mutation.

*Arithmetic.* To make $10^9$ cells from a few takes nearly $10^9$ divisions. These bring about $10^9/10^3 = 10^6$ new mutations.

*Compare.* The genome has 4.6 million letters, and each can change into three others, which makes 14 million different single changes. In \qty{14}{ml} of culture there have been about as many mutations as there are possible single changes.
:::

A small flask thus holds nearly any change of one letter. That is why resistance that needs one changed letter can turn up within days. But think again of the bacterium in the gut that cuts porphyran. Its new enzyme has several hundred amino acids in a certain order. No single change of a letter writes such a gene, and no sieve finds it if it is not there. The gene was ready made, in another cell. The next three sections are about how it can move.

::: check chk:b1-09-which-is-sampling
A student repeats the experiment and gets these counts (made-up numbers): 12, 9, 15, 11, 13, 10. They come either from six cultures or from six samples of one culture. Which do you think, and why?
:::

::: check chk:b1-09-late-and-early
Two cultures end with the same number of cells. In one a resistant mutant arose three doublings before the end, in the other seven. How many resistant cells has each at the end, if all of them live and divide?
:::
