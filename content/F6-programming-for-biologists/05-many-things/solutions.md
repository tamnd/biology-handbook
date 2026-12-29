---
title: Solutions
---

## Are you ready?

::: answer chk:f6-05-ready
1. The number 5. Go counts from 0, so the six letters have the numbers 0 to 5.
2. It still holds 5. The function got a copy of the number.
3. The function could not do its work, and the error says why. The other result must not be used.
4. The sum of the squares of the vertical gaps between the points and the line.
:::

## Check yourself

::: answer chk:f6-05-numbers-of-boxes
The last box has the number 11, and the first has 0. With `seeds[12]` the program stops with `index out of range [12] with length 12`.
:::

::: answer chk:f6-05-empty-start
Before the loop: `heavy := []string{}`, a row with no box. Inside the loop, after the question about the mass: `heavy = append(heavy, name)`.
:::

::: answer chk:f6-05-shared-or-not
Both hold 7, because there is one row with two names. With `second := make([]int, 3)` and `copy(second, first)`, `first[0]` stays 3 and `second[0]` holds 7.
:::

::: answer chk:f6-05-part-by-numbers
`days[0:7]` has the boxes 0 to 6, which are the days 1 to 7. `days[7:14]` has the boxes 7 to 13, the days 8 to 14. Each has 7 boxes: the second number minus the first.
:::

::: answer chk:f6-05-two-zeros
The line that reads the map. If it has only one name on the left, as in `n := counts["great egret"]`, the zero may mean that the bird was never on the list. With `n, ok :=` the program can tell.
:::

::: answer chk:f6-05-which-form
For example `type plant struct` with the fields `species string`, `heightCentimetres float64` and `flowers bool`.
:::

::: answer chk:f6-05-question-in-the-loop
Two rows: the Adelie penguins with 3750 and \qty{3800}{g}. The chinstrap has \qty{3500}{g}, which is less than 3600, and the other two are gentoos.
:::

::: answer chk:f6-05-heaviest-first
Turn the two around: `return cmp.Compare(b.mass, a.mass)`. Now the function gives a number below 0 when `a` is the heavier bird.
:::

## Recall

::: answer chk:f6-05-recall
1. It carries out each instruction as it stands. It fills no gaps and does not guess.
2. A `float64` holds a number to about 16 digits in powers of two, and 0.1 is not one of these numbers. A small rest is left over.
3. 25 rounds, with `i` from 0 to 24.
4. A comment before the function, which begins with its name and says what it gives and when it returns an error.
5. The compiler finds the text `"12"` where a number is needed. It does not find a mass in kg in a box for g.
6. Because the raw record is the only thing that shows what was measured, and each later step can be done again from it.
7. A guess outside the range of the data. The line has no information there.
:::

## Problems

::: answer exr:f6-05-boxes-and-numbers
1: 4. 2: 9. 3: the program stops, index out of range. 4: a slice with 15 and 9. 5: 20.
:::

::: solution exr:f6-05-boxes-and-numbers
After `append` the row is 12, 15, 9, 20 with the numbers 0 to 3. So there is no box 4. The part `[1:3]` has the boxes 1 and 2 and leaves 3 out. `len(heights)-1` is 3, the number of the last box.
:::

::: answer exr:f6-05-card-by-hand
The card ends with bee 4 and moth 2. `n` is 0 and `ok` is `false`.
:::

::: solution exr:f6-05-card-by-hand
After line 1: bee 4, fly 1. After line 2: bee 4, fly 1, moth 2, because a name without a row counts as 0, and 0 + 2 is 2. After line 3: bee 4, moth 2. The fourth line asks for a name that has no row now, so it gives 0 and `false`.
:::

::: answer exr:f6-05-which-container
1 slice, 2 map, 3 struct, 4 slice of structs, 5 map with slices as values.
:::

::: solution exr:f6-05-which-container
1: `[]float64` with 24 values, because the hours have an order. 2: `map[string]int`. 3: a struct with a `string`, a `float64` and an `int`. 4: a slice of this struct. 5: `map[string][]float64`. The value of a map may be a slice, and `lengths[name] = append(lengths[name], cm)` makes a row longer.
:::

::: answer exr:f6-05-eight-times
About 120 kinds. You would refuse areas far outside 0.1 to 50 hectares.
:::

::: solution exr:f6-05-eight-times
$16^{0.25} = 2$, because 2 × 2 × 2 × 2 = 16. So sixteen times the area gives twice the kinds, $60 \times 2 = 120$. For a square metre, or for a whole country, the line is silent.
:::

::: answer exr:f6-05-strange-names
1: dove, sparrow, egret. 2: it gives each name once, in the order of the first sighting. 3: the order of a walk along a map is not fixed.
:::

