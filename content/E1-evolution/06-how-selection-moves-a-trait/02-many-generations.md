---
title: Many generations
---

The red flour beetle *Tribolium castaneum* lives its whole life in flour, so a jar on a shelf holds a complete population. Peter Dawson used such beetles in 1970 to follow an allele that kills [@dawson1970]. A beetle with two copies of it dies before it breeds. A beetle with one copy lives and breeds like any other. The allele is a recessive lethal.

Dawson began with beetles that all had one copy. So the share of the lethal allele at the start was one half, as high as it can be among living adults. What do you expect: a quick end, or a slow one?

## Fast at first, then slow

Call the normal allele $A$ and the lethal allele $a$. The fitness values are $w_{11} = w_{12} = 1$ and $w_{22} = 0$. Follow the copies by hand once more, with 400 newborn beetles and $q = 1/2$.

| Step | $AA$ | $Aa$ | $aa$ | Share of $a$ |
| --- | --- | --- | --- | --- |
| newborn, generation 1 | 100 | 200 | 100 | 1/2 |
| adults, generation 1 | 100 | 200 | 0 | 200 of 600, or 1/3 |

The share fell from 1/2 to 1/3. Do the same with 1/3 and you get 1/4, and then 1/5. There is a pattern: write the share as one over a number, and that number grows by 1 in each generation. The formula of the last section gives it for any share. With these fitness values the new share is $q/(1 + q)$, and after $t$ generations it is
$$ q_t = \frac{q_0}{1 + t\,q_0}, $$ {#eq:e1-06-lethal-share}
where $q_0$ is the share at the start. A small 0 below a letter means "at the start", and a small $t$ means "after $t$ generations".

::: example ex:e1-06-one-in-hundred (How long until one copy in a hundred?)
A recessive lethal allele starts at $q_0 = 0.5$. After $t = 98$ generations its share is
$$ q_t = \frac{q_0}{1 + t\,q_0} = 0.01. $$
So one copy in a hundred is left after 98 generations. The first ten generations took the share from 1/2 to 1/12. To go from one in a hundred to one in a thousand takes 900 generations more, because the number below the line grows by only 1 each time.
:::

That settles the first question of your prediction: about 100 generations, although the allele kills each beetle that has two copies.

@fig:e1-06-many-generations draws the rule as a curve, together with counts from living beetles.

::: evidence ev:e1-06-beetles (Does a lethal allele follow the rule?)
*Question.* Does the share of a recessive lethal allele fall in living beetles as the formula says, fast at first and then ever more slowly?

*Method.* Dawson set up two populations of *Tribolium castaneum* from beetles with one lethal copy each, and followed the alleles for 12 generations [@dawson1970].

*Control.* The second population is the check on the first: same start, same food, other beetles. The rule itself was fixed in advance and has no number to adjust, so it could fail.

*Result.* The share of the normal allele rose from 0.50 to 0.65 and 0.70 in the first generation, where the rule gives 0.67. After 12 generations it was 0.92 and 0.93, and the rule gives 0.93 [@tobler2022].

*Rules out.* It rules out a steady loss by the same amount in each generation, which would have ended the allele after three generations. It also rules out harm in beetles with one copy that is large enough to see here, because then the allele would have gone faster.

*Open.* The points scatter around the curve, and two populations are few. Chapter 7 explains why small populations scatter.
:::

::: figure fig:e1-06-many-generations {fig=e1-06-many-generations width=1 alt="Two graphs. Graph a: share of the lethal allele against generation 0 to 12. A smooth curve falls from 0.5 to about 0.07 and flattens; two sets of points, filled and hollow, lie near it. Graph b: share of a helpful allele against generation 0 to 1,200, from a start at 0.01 with a fitness gain of one tenth. The dominant allele rises within the first hundred generations and then creeps towards 1. The recessive allele stays near 0 for about nine hundred generations and then rises steeply."}
Two ways in which the shape of a curve depends on the heterozygote. (a) Dawson's beetles [@dawson1970; @tobler2022]. The curve is the rule, and the filled and hollow points are the two populations. (b) A helpful allele that raises fitness by one tenth and starts at one copy in a hundred, calculated from the formula of @prop:e1-06-allele-change.
:::

## Hidden in the heterozygote

Why does the end take so long? Selection acts on beetles, not on alleles. At a share of $q = 0.01$, only one beetle in 10,000 has two lethal copies, because $0.01 \times 0.01 = 0.0001$. But about 200 in 10,000 have one copy. They live as well as any other, and the allele travels on in them. Of all lethal copies, 99 in 100 sit in such carriers, out of the reach of selection.

The same reasoning works for a helpful allele, and the right graph of @fig:e1-06-many-generations shows both cases. Suppose a new allele $A$ raises fitness by one tenth and starts at one copy in a hundred.

- If $A$ is dominant, one copy is enough for the gain. The allele passes one half after 59 generations. Then it slows down, because the last copies of the poorer allele hide in heterozygotes.
- If $A$ is recessive, only mice or beetles with two copies gain, and at first they are 1 in 10,000. The allele needs 1,031 generations to pass one half, and then it goes to the end quickly.

So "how fast does selection work?" has no single answer. It depends on the size of the gain, on the share at that moment, and on the heterozygote.

## Try it with beans

::: lab lab:e1-06-beans-in-a-cup (A lethal allele in a cup of beans) {kind=home kit=kitchen hazard=1 minutes=75 days=1 replicates=3 people=none organisms="phaseolus-vulgaris" control="a second cup with the same start, from which no pair is taken out"}
*Question.* Does a recessive lethal allele fall from 1/2 to 1/3, 1/4 and 1/5, and how much does chance push it off that line?

*Your prediction.* Write down the share that you expect after each of three generations in the cup with selection, and in the cup without it.

::: safety
Dried beans are not food until they are cooked. Do not eat or taste a raw bean, because some kinds can make you ill. Keep them away from small children, who may put them in the mouth, nose or ear. Pick up beans that fall, because they roll underfoot. Wash your hands at the end.
:::

*You need.* Kit 0, the kitchen: about 100 dark and 100 pale dried beans of the same size, two cups that you cannot see through, paper and a pen.

*Steps.*

1. Put 50 dark and 50 pale beans in each cup. Dark is the normal allele, and pale is the lethal one. Mark one cup "selection" and the other "control".
2. Shake the selection cup. Without looking, draw two beans. This pair is one newborn beetle. Write dark-dark, dark-pale or pale-pale, and put both beans back.
3. Repeat until you have 20 newborn beetles.
4. Cross out all pale-pale pairs. They died. Among the rest, count the pale copies and divide by all copies. This is the new share.
5. Change the beans in the cup so that the cup again holds 100 beans with the new share of pale ones, to the nearest bean.
6. Do steps 2 to 5 with the control cup, but cross out nothing.
7. Go on for three generations. Then begin again from step 1 until you have three complete runs of each cup.

| Generation | Selection, runs 1 to 3 | Rule | Control, runs 1 to 3 | Rule |
| --- | --- | --- | --- | --- |
| 0 | 0.50 | 0.50 | 0.50 | 0.50 |
| 1 | | 0.33 | | 0.50 |
| 2 | | 0.25 | | 0.50 |
| 3 | | 0.20 | | 0.50 |

*From counts to an answer.* Take the mean of the three runs for each generation and draw it with the rule. The control shows how far chance moves a share when nothing selects. A gap between the cups that is much larger than the wandering of the control is the effect of selection.

*What could be wrong.* If the pale beans are smaller, your fingers may tell them apart. If you do not put the pair back, the cup changes while you draw. With 20 pairs, chance moves a share by several hundredths, so one run can miss the rule by that much.

*Cleaning.* Put the beans back in their bags for cooking, and wash your hands.

*Next.* Cross out dark-dark pairs as well as pale-pale pairs. Which share does the cup move to? The next section tells you what to expect.
:::

::: check chk:e1-06-lethal-from-tenth
A recessive lethal allele has the share 1/10 among the adults. What is its share after one generation, after five, and after ten?
:::

::: check chk:e1-06-dominant-lethal
A dominant allele kills all its carriers before they breed. How many generations of selection remove it? Why is the answer so different from the beetles?
:::
