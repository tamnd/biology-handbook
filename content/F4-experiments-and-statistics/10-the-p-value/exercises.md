---
title: Exercises
---

One star means a short problem, and three stars mean a small project. For each one, hold the one true sentence in view: the p value is the chance, if the treatment does nothing, of a result at least as far from no effect as the one you saw.

::: exercise exr:f4-10-say-what {level=1 kind=context}
In one sentence, state what a p value is. Your sentence must name the assumption it is worked out under and the kind of result it counts.
:::

::: exercise exr:f4-10-compute-p {level=1 kind=computation}
A shuffle relabels an experiment many times and counts how many shuffles give a gap at least as far from zero as the real gap.

1. Out of 10,000 shuffles, 250 reach that far. Work out the p value.
2. Out of 4,000 shuffles, 1,200 reach that far. Work out the p value.
3. Out of 2,000 shuffles, 8 reach that far. Work out the p value.
:::

::: exercise exr:f4-10-not-list {level=1 kind=context}
Name three things a p value is not, and for each one write the question that reading would answer instead.
:::

::: exercise exr:f4-10-two-sided {level=1 kind=computation}
A shuffle of 10,000 relabellings gives 180 shuffles with a gap at least as large as the real gap in the same direction, and 160 shuffles with a gap at least as large in the other direction.

1. Work out the two-sided p value, which counts both tails.
2. Say why the two-sided value is the honest default when you did not call the direction before the test.
:::

::: exercise exr:f4-10-name-the-two {level=1 kind=context}
A test can make two kinds of mistake. Name each one in plain words, say which state of the world it happens in, and give the letter that stands for its rate where the chapter gives one.
:::

::: exercise exr:f4-10-base-rate {level=2 kind=computation}
A laboratory runs 2,000 tests. One idea in 10 is real, the line is set at $\alpha = 0.05$, and the power is 0.8.

1. How many of the tested ideas are real, and how many are dead?
2. How many false alarms do you expect from the dead ideas?
3. How many true hits do you expect from the real ideas?
4. What share of the significant results are false?
:::

::: exercise exr:f4-10-small-p-small-effect {level=2 kind=context}
A trial of 40,000 people finds a mean fall in cholesterol of 0.2 units with a p value below 0.001. A second trial of 25 people finds a mean fall of 8 units with a p value of 0.3.

1. Say what the small p value in the first trial does and does not tell you.
2. Say what the large p value in the second trial does and does not tell you.
3. For each trial, say which matters more to a patient, the p value or the size of the effect, and why.
:::

::: exercise exr:f4-10-tighten-line {level=2 kind=context}
A group moves its significance level from $\alpha = 0.05$ to $\alpha = 0.001$.

1. Say what happens to the rate of false alarms.
2. Say what happens to the rate of missed effects.
3. Name the one change that would lower both rates at once, and say why it works where moving the line does not.
:::

::: exercise exr:f4-10-read-off {level=2 kind=data}
A table gives the gaps from 10,000 shuffles of a seed-germination experiment, binned by how far each gap sits from zero. The real gap sits at 6 seeds.

| Distance from zero | Number of shuffles |
| --- | --- |
| 0 to 2 | 6,400 |
| 2 to 4 | 2,500 |
| 4 to 6 | 820 |
| 6 or more | 280 |

1. How many shuffles reached at least as far from zero as the real gap?
2. Work out the p value.
3. With a line at $\alpha = 0.05$, is the result significant? Say what that does and does not mean.
:::

::: exercise exr:f4-10-estimate-field {level=2 kind=estimation}
A field publishes about 500 significant results a year at $\alpha = 0.05$. Suppose that, across all the tests run to get them, 1 idea in 20 is real and the power is about 0.5.

1. Estimate the number of tests run behind those 500 significant results.
2. Estimate how many of the 500 are false alarms.
3. Say in one sentence what this says about reading a single significant result from the field.
:::

::: exercise exr:f4-10-transposed {level=2 kind=context}
A test for a rare condition is positive in 95 of every 100 people who have it. A commentator says that a positive test therefore means a 95 percent chance of having the condition.

1. Name the swap the commentator has made.
2. Say what extra number you would need to work out the chance of the condition given a positive test.
3. Link this swap to the first wrong reading of a p value from @sec:what-it-is-not.
:::

::: exercise exr:f4-10-derive-share {level=3 kind=derivation}
Write $b$ for the base rate, the share of tested ideas that are real, out of a run of $N$ tests. Write $\alpha$ for the significance level and write $w$ for the power.

1. Write an expression for the expected number of false alarms, in terms of $N$, $b$ and $\alpha$.
2. Write an expression for the expected number of true hits, in terms of $N$, $b$ and $w$.
3. Put the two together into an expression for the false share, the share of significant results that are false, and show that $N$ cancels.
4. Use your expression to find the false share when $b = 0.1$, $\alpha = 0.05$ and $w = 0.8$, and check it against the worked case in @sec:the-base-rate.
:::

::: exercise exr:f4-10-design-screen {level=3 kind=context}
You are to design a two-stage search for a drug among a thousand compounds. The first stage is a cheap screen, and every compound it calls significant goes on to a second, costly test that rarely lets a dead compound through.

1. Say whether you would set a loose or a tight line at the first stage, and why, in terms of the two kinds of mistake.
2. Say whether you would set a loose or a tight line at the second stage, and why.
3. Explain how the two stages together keep both the false-alarm rate and the missed-effect rate low, where a single stage could not.
:::

::: exercise exr:f4-10-critique {level=3 kind=context}
Find a news report, a textbook or a paper that states a result as significant at some level, where a group of measurements lies behind the claim.

1. Write out the exact claim and the level used.
2. Say whether the report reads the word significant in any of the wrong ways the chapter warns against, and quote the wording that shows it.
3. Say what the report would need to add, beside the p value, for a reader to judge whether the result matters, and whether the base rate behind the claim is high or low.
:::

::: exercise exr:f4-10-replication {level=3 kind=computation}
A field tests many long-shot ideas, so that of its significant results at $\alpha = 0.05$, only 1 in 3 is a true effect and the other 2 in 3 are false alarms. A result is now repeated in a fresh study at the same level, with power 0.8 for a true effect.

1. Of 300 significant results, how many are true effects and how many are false alarms?
2. Of the true effects, how many repeat as significant at power 0.8? Of the false alarms, how many repeat as significant at $\alpha = 0.05$?
3. Among the results that are significant a second time, what share are now true effects? Compare it with the 1 in 3 before the repeat, and say why a repeat helps.
:::
