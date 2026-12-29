---
title: Dying out by bad luck
---

In 1980 the whole species of the black robin, *Petroica traversi*, was five birds. They lived on the Chatham Islands, east of New Zealand, and only one pair among them bred [@massaro2013; @hautphenne2024]. People moved eggs into the nests of another bird, and in 1998 there were about 200 robins. All of them descend from that one pair. What if nobody had helped? A growing population can still die out by luck, when it is small.

## Births and deaths for each bird

Take the females only, because each new female needs a mother. In a short time $dt$ each female has a daughter with chance $b\,dt$ and dies with chance $d\,dt$. With $n$ females a step up has the rate $b\,n$ and a step down the rate $d\,n$. At $n = 0$ both are zero. Zero is a trap.

From 1989 on the robins of the island of Rangatira were left to themselves. Sophie Hautphenne and Brendan Patch fitted the model to the counts of females there [@hautphenne2024]. They found 0.28 births and 0.24 deaths for each female in one year. The errors are large, about 0.10 for each number. The mean grows by $b - d$, about 5 percent in a year.

@fig:f5-12-twenty-flocks shows what the model does with these rates. Each thin line is one flock, and the thick line is the mean.

::: figure fig:f5-12-twenty-flocks {fig=f5-12-twenty-flocks width=1 alt="Two graphs of the number of females over 26 years. Panel a, start with 3 females: of twenty thin stepped lines, eleven end at 0, each at a cross, and three end above 20. A thick curve, the mean, rises from 3 to 11. Panel b, start with 30 females: twenty thin lines spread out like a fan, and none reaches 0. The mean rises from 30 to 109. Dots for the counted females, from 30 in 1989 to 118 in 2015, lie among the lines."}
Twenty simulated flocks with the birth and death rates of the black robin. (a) From 3 females, eleven of the twenty die out within 26 years. (b) From 30 females, none does. The dots are the females counted on Rangatira from 1989 to 2015 [@hautphenne2024].
:::

In panel a the mean goes up, and still eleven flocks end at zero. A few flocks that had luck early hold the mean up. No bird in the lost flocks was weaker, because all had the same $b$ and the same $d$.

## The chance to die out

Let $q$ be the chance that the line of one female dies out some day. Wait for the first step in her life. As in the method of Gillespie, death comes first with the share $d/(b+d)$, and a daughter comes first with the share $b/(b+d)$. If she dies first, her line is gone. If a daughter comes first, there are two females, and *both* lines must die out. The two do not depend on each other, so the chance for that is $q \times q$:

$$ q = \frac{d}{b+d} + \frac{b}{b+d}\,q^2 . $$ {#eq:f5-12-line}

::: derivation der:f5-12-line (Solving for the chance of a line to end) {lean="none: school algebra with a choice between two roots, written out here"}
Multiply @eq:f5-12-line by $b + d$ and bring all terms to one side. This gives $b\,q^2 - (b + d)\,q + d = 0$, which splits into $(q - 1)(b\,q - d) = 0$. So $q = 1$ or $q = d/b$. A chance cannot be above 1. If $d$ is larger than $b$, only $q = 1$ is left: the line dies out for certain. If $b$ is larger than $d$, the smaller value $q = d/b$ is the right one, because the chance to be gone starts from 0 and grows until it meets the first value where it can rest.
:::

If $n_0$ females start the flock, all $n_0$ lines must end.

::: law law:f5-12-extinction (The chance to die out by luck) {evidence=lab:f5-12-coins-of-birth-and-death lean="none: derived in the text from the first step of one line"}
Each individual has the birth rate $b$ and the death rate $d$, the rates never change, and the individuals do not influence each other. If $b > d$, a population that starts with $n_0$ individuals dies out with the chance
$$ q^{n_0} = \left(\frac{d}{b}\right)^{n_0} . $$ {#eq:f5-12-extinction}
If $b \le d$, it dies out for certain.
:::

Test the case $b = d$. The formula gives 1. The mean stays level for ever, and each population still dies out in the end.

::: example ex:f5-12-robins (Robins from one female, from three and from thirty)
With four digits the fitted rates are 0.2845 births and 0.2350 deaths in one year [@hautphenne2024]. The chance for one line is $0.2350/0.2845 = 0.826$. For three females it is $0.826^3 = 0.56$, and for thirty it is $0.826^{30} = 0.003$.
:::

So the answer to your second prediction is more than a half. With one breeding female, a flock would be lost in about 83 of 100 cases. Twenty-five females bring the danger below 1 in 100. This is why the first few animals of a rescue count so much.

The birds of 1980 lived on another island than those who gave the rates, and people helped them. The formula says what luck would do with the rates of Rangatira, and no more.

## Look at islands

Jared Diamond and Lee Jones collected the breeding birds of the Channel Islands of California, island by island [@diamond1980; @jones1976]. A population there is one kind of bird on one island. @fig:f5-12-islands shows the formula beside the populations that had disappeared since the first surveys.

::: figure fig:f5-12-islands {fig=f5-12-islands width=1 alt="Panel a, the formula: the chance to die out falls from 0.83 for one female to 0.56 for three, 0.15 for ten and near 0 for thirty. Panel b, birds of the Channel Islands: the percentage of populations lost against the breeding pairs, on a scale of powers of ten. Eight dots: 45, 30, 8, 13, 0, 5, 0 and 0, from 1 to 3 pairs up to thousands of pairs."}
Small populations are lost more often. (a) The chance to die out with the rates of the black robin, from @eq:f5-12-extinction. (b) Bird populations of the Channel Islands that disappeared since the first surveys. The values were read from a graph and can be off by about one point of a hundred [@diamond1980].
:::

Nearly half of the populations with one to three pairs had disappeared, and none of those above 1,000 pairs. The direction is the one of the model. The size is no test of it, because we do not know $b$ and $d$ for each bird. A population can also be small because its place was getting worse. Then the bad place, and not luck, ends it.

## Two kinds of bad luck

In the model each bird has its own luck, and in a large flock the good and the bad cancel. A fire or a hard winter meets all birds in the same year, as the shared part of the noise met both colours. This kind does not cancel. The heath hen, a form of *Tympanuchus cupido*, lived at last on one island only, Martha's Vineyard. In 1916 an observer saw about 800 there. In May of that year a fire ran over the breeding grounds, and fewer than 100 birds were thought to be left. The last bird was seen in 1932 [@kamm2015]. For 800 birds @eq:f5-12-extinction gives a danger near zero. It was asked about the wrong luck.

::: check chk:f5-12-equal-rates
In a population births and deaths are equally likely, and a manager says, "The number is stable, so there is no danger." What do you answer for 5 animals, and what for 5,000?
:::

::: check chk:f5-12-two-islands
You can put 10 females on one island or 5 on each of two islands. By @eq:f5-12-extinction, which plan has the smaller chance that all are lost? Which kind of bad luck does the formula leave out, and what does it change?
:::
