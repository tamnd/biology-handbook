---
title: Seen only once
---

In 2008 ecologists set traps for the small life of the ground in Harvard Forest, in the north-east of the United States. In two plots the hemlock trees had been killed standing. In May they found 34 kinds of grown spiders there. Fourteen of the 34 kinds had come once only: one single spider each [@hf177].

Think of a party. You meet 34 guests in an hour. If you ran into each of them five times, you have met everybody. If you met half of them once, there are surely more people in the other rooms. Things that were seen once only tell about things that were not seen at all.

## A bag of beads

Make the question small. A friend has filled a bag with beads of many colours. You may not look in. You draw one bead, write down its colour and put it back, 30 times. How many colours are in the bag?

::: example ex:a1-16-bag-of-beads (Thirty beads)
Here is a case with made-up numbers. You saw 12 colours. Four of them came once, three came twice, and the others came more often.

*The rule.* Take the number of colours seen once, times itself. Divide by twice the number of colours seen twice.
$$ \frac{4 \times 4}{2 \times 3} = 2.7 $$

*The answer.* So about three colours were probably missed, and the bag holds about $12 + 3 = 15$ or more.

*Open the bag.* It holds 20. The rule was closer than the plain count, and it was still too low. That is its habit, as you will see.
:::

@fig:a1-16-beads shows the thirty draws.

::: figure fig:a1-16-beads {fig=a1-16-beads width=1 alt="Two panels. Panel a, the bag: a cloth bag with a few beads beside its opening. Panel b, 30 draws: 12 columns of beads, sorted by how often each colour came. One column has 6 beads, two columns have 4, two have 3, three have 2 and four have 1. A bracket under the three columns of two reads seen twice: 3, and a bracket under the four columns of one reads seen once: 4. On the right stand empty rings with the label not seen: at least about 3."}
(a) You draw from a bag without looking. (b) Thirty draws, sorted by sign; each sign stands for one colour. The columns with one bead tell how much is still hidden. Made-up numbers.
:::

Anne Chao published this rule in 1984 [@chao1984]. It needs no computer. Biologists use it for spiders, moths, words in a book, and bacteria in the gut [@chao2017].

## Why does it work?

Throw 100 balls at 100 boxes, so that each ball falls into any box with the same chance. Nobody aims. Afterwards about 37 boxes are empty, about 37 hold one ball, about 18 hold two, and the last few hold more. Now suppose that you may see only the boxes with balls. Put 37 and 18 into the rule: $37 \times 37 / (2 \times 18) = 38$. That is nearly the 37 empty boxes that you may not see.

::: model mod:a1-16-boxes (What the rule takes for granted) {lean="none: an estimator that is quoted from its source, not derived here"}
*Assumptions.*

1. Each kind is as likely to be caught as any other.
2. One catch does not change the next.
3. The bag stays the same while you draw: no kind comes in or goes out.
4. You can tell the kinds apart without a mistake.

*Result.* If all kinds are met $m$ times on average, the numbers of kinds seen never, once and twice stand as $1$ to $m$ to $m \times m / 2$. The square of the middle one, divided by twice the last one, gives the first one back.

*Where it fails.* Assumption 1 is false in nature: some kinds are common and others rare. Then more kinds stay hidden than the rule says. So its answer is a *lower limit*: "at least about so many".
:::

A number that is known to be too low is still of use. It says that the catch is not complete, and by how much at least.

## Try it on real spiders

A good test of such a rule needs a catch that went on. The spiders of Harvard Forest give one, for the team came back in July and in September. We counted the grown spiders of the two plots from the open table [@hf177]. We left out 985 young ones, because many young spiders cannot be named.

| Until the end of | Spiders | Kinds | Seen once | Seen twice | Missed, at least | Kinds in all, at least |
| --- | --- | --- | --- | --- | --- | --- |
| May | 297 | 34 | 14 | 5 | 20 | 54 |
| July | 415 | 38 | 15 | 6 | 19 | 57 |
| September | 617 | 47 | 17 | 5 | 29 | 76 |

::: evidence ev:a1-16-spiders-foretold (The rule foretold unseen spiders)
*Question.* Does the number of kinds that were seen once tell truly that kinds were missed?

*Method.* Take the catch of May from the open table [@hf177] by itself and work out the rule: $14 \times 14 / (2 \times 5) = 19.6$. It says that at least about 20 kinds were missed. Then look at the catches of July and September in the same plots.

*Control.* The later catches had no part in the reckoning. They can agree or disagree.

*Result.* By September 13 more kinds had turned up, so the 34 of May were in fact not all. The estimate did not fall as they came. It rose from 54 to 76.

*Rules out.* That the traps of May had caught nearly everything.

*Open.* Spiders grow up at different times. A kind that is an egg in May cannot be caught as a grown spider, so assumption 3 fails, and some of the new kinds are new in this sense only.
:::

This answers the second prediction. With 47 kinds and 17 of them seen once, you can say: at least 29 more, if you accept the assumptions. The commonest spider, *Ceratinella brunnea*, came 113 times, so the kinds are far from equal. The true number is likely to be higher still.

The same reckoning stands behind the insects of Costa Rica in the last section. One group of small wasps had 1,414 kinds in the traps, and 403 of them had come once only [@colwell2026].

::: lab lab:a1-16-beads-in-a-bag (How many colours did you miss?) {kind=home kit=kitchen hazard=1 minutes=60 days=1 replicates=3 people=none control="a second bag with the same colours, in equal numbers of beads"}
*Question.* How close does the rule come to a number that your friend knows?

*Your prediction.* In a bag of 20 colours, some common and some rare, will the rule come out too low, right or too high after 30 draws?

::: safety
Small beads can block the breath of a small child. Keep them away from children under three and from pets, and pick up all that fall. Buttons and beans carry the same risk.
:::

*You need.* Kit 0, the kitchen: two bags that you cannot see through, beads, buttons or slips of folded paper in 20 colours or with 20 different words, paper and a pen.

*Steps.*

1. Your friend fills bag A, the test: 5 colours with ten pieces each, 5 with four and 10 with one.
2. Your friend fills bag B, the control: 20 colours with four pieces each. You do not learn which bag is which.
3. Draw one piece from a bag without looking, write down its colour, and put it back. Shake. Do this 30 times.
4. Count the colours, those seen once and those seen twice. Work out the rule. If no colour came twice, draw on until one does.
5. Draw another 30 and work it out again with all 60.
6. Do steps 3 to 5 three times with each bag. Then let your friend tell you the truth.

*From counts to an answer.* For each run write three numbers: colours seen, the rule, and the true 20. Take the mean of the three runs. The gap between bag A and bag B shows what rare kinds do.

*What could be wrong.* Pieces of different size can be told by the fingers. With few colours seen twice, the rule jumps, since it divides by a small number. One run can miss by much.

*Next.* What happens if you take two nearly equal colours for one? Which assumption is broken, and which animals of this chapter does it remind you of?
:::

::: check chk:a1-16-all-seen-often
A birdwatcher has seen 60 kinds in a park, and each of them at least five times. What does the rule say? Is the park list complete for sure?
:::

::: check chk:a1-16-young-spiders
Suppose we had counted young spiders that cannot be named as kinds of their own. What would this do to the kinds seen once, and to the estimate?
:::

A trap catches what comes by. People see what they look for. The next section turns the question round and asks what a pile of records tells about us.
