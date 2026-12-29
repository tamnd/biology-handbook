---
title: Summary
---

- A computer cannot throw. It works out pseudorandom numbers by a rule from the state that it keeps. In Go, `rand.New(rand.NewPCG(seed, 1))` makes a generator, and `IntN(6)+1` throws a die (@sec:a-machine-that-cannot-throw).
- The seed sets the first state. The same seed gives the same row. Choose it before you see the result, print it beside the result, and make the generator once for the whole program (@sec:the-seed-of-the-dice).
- A program with chance is tested with a fixed seed, many throws and limits at four standard deviations on each side of the expected count. What does not depend on chance is tested exactly (@sec:does-the-dice-program-work).
- `Shuffle` on a copy, and then the first `k` values, draws without putting back. `xs[dice.IntN(len(xs))]`, again and again, draws with putting back (@sec:samples-from-a-list).
- The bootstrap draws many resamples from the sample and looks at the spread of their results. The middle 95 percent of 10,000 sorted means form an interval. The variance of the bootstrap mean is $s^2/n$ (@sec:the-bootstrap-interval).
- It fails with few values, for the largest value, when values are not independent, and when the sample leans. More rounds repair none of this (@sec:when-the-bootstrap-fails).
- A hundred times as many throws make the share of hits ten times steadier (@sec:dice-across-scales).

@fig:f6-11-summary puts the chapter on one picture. Chapter 12, A small world, gives these dice to a whole population.

::: figure fig:f6-11-summary {fig=f6-11-summary width=1 alt="Three pictures. Plant: a seed with the number 11 and five dice on a stem. Draw again: a box with four penguins and an arrow to a second box, in which one stands twice and one is missing. Look at the spread: a hill with a bracket marked 95 percent. Below stand four warnings: few values, the largest value, one bird many times, a sample that leans."}
Cover the words and say what each part does. Then name an example for each of the four warnings.
:::

## New terms

| New term | Section |
| --- | --- |
| pseudorandom number, generator | @sec:a-machine-that-cannot-throw |
| random seed | @sec:the-seed-of-the-dice |
| bootstrap, resample | @sec:the-bootstrap-interval |

## Recall

Close the book and answer on paper. These questions go back to earlier chapters and to F4.

::: check chk:f6-11-recall
1. What does `copy` do that `again := xs` does not do? (Chapter 5, Many things.)
2. Why do you write down the expected answer of a test before you run it? (Chapter 6, Tests.)
3. What do you do with a row of a table in which the mass of a bird is missing? (Chapter 7, Files and tables.)
4. What happens to the standard error of a mean when the sample is four times as large? (Volume F4.)
5. What is the difference between a random sample and random assignment? (Volume F4.)
:::
