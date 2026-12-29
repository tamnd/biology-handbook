---
title: The price of sons
---

Lake Alexandrina lies between bare hills on the South Island of New Zealand. In its shallow water lives a brown snail a few millimetres long. Some of its females mate and have daughters and sons. Others, on the same stones, bear only daughters and need no male. Suppose that both kinds of mother have the same number of young. Which kind will fill the lake?

Count it with small numbers. @fig:e1-10-cost-of-males starts with one mother of each kind and gives each mother two young that live to breed.

::: figure fig:e1-10-cost-of-males {fig=e1-10-cost-of-males width=0.95 alt="Two panels side by side, each with four rows for generations 0 to 3. Panel a, the clone: one filled dot, then two, then four, then eight, each dot joined by lines to two dots below it. Panel b, with sex: in each row one filled dot and one open square; the dot is joined by lines to the dot and the square below it, and a square has no lines to a row below. At the right of each row stands the number of females: 1, 2, 4, 8 in panel a, and 1, 1, 1, 1 in panel b."}
Each mother has two young. Dots are females and squares are males. (a) In the clone both young are daughters, so the number of females doubles. (b) With sex one young is a daughter and the other a son. The son helps to make the young of the next row, but he bears none, so the number of females stays the same.
:::

In the clone each mother is replaced by two mothers. In the sexual line each mother is replaced by one mother and one male. The male is needed, because without him the eggs of his partner do not grow. But he adds no eggs of his own. The number of eggs in the next generation depends on the number of females, and half of the sexual young are not females.

This loss has a name. It is one part of the [[cost-of-sex]], and often people mean this part when they use the word.

::: definition def:e1-10-cost-of-sex (Cost of sex) {lean="none: a definition of life science with no formal content"}
The **cost of sex** is the loss in the number of offspring, or of copies of its genes, that a sexual female has compared with a female of the same kind that breeds without sex. The part that comes from making sons is called the cost of males.
:::

## The count, step by step

Now do the count with letters, so that it holds for any numbers. Let each mother have $n$ young that live to breed, whichever kind she is. In generation 0 there are $a$ clone females and $s$ sexual females. We follow the ratio $r$ of clone females to sexual females, because Chapter 5 showed that a ratio is the easiest thing to follow. Fill in one generation.

| | Clone | Sexual population |
| --- | --- | --- |
| Females now | $a$ | $s$ |
| Young that live to breed | $n\,a$ | $n\,s$ |
| Sons among them | 0 | $\frac{1}{2} n s$ |
| Daughters among them | $n\,a$ | $\frac{1}{2} n s$ |
| Females in the next generation | $n\,a$ | $\frac{1}{2} n s$ |

Divide the last entry of the clone by the last entry of the sexual population. The number $n$ is on both sides and drops out, and so the ratio has become twice as large.

::: proposition prop:e1-10-cost-of-sex (A clone of females doubles its share against sexual females)
A clone of females that makes only daughters lives beside a sexual population. Suppose that each mother, clonal or sexual, has the same number of young, that one half of the sexual young are sons, that all the young survive equally well, and that males give no care. Then the ratio of clone females to sexual females doubles in each generation. If the ratio is $r_0$ at the start, it is after $t$ generations
$$ r_t = r_0\, 2^t. $$

::: proof
Let $a$ and $s$ be the numbers of clone and sexual females in one generation, with $s > 0$, and let $n > 0$ be the number of young of each mother that live to breed. By the assumptions $n$ is the same for both kinds. The clone has $n a$ young, and all are daughters. The sexual females have $n s$ young, and one half of them, $\frac{1}{2} n s$, are daughters. The males have no young of their own beside those already counted, and they do not change $n$. So the ratio in the next generation is
$$ \frac{n a}{\frac{1}{2} n s} = 2\, \frac{a}{s}. $$
The ratio is multiplied by 2 in one generation. After $t$ generations it has been multiplied by 2 a total of $t$ times, which gives $r_t = r_0\, 2^t$.
:::
:::

::: lean prop:e1-10-cost-of-sex
:::

In the words of Chapter 5, the clone has a relative fitness of 2 when we count daughters. An advantage of 5 percent took over a flask in the time of a few hundred generations. This is an advantage of 100 percent.

::: example ex:e1-10-one-in-half-a-million (One female among half a million)
Among 500,000 sexual females one is born that makes only daughters. The ratio at the start is $r_0 = 1/500\,000$. The two kinds are equal when $r_t = 1$, so $2^t = 500\,000$. Doubling 1 again and again gives 1,024 after 10 steps and 524,288 after 19 steps. So after about 19 generations there are as many clone females as sexual ones.

What happens next? After 5 more generations the ratio is about $2^5 = 32$, and 97 females of each 100 belong to the clone. At 10 generations after the equal point it is about 1,000. The clone is invisible for a long time, and then it is suddenly everywhere. That is the answer to the first question of your prediction at the start of the chapter.
:::

