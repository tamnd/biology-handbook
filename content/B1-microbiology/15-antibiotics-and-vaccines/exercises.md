---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Where a problem gives made-up numbers, it says so.

::: exercise exr:b1-15-which-target {level=1 kind=context}
For each finding name the most likely target of the antibiotic.

1. In sugar water the bacteria become balls and live. In plain water they burst.
2. The cells make no new protein, but they still copy DNA into RNA.
3. The cells leak at once, also when they do not grow.
4. The cells grow again when folate that they can take up is added to the broth.
:::

::: exercise exr:b1-15-read-the-mice {level=1 kind=data}
Use @fig:b1-15-mice.

1. How many of the 50 treated mice of panel (a) were alive after 10 days?
2. On which day would somebody who looked only at the treated mice have called the first test a full success?
3. What does panel (a) say that panel (b) does not?
:::

::: exercise exr:b1-15-rings {level=1 kind=computation}
Use the made-up curve of @ex:b1-15-halving: a disc of \qty{6}{mm}, 64 units at its rim, half as much after each \qty{3}{mm}.

1. How wide is the ring for bacteria that 4 units stop?
2. A ring is \qty{12}{mm} wide. Which concentration stops these bacteria?
3. A strain changes so that its ring shrinks from 24 to \qty{12}{mm}. By which factor has the stopping concentration grown?
:::

::: exercise exr:b1-15-four-flasks {level=1 kind=context}
Four flasks hold growing *E. coli* K-12: (a) plain broth, (b) plain broth with penicillin, (c) sugar water, (d) sugar water with penicillin. Predict what a microscope shows in each. Which flask shows that sugar water by itself does not turn rods into balls?
:::

::: exercise exr:b1-15-bad-day {level=1 kind=data}
The control strain of a laboratory should have a ring of 19 to \qty{23}{mm} (made-up numbers). Today it has \qty{15}{mm}. A patient's strain has \qty{13}{mm}, and it counts as sensitive from \qty{14}{mm}.

1. May the laboratory call the patient's strain "not sensitive"?
2. Name two things that could have made all rings smaller.
:::

::: exercise exr:b1-15-each-day {level=1 kind=estimation}
1. In 2021 about 1.14 million deaths were attributable to resistance. How many is that a day?
2. Give the smallest and the largest number a day that the interval allows.
3. Is it honest to write "3,123 people a day"?
:::

::: exercise exr:b1-15-two-tests {level=2 kind=computation}
A made-up illness is found in 5 of every 100 people of a town. A test has a sensitivity of 0.80 and a specificity of 0.98.

1. Make a table for 1,000 people and find the share of positive tests that are true.
2. In the waiting room of a doctor 40 of 100 people have the illness. Do the same.
3. You may improve one number to 0.99, the sensitivity or the specificity. Which one do you choose for the town?
:::

::: exercise exr:b1-15-when-equal {level=2 kind=derivation}
In the race of @cmp:b1-15-race there are $S = 10^9 \times 10^{-t}$ sensitive cells after $t$ hours and $R = 10 \times 2^t$ resistant ones.

1. Show that both are equal when $20^t = 10^8$, and find $t$.
2. How many hours pass until the resistant cells are 1,000 million?
3. Suppose there are 1,000 resistant cells at the start instead of 10. By how many hours does the answer of part 2 change? What does this say about the number of bacteria at the start of a treatment?
:::

::: exercise exr:b1-15-courses-saved {level=2 kind=computation}
Take 1,000 children with a sore throat and the numbers of @ex:b1-15-throat. Suppose, as a model, that each child with a positive test gets an antibiotic and no other child does.

1. How many courses are given? How many fewer is that than when all 1,000 get one?
2. What is the price of this rule, in children who are missed?
:::

::: exercise exr:b1-15-half-lives {level=2 kind=estimation}
A person has 16 times as much antibody against tetanus as is needed for protection, in made-up units. The antibody falls to half in 11 years.

1. After how many years is only the needed amount left?
2. Another person begins with 4 times as much. After how many years?
3. The antibody against measles falls to half in about 200 years. What does the same calculation give, and what does the answer tell you?
:::

::: exercise exr:b1-15-seven-of-eleven {level=2 kind=data}
In Levy's study 7 of 11 people on the farm had at least two samples with mostly resistant bacteria, and 3 of 24 neighbours.

1. Write both as shares.
2. A critic says that farm families are near to animals anyway, and that the feed has nothing to do with it. Which further comparison on the farm would answer them?
3. What does the study leave open, since there was one farm?
:::

::: exercise exr:b1-15-design-a-trial {level=2 kind=context}
In a village half of the people received a vaccine of their own free will. A year later the illness was seen in 2 of 100 with the vaccine and in 6 of 100 without it.

1. Give a reason, other than the vaccine, that could cause such a difference.
2. How would you design the study so that this reason falls away? Say who gets what, and who knows it.
3. Why is a placebo not always allowed when a good vaccine exists already?
:::

::: exercise exr:b1-15-best-group {level=3 kind=derivation}
Let $s$ and $c$ be fixed with $s > 1 - c$ and $c < 1$. Write $f(p)$ for the share of positive tests that are true.

1. Show that $f(p) > p$ for each $p$ between 0 and 1. In words: a positive result always makes the illness more likely than before.
2. What happens when $s = 1 - c$? What kind of test is it?
3. Find the $p$ at which one half of the positive tests are true, and work it out for $s = 0.90$ and $c = 0.95$.
:::

::: exercise exr:b1-15-next-vanished {level=3 kind=context}
Choose one of these: measles, polio, rabies, tetanus, influenza. Make a table with the questions of @sec:what-a-vaccine-teaches: does it live only in people, can each case be seen, does the vaccine last, is there a way to break the chain? Give a source for each answer. Could it vanish, and what stands in the way?
:::

::: exercise exr:b1-15-headline {level=3 kind=data}
Find a newspaper article about resistance to antibiotics that has a number in it, and the study behind it. Is the number attributable or associated? What is the interval? Which year and which countries? Write a headline that is true and still short.
:::
