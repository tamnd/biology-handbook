---
title: Exercises
---

::: exercise exr:f9-07-first-in-print {level=1 kind=data}
Use @tbl:f9-07-dates.

1. Which paper was the first in print with a known day?
2. How many days passed between the arrival and the print of the German paper of de Vries? How many for the first paper of Correns?
3. A book writes: "De Vries was first, because his paper names the law and Correns came later." Which two different things does the word "first" mix up here?
:::

::: exercise exr:f9-07-one-plant {level=1 kind=computation}
The first of the ten plants that Mendel lists for the form of the seed had 45 round and 12 wrinkled seeds [@mendel1866].

1. Find the expected counts for 3 to 1.
2. Calculate $\chi^2$.
3. Compare it with its mean.
:::

::: exercise exr:f9-07-five-characters {level=1 kind=computation}
Two parent stocks of peas differ in five characters. Their hybrid is allowed to pollinate itself.

1. How many equally likely pairs, how many kinds of offspring and how many pure kinds does @prop:f9-07-mendels-series give?
2. Which share of the kinds is pure? Which share of the plants is pure?
3. Why are the two shares not the same?
:::

::: exercise exr:f9-07-stevens-sentence {level=1 kind=context}
Read again the sentence of Stevens that is quoted in @sec:stevens-and-the-small-chromosome.

1. Which facts must be true so that she can write it?
2. Does the sentence say that the small chromosome is the cause? Find the word on which this hangs.
3. Name one thing that the sentence does not show about other animals.
:::

::: exercise exr:f9-07-who-found-it {level=1 kind=data}
Use @tbl:f9-07-finders.

1. Which share did Morgan find himself?
2. The report calls Rawls, Hoge, Stark and Tice Miss or Mrs. Which share did these four find together?
3. Why is it unsafe to say that the other names all belong to men?
:::

::: exercise exr:f9-07-test-done-twice {level=2 kind=data}
Mendel tested 100 plants with green pods and found 60 of mixed offspring and 40 that bred true. He did the test again and found 65 and 35 [@mendel1866]. The rule says 2 to 1.

1. Calculate $\chi^2$ for each test.
2. Add the counts of the two tests and calculate $\chi^2$ again.
3. What would a reader have thought if Mendel had printed only the second test?
4. Was the first test in fact a bad one? Compare with the mean.
:::

::: exercise exr:f9-07-two-seeds-by-hand {level=2 kind=derivation}
Check @prop:f9-07-mean-of-chi-square for $n = 2$ seeds and the chances $\frac34$ and $\frac14$.

1. Write the three results that two seeds can give, with their chances.
2. Calculate $\chi^2$ for each.
3. Find the mean.
4. Which part of the proof would fail if the second seed always had the same form as the first? Find the mean of $\chi^2$ for that case.
:::

::: exercise exr:f9-07-look-nice {level=2 kind=computation}
Call a trial "nice" when its $\chi^2$ is so small that 1 honest trial in 4 would give such a value. A gardener repeats a trial until it is nice, and she reports only the nice one.

1. What is the chance that at least one of two trials is nice? Of three?
2. How many trials does she need so that the chance is above 90 percent?
3. She writes in her paper: "The fit is so good that chance gives a better one in only 1 of 4 cases." What must she add?
:::

::: exercise exr:f9-07-who-read-it {level=2 kind=estimation}
Estimate how many people between 1866 and 1899 may have read Mendel's paper to the end.

1. Start from the 115 partners of the society. Guess how many people looked through a volume in each place, which share stopped at a paper on hybrids, and which share of these read the algebra.
2. Add the readers of the forty reprints.
3. Compare with the printed traces in @fig:f9-07-mentions. Which of your guesses is the weakest?
:::

::: exercise exr:f9-07-wilsons-bugs {level=2 kind=computation}
Wilson gives these numbers for body cells [@wilson1905]. In *Protenor* the female has 14 chromosomes and the male 13. In *Lygaeus* both have 14, and the male has one small partner.

1. For each bug, find the number of chromosomes in the eggs and in the two kinds of sperm.
2. Say for each which sperm gives a female.
3. McClung had guessed that the sperm with the accessory chromosome gives a male. Does *Protenor* agree?
4. Wilson says that the first type may come from the second. What would have to happen to the small chromosome?
:::

::: exercise exr:f9-07-rank-the-sources {level=2 kind=context}
You want to know whether Bateson read Mendel's paper in the train on 8 May 1900. Put these sources in the order of their strength, and give one reason for each place. The first, the third and the fourth are invented for this problem.

1. A diary of a passenger with the entry "8 May. B. read an old paper on peas all the way to London."
2. The memoir of his wife, printed in 1928.
3. A letter of Bateson dated 10 May 1900 that tells a friend what he read, with no word on where.
4. A newspaper of 1950 that tells the story of the train.
:::

::: exercise exr:f9-07-better-of-two {level=3 kind=derivation}
For an honest trial the p-value is equally likely to lie anywhere between 0 and 1. Pires and Branco suppose that a trial with a p-value below $\alpha$ was done once more, and that the larger of the two p-values was reported [@pires2010].

1. Show that a reported p-value is below $x$ with the chance $x^2$ when $x$ is below $\alpha$.
2. Show that for $x$ above $\alpha$ the chance is $x - \alpha + \alpha x$.
3. Take $\alpha = 0.2$. Of 84 comparisons, how many should have a p-value below 0.05 if all trials are honest, and how many under this rule?
4. What would you look for in the p-values to tell this rule from a gardener who invents numbers close to the ratio?
:::

::: exercise exr:f9-07-one-formula {level=3 kind=derivation}
Show that for two classes with the chances $p$ and $1-p$ we have $\chi^2 = \frac{(O_1 - np)^2}{n p (1-p)}$.

1. Start from the two parts of the sum. How far does the second class miss when the first misses by $d$?
2. Use the formula for the 5,474 round seeds among 7,324.
3. Use it to show in one line that the mean of $\chi^2$ is 1.
:::

::: exercise exr:f9-07-an-honest-plan {level=3 kind=context}
Your friend plans to test with seeds of a hybrid pea whether flower colour splits 3 to 1. Write a plan of ten lines at most that a critic like Fisher could not attack. Say how many seeds she sows, who counts, what she does with doubtful plants, when she stops, and what she prints. Then name one point where your plan costs more than Mendel's way.
:::

::: exercise exr:f9-07-credit-line {level=3 kind=context}
Write the paragraph of a school book that tells who found out how chromosomes and sex go together, in at most 90 words. Check each half-sentence against @tbl:f9-07-two-reports and @sec:stevens-and-the-small-chromosome. Then a classmate marks each claim as "in the sources", "reasonable, but not in the sources" or "wrong".
:::
