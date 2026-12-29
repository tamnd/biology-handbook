---
title: What does a positive mean to you?
---

In Germany 1,577 people with health insurance got a letter about a screening test for cancer of the bowel. Anke Steckelberg and co-workers had drawn by lot who got which text. One half got the official leaflet. The other half got a brochure with the possible benefit and harm in counts of people. Afterwards 59.6 of 100 people with the numbers had good knowledge, against 16.2 of 100 with the leaflet [@steckelberg2011].

A screening test is for people who feel well. No such test is perfect, so a "positive" can be true or false. Whoever opens the letter has one question: how likely is it that I have the illness?

## Thirteen letters

Take an invented illness and an invented test. Of 100 people, 1 has the illness. The test finds 90 of 100 people who have it: its *sensitivity* is 90 percent. It clears 95 of 100 people who do not have it: its *specificity* is 95 percent.

::: example ex:f11-04-ten-thousand (Ten thousand letters)
*Read.* We count people and not percent. Imagine that 10,000 people take the test.

*Ill.* $10000 \times 0.01 = 100$ people. The test finds $100 \times 0.9 = 90$ of them and misses 10.

*Not ill.* There are 9,900. The test calls 5 of 100 positive: $9900 \times 0.05 = 495$ people.

*Positive letters.* $90 + 495 = 585$ letters say "positive", and 90 of these people are ill. So
$$ \frac{90}{585} = \frac{2}{13} \approx 0.15. $$
*Say it in words.* Of 13 people with a positive letter, 2 have the illness and 11 do not.

*Check.* The other 9,415 letters say "negative", and 10 of these people are ill. That is about 1 in 940.
:::

Did you guess 90 or 95 percent? The healthy group is 99 times as large as the ill one. A small mistake in a huge group gives more letters than a good result in a tiny one.

Volumes B1, F7 and F4 use the same calculation for a rapid test, for an antibody and for false alarms among many experiments. Here a person has to understand it before a yes to the test means much.

::: proposition prop:f11-04-true-among-found (More people affected, more true letters)
Let a test have the sensitivity $s$ and the specificity $c$, the same for each person, with $0 < s \le 1$ and $0 \le c < 1$. Let $p$ be the share of people who are affected, with $0 \le p \le 1$. Then the share of true positives among all positives is
$$ v(p) = \frac{s\,p}{s\,p + (1 - c)(1 - p)}, $$
and $v$ rises strictly from $v(0) = 0$ to $v(1) = 1$ when $p$ rises from $0$ to $1$.
:::

In words: the same test gives letters that are worth more where more people are ill.

::: proof prop:f11-04-true-among-found
Take $N$ people. The affected ones are $Np$, and the test finds $Nsp$ of them. The others are $N(1 - p)$, and $N(1 - c)(1 - p)$ of them get a false positive. All positives together are the sum of both, and $N$ cancels in the fraction. This is the formula.

For $p = 0$ the denominator is $1 - c > 0$, so $v(0) = 0$. For $p > 0$ the term $sp$ is positive and the other term is not negative, so $v(p) > 0$. For $p = 1$ the second term is zero, and $v(1) = 1$.

Now take $p > 0$ and divide the numerator and the denominator by $sp$:
$$ v(p) = \frac{1}{1 + \dfrac{1 - c}{s}\left(\dfrac{1}{p} - 1\right)}. $$
When $p$ rises, $1/p$ falls. The factor $(1 - c)/s$ is positive and stays the same. So the denominator falls strictly, and the fraction rises strictly. Together with $v(0) = 0 < v(p)$ this holds for the whole range from $0$ to $1$.
:::

A computer can check this counting. It cannot check whether a letter is fair. Whether a thing is right is not a theorem. @fig:f11-04-thirteen-letters shows both.

::: figure fig:f11-04-thirteen-letters {fig=f11-04-thirteen-letters width=1 alt="Panel a: thirteen envelopes in rows of five, five and three. Two are filled: have the illness. Eleven are empty: do not have it. Panel b: a curve that rises from zero, steeply at first and then flat. Across: people who are ill, 0 to 50 percent. Upwards: positive letters that are true, 0 to 100 percent. Three points are marked: 1 percent gives 15, 10 percent gives 67, and 50 percent gives 95."}
(a) Thirteen people opened a letter that says "positive". (b) The same test in groups with more and more ill people, by the formula of the proposition. The numbers are made up.
:::

Follow the curve. In a group where 10 of 100 are ill, the share of true letters is $0.09/(0.09 + 0.045) = 2/3$. Where half are ill, it is about 95 percent. So "how good is the test?" is half of the question. The other half is "who takes it?" The share of ill people, the [[prevalence>]], comes back at the bedside in Volume H4.

::: simulation sim:f11-04-screen (How many positive results are true?) {sim=screen}
The program `screen` gives a test to 100,000 invented people, of whom 1 in 100 is affected. The test finds 90 of 100 affected people and clears 95 of 100 of the others. One expects 900 true positives, 4,950 false positives, 100 affected people who are missed and 94,050 correct negatives. So the share of true results among the positives is exactly $2/13$, about 15 of 100. In one run it was 883 of 5,791. The same test gives other shares in other groups of people. When 0.1 of 100 people are affected, 1.8 of 100 positives are true. For 10 of 100 the share is 66.7, and for 50 of 100 it is 94.7.

*What it leaves out.* The test is equally good for each person, and its two numbers are made up. The program does not know what a false alarm costs a person, or what an early answer can do for them. It cannot decide whether a test should be offered, or what a person should choose.

*What to change.* In the folder `sims`, run `go run ./F11/screen -second`. Each person with a positive result now has a second test, and 76.6 of 100 people who are positive two times are affected. But 190 affected people are missed and not 100. The program takes the two tests as independent. Two real tests are often not independent, because the cause of the first error can also cause the second one. Then the second test tells less.
:::

## What a fair letter tells

Did the people with the numbers stay away from the test? In Germany they did not: 72.4 percent took it or planned to, and 72.9 percent of the others. In a trial in Australia they did: 59 percent took the test, against 75 [@smith2010aid]. In both countries more of them made an *informed choice*, with good knowledge and in line with their own view of the test. In Germany it was 44.0 percent against 12.8 [@steckelberg2011].

A fair letter says neither "come" nor "stay away". It gives counts, always out of the same total:

1. how many of 1,000 people like you have the illness;
2. how many get a positive letter, how many of these are ill, and how many ill people are missed;
3. what happens after a positive letter, and what that can do to you;
4. how many live longer or better because of the test, and how many are harmed;
5. that you may say no, and that nobody will treat you worse for it.

How hard may a health service push? This is open. In 2010 an editorial by Bekker in a medical journal feared that more information may do harm when a test is known to save lives; we know it through the German paper [@steckelberg2011]. The strongest reason of this side is the Australian result: some who stay away may die of an illness that could have been found. Its hardest problem is that the reader cannot see which facts were left out. Steckelberg and co-workers hold that an invitation should inform and not persuade. Their strongest reason is that a healthy person is asked to take a small risk, and that only this person can weigh it. Their hardest problem is that even with the better text more than half did not reach an informed choice. New facts can show how many lives a test saves. How hard to push is a question of values.

This book gives no advice for or against any test. A doctor or a nurse can tell you the five points for your own case.

::: check chk:f11-04-other-half
A friend says: "The test is 90 percent sure, so my positive result is 90 percent sure." Answer in two sentences, with people and not with percent.
:::

::: check chk:f11-04-rarer
The same test is used for an illness that 1 of 1,000 people have. Without a calculation: is the share of true letters higher or lower than 2 of 13? Which sentence of the proposition tells you?
:::
