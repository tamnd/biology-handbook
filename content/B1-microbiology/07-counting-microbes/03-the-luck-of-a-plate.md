---
title: The luck of a plate
---

William Sealy Gosset was a brewer at Guinness in Dublin. A brewery must know how much yeast goes into the beer, so somebody has to look through a microscope and count it. Gosset wanted to know how far such a count can be trusted. He published the answer in 1907, and signed it "Student" [@student1907].

Student's question fits every plate and every grid of this chapter. If nobody makes a mistake, how much do two counts of the same well-mixed liquid differ?

## 400 squares of yeast

::: evidence ev:b1-07-students-squares (How unequal are equal squares?)
*Question.* If cells are spread by chance, some squares of a grid get more and some fewer. By how much? Theory says that chance follows the pattern of Poisson.

*Method.* Student counted the yeast cells in 400 small squares that together covered one square millimetre. He did this for four liquids, from thin to thick [@student1907].

*Control.* The comparison is with a calculation. Theory needs one number from the count, the mean, and then foretells how many squares have 0, 1, 2 cells and so on. If cells pushed each other away, the squares would be too equal. If they stuck together, there would be too many empty and too many crowded ones.

*Result.* In the thickest liquid the squares held from 1 to 12 cells, with a mean of 4.68. The standard deviation was 2.11, and theory gives $\sqrt{4.68} = 2.16$. The number of squares with each count lay close to the calculated one, as @fig:b1-07-luck shows.

*Rules out.* That an uneven count needs a careless counter or a badly mixed liquid. Chance by itself makes one square with 1 and another with 12.

*Open.* The pattern holds while cells land one by one. Student warned that the error grows when cells hang together in clumps.
:::

::: figure fig:b1-07-luck {fig=b1-07-luck width=1 alt="Two panels. Panel a, a bar chart: the horizontal axis is the number of yeast cells in a square, from 0 to 12, and the vertical axis the number of squares, from 0 to 90. The bars have the heights 0, 20, 43, 53, 86, 70, 54, 37, 18, 10, 5, 2 and 2. Dots for the calculated numbers lie close to the bar tops. Panel b, a graph: the horizontal axis is the number of colonies on a plate, from 10 to 1,000, and the vertical axis the error in percent, from 0 to 35. One curve, chance, falls from 32 at 10 to 3 at 1,000. The other curve, colonies that hide others, rises from near 0 to 26. The range from 30 to 300 is shaded."}
Luck in a count. (a) Yeast cells in 400 squares: bars are the counts of Student, dots the calculated pattern of Poisson for a mean of 4.68. Drawn from the table in [@student1907]. (b) Two errors of a plate. Chance is the standard deviation in percent of the count. The second curve comes from a model with made-up sizes: colonies with middles closer than \qty{1}{mm} look like one, on a plate \qty{82}{mm} across.
:::

## Where the square root comes from

In Volume F1 you met two facts about a small count that chance rules. The spread is about the square root of the mean, and the share of empty cases is $e$ to the power of minus the mean. Now you can see why the first is true. You need one idea from G1, the [[binomial-distribution]], and one from F4, that variances of independent things add.

::: proposition prop:b1-07-count-spread (The spread of a count) {lean="none: a sum of the variances of independent cells, proved in the text; a tie to Lean can come later"}
A liquid holds $n$ cells. Each of them lands in the counted part with the same chance $p$, whatever the others do. Then the count has the mean $np$ and the variance $np(1-p)$. When the counted part is a small share of the liquid, the variance is nearly the mean, and the standard deviation nearly $\sqrt{np}$.
:::

::: proof
Follow one cell. It adds 1 to the count with chance $p$, and 0 otherwise. On average it adds $p$. The square of what it adds is also 1 or 0, with the same chances, so the mean of the square is $p$ too. Its variance is the mean of the square minus the square of the mean, $p - p^2 = p(1-p)$.

The count is the sum over $n$ such cells. The means add to $np$. Because the cells do not influence each other, the variances add as well, to $np(1-p)$. If $p$ is small, $1-p$ is nearly 1. For a plate that gets a hundredth of a millilitre from a cup, $p$ is so small that no count could show the difference.
:::

The condition does the work here: whatever the others do. In a clump the cells land together, and then the proof fails and the spread grows.

::: example ex:b1-07-hundred-and-ten (A count of 100)
*How sure is it?* One plate shows 100 colonies. The standard deviation is about $\sqrt{100} = 10$, a tenth of the count. About 95 of 100 such counts lie within two standard deviations of the mean. So the mean is probably between 80 and 120.

*A thinner tube.* The plate of the next tube shows 10. Now the standard deviation is $\sqrt{10} = 3.2$, about a third of the count.

*More plates.* Three plates of the first tube show 100, 92 and 111 colonies. Together that is a count of 303, with a standard deviation of $\sqrt{303} = 17.4$, or 5.7 percent. To make the error half as large you need four times as many colonies.
:::

It does not matter whether 100 colonies sit on one plate or on ten. Student said it in this way: the accuracy depends on the number of cells that you count, and not on how thin the liquid is.

The first question of your prediction has its answer now. After a first plate of 100, the other three can well have 88, 104 and 115. Three plates with 100, 100 and 100 would be a reason to ask who counted.

## Why 30 to 300?

Many books say: count plates with 30 to 300 colonies. Panel (b) of @fig:b1-07-luck shows where such a rule comes from.

