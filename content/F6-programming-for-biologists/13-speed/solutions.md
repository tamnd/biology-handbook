---
title: Solutions
---

## Are you ready?

::: answer chk:f6-13-ready
1. `ACA`, the letters 4, 5 and 6, counted from 0.
2. Whether the map has a row for this word.
3. `TGTAATC`. A read can come from either strand, and the file of the genome holds only one of them.
4. With known answers from small cases that you did by hand, and with rules that must hold for each input.
5. The mean and the standard deviation, or the median and the range.
:::

## Check yourself

::: answer chk:f6-13-by-hand
Three comparisons, and the place 0. The word fits at once, and the function returns the first place. It does not come to the second one at 7.
:::

::: answer chk:f6-13-four-rounds
$200 \times 199/2 = 19{,}900$, and $400 \times 399/2 = 79{,}800$. Twice the birds, about four times the work.
:::

::: answer chk:f6-13-which-shape
The longest read needs one walk, so the steps grow as $n$. The two most similar reads need all pairs in the plain method, so the steps grow as $n^2$.
:::

::: answer chk:f6-13-price-of-order
No. To make the table you walk along the genome once and also store each word. For one question a walk without a table is less work.
:::

::: answer chk:f6-13-largest-saving
With faster comparing: 5 + 8 + 15 = 28 s. With faster reading: 0.5 + 80 + 15 = 95.5 s.
:::

::: answer chk:f6-13-share-the-work
Each keeps the longest read of its own share. At the end one place receives five reads and takes the longest of them.
:::

::: answer chk:f6-13-hands-limit
6 + 54/6 = 15 minutes. No number of workers gets below 6 minutes.
:::

::: answer chk:f6-13-does-it-pay
You save 30 minutes each week, so 8 hours are back after 16 weeks. If you only start the program and then do other things, you save almost none of your own time, and it may never pay.
:::

## Recall

::: answer chk:f6-13-recall
1. The order is not fixed and may differ from one walk to the next.
2. You know it from another way: by hand, from a published value, or from a rule. It does not come from the program itself.
3. The chance that the letter is wrong is 1 in 100.
4. Because only the raw file shows what was measured, and each step can be repeated from it.
5. It gives the same series of random numbers, so the reader gets the same result.
6. Four times as many.
7. The first hundred may share something, such as place or time. A random sample gives each thing the same chance.
:::

## Problems

::: answer exr:f6-13-slide-by-hand
18 comparisons, and the place 5.
:::

::: solution exr:f6-13-slide-by-hand
At the places 0 to 4 the word fits in two letters and fails at the third, so each place costs 3 comparisons. At place 5 all three letters fit. This makes 6 × 3 = 18. In a genome with mixed letters most places fail at the first letter. Here each place fails as late as it can.
:::

::: answer exr:f6-13-count-the-rounds
20, 100 and 45. For 20: 40, 400 and 190.
:::

::: solution exr:f6-13-count-the-rounds
1: two loops one after the other add up, 10 + 10. 2: a loop in a loop multiplies, 10 × 10. 3: the inner loop has 0, 1, 2 and so on up to 9 rounds, and the sum is 10 × 9/2 = 45. When $n$ doubles, the first doubles, the second grows four times, and the third grows 190/45 = 4.2 times. For large $n$ the third comes close to four.
:::

::: answer exr:f6-13-doubling-time
For 20,000 values: about 4 s, 8 s and a little more than 0.02 ms. For a million: 200 s, 20,000 s and 0.03 ms.
:::

::: solution exr:f6-13-doubling-time
A million is 100 times 10,000. A grows as $n$, so 2 × 100 = 200 s. B grows as $n^2$, so 2 × 10,000 = 20,000 s, about five and a half hours. C needs 14 looks for 10,000 values, 15 for 20,000 and 20 for a million. So its time grows from 0.02 to about 0.02 × 20/14 = 0.03 ms.
:::

::: answer exr:f6-13-which-tool
1 walk, 2 map, 3 sorted list, 4 walk.
:::

::: solution exr:f6-13-which-tool
1: each penguin must be seen once, so nothing is better than a walk. 2: many questions of the kind "is it there?" to one table. This is the work of a map. 3: a map has no order and cannot say what comes next. In a sorted list the neighbour stands one box further. 4: one walk costs less than any preparation.
:::

::: answer exr:f6-13-longest-part
The loop over all pairs. The program can come down to 60 s. With the picture only, to 190 s.
:::

::: solution exr:f6-13-longest-part
If the loop took no time, 20 + 30 + 10 = 60 s would remain. If the picture took no time, 200 - 10 = 190 s would remain. The loop also grows with the square of the data, so next year it will be a still larger part.
:::

::: answer exr:f6-13-stranger-program
1: it counts the plants that stand in both lists. 2: 1.6 billion. 3: with a map, see the solution. 4: the line that adds 1 to the count. The version of the stranger would be wrong too.
:::

::: solution exr:f6-13-stranger-program
1. A good name is `countShared(garden, park []string)`, with `shared` in place of `n`.
2. 40,000 × 40,000 = 1,600,000,000 comparisons.
3. Make `inGarden := map[string]bool{}` and write `inGarden[name] = true` for each name of the garden. Then walk along the park, and do `shared++` whenever `inGarden[name]` is true. These are 40,000 + 40,000 steps. For a garden with daisy, clover, nettle and dandelion and a park with clover, plantain and daisy, both versions printed 2.
4. The line `shared++` would count this plant twice. The loop in the loop has the same weakness: it finds the plant once for each time that `b` names it. The two versions agree also when they are both wrong, so a test against the slow version does not find this fault.
:::

