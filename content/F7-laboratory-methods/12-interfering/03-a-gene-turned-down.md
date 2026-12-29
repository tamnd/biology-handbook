---
title: A gene turned down
---

Look at a blot with six lanes. The three lanes on the left have strong bands of a protein, and the three on the right have weak ones. Weak, and not empty. Nobody touched the gene. It stands in the chromosome as before, and the cell copies it into messenger RNA as before. What has changed is the fate of the messenger.

*What is measured?* The protein that is left. *What is assumed?* That it is small enough to be missed, and that only this one messenger was hit.

::: definition def:f7-12-gene-knockdown (Gene knockdown) {lean="none: a term of genetics"}
A **gene knockdown** lowers the amount of the product of a gene and leaves the gene itself as it was. It is mostly partial, and it ends when the treatment ends.
:::

## The cell cuts up the messenger

Many plants and animals have a defence against foreign RNA. If RNA with two strands turns up, the cell chops it into short pieces of some twenty letters. It uses one strand of each piece as a search word, and it destroys messengers in which this word fits. The defence is called RNA interference. A person can use it by giving the cell a short RNA with a word from the chosen gene. Volume G2 tells how it works.

In 1998 Andrew Fire, Craig Mello and co-workers injected RNA into the roundworm *Caenorhabditis elegans*. RNA with two strands turned a gene down much better than either strand by itself, and a few molecules for each cell were enough [@fire1998].

Not every cell has this defence. Baker's yeast has lost it, and some of its relatives have kept it. With two genes of such a relative, baker's yeast has the defence again [@drinnenberg2009]. So you cannot turn X down in this way in our running case. There are other ways, such as a switch in front of the gene that stands at low. The questions to ask are the same.

## Measure what is left

::: example ex:f7-12-what-is-left (How much is left?)
This is an example with made-up numbers. Three cultures of worm cells got a small RNA against protein Y, and three got a small RNA that fits no gene of the worm. The numbers are bands of Y divided by the loading control. The mean of the three controls stands for 100.

| Small RNA | Culture 1 | Culture 2 | Culture 3 | Mean |
| --- | --- | --- | --- | --- |
| fits nothing | 104 | 91 | 105 | 100 |
| fits Y | 20 | 27 | 19 | 22 |

So 22 percent is left, and the amount fell by $100 - 22 = 78$ percent. Papers use both sentences, so read twice which of the two is meant.
:::

The control here is a small RNA that fits nothing, and not the untreated cell. The treatment itself disturbs a cell: something is brought in, and the machine for RNA interference gets work. The RNA that fits nothing shares all this and lacks only the target.

## Is 22 percent little?

That hangs on the protein. A cell makes plenty of some. A house with ten candles is still bright enough for a meal with two. Others are scarce, and half of them are too few.

@fig:f7-12-turned-down shows both in a small model. Let the share of the work that gets done be
$$ f = \frac{a (1 + K)}{a + K} $$
where $a$ is the amount that is left, from 0 to 1, and $K$ says how much is needed. With the full amount, $a = 1$ and $f = 1$. If $K$ is small, the cell has plenty.

::: figure fig:f7-12-turned-down {fig=f7-12-turned-down width=1 alt="Panel a: two groups of three dots, about 100 with an RNA that fits nothing and about 22 with an RNA that fits Y. Panel b: work done against amount left. The curve of a protein in plenty rises steeply and is at 0.86 when 0.22 is left. The curve of a scarce protein is almost straight and is at 0.30 there."}
(a) What is left of protein Y after a knockdown, in the example with made-up numbers. (b) What this means for two model proteins. The dashed line stands at 0.22.
:::

::: example ex:f7-12-plenty-or-scarce (The same rest, two cells)
Take $a = 0.22$. For a protein that the cell has in plenty, let $K = 0.05$. Then
$$ f = \frac{0.22 \times 1.05}{0.22 + 0.05} \approx 0.86 $$
Most of the work is still done, and you may see no change at all. For a scarce protein let $K = 2$. Then
$$ f = \frac{0.22 \times 3}{0.22 + 2} \approx 0.30 $$
and less than a third of the work is done.

The two proteins and the values of $K$ are made up. The knockdown is equally good in both.
:::

That answers the second question of Predict. "Nothing changed" can mean that the protein is not needed. It can also mean that 22 percent is enough. Hsp104 is an example of this. After a mild warming, yeast gets along with a low amount of it [@lindquist1996]. A knockdown could easily have missed its job.

## The old protein is still there

There is one more trap, and it has to do with time. A small RNA destroys the messenger. The protein that was made yesterday is still there.

::: example ex:f7-12-old-protein (Waiting for the old protein to go)
Suppose, as a made-up case, that from this hour on the cells make no new Y. Y is stable, so it gets less only because the cells grow and share it out. Each division halves the amount in a cell. After three divisions the part $0.5^3 = 0.125$ is left, and after five $0.5^5 = 0.03125$. If the cells divide once a day and somebody looks on the first day, half of the protein is still at work.
:::

So it is not enough to measure the messenger, although it is easier. Measure the protein, and on the day on which you judge the cells.

## Why do it at all?

If a knockout is complete and a knockdown leaves a rest, why would anybody choose the second? There are three good reasons. First, a cell without a needed gene is dead, and you cannot study a dead strain. With the gene turned down, the cell may live and show what it lacks. Secondly, a knockdown is quick, and it has an end. Thirdly, drugs often leave a rest as well, and then a partial loss is the right experiment.

::: check chk:f7-12-messenger-only
A made-up paper shows that the messenger of Y fell to 15 percent on day 1. The cells were judged on day 1, too, and looked normal. The authors write that Y is not needed. What is missing?
:::

::: check chk:f7-12-untreated-lane
In another study, cells with a small RNA against Y are compared with cells that got nothing. They grow at half the speed. Which control would you ask for, and what do you conclude if those cells also grow at half the speed?
:::
