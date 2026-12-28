---
title: Exercises
---

Ask first: what was marked, what was the second catch, and what was taken for granted?

::: exercise exr:l5-13-name-the-leak {level=1 kind=context}
Which of the four assumptions of @mod:l5-13-closed-jar is broken, if any?

1. "Two of the paint dots had come off in the rain."
2. "The marked mice had learned that the trap holds oats."
3. "Between the catches a flood opened the pond to the river."
4. "Large crabs came into the net far more often than small ones."
5. "The second catch was larger than the first."
:::

::: exercise exr:l5-13-high-or-low {level=1 kind=context}
Too high, too low or right for the day of the first catch?

1. A third of all beetles die between the catches, marked and unmarked alike.
2. The marked beetles are weak and most of them die, while the others live.
3. Many young beetles hatch between the catches.
4. The second catch is made in the one corner where the marked beetles were let go.
:::

::: exercise exr:l5-13-chapman-by-hand {level=1 kind=computation}
A class marks 60 snails in a garden. Two days later it finds 45 snails, and 9 of them carry a mark. Made-up numbers.

1. Work out the estimate with the simple rule and with the rule of Chapman.
2. Work out the standard error $S$ and the rough range.
:::

::: exercise exr:l5-13-read-the-bars {level=1 kind=data}
Use @fig:l5-13-handfuls. The jar has 200 beads, 50 of them red, and a handful has 50.

1. Which number of red beads is the commonest, and in about how many of 100 handfuls does it come?
2. Which estimate belongs to 9 red beads? Is it too high or too low?
3. In about how many of 100 handfuls does the estimate lie outside 150 to 250?
:::

::: exercise exr:l5-13-seven-back {level=1 kind=estimation}
You think that a pond has about 500 fish. A person with a permit has marked 50 of them.

1. How large must the second catch be, so that you expect ten marked fish in it?
2. In truth the pond has 1,500 fish. How many marked fish do you now expect in the catch of part 1?
:::

::: exercise exr:l5-13-cup-of-six {level=2 kind=derivation}
A cup has six beans, three of them marked. A hand takes three.

1. How many hands are there in all? How many have 0, 1, 2 and 3 marked beans?
2. Work out the Chapman estimate for each of the four cases.
3. Work out the mean over all hands.
:::

::: exercise exr:l5-13-nothing-marked {level=2 kind=data}
You mark 30 beads, take 30, and none of them is red. Every jar with 275 beads or more gives such a handful at least 2.5 times in 100.

1. What does the simple rule say, and what does the rule of Chapman say?
2. What is the honest answer? What do you do next?
:::

::: exercise exr:l5-13-two-marks {level=2 kind=computation}
A textbook tells of 500 beetles that each got two marks, A and B [@krebs2021]. Among the beetles that came back, 127 had both marks, 23 had only mark A and 6 had only mark B.

1. Which share of the beetles that still have mark B has lost A?
2. Which share of the beetles that still have mark A has lost B?
3. If each beetle had got only mark B, how far off would an estimate be, and in which direction?
:::

::: exercise exr:l5-13-two-pairs {level=2 kind=data}
Here are two of the 28 pairs of walkers of @ev:l5-13-stakes [@mrds2025]. The true number of stakes is 150.

| Pair | First saw | Second saw | Both saw |
| --- | --- | --- | --- |
| 1 and 8 | 81 | 84 | 63 |
| 4 and 7 | 51 | 54 | 36 |

1. Work out the Chapman estimate for each pair.
2. How many stakes did each pair see together, on one list or on both?
3. What does each estimate add, and what does it still lack?
:::

::: exercise exr:l5-13-divide-first {level=2 kind=computation}
A pond with made-up numbers has 100 fish near the bank and 100 among the roots. The first netting catches 30 near the bank and 10 among the roots, and all get a mark. The second again catches 30 and 10. As expected, 9 of the 30 and 1 of the 10 are marked.

1. Put all fish together and use the simple rule.
2. Use the simple rule for the bank and for the roots apart, and add the two results.
3. Explain the difference in two sentences.
:::

::: exercise exr:l5-13-your-own-count {level=3 kind=context}
Design a count without catching or touching any animal: geckos in a city lane, egrets behind the ploughs of a village, or snails on a garden wall. Say what you count, how you find the share that you miss, which assumption worries you most and to which side it pushes. Add the safety line.
:::

::: exercise exr:l5-13-the-missing-part {level=3 kind=derivation}
Go back to Step 5 of the proof of @prop:l5-13-chapman-unbiased, and let $M + C$ be smaller than $N$.

1. How many larger hands of $C + 1$ beads have no red bead?
2. Show that the mean of the Chapman estimate falls short of $N$ by $(C+1)\binom{N-M}{C+1}$ divided by $\binom{N}{C}$.
3. Test this with 5 beans, 2 marked and a hand of 2, and with 10 beans, 3 marked and a hand of 3.
:::

::: exercise exr:l5-13-deaths-and-births {level=3 kind=computation}
A pond has $N$ fish, and $M$ of them are marked. Between the catches a share of all fish dies, marked and unmarked alike. Then new fish arrive. Use expected shares and the simple rule.

1. Take 200 fish, 40 marked. A quarter dies, and 50 arrive. What is the estimate?
2. Do the same with half of all fish dying and 50 arriving.
3. Show that the deaths drop out of the estimate, and that the push comes only from the newcomers compared with the survivors.
:::

::: exercise exr:l5-13-the-news {level=3 kind=context}
A made-up piece of news says: "The lake holds exactly 12,467 carp. Scientists marked 400 carp at the landing place in May. In October they netted 374 carp at the same place, and 12 of them had a mark. The stock has grown by 39 percent, for an estimate of 2019 gave 9,000."

1. Check the number 12,467 and work out the estimate of Chapman with its rough range.
2. Find four things in the text that you do not accept. Give the direction of the push for two of them.
:::

::: exercise exr:l5-13-split-the-work {level=3 kind=estimation}
A team can handle 800 fish in all, in the first and the second catch together. The lake has about 4,000.

1. How many recaptures do you expect with 400 and 400? With 200 and 600? With 100 and 700?
2. Which split is best, and why?
3. The typical miss, as a share of the truth, is about 1 divided by the square root of the recaptures. What happens to it when the team may handle twice as many fish?
:::
