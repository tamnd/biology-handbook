---
title: Species and area, by program
---

Go back to the open land between the aspens. Two squares that lie side by side have more kinds of plant than one, but not twice as many, because most names of the second square are on the list already. Gleason put the 240 squares together in groups, counted the kinds in each group, and took the mean [@gleason1922]. Here is the whole table. A `plot` is a struct with two fields, `area` in m^2 and `species`, the mean number of species:

```go file=examples/F6/c05aspen/main.go region=plots
plots := []plot{
    {1, 4.375}, {2, 5.817}, {3, 6.9}, {4, 7.6}, {5, 8.208},
    {6, 8.95}, {8, 9.667}, {10, 10.333}, {12, 11.25},
    {15, 12.25}, {16, 12}, {20, 12.917}, {24, 13.5},
    {30, 15.125}, {40, 16.167}, {60, 19.75}, {80, 20},
    {120, 23.5}, {240, 27},
}
```

Groups of 2 squares had 5.817 species on average. Now read down the table with a doubling in mind. From 1 to \qty{2}{m^2} the number grows by a factor of 1.33, and from 120 to \qty{240}{m^2} by 1.15. In between, most doublings give a factor near 1.25. A doubling of the area multiplies the number of species by about the same factor, again and again. Volume L8 studies this pattern as the [[species-area-relationship>]].

## Why logarithms

"The same factor for each doubling" is hard to see in a plot of the numbers, which bends. The natural logarithm makes a line of it. You need one property: when a number is multiplied by some factor, its logarithm grows by a fixed step. Each doubling of the area adds 0.693 to its logarithm, from 1 to 2 as well as from 120 to 240. So if each doubling also adds a fixed step to the logarithm of the number of species, the points lie on a line. In Go the tool is `math.Log`.

The [[scatter-plot]] in @fig:f6-05-aspen has the logarithms on both axes. The points come close to a line. Volume F4 gave you the [[regression-line]] and its rule, [[least-squares]]: with $x$ and $y$ for the two measurements and $\bar{x}$, $\bar{y}$ for their means, the slope is

$$ b = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2}, \qquad a = \bar{y} - b \bar{x}. $$

## A function that fits a line

The formula has two sums, so it becomes a loop with two boxes, `top` and `bottom`. `mean` is the function of @sec:a-list-of-species-in-a-slice.

```go file=examples/F6/c05aspen/main.go region=fit-line
// fitLine gives the line of least squares through some points.
func fitLine(xs, ys []float64) (slope, start float64, err error) {
    mx, errX := mean(xs)
    my, errY := mean(ys)
    if errX != nil || errY != nil || len(xs) != len(ys) {
        return 0, 0, fmt.Errorf("%d xs and %d ys", len(xs), len(ys))
    }
    top, bottom := 0.0, 0.0
    for i := range xs {
        dx := xs[i] - mx
        top += dx * (ys[i] - my)
        bottom += dx * dx
    }
    if bottom == 0 {
        return 0, 0, fmt.Errorf("all xs are equal, so no line")
    }
    slope = top / bottom
    return slope, my - slope*mx, nil
}
```

The results have names here. The word `start` stands for $a$, the height of the line where $x$ is 0. The function also asks questions before it answers. Is there any value at all? Do the two slices have the same length? If all areas are equal, `bottom` is 0, and no line can be drawn. Then the function says so and gives no number.

Do the loop by hand once, with three points that lie on a line: $x$ is 1, 2, 3 and $y$ is 5, 7, 9. The means are 2 and 7. After the three rounds `top` holds 2, then 2, then 4, and `bottom` holds 1, then 1, then 2. The slope is 4 / 2 = 2, and the start is 7 - 2 × 2 = 3. Check it at the first point: 3 + 2 × 1 = 5.

## The plants of the aspen land

Now the squares. The program builds two slices with the logarithms and calls `fitLine`. At the end `math.Exp` undoes the logarithm, so that the answer comes out in species again.

```go file=examples/F6/c05aspen/main.go region=fit
logAreas, logSpecies := []float64{}, []float64{}
for _, p := range plots {
    logAreas = append(logAreas, math.Log(p.area))
    logSpecies = append(logSpecies, math.Log(p.species))
}
slope, start, err := fitLine(logAreas, logSpecies)
if err != nil {
    fmt.Println(err)
    return
}
fmt.Printf("slope %.3f, start %.3f\n", slope, start)
for _, area := range []float64{1, 240, 25e6} {
    species := math.Exp(start + slope*math.Log(area))
    fmt.Printf("%.0f m^2: %.1f species\n", area, species)
}
```

```text file=examples/F6/c05aspen/session.txt region=run
$ go run .
slope 0.333, start 1.559
1 m^2: 4.8 species
240 m^2: 29.5 species
25000000 m^2: 1390.7 species
```

::: example ex:f6-05-twice-the-area (Twice the area, how many more species?)
The slope is 0.333. On the line, a doubling of the area multiplies the number of species by $2^{0.333} = 1.26$. So twice the ground gives about a quarter more species, and not twice as many. To get twice as many species you need eight times the ground, because $8^{0.333} = 2.0$.
:::

Next, compare the line with the counts. For \qty{1}{m^2} it says 4.8, and the count was 4.375. For \qty{240}{m^2} it says 29.5, and the count was 27.

