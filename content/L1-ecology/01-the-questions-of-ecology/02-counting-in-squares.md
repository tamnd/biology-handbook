---
title: Counting in squares
---

On the grassy bank between two rice fields grows a small plant with purple flowers. There are too many to count them all before dark. So you take a frame of string, one metre on each side, lay it down and count what is inside. Then you lay it down again somewhere else. Such a counting square is called a [[quadrat>]].

The first squares hold 0, 7, 0 and 1 plants. How much difference is normal, and when does the difference itself tell you something?

## Three fields with the same mean

@fig:l1-01-three-patterns shows three fields. Each has 32 plants, and each is cut into 16 squares. So the mean is 2 plants for each square in all three.

::: figure fig:l1-01-three-patterns {fig=l1-01-three-patterns width=1 alt="Three square fields, each cut into 16 equal squares by thin lines, with 32 dots for plants in each. Panel a, even: two dots in each small square, in regular rows. Panel b, random: the dots are scattered, one small square has 6 dots, one has none, and the others have 1 to 3. Panel c, clumped: the dots stand in two dense groups, four small squares hold 10, 9, 6 and 5 dots, two hold 1, and ten are empty."}
Three made-up fields with 32 plants each and a mean of 2 plants in a square. (a) Even. (b) Each plant was put down by chance. (c) In clumps. The mean cannot tell them apart.
:::

The mean is blind to the difference that your eye sees at once. To measure it, make a list. How many squares hold no plant, how many hold one, and so on?

| Plants in a square | Squares, even | Squares, random | Squares, clumped |
| --- | --- | --- | --- |
| 0 | 0 | 1 | 10 |
| 1 | 0 | 6 | 2 |
| 2 | 16 | 4 | 0 |
| 3 | 0 | 4 | 0 |
| 5 | 0 | 0 | 1 |
| 6 | 0 | 1 | 1 |
| 9 | 0 | 0 | 1 |
| 10 | 0 | 0 | 1 |

The column for the random field answers the first question of your prediction. When chance puts the plants down, only about a quarter of the squares hold exactly the mean. Chance does not spread things evenly. It makes empty places and small crowds.

The number that measures the spread is the [[variance]]: take the distance of each count from the mean, square it, add up, and divide by the number of squares less one. For the even field each distance is 0, so the variance is 0. For the random field the work looks like this.

| Count | Distance from the mean of 2 | Squared | Squares with this count | Product |
| --- | --- | --- | --- | --- |
| 0 | 2 below | 4 | 1 | 4 |
| 1 | 1 below | 1 | 6 | 6 |
| 2 | 0 | 0 | 4 | 0 |
| 3 | 1 above | 1 | 4 | 4 |
| 6 | 4 above | 16 | 1 | 16 |
| Sum | | | 16 | 30 |

The variance is $30/15 = 2.0$. That is the same as the mean. For the clumped field the sum is 180 and the variance is $180/15 = 12$, six times the mean.

This field was picked because it fits so exactly. But the rule behind it is no accident.

::: model mod:l1-01-random-squares (Plants put down by chance) {lean="none: a small computation with expected values, left as an exercise of this chapter"}
*Assumptions.* A field is cut into $m$ equal squares, and $n$ plants stand in it. Each plant is in any square with the same chance, whatever the other plants do.

*Result.* The mean count is $n/m$. Over many such fields, the variance of the counts is on average also $n/m$. So the variance divided by the mean is about 1.

*Where it fails.* In real fields seeds fall near the mother plant, soil differs from step to step, and large plants shade out small ones near them. Each of these breaks one of the two assumptions.
:::

So the [[variance-to-mean-ratio]] is a ruler for pattern. It is near 1 when each plant stands without regard to the others. It is below 1 for an even field and above 1 for clumps. Check the limit: with all 32 plants in one square the variance is 64, and the ratio is 32.

How far from 1 is far? Chance moves the ratio too. A short Python run for this chapter threw 32 points on 16 squares 100,000 times. The middle 95 percent of the ratios lay between 0.47 and 1.8, and the largest of all was 4.0. The ratio of 6 in our clumped field did not come up once.

::: simulation sim:l1-01-quadrat (Squares on three fields) {sim=quadrat}
The program `quadrat` throws squares on three fields and counts the plants in each square. The numbers are made up: each field is 100 m by 100 m and has 4 plants on each square metre. In the first field chance picks the place of each plant. In the second the plants stand in families of 10, close round a middle that chance picks. In the third the ground is cut into cells of half a metre, with one plant in each. The program throws 1,000 squares of one metre and writes the counts to `sims/L1/quadrat/out/`. The mean is close to 4 in all three fields: 3.93, 4.01 and 3.95. The variances are far apart: 3.86, 19.27 and 1.28. The variance divided by the mean is 0.98 for chance, 4.81 for families and 0.32 for the even field. The exact values are 1.00, 4.97 and 0.31.

