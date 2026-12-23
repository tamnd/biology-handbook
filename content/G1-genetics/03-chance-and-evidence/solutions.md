---
title: Solutions
---

## Are you ready?

::: answer chk:g1-03-ready
1. A probability is a number from 0 to 1 that gives how often an outcome happens in the long run. The smallest value is 0, an outcome that never happens; the largest is 1, one that always happens.
2. Each hybrid plant carries two factors, one dominant and one recessive. When it makes sex cells, each cell gets one factor, chosen at random, so half carry each. Self-fertilising combines two such cells, and the dominant factor hides the recessive one, so three offspring in four show the dominant form and one in four the recessive. Chapter 2 shows this (Th27).
3. Meiosis, the division that makes sex cells with one member of each pair of chromosomes. You met it in Volume C1, and first in Volume S13.
4. The fractions are $9/16$, $3/16$, $3/16$ and $1/16$. They add to $16/16 = 1$, as the fractions of all the offspring must.
5. The chance of two heads is $1/4$. You multiply because the two tosses are independent: the result of the first does not change the chance of the second, so by the product rule the chance of both is $1/2 \times 1/2 = 1/4$.
:::

## Check yourself

::: answer chk:g1-03-multiply-or-add
You multiply, because a wrinkled seed needs two things to happen together: the wrinkled factor from the pollen and the wrinkled factor from the egg. The two draws are independent, so by the product rule the chance is $1/2 \times 1/2 = 1/4$.
:::

::: answer chk:g1-03-round-three-quarters
A round-looking seed is either round-breeding, with chance $1/4$ by the product rule, or a hybrid, with chance $1/2$. These are mutually exclusive, so by the sum rule the chance of round is $1/4 + 1/2 = 3/4$. The product rule gives the chance of each kind of seed; the sum rule adds the two kinds that look round.
:::

::: answer chk:g1-03-independent
Independent means that knowing the result of one draw tells you nothing about the other. The factor carried by the pollen cell is decided when that cell forms, and the factor in the egg cell when it forms. The two cells form separately, so one result does not change the chance of the other.
:::

::: answer chk:g1-03-why-fractions
The ratio 9 : 3 : 3 : 1 has $9 + 3 + 3 + 1 = 16$ parts, so the classes take the fractions $9/16$, $3/16$, $3/16$ and $1/16$. They add to one because every offspring falls into exactly one class, so the shares of all the classes together make the whole.
:::

::: answer chk:g1-03-not-whole
The expected number 34.75 is a long-run average, not a count you must see, so a fraction is correct. Rounding it to 35 throws away a little of the ratio and makes the four expected numbers no longer add to the true total, which would spoil the chi-square number that uses them.
:::

::: answer chk:g1-03-expected-240
Three to one in 240 gives $240 \times 3/4 = 180$ of one kind and $240 \times 1/4 = 60$ of the other. A real count of 185 and 55 differs from 180 and 60 by only five in each class. That gap is the ordinary jitter of chance in a finite count, so it is no sign that the ratio is wrong.
:::

::: answer chk:g1-03-why-spread
A quarter of four is one on average, but the binomial distribution for $n = 4$ and $p = 1/4$ spreads the count over 0, 1, 2, 3 and 4. A family of four has a good chance of no recessive child or of two, not only of one. So one is the most likely single count, not the count you should expect to see for certain.
:::

::: answer chk:g1-03-mean-np
The mean number of the recessive form is $np = 6 \times 1/4 = 1.5$. You get it by multiplying the family size $n$ by the chance $p$ that each offspring shows the form.
:::

::: answer chk:g1-03-large-n
Both obey the binomial law, but the spread, measured as a share of the total, shrinks as $n$ grows. In a small family the count may be far from the ratio by chance; in a large count the share lands close to the ratio, so a large count tests the ratio with more force.
:::

::: answer chk:g1-03-null-words
The null hypothesis is that the offspring follow the three-to-one ratio and every gap between the counted and expected numbers is due to chance. The test never sets out to prove this claim, because many ratios could fit the same count; it can only ask whether the count gives enough reason to reject it.
:::

