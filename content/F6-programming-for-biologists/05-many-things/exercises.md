---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Predict on paper before you run anything. The numbers are made up unless the problem names a source.

::: exercise exr:f6-05-boxes-and-numbers {level=1 kind=computation}
A program has `heights := []int{12, 15, 9}` and then `heights = append(heights, 20)`. Say what each of these gives, or what goes wrong.

1. `len(heights)`
2. `heights[2]`
3. `heights[4]`
4. `heights[1:3]`
5. `heights[len(heights)-1]`
:::

::: exercise exr:f6-05-card-by-hand {level=1 kind=computation}
A map starts with `counts := map[string]int{"bee": 3, "fly": 1}`. Then the machine carries out four lines: `counts["bee"]++`, `counts["moth"] += 2`, `delete(counts, "fly")` and `n, ok := counts["fly"]`. Draw the card after each of the first three lines. What are `n` and `ok`?
:::

::: exercise exr:f6-05-which-container {level=1 kind=context}
Slice, map or struct? Choose one for each, or two together, and give the types.

1. The temperature of a pond, once an hour for a day.
2. For each kind of tree in a street, how many there are.
3. One leaf with its species, its length in cm and its number of teeth.
4. The leaves of a whole tree, each as in 3.
5. For each species, all the leaf lengths that were measured.
:::

::: exercise exr:f6-05-eight-times {level=1 kind=estimation}
A wood of one hectare has 60 kinds of plant. The slope of the line for woods of this region is about 0.25, fitted from 0.1 to 50 hectares. Estimate the number for 16 hectares in your head. For which area would you refuse to answer?
:::

::: exercise exr:f6-05-strange-names {level=2 kind=data}
A colleague left this function, and the names say little.

```go file=examples/F6/c05sol7/main.go region=strange
func f(xs []string) []string {
    m := map[string]bool{}
    ys := []string{}
    for _, x := range xs {
        if !m[x] {
            m[x] = true
            ys = append(ys, x)
        }
    }
    return ys
}
```

1. What does the function give for the row dove, sparrow, dove, egret, sparrow? Do it by hand, with the card `m` after each round.
2. Say in one sentence what the function does for a biologist, and give `f`, `m`, `xs` and `ys` better names.
3. Why does it not walk along the map at the end? The names are all there.
:::

::: exercise exr:f6-05-spoiled-record {level=2 kind=data}
This function gives the middle value of a row, which Volume F4 calls the median, when the number of values is odd.

```go file=examples/F6/c05sol8/main.go region=middle
func middle(xs []int) int {
    slices.Sort(xs)
    return xs[len(xs)/2]
}
```

The slice `week` holds the sparrows of seven days: 4, 7, 5, 9, 12, 0, 3. The program prints `middle(week)`, and after it `week[0]`, the count of the first day.

1. Predict the two numbers.
2. The middle value is right. What is wrong, and who will notice it?
3. Repair the function.
:::

::: exercise exr:f6-05-heavy-birds {level=2 kind=context}
Change the program of @sec:a-table-of-structs so that it keeps the flipper lengths of all birds heavier than \qty{3700}{g}, and prints how many there are and their mean flipper length. Use the function `mean`. Work out the answer by hand first, from the five birds.
:::

::: exercise exr:f6-05-commonest-first {level=2 kind=context}
The tally of @sec:a-map-from-name-to-count prints the names in the order of the alphabet. Make it print the commonest bird first. A map cannot be sorted, so where do you put the rows? Hint: a small struct with a name and a count.
:::

::: exercise exr:f6-05-smaller-squares {level=2 kind=data}
Somebody has only the plots of at most \qty{16}{m^2} from the table of @sec:species-and-area-by-program.

1. Change the program so that it leaves out the larger plots. How many rows are left?
2. What do the slope and the species for \qty{240}{m^2} become? The count was 27.
3. By how many percent is the forecast too high? The step from 16 to \qty{240}{m^2} is a factor of 15. What do you expect for the step to \qty{25}{km^2}?
:::

::: exercise exr:f6-05-claim-of-the-program {level=2 kind=context}
A newspaper writes: "A computer program shows that the forest of the valley, \qty{40}{km^2}, holds 2,300 species of plant. Researchers fitted a line through plots of up to \qty{100}{m^2}, and the line fits almost perfectly." Write three questions to the researchers. Which of them is the most important one, and why does the good fit not answer it?
:::

::: exercise exr:f6-05-append-surprise {level=3 kind=data}
Predict the output of this piece, run it, and explain it with a drawing of the boxes.

```go file=examples/F6/c05sol3/main.go region=part
week := []int{4, 7, 5, 9}
firstDays := week[:2]
firstDays = append(firstDays, 100)
fmt.Println(week)
```

Then change the first line of the piece to a row with only two values, 4 and 7, run it again, and explain the difference. Last, write the repair that works in both cases.
:::

::: exercise exr:f6-05-other-line {level=3 kind=data}
Gleason proposed another line for the squares: the number of species itself, and not its logarithm, against the logarithm of the area.

1. Change the program so that it fits this line. Only one of the two slices changes.
2. What does the line say for \qty{1}{m^2}, for \qty{240}{m^2} and for \qty{25}{km^2}?
3. The paper gives fewer than 100 species for the tract, with about 80 known. Which line comes nearer? Which one is nearer to the counts at 1 and \qty{240}{m^2}?
4. Does this prove that the second line is the right law? Say what you would need to see.
:::