*What it leaves out.* The ground is the same at each place. In a real field wet spots make clumps too, so a ratio above 1 does not say what made the clumps. The person who counts misses no plant, and a square can fall anywhere.

*What to change.* In the folder `sims`, run `go run ./L1/quadrat -squares 20`, and then the same with `-seed 2`. The ratio of the first field is now 1.02 and then 1.43, so a ratio from 20 squares says little. Then run it with `-size 0.2`, which throws squares of 20 cm. Before you look, say if such small squares can still see the families.
:::

## Sixteen squares of self-heal

The purple flower on the bank could be self-heal, *Prunella vulgaris*. In 1932 A. R. Clapham printed counts of this plant in 16 squares of one metre each. The mean was 24 plants, and the variance was 565.3 [@krebs2017].

::: example ex:l1-01-self-heal (Reading the sixteen squares)
The ratio is $565.3/24 = 23.6$. With 16 squares, chance gives ratios up to about 1.8. So the plants stand in strong clumps.

The clumps also make the mean unsure. Its [[standard-error]] is the square root of the variance divided by the number of squares: $\sqrt{565.3/16} = 5.9$ plants. If the plants stood at random, the variance would be 24, and the standard error would be $\sqrt{24/16} = 1.2$ plants. The clumps make the same work five times less exact.
:::

Volume L5 shows how to lay the squares so that the mean is fair. Here another question matters more. What does the clump tell you about its *cause*?

## A pattern does not name its cause

Self-heal creeps. A stem that touches the ground takes root, so young plants stand near old ones. That makes clumps. But seeds that fall near the mother make clumps as well. And if the bank is damp in some places and dry in others, plants gather in the damp places. Three causes, one pattern.

So a count answers "is there something to explain?" and never "what explains it?". To tell the causes apart, find something that they predict differently. If the plants creep, then dig up two neighbours and look for the stem between them. If damp ground is the cause, then the damp places without a mother plant must also fill up when you sow there. More squares of the same kind cannot do that.

Now take the frame outdoors.

::: lab lab:l1-01-one-square-metre (One square metre in four seasons) {kind=activity kit=kitchen hazard=1 minutes=60 days=4 season=any replicates=4 people=none control="a second square on another kind of ground, counted on the same day"}
*Question.* What lives on one square metre near you, and how does the list change through the year?

*Your prediction.* Write down before you go: how many kinds of living thing will you find, and which will be most abundant? Will the second square share more than half of them?

::: safety
Choose a place away from cars, motorbikes and water, on public ground or with the owner's permission. A child goes with an adult. Look with your eyes and a pencil, not with your fingers, and never put a hand into a hole or under a stone, because of snakes, scorpions and stinging ants. Touch no snails, no droppings and no dead animals. Wear long clothes and closed shoes against ticks and mosquitoes, and a hat, and take water. Go away slowly from an unknown dog. Do not go out in great heat, and go indoors at the first thunder. Eat nothing that you find, and wash your hands afterwards.
:::

*You need.* Four metres of string and four small stones, paper and pencil, a watch, and a phone for photographs if you have one.

*Steps.*

1. Choose two kinds of ground: the foot of a wall or a street tree, a lawn, a grassy bank beside a rice field. Lay the string as a square of one metre on each. Do not choose the richest spot. Take ten steps from the path, with your eyes on the horizon, and lay it where you stop.
2. Draw the square and mark in it what does not move: stones, tufts, bare soil, a wall.
3. For ten minutes, write down each kind of living thing. A name is good, and "small red ant, 3 mm" is good enough. Make one photograph of each kind.
4. Divide the square into 16 small ones with your eyes. For one plant that is common, write its count in each of the 16.
5. Count the ants that cross one side in one minute. Do it three times.
6. Come back in each season, to the same square, at the same time of day.

| Date, time, weather | Square | Kinds of plant | Kinds of animal | Most abundant kind | Ants in one minute | Variance divided by mean |
| --- | --- | --- | --- | --- | --- | --- |
| | first | | | | | |
| | second | | | | | |

*What the numbers say.* Work out the ratio from step 4. If it is above 1.8, name two causes that could make the clumps, and one look that would tell them apart.

*What could be wrong.* Ten minutes of one observer miss what is small, what hides and what comes at night. Two squares do not stand for two kinds of ground: to compare lawns with walls you need many of each, chosen by lot.

*Leave the place as it was.* Pick nothing, turn no stone, take the string home and carry nothing living to another place.

*Keep the record.* If you share it leave out your home and the names of people, and hide the place of a rare species. If you are under 13, keep it on paper.

*Next.* Keep this square, and ask of it in later chapters what eats what and where its energy comes from.
:::

::: check chk:l1-01-same-mean
Two banks have a mean of 5 plants for each square metre, from 16 squares. The variance is 5.5 on the first and 60 on the second. What can you say about each bank, and what can you not say?
:::