::: answer exr:f6-13-missing-words
1: `AC`, `CC`, `TA` and `TT`. 3: `for low <= high`. 4: a test that looks for each word of a short list.
:::

::: solution exr:f6-13-missing-words
1. The first look is at `GT` and the second at `CA` or `TG`. These three are found. For the other four words only one card is left, with `low` equal to `high`, and the loop ends before it looks at this card. The program printed `true` for `CA`, `GT` and `TG` only.
2. Here `high` is the last card that is still in the game, and not the one behind it. So `low == high` means one card, and not none.
3. Write `for low <= high`.
4. Test each word of a list with seven words, and also a list with one word and an empty one. Faults at the edges are frequent, as Chapter 3 told.
:::

::: answer exr:f6-13-all-places
The places 8 and 10. The order of growth stays the same.
:::

::: solution exr:f6-13-all-places
Do not return at the first fit. Instead write `places = append(places, place)` there, go on, and return `places` after the loop. For `GAT` the program printed `[0 7]`, and for `ATA` it printed `[8 10]`. These two places share the letter A at place 10. The walk now always goes to the end of the genome, also when the word stands at the start. So the steps still grow in step with the length.
:::

::: answer exr:f6-13-extra-reads
One read that stands there $k$ times gives $k - 1$ repeats, but $k(k-1)/2$ pairs.
:::

::: solution exr:f6-13-extra-reads
Make a copy, sort it with `slices.Sort`, and let `i` go from 1 to the end. Add 1 whenever `order[i] == order[i-1]`. For `ACG`, `ACG`, `ACG` there are 2 repeats and 3 pairs. The read with 59 copies gives 58 repeats and 1,711 pairs. So a few reads with many copies make most of the pairs. The number 324 is easier to understand: 676 different reads remain. Sort a copy, because `slices.Sort` changes the row of the caller.
:::

::: answer exr:f6-13-word-length
1: 256 and 65,536. 2: 12 or 16 letters. 3: more than 16 letters.
:::

::: solution exr:f6-13-word-length
1. $4^4 = 256$, and all of them occur in lambda, none at one place only. $4^8 = 65{,}536$, which is more than the 48,495 places in the genome. Yet only 30,349 of these words occur, because some come several times by chance.
2. With 12 letters 48,169 of 48,330 words have one place, and with 16 letters all have. A shorter word is less often spoiled by a wrong letter in the read. So 16 finds more reads than 25, and 12 still more if you check the rest of the read afterwards.
3. With 16 letters there are about as many possible words as places, so many words would come twice by chance. Each further letter makes four times as many words. With 20 letters there are $1.1 \times 10^{12}$ words, about 350 for each place. Chance is then a small problem. True repeats in the genome remain, and no word length of this size removes them.
:::

::: answer exr:f6-13-shared-map
No. It is a data race, and a run without a message can be wrong too. Give each goroutine its own map, and add the maps in one place.
:::

::: solution exr:f6-13-shared-map
"A run that ends without a message does not have to be right, because counts can be lost in silence. All eight workers change one map, and the makers of Go say that this is not safe. Let each worker fill a map of its own and send it through a channel. One loop at the end takes the eight maps and adds them. Then run the tests with `-race`."
:::

::: answer exr:f6-13-four-thirds
$1 + 1/4 + 1/16 + \dots = 4/3$. Yes, it agrees.
:::

::: solution exr:f6-13-four-thirds
The first letter is always compared. The second is compared only if the first fits, with the chance 1/4. The third needs two fits, with the chance 1/16, and so on. The sum of the series with the factor 1/4 is $1/(1 - 1/4) = 4/3$. The word has 25 letters, so the series stops there, but what is missing is far too small to see. A million letters have 999,976 places, and 4/3 of this is 1,333,301. The program counted 1,333,320 as the mean of 20 words.
:::

::: answer exr:f6-13-read-a-benchmark
The difference is 5 %, and one run of each does not show that it is real.
:::

::: solution exr:f6-13-read-a-benchmark
Repeat both benchmarks, for example ten times each with `-count 10`, in turn and on a quiet machine. Compare the spread with the difference, as in Volume F4. If the 5 % stay, ask what they are worth: 60 more lines are 60 more places for a fault. For a program that runs for a second, keep the short one.
:::

::: answer exr:f6-13-your-own-clock
A table with one row for each part, the largest gain that each part can give, and a decision with its reason.
:::

::: hint exr:f6-13-your-own-clock
Use `start = time.Now()` before each part and print `time.Since(start)` after it. The first run of the day is often the slowest, because the file is not in the memory yet. When one part takes less than 1 ms, use a benchmark for it. "Nothing to do" is a good result.
:::

::: answer exr:f6-13-table-and-growth
The walk and the making of the table both grow in step with the length, and the look-ups stay almost the same.
:::

::: hint exr:f6-13-table-and-growth
Make the genome with a fixed seed, as in Chapter 11, Dice. The time of the walk for one word is $w$, and the time to make the table is $t$. If a look-up costs almost nothing, the table pays when the number of words is larger than $t/w$. For lambda our times give the order of size: 559 ms for 1,000 reads, and 65 ms for the table. So the table pays after about 120 reads.
:::
