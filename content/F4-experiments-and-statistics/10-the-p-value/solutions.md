---
title: Solutions
---

## Are you ready?

::: answer chk:f4-10-ready
1. The difference is 20 beats a minute, and the second group is the higher of the two.
2. Out of many tosses, about half land heads. A probability of 0.05 is 5 out of every 100.
3. The spread of the shuffled differences is the null distribution: the gaps that chance on its own throws up when the treatment does nothing.
4. No. A test positive in 99 of 100 who have the disease gives the chance of a positive test given the disease, not the chance of the disease given a positive test. For the second you also need how common the disease is.
5. You count the share of the bars, by area, that lie to the right of the given height, out of the whole histogram.
:::

## Check yourself

::: answer chk:f4-10-read-tail
The p value is $1150 / 5000 = 0.23$. In a world where the treatment does nothing, chance on its own reaches as far as the real gap about 23 times in 100, so the data sit well enough with no effect and give no reason to rule it out.
:::

::: answer chk:f4-10-small-large
For the p value of 0.002, chance on its own with no effect would reach as far as the data only about twice in a thousand, so rarely. For 0.4, it would reach that far about 40 times in 100, so often. The result with the p value of 0.002 sits worse with the idea of no effect.
:::

::: answer chk:f4-10-swap
The newspaper has swapped the probability of the data given no effect for the probability of no effect given the data. The 0.01 means that, if the drug did nothing, chance on its own would give a result at least this extreme about 1 time in 100. It does not give the chance that the drug works.
:::

::: answer chk:f4-10-size
A sample of 50,000 pins down even a tiny gap well enough to rule out zero, so the p value is small. The size of the gap, a rise of 0.1 percent, is what tells you whether it matters, and a rise that small is too small to change anyone's diet. The p value answers how well the data rule out no effect, not how large the effect is.
:::

::: answer chk:f4-10-significant-means
The reader has read in that the diet works well, which is about the size of the effect, and that the loss is large, which is also about size. Significant at 0.05 means only that the p value fell at or below the line, not that the effect is large or important.
:::

::: answer chk:f4-10-move-line
The level guards you only when it is fixed before the data, so the data cannot pick the line that suits them. If you read the p value first and then set the line to include it, you have chosen a result, not a level, and the result carries none of the protection the line was meant to give.
:::

::: answer chk:f4-10-name-mistakes
Called significant: the call is correct when there is a real effect, and it is a type I error, a false alarm, when there is no real effect. Called not significant: the call is correct when there is no real effect, and it is a type II error, a missed effect, when there is a real effect.
:::

::: answer chk:f4-10-tighten
A tighter line at 0.01 makes false alarms rarer, because chance crosses the tighter line less often, and it makes missed effects more common, because a real effect is harder to push across the tighter line too. The one change that lowers both at once is to gather more data, which sharpens the whole test.
:::

::: answer chk:f4-10-base-rate-count
Of the 1,000 tests, 200 ideas are real and 800 are dead. The dead ones give $0.05 \times 800 = 40$ false alarms, and the real ones give $0.8 \times 200 = 160$ true hits, so $40 + 160 = 200$ results are significant. The false share is $40 / 200 = 0.2$, so 1 significant result in 5 is false.
:::

::: answer chk:f4-10-raise-base-rate
The two results do not deserve equal trust because the base rate behind them differs. The prediction from known biology has a high base rate, so a significant result is likely a true hit; the blind screen of five hundred genes has a low base rate, so more of its significant results are false alarms. The quantity that makes the difference is the base rate, how likely the idea was to be real before the test.
:::

::: answer chk:f4-10-recall
1. The p value is the chance, if the treatment does nothing, of a result at least as far from no effect as the one you saw.
2. It is not the chance the treatment does nothing, not the chance the result was luck, and not a measure of how large the effect is.
3. The significance level is the largest p value you agree to call surprising, set before you look so the data cannot pick the line that suits them.
4. A type I error is a false alarm, which happens when there is no real effect; a type II error is a missed effect, which happens when there is a real effect.
5. When the idea tested is rarely real, the many dead ideas give enough false alarms to outweigh the true hits, so a share of significant results are false even with the line held at 0.05.
6. The p value says only how well the data rule out no effect, so you report the size of the effect and its interval to say how much the treatment does and how well you have pinned it down. (This goes forward to the two-group test of Chapter 11.)
:::

