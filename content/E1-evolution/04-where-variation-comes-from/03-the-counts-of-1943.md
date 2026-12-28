---
title: The counts of 1943
---

In 1943 Luria was at Indiana University and Delbrück at Vanderbilt University, in Tennessee. Luria did the experiments, and Delbrück, who had been trained in physics, worked out the theory. Their paper prints the counts of every plate, so you can work with the same numbers that they had. Read the experiment slowly. It is a pattern for how a question about causes turns into a question about counts.

::: evidence ev:e1-04-fluctuation (Does the phage cause the resistance?)
*Question.* Do bacteria become resistant to a phage because they meet it, or are resistant cells present before they meet it?

*Method.* Luria and Delbrück started many separate cultures of one strain of *Escherichia coli*, each from a few cells, so few that a resistant cell among them was improbable. The cultures grew to full density with no phage present. Then cells of each culture were spread on a plate covered with phage, and the resistant colonies were counted [@luria1943].

*Control.* In parallel, they took ten samples from *one* culture and spread each on its own plate in the same way. These plates share one history. Their spread shows how much the counting and the spreading add by themselves.

*Result.* Ten samples of one culture gave 14, 15, 13, 21, 15, 14, 26, 16, 20 and 13, with a mean of 16.7 and a variance-to-mean ratio of 1.1. Twenty separate cultures gave the counts of @fig:e1-04-opening-plate: eleven zeros, six counts from 1 to 6, and 35, 64 and 107. Their mean is 11.35 and their ratio is 66. In all ten of their experiments with separate cultures the ratio was above 3, and in most it was above 20.

*Rules out.* The result rules out that resistance arises only on contact, with the same small chance in each cell. That account predicts a ratio near 1 for separate cultures too. The large families fit cells that mutated during growth and passed the change on before any phage was near.

*Open.* The experiment shows this for one strain and one kind of resistance, and the authors wrote that it remained to be seen how general the result was. The counts also leave room for a mixture, with most mutations during growth and a few on contact [@holmes2017].
:::

@fig:e1-04-real-counts puts the control and the cultures on one scale. Cover the right chart with your hand, and the left one looks like any set of repeated counts. Take the hand away, and you see what a history does to a crowd of cells.

::: figure fig:e1-04-real-counts {fig=e1-04-real-counts width=1 alt="Two bar charts side by side with the same upright scale, from 0 to 120 resistant colonies. The left chart, samples of one culture, has ten bars of similar height, between 13 and 26, with a dashed line at the mean of 16.7. The right chart, separate cultures, has twenty places. Eleven are empty, six have bars of 1 to 6, and three bars in the accent colour stand at 35, 64 and 107, with a dashed line at the mean of 11.35."}
Real counts of 1943. Left, ten samples of one culture. Right, twenty separate cultures. The two means, drawn as dashed lines, are not far apart, but the spreads are. The three tallest bars on the right are jackpot cultures. The counts are from two experiments of the same paper [@luria1943].
:::

::: example ex:e1-04-ratio-sixteen (The ratio for the twenty cultures)
The twenty counts add to 227, so the mean is $227 / 20 = 11.35$. The squared distances from the mean add to 14,290.55. Divide by 19, and then by the mean:
$$ s^2 = \frac{14290.55}{19} = 752.1, \qquad \frac{s^2}{\bar{x}} = \frac{752.1}{11.35} = 66.3. $$
Now ask how much of this comes from the jackpots. The three largest counts add to $35 + 64 + 107 = 206$, which is 91 percent of all the colonies. The other seventeen cultures together have 21. A mean of 11.35 describes no culture in the set: not one of the twenty has a count between 7 and 34.
:::

A mean that describes nobody is a warning that you will meet again. When a few units carry most of the total, look at all the counts before you trust the mean. The mean of these cultures would be 6.3 without the largest one, and 3.1 without the two largest ones. By contrast, take any one plate from the ten samples, and the mean hardly moves.

There is one weak point that a careful reader should press. Were the twenty cultures different in some way that has nothing to do with mutation? One tube may have been warmer, or a little fuller. Then the cells of that tube might each have had a larger chance to become resistant on contact, and the counts would spread more than a ratio of 1. Luria and Delbrück measured the number of bacteria per culture and found that it varied little. A tube that is fuller by a tenth cannot turn 0 into 107. To explain the jackpots on the contact account, one tube would need cells with hundreds of times the chance of its neighbours. Nothing that was measured shows a sign of such a difference.

A second worry is contamination: some resistant cells may have been in the starting drop. The cultures were started from so few cells that this was improbable for one culture, and it cannot have happened for most of them, since eleven of twenty had none at the end.

You have seen the control, the result and what it rules out. The counts hold more than that. The number of cultures with *no* colony carries a measurement of its own, and the next section reads it.

::: check chk:e1-04-why-ten-samples
What would you conclude if the ten samples of one culture had also given a variance-to-mean ratio of 66?
:::

::: check chk:e1-04-mean-of-nobody
The mean of the twenty cultures is 11.35. Why is it a poor description of a typical culture? Which number would you give instead?
:::

::: check chk:e1-04-warm-tube
A critic says that the tubes differed in warmth, so the cells differed in their chance to become resistant on contact. What does this critic have to assume about the tube with 107 colonies, compared with the tubes with none?
:::