::: answer chk:g1-03-why-square
Each gap is squared so that a count above the expected number and one below both add to the misfit rather than cancelling. Each squared gap is divided by the expected number of its class. The same gap in seeds then counts for more in a small class than in a large one, which weighs every class on the same footing.
:::

::: answer chk:g1-03-grower-number
The expected numbers are 75 and 25, and the gaps are $+10$ and $-10$. The chi-square number is $(10)^2/75 + (10)^2/25 = 1.33 + 4.0 = 5.33$. This is much larger than Mendel's 0.26, which suggests the grower's count fits three to one far less well.
:::

::: answer chk:g1-03-why-c-minus-one
The four class counts must add to the fixed total, so once you know three of them the fourth is settled. Three counts are free to vary and one is tied down, giving $4 - 1 = 3$ degrees of freedom.
:::

::: answer chk:g1-03-use-the-table
A three-to-one cross has two classes, so one degree of freedom. The critical value at one degree of freedom is 3.84. A chi-square of 2.1 is below 3.84, so you do not reject the ratio; the count is an ordinary result for a true three-to-one ratio.
:::

::: answer chk:g1-03-pass-not-prove
Passing means only that the count gives no reason to reject 9 : 3 : 3 : 1, not that the ratio is proved. Other ratios close to it could pass the same count. The test has shown that the count is consistent with the ratio, which is weaker and more honest than proof.
:::

::: answer chk:g1-03-average-chisq
The chi-square curves have their weight spread across a range, not piled at zero, so a count landing exactly on its expected numbers is as unusual as one landing far away. Chance gives scatter in both directions, so the chi-square of a true ratio averages near its degrees of freedom rather than near zero.
:::

::: answer chk:g1-03-two-tails
A value in the left tail means the count hugs the ratio more tightly than chance allows: the fit is too good. This differs from the usual failure in the right tail, where the count strays too far from the ratio. The right tail says the ratio may be wrong; the left tail says something other than chance has shaped the counts.
:::

::: answer chk:g1-03-fair-reading
What is agreed: Mendel's reported counts, taken together, fit his ratios more closely than chance predicts, and Fisher's arithmetic holds. What is disputed: the cause, whether unconscious bias in scoring doubtful plants, a helper who knew the expected numbers, or selective reporting. It cannot be fully settled because the original records are lost, so no one can check a count against them. It is wrong to say Fisher proved fraud: he suggested bias and a helper, and later workers found no evidence of deliberate deception, and Mendel's ratios were right.
:::

## Problems

::: answer exr:g1-03-which-rule
1. Product rule: two independent draws must both give the wrinkled factor. 2. Sum rule: two exclusive kinds of seed both look round. 3. Both: add the ways to be wrinkled and the ways to be green at each gene if needed, then multiply the two independent genes.
:::

::: solution exr:g1-03-which-rule
1. A wrinkled seed needs the wrinkled factor from both parents, two independent events that must both happen, so you multiply by the product rule: $1/2 \times 1/2 = 1/4$.
2. A round-looking seed is round-breeding or a hybrid, two mutually exclusive kinds, so you add by the sum rule: $1/4 + 1/2 = 3/4$.
3. Being wrinkled is one event, chance $1/4$, and being green is another, chance $1/4$. The two genes are independent, so you multiply: $1/4 \times 1/4 = 1/16$. Each gene's chance was itself found by the rules of parts 1 and 2, so both rules are at work.
:::

::: answer exr:g1-03-two-coins
1. $1/4$, by the product rule. 2. $3/4$. 3. $1/4$.
:::

::: solution exr:g1-03-two-coins
1. Two heads need a head on each coin, two independent events, so by the product rule the chance is $1/2 \times 1/2 = 1/4$.
2. No head means two tails, chance $1/4$. At least one head is the rest, so $1 - 1/4 = 3/4$. Finding the chance of the opposite and taking it from 1 is often the quick route.
3. A wrinkled seed from a selfed hybrid has the same chance as two heads, $1/4$, because both need two independent one-in-two draws to agree.
:::

::: answer exr:g1-03-expected-480
1. 360 and 120. 2. 270, 90, 90 and 30. 3. $360 + 120 = 480$; $270 + 90 + 90 + 30 = 480$.
:::

