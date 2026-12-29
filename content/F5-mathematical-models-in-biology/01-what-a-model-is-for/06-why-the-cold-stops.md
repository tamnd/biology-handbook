---
title: Why the cold stops
---

Day 20 on the ship. One stoker is still coughing at breakfast, and 16 people at the tables have never had the cold. The stoker coughs, and nothing comes of it. On the first day the same cough would have found somebody. What has changed? Of ten people whom the stoker meets, two could still catch it, and the other eight are over it.

## Count from the side of one ill person

Ask two questions about one ill person on one day. How many others does this person infect? And how much of the illness is over by tonight? The model answers both. The first number is $\beta S/N$. The second is $\gamma$, for a share of 0.4 of the ill recover each day. @fig:f5-01-why-it-stops compares the two on three days.

::: figure fig:f5-01-why-it-stops {fig=f5-01-why-it-stops width=1 alt="Three panels, each with one coughing person in a ring of ten people. Panel a, day 0: all ten are open circles, not yet ill; bars read new 0.76, well again 0.40. Panel b, day 7: five open, two filled, three crossed; bars 0.38 and 0.40. Panel c, day 20: two open, eight crossed; bars 0.13 and 0.40."}
One ill person and ten others whom this person meets, on three days. The bars compare what one ill person adds in a day with what recovery takes away. The rings are rounded to whole people.
:::

On the first day one ill person adds 0.76 new cases while 0.40 of the illness ends, so the number of ill people rises. Near day 7 the two numbers cross. After that each ill person is replaced by less than one, so the number of ill people shrinks. The cold does not need to run out of victims. It only needs victims to be rare enough.

::: proposition prop:f5-01-turning-point (When the number of ill people rises) {lean="none: two lines of algebra; Chapter 10, Epidemics, states the general result"}
In the ship model let $\beta$ and $N$ be above 0, and let some people be ill, so that $I$ is above 0. Then $I$ rises at that moment exactly when
$$ S > \frac{\gamma N}{\beta}, $$
it falls when $S$ is smaller than this number, and it stands still when the two are equal.
:::

::: proof
Take the middle equation of @eq:f5-01-ship-rates. Both of its terms contain $I$, so take $I$ out in front:
$$ \frac{\mathrm{d}I}{\mathrm{d}t} = \Bigl( \beta \, \frac{S}{N} - \gamma \Bigr) I. $$
Because $I$ is above 0, the sign of the product is the sign of the bracket. The bracket is above 0 exactly when $\beta S/N > \gamma$. Multiply both sides by $N$ and divide by $\beta$. Both are above 0, so the sign $>$ stays as it is. With $<$ or $=$ the same steps give the other two cases.
:::

::: example ex:f5-01-fifty (The number for the ship)
$$ \frac{\gamma N}{\beta} = \frac{\qty{0.4}{d^{-1}} \times 100}{\qty{0.8}{d^{-1}}} = 50. $$
The units cancel, and 50 people are left. In @fig:f5-01-ship-run the peak comes where $S$ passes 50, between day 6 with $S = 55.4$ and day 7 with $S = 47.0$.

*A limit to check.* Let the illness be short, so that $\gamma$ is larger than $\beta$. Then $\gamma N/\beta$ is larger than $N$, and $S$ can never be above it. A cold that is over before it can be passed on makes no outbreak.
:::

Look back at your first prediction. In the model nobody has a strong heart or a warm coat, and still 16 are spared. So such gifts are not *needed* to explain why some people stay healthy. Which 16 it is, the model does not say.

## Explain

This is the third use of a model. It *explains* when the result follows from parts that you can point at, and when you can say what happens if a part is changed. The line of the cricket has no such parts. The ship explains something and predicts almost nothing. You would lose a bet on "exactly 20 ill people on day 7". But the reason why it stops does not hang on the exact numbers.

::: compare cmp:f5-01-three-uses (Three things that you can ask of a model)
| | Describe | Predict | Explain |
| --- | --- | --- | --- |
| The question | How was it? | What will I see where I have not looked? | Why does it happen, and what if I change a part? |
| What it needs | few numbers, close to the data | a check on data that it has not seen | parts that stand for real things |
| It fails when | the data are read wrongly | the new data disagree | the parts work differently in nature |
:::

A model can do one of these and not the others. So a sentence such as "this is a good model" is not finished. Good for what? Joshua Epstein wrote a list of 16 reasons to build a model besides prediction. Explanation is the first of them, and the second is that a model can tell you *what to measure next* [@epstein2008].

## Enough is not proof

The model shows that the lack of new victims is *enough* to end an outbreak. It does not show that this *was* the reason on a given ship.

Suppose a friend says that the germ grew weaker. On day 0 each ill person infected 0.76 others, on day 7 only 0.38 and on day 20 only 0.13. Put these numbers into the arrow *catch*, and you get the same curve, to the last digit. No amount of staring at the curve can decide.

Kermack and McKendrick compared their model with the deaths from plague in Bombay in 1906, and the curve fitted so well that many textbooks printed it. More than 80 years later Nicolas Bacaër looked into the old reports. The plague had come to Bombay each year from 1897 to at least 1911, always at the same season. So the epidemic of 1906 ended because its season ended, Bacaër argued, and not because few people were left to infect [@bacaer2012].

How do you decide between two explanations? Find a place where they say different things. In the friend's story the cold is weak on day 20. In yours it is as strong as ever, and only the ship has changed. So look at the cold itself: is there as much of the germ in the nose of somebody who falls ill on day 20 as on day 1? Now the model has told you what to measure. Chapter 15, Criticism, is about such measurements.

::: check chk:f5-01-bigger-ship
Another ship has 1,000 people, and $\beta$ and $\gamma$ are the same. At which number $S$ does the number of ill people begin to fall? Is this a larger or a smaller *share* of the people on board?
:::
