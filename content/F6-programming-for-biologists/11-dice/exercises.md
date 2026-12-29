---
title: Exercises
---

Predict first, then run. Each program with chance prints its seed. Where the text does not name a source, the numbers are made up.

::: exercise exr:f6-11-another-ring {level=1 kind=computation}
Work with pencil and paper.

1. Use the rule of @sec:a-machine-that-cannot-throw, `(5*number + 3) % 16`, and start with 2. Write down the next four numbers.
2. Now use `(4*number + 3) % 16`, and start with 1. What happens?
:::

::: exercise exr:f6-11-mean-of-the-die {level=1 kind=context}
A program throws a die 60,000 times and prints the mean of the throws. Each run gives a number near 2.5.

1. Which mean do you expect of a fair die with the faces 1 to 6?
2. Which line of the program is wrong, and how?
:::

::: exercise exr:f6-11-two-equal-groups {level=1 kind=context}
How far can two groups of ten plants differ by chance? A student lets the program make a generator with the seed 11 and draw ten heights for the first group. For the second group it makes a new generator with the seed 11 and draws ten heights by the same rule. The difference of the two means is 0.0 in each run, also with other seeds. Why? Repair the program in words.
:::

::: exercise exr:f6-11-mix-the-pots {level=1 kind=context compute=true}
Eight pots with bean seedlings have the numbers 1 to 8. Four shall stand in the light and four in the dark.

1. Write a program with the seed 42 that prints which pots go where. Use `Shuffle`.
2. Why is it a bad idea to run it with several seeds until the taller seedlings are spread "nicely"?
:::

::: exercise exr:f6-11-small-test {level=2 kind=computation compute=true}
How many peas does a test need to find the fault "one third in place of one quarter"? A test allows four standard deviations on each side of the right count.

1. Work out the limits for 80, 800 and 8,000 peas.
2. Write a program that forms the peas with the wrong chance $\frac{1}{3}$, 1,000 times for each of the three numbers, and counts how often the fault gets through the test.
:::

::: exercise exr:f6-11-weldons-patience {level=2 kind=estimation}
A die shows a five or a six with the chance 0.3377 in place of 0.3333. How many dice must you throw until the difference is four standard deviations? How many hours are that with twelve dice and ten seconds for each throw?
:::

::: exercise exr:f6-11-median-interval {level=2 kind=data compute=true}
Work out the 95 percent bootstrap interval of the *median* of our ten penguins, with 10,000 rounds and the seed 11.

1. Compare the width with the interval of the mean.
2. The medians of the resamples take only a few different values. Why?
:::

::: exercise exr:f6-11-all-27 {level=2 kind=computation compute=true}
Write a program with three loops, one inside another, that makes all 27 resamples of the leaves 1, 2 and 6 and prints the mean and the variance of the 27 means.

1. Does it need a seed?
2. How many resamples would there be for our ten penguins?
:::

::: exercise exr:f6-11-sprouted-seeds {level=2 kind=data compute=true}
On one tray 17 of 20 seeds sprouted, on another 20 of 20. Write a sprouted seed as 1 and the other kind as 0, so that the mean is the share.

1. Work out the 95 percent bootstrap interval of both shares, with the seed 11.
2. What does the interval of the second tray say about the next seed? Do you believe it?
:::

::: exercise exr:f6-11-read-the-cover {level=2 kind=data}
Look at the output of the program in @sec:when-the-bootstrap-fails, with 3 to 50 birds.

1. For which sample does the interval miss the true mean most often, and how often?
2. Each percentage comes from 2,000 samples. How large is its standard deviation if the true percentage is 95?
3. Is the interval with 50 birds worse than 95 percent, or could this be the play of chance?
:::

::: exercise exr:f6-11-three-whales {level=2 kind=context}
A report says: "We measured three whales. A bootstrap of one million rounds gave the mean length of the population with high precision, 12.1 to 12.9 m. It also gave the greatest length of the species, 13.0 m." Name three faults, and write one sentence that the data do support.
:::

::: exercise exr:f6-11-with-plant-food {level=3 kind=data compute=true}
Eight bean shoots got plant food and eight did not. Their heights in mm after two weeks (made-up numbers) are:

fed: 148, 162, 155, 171, 139, 166, 158, 150

plain: 141, 150, 137, 159, 146, 152, 133, 144

Write a program that gives the difference of the two means with its 95 percent bootstrap interval. How do you draw the resamples?
:::

::: exercise exr:f6-11-chicks-in-nests {level=3 kind=data compute=true}
Five nests were drawn by chance, and all four chicks of each were weighed. The masses in g (made-up numbers) are:

| Nest | Chicks |
| --- | --- |
| 1 | 410, 415, 405, 412 |
| 2 | 372, 380, 377, 369 |
| 3 | 398, 391, 402, 395 |
| 4 | 440, 436, 447, 441 |
| 5 | 385, 390, 379, 388 |

Work out the bootstrap interval of the mean mass twice. First draw 20 single chicks each time, then draw 5 whole nests each time. Which interval is the honest one?
:::

::: exercise exr:f6-11-orders-and-seeds {level=3 kind=derivation}
You deal out 25 pots by shuffling them, with a seed of the type `uint64`, which has 64 places for a 0 or a 1. In how many orders can 25 pots stand? Can each of them come out of this program? Does it matter for your experiment?
:::

::: exercise exr:f6-11-middle-square {level=3 kind=computation compute=true}
Von Neumann's rule, in small: take a number with two digits, square it, write the result with four digits (put zeros in front if needed), and keep the two digits in the middle. So 44 gives 1936 and then 93.

1. Go on from 44 by hand. Where does it end?
2. Start with 24. What happens?
3. Write a program that tries all starts from 0 to 99 and says how many of them end at 0.
:::