Panel (a) of @fig:e1-10-race draws this example. The curve is not a prophecy. It is what must happen if the assumptions hold, and so it is useful in a second way. In nature sexual snails have not disappeared. So at least one of the assumptions fails there, and we have to find out which. The British biologist John Maynard Smith made this argument well known in the 1970s [@maynardsmith1971]. He used the count as a question, not as an answer.

::: figure fig:e1-10-race {fig=e1-10-race width=1 alt="Two graphs side by side. Panel a, the count: the share of clone females from 0 to 1 against the generation from 0 to 30; the curve lies on the bottom until about generation 14, crosses one half near generation 19 and is near 1 by generation 25. Panel b, the test: three bars for the share of clone snails; the first bar, parents, 29 percent; the second bar, expected with a cost of 2, 45 percent; the third bar, counted in the young, 46 percent, in the accent colour, with a line for the interval from 43 to 50 percent."}
(a) The share of clone females in @ex:e1-10-one-in-half-a-million, computed from @prop:e1-10-cost-of-sex. For 14 generations there is almost nothing to see. (b) The test in outdoor tanks with mud snails [@gibson2017]. The share of clone snails before and after one generation, beside the share that a cost of 2 predicts. The last bar is the first one times the measured rise of 1.60, and the line shows the interval of that rise.
:::

## Is the cost real?

A count on paper is not yet a fact about snails. Perhaps clone mothers have fewer young, or their young die more often. Then the cost would be smaller than 2, or there would be none. For more than forty years the "twofold cost" stood in the textbooks, and few people had measured it in animals that live side by side.

::: evidence ev:e1-10-tanks (Do clone snails gain as fast as the count says?)
*Question.* Do snails without sex gain on snails with sex when both live together out of doors, and does the gain fit a cost of 2?

*Method.* Amanda Gibson, Lynda Delph and Curtis Lively took young mud snails from Lake Alexandrina. In each year from 2012 to 2015 they filled six outdoor tanks with lake water and put 800 snails into each. They let the snails grow and breed for one generation. A count of the sets of chromosomes tells the kinds apart, because sexual snails have two sets and clones in this lake have three or more [@gibson2017].

*Control.* The comparison is inside each tank: both kinds had the same water, food and neighbours. Infected snails were left out, so parasites could not decide the outcome. The authors also compared the counts with three calculations: no cost, a cost of exactly 2, and a cost that the data choose.

*Result.* About 29 of each 100 snails of the parent generation were clones, with the males counted among the 100. In the young the share was 1.60 times as large, with an interval from 1.48 to 1.73, and it rose in all four years. The cost that fits best is 2.14, with an interval from 1.81 to 2.55. The calculation with no cost failed, and the one with a cost of 2 did best [@gibson2017].

*Rules out.* It rules out that clone snails pay for the missing males with fewer or weaker young, at least under these conditions. So the assumptions of @prop:e1-10-cost-of-sex hold well in the tanks.

*Open.* The tanks had no infected snails, no ducks and only one generation. The calculation takes one half of the sexual young as sons, and nobody counted that at birth. Other species can differ: in a review of the subject the cost of sex is large in some, and small or absent in others [@meirmans2012].
:::

::: example ex:e1-10-check-the-tanks (Check the numbers of the tanks)
Use the ratio. A share of 0.29 is a ratio of $0.29/0.71 = 0.408$. With a cost of 2.14 the ratio of the young is $0.408 \times 2.14 = 0.874$. Turn it back into a share: $0.874/1.874 = 0.466$. Compare it with the share of the parents: $0.466/0.29 = 1.6$. So the two numbers of the paper, 2.14 and 1.60, say the same thing in two ways.

Why is the share not doubled when the ratio is? Because shares cannot pass 1. A rare clone doubles its share, or nearly. A clone that already has 90 of each 100 places cannot.
:::

## More things to pay for

Sons are the largest item, but the bill has other lines. A sexual animal has to find a mate. In a thin population that takes time, and some females find none. A dandelion that needs pollen can stay without seed when no insect flies. Mating can pass on diseases, and an animal that sings or shows its colours is easy to find for a hunter as well (Chapter 9). And sex takes apart what worked: a female that lives to breed has a set of genes that has passed a test, and she mixes it with another set. The next section weighs that part.

You may meet a second way to count: a mother without sex passes on all of her genes, and a mother with sex only half. This is mostly the same loss seen from the side of the genes. Do not add the two and speak of a cost of four.

The assumption about care deserves a second look. In many birds and some fishes the male feeds or guards the young. If two parents can raise twice as many young as one, then a sexual mother has $2n$ young and a mother without a mate has $n$, and the cost of males is gone. So the puzzle is sharpest in the many animals whose males give sperm and nothing else, as in the snail.

::: check chk:e1-10-which-assumption
For each case say which assumption of @prop:e1-10-cost-of-sex fails, and whether the clone gains faster or more slowly.

1. Three quarters of the sexual young are daughters.
2. Half of the eggs of the clone do not hatch.
3. The father brings food, and the pair raises twice as many young.
:::

::: check chk:e1-10-double-or-not
A clone has 1 percent of the females in a pond, and later another clone has 80 percent in another pond. Both have the advantage of the proposition. What are the two shares one generation later? Why does only one of them nearly double?
:::