*Below.* With 30 colonies the standard deviation is $\sqrt{30} = 5.5$, or 18 percent. With 10 it is 32 percent. A thin plate is an honest plate with a loud voice of luck.

*Above.* On a full plate colonies run into each other, and two that touch are counted as one. They also share the food, so late ones stay small or do not appear. In our model a plate with 300 colonies loses 8 of every 100, and the error goes in one direction, always too low. More plates do not cure it.

Between the two there is a window, and its edges are a choice and no law of nature. Robert Breed and W. D. Dotterrer looked at 1,435 plates from the testing of milk in 1916. Plates with more than 40 and fewer than 200 colonies agreed best [@breed1916; @otoole2016]. Diane Tomasiewicz and co-workers did the test again with 65 samples of raw milk and proposed 25 to 250 [@tomasiewicz1980]. If you meet another window in another book, ask how large the colonies were.

## What does nothing mean?

A plate without a colony does not say "zero cells". It says "none in the part that I looked at". The second fact of F1 tells how much that is worth. If the mean is 3, the chance of an empty plate is $e^{-3} = 0.05$, one in twenty. So an empty plate makes a mean above 3 unlikely, and says no more.

::: example ex:b1-07-nothing-in-100 (Nothing in 100 millilitres)
The World Health Organization asks that *E. coli* must not be detectable in any sample of \qty{100}{mL} of drinking water [@who2017water]. This bacterium lives in the gut. Where it turns up, something from a gut has reached the water.

*Suppose* a water had 3 such cells in every 100 millilitres on average. Then one sample in twenty would show none, by luck.

*Suppose* it had 1 for each 100 millilitres. Then $e^{-1} = 0.37$, more than one sample in three, would show none.

*So* one clean sample is weak news. That is why waterworks take samples again and again, and look at the whole way of the water from the spring to the tap.
:::

::: simulation sim:b1-07-plates (Ten thousand plates from one culture) {sim=plates}
The program `plates` starts with 100 million living cells of *E. coli* K-12 in a millilitre. It thins them five times by ten and puts a tenth of a millilitre on a plate. Each cell goes with the pipette by chance, whatever the others do. It does this 10,000 times, each time with a new dilution series. The counts have a mean of 99.95 and a variance of 100.8, so the variance is equal to the mean, up to luck. The standard deviation is 10.04. The first five plates have 99, 106, 123, 113 and 102 colonies, and nobody made a mistake. Of 100 plates, 96.1 have from 80 to 120 colonies. One tube earlier the mean is 1,000 and the standard deviation 31. One tube later they are 10 and 3.2. The results are in `sims/B1/plates/out/`.

*What it leaves out.* Colonies that touch are still counted as two. No cells hang together in chains, and each living cell makes a colony. The volumes are exact.

*What to change.* In the folder `sims`, run `go run ./B1/plates -pipette 5`. Each volume now has an error of 5 percent. The mean stays at 100, but the standard deviation grows to 15.8. Then change `-seed` and look at the first five plates again. What would you say about a person who always reports 100?
:::

::: lab lab:b1-07-count-the-colonies (Count the colonies) {kind=data data=drawn-plates minutes=60}
*Question.* A program has spread a made-up cup of water on five plates. It knows how many cells were in a millilitre. How close can you get from the plates?

*Your prediction.* Look at @fig:b1-07-lab-plates for ten seconds. Write down which plate you would trust most, and a first guess for the cells in a millilitre.

*Work.* You need the figure, a pencil and a calculator. For steps 4 and 5 you need the table `data/B1/drawn-plates/extract/colonies.csv` and a table program. There is nothing living in this lab, so it needs no safety rule. Do not open `fetch.py` before the end, because the truth stands in it.

1. Each plate got \qty{0.1}{mL} of the tube that is written under it. Count the colonies on B1, B2 and B3. Put a dot on each one that you have counted.
2. Work out the CFU in a millilitre from each of the three plates. Then add the three counts and work out one better number. Give its standard deviation.
3. Count plate C, and work out its number and its standard deviation. Does it fit?
4. Count plate A as well as you can. Then count its rows in the table, where colonies cannot hide each other. How many did you miss?
5. Which of your numbers would you print, and with how many digits?

*What you should see.*

| Plates | Counted | Standard deviation of the count | Your number for a millilitre |
| --- | --- | --- | --- |
| B1, B2, B3 together | near 100 | near 10 | between 300,000 and 400,000 |
| C | a few | as large as half the count, or more | anywhere |
| A by eye | far fewer than the table has | small | too low |

*What could be wrong.* You may count two colonies that touch as one, on the B plates too. The program put the cells one by one and evenly over the plate. Real cells come in chains, and a real plate is often thicker at the rim.

*Next.* You may spread ten more plates of one tube. Which tube do you take, and what will your standard deviation be?
:::

::: figure fig:b1-07-lab-plates {fig=b1-07-lab-plates width=1 alt="Five round plates with drawn colonies. Plate A, from the tube one hundredth, is crowded with several hundred spots, and many touch. Plates B1, B2 and B3, from the tube one thousandth, have some dozens of separate spots each. Plate C, from the tube one ten-thousandth, has two spots."}
Five plates of one made-up cup, drawn by a program. Each got \qty{0.1}{mL}. The data are in `data/B1/drawn-plates/`.
:::

::: check chk:b1-07-lab-truth
Do this after the lab, for the answer tells the truth behind the plates. How many standard deviations is your number from B1 to B3 away from it?
:::

Counting takes days for a plate and an hour for a grid. A growing culture does not wait. For that there is a way that takes a second.