::: solution exr:g1-03-expected-480
1. Three to one has four parts, so $480 \times 3/4 = 360$ of one class and $480 \times 1/4 = 120$ of the other.
2. The ratio 9 : 3 : 3 : 1 has 16 parts, so $480 \times 9/16 = 270$, $480 \times 3/16 = 90$, $480 \times 3/16 = 90$ and $480 \times 1/16 = 30$.
3. The two classes add to $360 + 120 = 480$, and the four classes add to $270 + 90 + 90 + 30 = 480$, the whole count in each case.
:::

::: answer exr:g1-03-null-state
1. The seeds follow 9 : 3 : 3 : 1, and every gap from the expected numbers is chance. 2. No. 3. Reject the ratio, or fail to reject it.
:::

::: solution exr:g1-03-null-state
1. The null hypothesis is that the offspring follow the 9 : 3 : 3 : 1 ratio and that the differences between the counted and the expected numbers are due to chance.
2. The test cannot prove the null hypothesis true. Many ratios close to 9 : 3 : 3 : 1 could fit the same count, so passing the test shows only that the count gives no reason to reject the ratio.
3. The two verdicts are to reject the null hypothesis, when the chi-square passes the critical value, or to fail to reject it, when the chi-square stays below the critical value.
:::

::: answer exr:g1-03-dof
1. One. 2. Two. 3. Three. In each case the degrees of freedom are the number of classes minus one, because the class counts must add to a fixed total.
:::

::: solution exr:g1-03-dof
The degrees of freedom of a goodness-of-fit test against a stated ratio are the number of classes minus one. The counts must add to the fixed total, so the last count is settled by the others.
1. Two classes, so $2 - 1 = 1$.
2. Three classes, so $3 - 1 = 2$.
3. Four classes, so $4 - 1 = 3$.
:::

::: answer exr:g1-03-pod-of-three
1. $P(0) = 27/64 = 0.42$, $P(1) = 27/64 = 0.42$, $P(2) = 9/64 = 0.14$, $P(3) = 1/64 = 0.016$. 2. They add to 1. 3. Mean $0.75$; 0 and 1 are equally the most likely.
:::

::: solution exr:g1-03-pod-of-three
1. With $n = 3$ and $p = 1/4$:
$$ P(0) = \left(\tfrac{3}{4}\right)^{3} = \tfrac{27}{64} = 0.42, \quad P(1) = \binom{3}{1}\tfrac{1}{4}\left(\tfrac{3}{4}\right)^{2} = \tfrac{27}{64} = 0.42, $$
$$ P(2) = \binom{3}{2}\left(\tfrac{1}{4}\right)^{2}\tfrac{3}{4} = \tfrac{9}{64} = 0.14, \quad P(3) = \left(\tfrac{1}{4}\right)^{3} = \tfrac{1}{64} = 0.016. $$
2. The four add to $27/64 + 27/64 + 9/64 + 1/64 = 64/64 = 1$.
3. The mean is $np = 3 \times 1/4 = 0.75$. The counts 0 and 1 are equally the most likely, each $27/64$, which shows that the mean need not be the most likely count.
:::

::: answer exr:g1-03-chisq-31
1. 90 and 30. 2. $\chi^2 = 4.44$. 3. One degree of freedom, critical value 3.84; since $4.44 > 3.84$, reject the three-to-one ratio.
:::

::: solution exr:g1-03-chisq-31
1. Three to one in 120 gives $120 \times 3/4 = 90$ dominant and $120 \times 1/4 = 30$ recessive.
2. The gaps are $80 - 90 = -10$ and $40 - 30 = 10$, so
$$ \frac{(-10)^2}{90} + \frac{(10)^2}{30} = 1.11 + 3.33 = 4.44. $$
3. Two classes give one degree of freedom, with critical value 3.84. The chi-square 4.44 is above 3.84, in the rare 5 percent, so you reject the three-to-one ratio for this count: the count strays further than chance would usually allow.
:::

::: answer exr:g1-03-chisq-934
1. 90, 30, 30 and 10. 2. $\chi^2 = 0.71$. 3. Three degrees of freedom, critical value 7.81; since $0.71 < 7.81$, do not reject 9 : 3 : 3 : 1.
:::