::: solution exr:f6-05-strange-names
1. The card holds dove after round 1, and dove and sparrow after round 2. Round 3 changes nothing. After round 4 it holds dove, sparrow and egret, and round 5 changes nothing. A program with this row printed `3 [dove sparrow egret]`.
2. It makes the list of species of a walk, first seen first. Better names: `firstSeen`, `seen`, `sightings`, `species`.
3. A walk along the map would give the same names in an order that can change from run to run. The slice keeps the order of the first sightings.
:::

::: answer exr:f6-05-spoiled-record
1: 5 and 0. 2: the row of the caller has been sorted, so the days are lost. 3: sort a copy.
:::

::: solution exr:f6-05-spoiled-record
1. The sorted row is 0, 3, 4, 5, 7, 9, 12, and its middle value is 5. `slices.Sort` works on the row of the caller, so box 0 of `week` now holds 0.
2. The table no longer says which day had which count. Nobody will notice at once, because the median is right.
3. Three lines take the place of the sort: `sorted := make([]int, len(xs))`, then `copy(sorted, xs)`, then `slices.Sort(sorted)`. Take the middle of `sorted`. The repaired program printed 5 and 4.
:::

::: answer exr:f6-05-heavy-birds
4 birds, mean flipper length \qty{202}{mm}.
:::

::: solution exr:f6-05-heavy-birds
Start with `flippers := []float64{}`. In the loop, ask `if b.mass > 3700` and then write `flippers = append(flippers, b.flipper)`. After the loop, `m, err := mean(flippers)`. By hand, the birds with 3750, 4500, 3800 and \qty{5700}{g} stay. Their flippers are 181, 211, 186 and \qty{230}{mm}, the sum is 808, and a quarter of it is 202. The program printed 4 birds and 202.
:::

::: answer exr:f6-05-commonest-first
Put the rows of the map in a slice of small structs, and sort the slice by the count.
:::

::: solution exr:f6-05-commonest-first
Describe a type `line` with the fields `name string` and `count int`. Walk along the map with `for name, count := range counts` and write `lines = append(lines, line{name, count})`. Sort with `slices.SortFunc(lines, mostFirst)`, where `mostFirst(a, b line) int` returns `cmp.Compare(b.count, a.count)`. For four sparrows, two doves and one egret the program printed `[{tree sparrow 4} {spotted dove 2} {great egret 1}]`. Two birds with the same count can stand in either order.
:::

::: answer exr:f6-05-smaller-squares
1: 11 rows. 2: slope 0.366, and 33.5 species. 3: about 24 percent too high.
:::

::: solution exr:f6-05-smaller-squares
1. In the loop over the plots, write `if p.area > 16 { continue }` before the two lines with `append`. The rows from 1 to \qty{16}{m^2} are 11.
2. The program printed a slope of 0.366 and 33.5 species for \qty{240}{m^2}.
3. $33.5 / 27 = 1.24$, so the forecast is 24 percent too high after a step of 15 times. The gap grows with the distance, and the step from \qty{16}{m^2} to \qty{25}{km^2} is more than a million times. This line gives about 2,300.
:::

::: answer exr:f6-05-claim-of-the-program
The most important question is about the range: what do you know of areas larger than \qty{100}{m^2}?
:::

::: solution exr:f6-05-claim-of-the-program
For example: How many species are known from the whole region, from lists and collections? On what range was the line tested, and did you try it on a larger area with a known answer? How were the plots placed? The valley is 400,000 times larger than the largest plot. A good fit says that the line describes the plots, and it says nothing about the ground between \qty{100}{m^2} and \qty{40}{km^2}. The squares of Gleason fitted well too, and the forecast was more than ten times too high [@gleason1922].
:::

::: answer exr:f6-05-append-surprise
It prints `[4 7 100 9]`. The value 5 of the third day is gone. With only two values in the row, `week` keeps 4 and 7.
:::

::: hint exr:f6-05-append-surprise
Draw the small box of `firstDays`: it says 2 boxes, but the row under it has four. Is there a box behind the second one that `append` can use? In the second case there is none, so `append` must take a new row. For the repair, make a row of your own first, copy the two values into it, and append to that. The book's repaired program printed `[4 7 5 9]`.
:::

::: answer exr:f6-05-other-line
It gives 1.7 species for \qty{1}{m^2}, 24.6 for \qty{240}{m^2} and 72.8 for \qty{25}{km^2}. It comes nearer for the tract. At 1 and \qty{240}{m^2} the two lines miss the counts by similar amounts at the large end, and the second is far worse at the small end.
:::

::: hint exr:f6-05-other-line
Append `p.species` in place of `math.Log(p.species)`, and take away `math.Exp` at the end, because the answer is already in species. The paper gives 56 for the tract, because it took the slope from the two ends of the table and not from all 19 points. So two good methods and one table give 56 and 73. What would you need: other places, larger squares, and a forecast that was written down before the count?
:::