The last line of the output is the answer to the question at the start of the chapter: 1,391 species on \qty{25}{km^2}, which are 25 million square metres. Can this be true? The paper that has the table also has the answer. The tract covers not less than \qty{25}{km^2}, and it has fewer than 100 species, of which about 80 were known [@gleason1922]. The program is wrong by a factor of more than ten.

::: figure fig:f6-05-aspen {fig=f6-05-aspen width=1 alt="Number of species against area, both axes with steps of a factor of ten. Nineteen dots climb from 4.4 species at 1 square metre to 27 at 240, close to a solid line. The line goes on dashed to 25 million square metres, where it stands at 1,391 species. A bar at the same area reaches from 80 to 100 species."}
The 19 rows of the table and the line of the program. Inside the range of the squares (tint) the line describes the plants. At \qty{25}{km^2} it says 1,391 species, where the paper gives fewer than 100.
:::

There is no fault in the code. The fault is in the question. The largest group of squares had \qty{240}{m^2}, and we asked about an area that is a hundred thousand times larger. This is [[extrapolation]], and Volume F4 warned you of it: outside the range of the data the line is a guess that wears the clothes of a result. A plant cannot come onto the list if it does not grow in the region. The line does not know the region.

Gleason wrote the paper to make this point. A year before, Olof Arrhenius had published such a formula from squares near Stockholm [@arrhenius1921], and Gleason took the formula at its word: for one square kilometre of pine wood it gave 33,000 species. There were no computers, and the mistake was there already.

So add the range to the answer whenever you print a line: "0.333, from squares of 1 to \qty{240}{m^2}". The rows of this table are nested, too: the square metre is part of the two square metres. So they are not nineteen independent facts, and we give no interval for the slope.

## The lab: squares of string

Now measure your own piece of ground, with squares that lie inside one another as in @fig:f6-05-lab-squares.

::: figure fig:f6-05-lab-squares {fig=f6-05-lab-squares width=1 alt="Five squares on a lawn share one corner with a peg, with sides of 0.25, 0.5, 1, 2 and 4 metres. Small plants of six shapes grow in them. A table gives the new kinds of each square, 2, 1, 1, 1 and 1, and the running total 2, 3, 4, 5, 6."}
Five squares with one common corner. Search the smallest first. For each larger one, write down only the kinds that are new, and add them up. The plants and the counts of this drawing are made up.
:::

::: lab lab:f6-05-species-and-area (Species and area in a park) {kind=home kit=kitchen adult=true hazard=1 minutes=90 replicates=3 number=45 people=none control="the same squares on ground of a second kind, such as a mown lawn beside a strip that nobody mows"}
*Question.* By which factor does the number of plant kinds grow when the area grows four times?

*Your prediction.* Write down the number of kinds that you expect in one square metre and in sixteen.

::: safety
Go with someone, tell someone at home where you are and when you will be back, and go in daylight. A child goes with an adult. Choose a public park or your own garden, follow the rules of the park, and ask the owner before you step on private land. Stay away from roads, slopes and water. Go home at thunder, and stay out of the heat of midday. Wear closed shoes and long trousers against ticks, mosquitoes and thorns, and look over your skin after the walk. If you find a tick, follow the advice of the health service of your country. Look before you put your hand into grass: leave snakes, insects' nests and dogs in peace, and step round dog waste and broken glass. Do not taste any plant, and do not touch one that you suspect to sting or burn. Wash your hands at the end.
:::

*You need.* Seventeen metres of string or a long tape, five pegs or stones, a ruler, paper and pencil, and a phone or camera if you have one. At home, the program of this section.

*Steps.*

1. Choose a place without rare plants and nests. Write down the date and the kind of ground, for example "lawn, mown".
2. Put a peg at one corner. Lay a square with sides of \qty{0.25}{m} from it.
3. Search it from above. Give each kind of plant a line in your list. A name is not necessary: "round leaf, hairy" will do, with a small drawing. The same kind must get the same name each time.
4. Make the square larger from the same corner: \qty{0.5}{m}, \qty{1}{m}, \qty{2}{m}, \qty{4}{m}. Each time, search the new part and add only the kinds that are not on the list.
5. Do steps 2 to 4 at two more places on the same ground, and then at three places on the ground of the second kind.
6. Take the mean number of kinds of the three places for each area, once for each kind of ground.
7. Copy the program into a new folder, put your areas and means into the slice `plots`, and run it. Leave out the area of \qty{25}{km^2}.

| Area (m^2) | Place 1 | Place 2 | Place 3 | Mean |
| --- | --- | --- | --- | --- |
| 0.0625 | | | | |
| 0.25 | | | | |
| 1 | | | | |
| 4 | | | | |
| 16 | | | | |

*What the numbers say.* If your slope is $b$, four times the area gives $4^b$ times as many kinds. Compare the two kinds of ground. Then plot the logarithms on paper and look whether the points bend.

*What could be wrong.* A square with no plant has no logarithm: `math.Log(0)` does not give a number that you can use, so note the empty square and start with the next area. Two kinds of grass without flowers may look like one. A plant on the edge must be in or out by a rule that you wrote down before.

*Another way.* If you cannot go out, use a photograph of a piece of ground, taken by yourself from straight above and with a ruler in it. Draw the squares on the print. Small plants under others will be missing, so do not mix the two methods in one line.

*Leave.* Take the string, the pegs and all rubbish with you. Pick nothing and dig out nothing. The list stays with you. Do not publish the place of a rare plant or of your home.

*Next.* Go back in another season, to the same place. Which part of the answer changed? (The handbook has not tried this lab outdoors yet.)
:::