::: solution exr:g1-03-chisq-934
1. The ratio 9 : 3 : 3 : 1 in 160 gives $160 \times 9/16 = 90$, $160 \times 3/16 = 30$, $160 \times 3/16 = 30$ and $160 \times 1/16 = 10$.
2. The gaps are $5$, $-2$, $-3$ and $0$, so
$$ \frac{(5)^2}{90} + \frac{(-2)^2}{30} + \frac{(-3)^2}{30} + \frac{(0)^2}{10} = 0.28 + 0.13 + 0.30 + 0 = 0.71. $$
3. Four classes give three degrees of freedom, with critical value 7.81. The chi-square 0.71 is far below it, so the count is an ordinary result for a true 9 : 3 : 3 : 1 ratio and you do not reject it.
:::

::: answer exr:g1-03-read-figure
1. Wrinkled green: a gap of 2.75 on an expected 34.75, about 8 percent, the largest share. 2. It fits, because the observed and expected bars are nearly level in every class. 3. Dividing by the large expected number makes a few-seed gap a tiny share, so it adds little to the chi-square.
:::

::: solution exr:g1-03-read-figure
1. Measured as a share of the expected number, the largest gap is in wrinkled green: $2.75/34.75$, about 8 percent. Round green is next at $3.75/104.25$, about 4 percent. Round yellow, though much the biggest class, has the smallest share.
2. The count fits 9 : 3 : 3 : 1. You can tell because in every class the observed bar and the expected bar are almost the same height, so no single class pulls the chi-square up. A chi-square of 0.47 against the critical value 7.81 confirms it.
3. The chi-square divides each squared gap by the expected number of its class. A large class has a large expected number, so even a gap of a few seeds becomes a tiny share once divided, and adds little to the total.
:::

::: answer exr:g1-03-two-genes-prob
1. $1/16$. 2. $9/16$. 3. $3/16$. These are the four parts of the 9 : 3 : 3 : 1 ratio.
:::

::: solution exr:g1-03-two-genes-prob
1. The recessive form of both needs a recessive result at each independent gene, so by the product rule $1/4 \times 1/4 = 1/16$.
2. The dominant form of both is $3/4 \times 3/4 = 9/16$.
3. The dominant form of the first and the recessive of the second is $3/4 \times 1/4 = 3/16$; the other mixed class is also $3/16$. The four chances $9/16$, $3/16$, $3/16$ and $1/16$ are exactly the four parts of the 9 : 3 : 3 : 1 ratio, which is why two independent three-to-one genes give that pattern.
:::

::: answer exr:g1-03-big-count-sensitive
1. At 40: expected recessive count 10 against 9.76, a difference of about 0.24, far below the scatter of about 2.7, so the test will almost never notice. 2. The shift is about $0.006\,n$ and the scatter about $0.43\sqrt{n}$; setting the shift to a couple of scatters gives $n$ of order 20,000. 3. A large count can reject a ratio off by an amount too small to matter, so "statistically rejected" is not the same as "importantly different".
:::

::: solution exr:g1-03-big-count-sensitive
1. In a count of 40 the expected recessive count is $40 \times 0.25 = 10$ under 3 : 1 and $40 \times 0.244 = 9.76$ under 3.1 : 1, a difference of about 0.24 seeds. The ordinary scatter is about $\sqrt{40 \times 0.25 \times 0.75} = \sqrt{7.5} = 2.7$. The shift is far smaller than the scatter, so the departure is buried in the binomial spread and the test will almost never reject 3 : 1.
2. The shift in the recessive count grows as $(0.25 - 0.244)\,n = 0.006\,n$, while the scatter grows only as $0.43\sqrt{n}$. The test begins to notice when the shift reaches a couple of scatters, $0.006\,n \approx 2 \times 0.43\sqrt{n}$, which gives $\sqrt{n} \approx 140$ and $n \approx 20{,}000$. So a count of order ten thousand or more is needed.
3. A large count can reject a ratio that is off by an amount too small to matter, because the test grows more sensitive as the count grows. So "statistically rejected" is not the same as "importantly different": always look at the size of the departure, not only the verdict.
:::