## Problems

::: answer exr:f4-10-say-what
The p value is the chance, worked out on the assumption that the treatment does nothing, of a result at least as far from no effect as the one you saw.
:::

::: solution exr:f4-10-say-what
A full sentence has two parts. The assumption at the front: the treatment does nothing, the world of the shuffle. The result it counts: one at least as far from no effect as the one seen, in either direction for a two-sided test. Put together, the p value is the chance, if the treatment does nothing, of a result at least as extreme as the one observed. Any sentence missing the assumption, or saying the chance the treatment works, is wrong.
:::

::: answer exr:f4-10-compute-p
1. $250 / 10000 = 0.025$. 2. $1200 / 4000 = 0.3$. 3. $8 / 2000 = 0.004$.
:::

::: solution exr:f4-10-compute-p
The p value is the share of shuffles that reached at least as far from zero as the real gap, so you divide the count by the number of shuffles. 1. $250 / 10000 = 0.025$. 2. $1200 / 4000 = 0.3$. 3. $8 / 2000 = 0.004$. The third is small because only 8 of 2,000 shuffles reached so far, but it is not zero, because the count can never fall below the shuffles that reached that far.
:::

::: answer exr:f4-10-not-list
A p value is not the chance the treatment does nothing, which would answer how likely no effect is given the data. It is not the chance the result was luck, which would answer the probability of the no-effect assumption itself. It is not a measure of how large the effect is, which would answer how much the treatment does.
:::

::: solution exr:f4-10-not-list
Each wrong reading matches a real question the p value does not answer. The chance the treatment does nothing is the probability of no effect given the data, the reverse of what the p value computes. The chance the result was luck is the probability of the no-effect assumption, which a number worked out inside that assumption cannot give. The size of the effect is how much the treatment changes the outcome, which you read from the effect and its interval, not from the p value, since a tiny effect in a large sample can give a small p value.
:::

::: answer exr:f4-10-two-sided
1. $(180 + 160) / 10000 = 340 / 10000 = 0.034$. 2. You did not call the direction in advance, so a gap as large the other way would have surprised you the same, and an honest count includes both tails.
:::

::: solution exr:f4-10-two-sided
1. A result at least as far from zero means at least as far in either direction, so you add the two tail counts: $180 + 160 = 340$, and $340 / 10000 = 0.034$. 2. Before the test you did not know which way the treatment would push the result, so both directions count as at least as extreme. Counting only the one tail you happened to land in would halve the p value and reward you for a direction you did not predict, which is why the two-sided value is the honest default.
:::

::: answer exr:f4-10-name-the-two
A type I error is a false alarm: you call a result significant when the treatment does nothing, and its rate is at most the level $\alpha$. A type II error is a missed effect: you call a result not significant when the treatment does work, and its rate rises when the study is small or the effect is small.
:::

::: solution exr:f4-10-name-the-two
The two mistakes live in different states of the world. A type I error happens when there is no real effect, yet the p value crosses the line by chance. Its rate is at most the level $\alpha$ you chose, since $\alpha$ is the ceiling on the share of dead treatments that slip through. A type II error happens when there is a real effect, yet the test fails to reach the line; its rate has no single value, because it depends on the size of the effect, the spread of the measurements and the sample size. The chance of catching a real effect, the opposite of a type II error, is the power of the test.
:::

::: answer exr:f4-10-base-rate
1. 200 real and 1,800 dead. 2. $0.05 \times 1800 = 90$ false alarms. 3. $0.8 \times 200 = 160$ true hits. 4. $90 / (90 + 160) = 90 / 250 = 0.36$, so 36 percent of the significant results are false.
:::

