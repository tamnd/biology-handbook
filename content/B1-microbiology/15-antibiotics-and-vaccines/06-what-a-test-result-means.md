---
title: What a test result means
---

A strip of paper lies on a table and has two lines. The test says "positive". So are you ill? Most people would answer yes, and add: "The test is right in 95 of 100 cases, so I am 95 percent sure." That sentence has two mistakes in it. With beans and a table you can find both.

## Two ways to be right, two ways to be wrong

A test can fail in two ways. It can miss somebody who is ill, and it can ring the alarm for somebody who is well. So there are two numbers for how good it is.

::: definition def:b1-15-sensitivity (Sensitivity and specificity) {lean="none: names for two shares that are measured"}
The *sensitivity* $s$ of a test is the share of ill people for whom it is positive. The *specificity* $c$ is the share of well people for whom it is negative.
:::

Both are measured on people whose state is known from a better and slower test. And both start from the person: *given* that somebody is ill, what will the test say? But you sit in front of the strip and ask the other way round: *given* that the test is positive, am I ill? These are two questions, and the answers can be far apart. All dogs have four legs. Not all that has four legs is a dog.

## A thousand people

Take a made-up test with $s = 0.90$ and $c = 0.95$, and a town where 2 of every 100 people have the illness. The test is offered to 1,000 people, whether they feel ill or not.

- 20 people are ill. The test finds 18 of them and misses 2.
- 980 people are well. It is negative for 931 of them and positive for 49, because $980 \times 0.05 = 49$.

So 67 people hold a positive strip, and 18 of them are ill. That is 27 of 100. Nearly three of every four alarms are false, with a test that is good.

Now take the same test into the waiting room of a doctor. The people there have a fever and a cough, and 30 of every 100 have the illness. Of 1,000 such people 300 are ill, and the test finds 270. Of the 700 well people 35 get a false alarm. Now 270 of 305 alarms are true, which is 89 of 100. The strip is the same, and so are the lines on it. The people are others (@fig:b1-15-thousand-people).

::: figure fig:b1-15-thousand-people {fig=b1-15-thousand-people width=1 alt="Two fields of 1,000 small marks. Left, the town: 2 open rings are ill people who are missed, 18 filled dots are ill people who are found, 49 crosses are false alarms, the rest are pale dots. Below: 67 alarms, 18 true. Right, the waiting room: 30 open rings, 270 filled dots, 35 crosses. Below: 305 alarms, 270 true."}
The same test on 1,000 people of a town and on 1,000 people in a waiting room. Each dot is a person. Compare the dark dots (ill, alarm) with the crosses (well, alarm). Numbers made up.
:::

Where does the difference come from? The false alarms come out of the *well* people. In the town there are many well people, so even a small share of them is a crowd. It covers the few who are ill.

## The proposition

The same thing for any test and any group.

::: proposition prop:b1-15-true-among-positive (How many positive tests are true)
In a group the share $p$ of the people have an illness. A test has the sensitivity $s$ and the specificity $c$, the same for each person. Let at least one of the two products $s p$ and $(1 - c)(1 - p)$ be larger than 0. Then the share of the positive tests that are true is
$$
\frac{s p}{s p + (1 - c)(1 - p)} .
$$
:::

::: proof prop:b1-15-true-among-positive
Let the group have $N$ people. Then $N p$ of them are ill and $N(1 - p)$ are well.

Among the ill the share $s$ gets a positive result. These are the true alarms, $N s p$ in number.

Among the well the share $c$ gets a negative result, so the share $1 - c$ gets a positive one. These are the false alarms, $N (1 - c)(1 - p)$ in number.

Nobody else is positive. So there are $N s p + N(1 - c)(1 - p)$ positive tests. By the assumption this is more than 0, and we may divide by it. The share of true ones is
$$
\frac{N s p}{N s p + N(1 - c)(1 - p)} = \frac{s p}{s p + (1 - c)(1 - p)} ,
$$
because $N$ cancels.
:::

The number is also called the [[predictive-value>|predictive value]] of a positive result. Whoever knows probability (Volume F4) sees Bayes' rule in it.

*Where it fails.* Take away "the same for each person", and the formula no longer holds. A test finds an illness more easily when there are many microbes, so $s$ is larger in people who are badly ill than in people at the beginning. Then a sensitivity that was measured in a hospital is too good for a town. No proof can tell you which $s$, $c$ and $p$ belong to the person at the table. That has to be measured.

Three things can be read off the formula. When $p$ is small, the false alarms win, however good the test looks. When $c = 1$, there are no false alarms, and each positive result is true for any $p$ above 0. And for a rare illness a better specificity helps far more than a better sensitivity.

## A sore throat

Now real numbers. Most sore throats come from viruses, and no antibiotic helps there. Some come from *Streptococcus pyogenes*. A rapid test looks for a piece of the wall of this bacterium on a swab that a doctor or nurse has taken.

::: example ex:b1-15-throat (Who has the bacterium?)
Many studies together gave for this test in children $s = 0.856$ and $c = 0.954$ [@cohen2016]. Among children who come to a doctor with a sore throat about 37 of every 100 carry the bacterium [@shaikh2010].

*The positive result.* With $p = 0.37$:
$$
\frac{0.856 \times 0.37}{0.856 \times 0.37 + 0.046 \times 0.63} = \frac{0.3167}{0.3167 + 0.0290} = 0.92 .
$$
Of 100 positive tests about 92 are true.

*The negative result.* Of 1,000 children $1{,}000 \times 0.63 \times 0.954 = 601$ are free of the bacterium and test negative, and $370 \times 0.144 = 53$ have it and are missed. So 601 of 654 negative results are true, again 92 of 100.

*The same test for well children.* About 12 of every 100 well children carry the bacterium without any illness. With $p = 0.12$ the share of true results is 0.72. And even the true ones say only "it is there". They do not say "it makes you ill".
:::

The proposition counts whether the *thing that the test looks for* is there. A child can have a virus in the throat that hurts and streptococci that sit there quietly. The test is then positive and true, and still the antibiotic will not end the sore throat. So a doctor does not test everybody. Questions and a look into the throat come first, and they raise $p$. In your third prediction you had the town of this section. The answer is 27 of 100.

A test like this one also guards the medicines. Each sore throat that turns out to be a virus is a course of antibiotics that nobody takes, and one selection less. If you hold a positive test in your hand one day, or a negative one and feel ill, the next step is the same: ask a doctor.

::: check chk:b1-15-second-test
In the town of 1,000 people the 67 with an alarm are tested again with another test that has the same $s$ and $c$ and makes its mistakes independently. What share of the second alarms is true? Take $p$ from the first round.
:::

::: check chk:b1-15-all-negative
A box in a shop has a "test" that is always negative. The seller says it is right for 98 of 100 people in the town. Is that true? Give its $s$ and $c$.
:::