::: answer exr:g1-03-design-test
1. Count the two kinds of seed in a large sample, find the expected numbers from the 3 : 1 ratio and the total, and compute the chi-square. 2. Null hypothesis: the seeds follow 3 : 1 and the gaps are chance; one degree of freedom; critical value 3.84. 3. A chi-square above 3.84 rejects the claim; one below lets it stand. Neither verdict can prove it, because other ratios can pass the same count.
:::

::: solution exr:g1-03-design-test
1. Take a large random sample, several hundred seeds, and sort them into the two forms with the hand lens, scoring doubtful seeds by a fixed rule written down in advance. Count each form, work out the expected numbers as the total times $3/4$ and $1/4$, and compute the chi-square number.
2. The null hypothesis is that the seeds follow 3 : 1 and that every gap from the expected numbers is chance. Two classes give one degree of freedom, and the critical value at 5 percent is 3.84.
3. A chi-square above 3.84 puts the count in the rare 5 percent and you reject the claim; a chi-square below 3.84 lets the claim stand. Neither result can prove the ratio, because a near ratio could fit the same count, and even a true ratio gives a rejecting count about once in twenty.
:::

::: hint exr:g1-03-binomial-build
Write one family as a string of R and r, find its chance by the product rule, then count how many strings have exactly $k$ letters r.
:::

::: answer exr:g1-03-binomial-build
One named family with $k$ wrinkled and $n - k$ round seeds has chance $p^{k}(1-p)^{n-k}$ by the product rule. There are $\binom{n}{k}$ ways to choose which seeds are wrinkled, and these families are mutually exclusive, so the sum rule adds their equal chances to give $P(k) = \binom{n}{k} p^{k}(1-p)^{n-k}$. For $k = n$ this is $\binom{n}{n} p^{n} = p^{n}$.
:::

::: hint exr:g1-03-fisher-explain
Keep three things apart: the statistical fact, the proposed cause, and what the lost records mean for settling it.
:::

::: answer exr:g1-03-fisher-explain
1. Fisher found that Mendel's counts, taken together, fit their ratios more closely than chance allows, with a combined chi-square far below its degrees of freedom. This fact is not seriously disputed. 2. Fisher suggested the counts had been shifted toward the ratios, perhaps by an assistant who knew the expected numbers or by unconscious bias in scoring. Later workers found no evidence of deliberate deception, and favour a mix of honest effects. 3. The cause cannot be settled because Mendel's original records are lost, so no count can be checked against them. Saying Fisher proved Mendel cheated is wrong: Fisher pointed to bias and a helper, not invention, and Mendel's ratios were right.
:::

::: hint exr:g1-03-too-good-judge
Over twenty runs the chi-square should scatter, averaging near one for a two-class test. All twenty near zero is itself suspicious.
:::

::: answer exr:g1-03-too-good-judge
1. No. A true ratio gives a chi-square that averages near its one degree of freedom and scatters across a range. So twenty runs should give a mix of small, middling and larger values, not twenty near zero. 2. Besides rare luck, the student may have miscounted toward the expected 25 and 75, stopped tossing when the count looked right, or recorded only the runs that fit. 3. Ask the student to show the raw counts of every run, including any discarded, and to toss blind to the expected numbers. This echoes Fisher: a fit far too good across many trials is a signal that something other than chance has shaped the counts.
:::

::: hint exr:g1-03-which-ratio
Work both tests to the end. If both chi-square numbers fall below 3.84, one count cannot choose between the ratios.
:::

::: answer exr:g1-03-which-ratio
1. For 3 : 1, expected 150 and 50; gaps $-2$ and $+2$; $\chi^2 = 4/150 + 4/50 = 0.11$; one degree of freedom, critical value 3.84; do not reject. 2. For 7 : 3, expected 140 and 60; gaps $+8$ and $-8$; $\chi^2 = 64/140 + 64/60 = 1.52$; one degree of freedom; do not reject. 3. The count passes both tests, so one count of 200 cannot tell 3 : 1 from 7 : 3. To tell them apart you would count a much larger sample, where the two ratios predict different numbers and only one can still pass.
:::