::: solution exr:f4-10-base-rate
1. One idea in 10 of 2,000 is real, so 200 are real and 1,800 are dead. 2. The line lets a share $\alpha = 0.05$ of the dead ideas through, so $0.05 \times 1800 = 90$ false alarms. 3. Power catches a share 0.8 of the real ideas, so $0.8 \times 200 = 160$ true hits. 4. The significant results number $90 + 160 = 250$, and the false share is $90 / 250 = 0.36$. More than a third of the significant results are false, even though the false-alarm rate was held at 5 percent, because the dead ideas far outnumber the real ones.
:::

::: answer exr:f4-10-small-p-small-effect
1. The small p value says the data rule out a fall of zero with ease; it does not say the fall is large, and 0.2 units is tiny. 2. The large p value says the small sample cannot rule out zero; it does not say the treatment does nothing, since the fall of 8 units could matter. 3. The first trial: the size matters more, because the effect is real but too small to help. The second: the size matters more too, because the effect could help but is unproven.
:::

::: solution exr:f4-10-small-p-small-effect
1. With 40,000 people even a fall of 0.2 units is pinned down well enough to rule out zero, so the p value is below 0.001. That tells you the fall is real, not that it is large; a fall of 0.2 units helps no patient. 2. With 25 people the sample cannot rule out zero whatever the fall, so the p value is 0.3. That does not mean the drug does nothing; the fall of 8 units is the kind that would matter, and the study was too small to settle it. 3. In both trials the size of the effect, read with its interval, is what tells a patient whether the drug is worth taking; the p value on its own would call the trivial effect a triumph and the promising one a failure.
:::

::: answer exr:f4-10-tighten-line
1. False alarms grow rarer. 2. Missed effects grow more common. 3. Gather more data, which sharpens the whole test and pushes real effects clear of the line without raising the false-alarm rate, where moving the line only trades one mistake for the other.
:::

::: solution exr:f4-10-tighten-line
1. A tighter line at 0.001 is crossed by chance less often, so the false-alarm rate falls from at most 1 in 20 to at most 1 in 1,000. 2. The same tighter line is harder for a real effect to cross, so more real effects fail to reach it and missed effects grow more common; the power falls. 3. Moving the line only shifts weight between the two mistakes. Gathering more data narrows the null distribution and lifts the power at once, so a real effect lands clear of the line while the false-alarm rate stays at whatever level you set. More data is the only move that lowers both.
:::

::: answer exr:f4-10-read-off
1. 280 shuffles. 2. $280 / 10000 = 0.028$. 3. Yes, significant at $\alpha = 0.05$, since $0.028 \le 0.05$. It means the data sit badly enough with no effect to cross the line; it does not mean the effect is large or that the result is proven.
:::

::: solution exr:f4-10-read-off
1. The real gap is 6 seeds, so the shuffles at least as far from zero are those in the bin 6 or more, which holds 280. 2. The p value is their share of all the shuffles, $280 / 10000 = 0.028$. 3. Since $0.028 \le 0.05$, the result is significant at that line. That is all the word means: the p value fell at or below the chosen level. To learn whether the effect matters you would still look at the size of the gap and its interval.
:::

::: answer exr:f4-10-estimate-field
1. About 6,900 tests. 2. About 330 of the 500 are false alarms. 3. More than half of the field's significant results are false, so a single one, on its own, is as likely to be a false alarm as a true effect.
:::

::: solution exr:f4-10-estimate-field
1. Each test ends significant either as a false alarm, with chance $(1 - 0.05) \times 0.05 = 0.0475$, or as a true hit, with chance $0.05 \times 0.5 = 0.025$, so the chance of a significant result per test is about $0.0725$. For this to give 500 results you need about $500 / 0.0725 \approx 6900$ tests. 2. The false alarms number about $6900 \times 0.0475 \approx 330$. 3. So roughly 330 of the 500 published results are false alarms, which means a single significant result from this low-base-rate field is more likely false than true and needs a repeat before you trust it.
:::

::: answer exr:f4-10-transposed
1. The commentator has swapped the chance of a positive test given the condition for the chance of the condition given a positive test. 2. You would need the base rate, how common the condition is in the group tested. 3. It is the same swap as reading a p value of 0.05 as a 5 percent chance that the treatment does nothing; both read a conditional probability backwards.
:::

::: solution exr:f4-10-transposed
1. A test positive in 95 of 100 who have the condition gives the chance of a positive test given the condition, 0.95. The chance of the condition given a positive test reads the other way and is a different number. 2. To work it out you need the base rate, the share of the tested group who have the condition; when the condition is rare, most positive tests come from the many healthy people and the chance of the condition given a positive test is low. 3. This is the transposed conditional of @sec:what-it-is-not: the p value is the chance of the data given no effect, and reading it as the chance of no effect given the data is the same backwards step.
:::

::: hint exr:f4-10-derive-share
Out of $N$ tests, a share $b$ are real and a share $1 - b$ are dead. The dead ones give false alarms at rate $\alpha$, and the real ones give true hits at rate $w$. Write the two counts, then put the false alarms over the sum of the two. Look for the common factor $N$ in the top and bottom.
:::

::: answer exr:f4-10-derive-share
1. False alarms $= N(1 - b)\alpha$. 2. True hits $= Nbw$. 3. False share $= \dfrac{(1 - b)\alpha}{(1 - b)\alpha + bw}$, with $N$ cancelled from top and bottom. 4. With $b = 0.1$, $\alpha = 0.05$, $w = 0.8$ it is $\dfrac{0.045}{0.045 + 0.08} = \dfrac{0.045}{0.125} = 0.36$, which matches the worked case.
:::

::: hint exr:f4-10-design-screen
Ask at each stage which mistake is cheap and which is dear. At the first stage a false alarm is caught later but a missed effect is lost for good. At the second stage a false alarm passes a dead compound on as a hit.
:::

::: answer exr:f4-10-design-screen
1. Set a loose line at the first stage, because a missed effect loses a real drug for good while a false alarm is caught by the second test; a loose line keeps power high. 2. Set a tight line at the second stage, because a false alarm there passes a dead compound on as a finding; a tight line guards against that. 3. The loose first stage rarely drops a real drug, and the tight second stage rarely passes a dead one, so the pair holds both the missed-effect rate and the false-alarm rate low, which one line set anywhere on the scale could not do.
:::

::: hint exr:f4-10-critique
Copy the claim and the level word for word first. Then test the wording against the four wrong readings: does it treat significant as large, as proven, as the chance of no effect, or as the chance of luck? Last, ask what is missing: the size of the effect, its interval, and how likely the idea was before the test.
:::

::: answer exr:f4-10-critique
A strong answer quotes the exact claim and level, points to any wording that reads significant as large, proven or as a probability that the treatment does nothing, and names what the report omits: the size of the effect, its interval and a sense of the base rate behind the claim. It judges whether the base rate is high, as for a well-grounded prediction, or low, as for a trawl through many variables, and says that a low base rate makes a lone significant result weak until it repeats.
:::

::: hint exr:f4-10-replication
Split the 300 into true effects and false alarms by the 1-in-3 share. A true effect repeats as significant with the power, 0.8; a false alarm repeats only by chance, at the rate $\alpha = 0.05$. Then put the repeating true effects over all the results that repeat.
:::

::: answer exr:f4-10-replication
1. Of 300, a third are true effects, so 100 true effects and 200 false alarms. 2. The true effects repeat at power 0.8, so $0.8 \times 100 = 80$ repeat; the false alarms repeat at rate 0.05, so $0.05 \times 200 = 10$ repeat. 3. Of the $80 + 10 = 90$ results significant a second time, $80 / 90 \approx 0.89$ are true effects, up from 1 in 3 before the repeat. A repeat helps because a true effect returns most times you look, while a false alarm rarely strikes twice.
:::
