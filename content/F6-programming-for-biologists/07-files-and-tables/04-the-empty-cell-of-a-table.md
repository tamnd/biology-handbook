---
title: The empty cell of a table
---

Go back to nest number 2 on Torgersen. One bird, N2A1, weighs \qty{3250}{g}. The other, N2A2, stood on the pebbles too, with a heart, two flippers and a mass. We know that it had a mass. We do not know which.

A cell for such a bird needs a sign that says "nobody knows". The penguin table writes NA, "not available". Other tables leave the cell empty, or write a dash, or `-999`. Karl Broman, a statistician, advises to fill each cell and to use one code for the holes. Then a reader sees that the gap is meant and not forgotten [@bromandataorg]. A number such as `-999` is a poor code, because a program can add it up.

::: definition def:f6-07-missing-value (Missing value) {lean="none: a term of data handling, not a statement of mathematics"}
A **missing value** is a value that exists or could exist, and that the table does not know. The cell holds a sign for this, such as `NA`, and never a number.
:::

A missing value is not a zero. A nest box with 0 eggs was opened, and it was empty. A nest box with NA was not opened. The first is a result, the second is a hole. @fig:f6-07-missing-map shows all the holes in six columns of the penguin table.

::: figure fig:f6-07-missing-map {fig=f6-07-missing-map width=0.95 alt="A map of 344 rows and six columns with a dark dash for each missing cell. Beak, flipper and mass have two dashes each, at the same two rows. Sex has 11, nitrogen 14 and carbon 13."}
Where the holes are. Each dash is one cell with NA. Two birds have no measurement at all, and more birds have no sex or no value from the blood. Data from the penguins of the Palmer Archipelago [@horst2020].
:::

The holes are few, and most of them have a reason. The two birds without a flipper length are the same two that have no mass: these adults were not sampled. For other birds the column of comments says "Not enough blood for isotopes." or "Sexing primers did not amplify.", which means that the test for the sex gave no answer. Why a value is missing is itself a piece of the data.

## What a zero does to a mean

Do the first four adults of the table by hand. Their masses are 3,750 g, 3,800 g, 3,250 g and NA. Three masses add up to 10,800 g. For three measured birds, the mean is 10,800 / 3 = 3,600 g. If the hole counts as 0, there are four values, and the mean is 10,800 / 4 = 2,700 g. One false zero pulls the mean down by 900 g.

None of the three measured birds weighs less than 3,250 g, and the false mean is 2,700 g. Would a program do such a thing? See what `ParseFloat` gives for each of the four cells:

```go file=examples/F6/c07zero/main.go region=means
// twoMeans adds up the same cells once. Then it divides by the
// number of cells, and by the number of measured birds.
func twoMeans(cells []string) (naIsZero, naLeftOut float64) {
    sum, measured := 0.0, 0
    for _, cell := range cells {
        mass, err := strconv.ParseFloat(cell, 64)
        fmt.Println(mass, err)
        sum += mass
        if err == nil {
            measured++
        }
    }
    return sum / float64(len(cells)), sum / float64(measured)
}
```

```text file=examples/F6/c07zero/session.txt region=run
$ go run .
3750 <nil>
3800 <nil>
3250 <nil>
0 strconv.ParseFloat: parsing "NA": invalid syntax
2700 3600
```

Look at the fourth line. For `NA` the function gives two things: the number 0 and an error that says why. The first three cells give their number and `<nil>`, which means no error. The 0 is not an answer. The error is the part that counts. A program that skips the check takes the 0 for a mass. The last line holds the two means that you did by hand.

In the whole table 2 of 344 birds have no mass. Counted as zeros, they move the mean from 4,201.8 g to 4,177.3 g. This fault is worse than the penguin of 200.9 g, because 4,177.3 g looks perfectly sound. Nobody would see it. So test the error each time you turn a text into a number, and never let a cell become a number by itself.

::: check chk:f6-07-empty-text
You add an empty cell `""` to the four cells in `main`. Predict the new line of the output, and predict what happens to each of the two means.
:::

## May you leave a bird out?

To leave the two birds out seems harmless, and here it is: 342 birds of 344 stay. But the rule "leave it out" says something about the world. It says that the birds with a hole are like the birds without one.

Picture a scale that ends at 5,000 g, and a note "NA, too heavy". Leave those birds out, and your mean is the mean of the lighter ones. This is a [[sampling-bias|sampling bias]] that enters after the sample was taken. The people on the island had a spring scale up to \qty{5}{kg} and one up to \qty{10}{kg} [@gorman2014], so their heavy birds are in the table. Before you drop a row, ask what made the hole, and whether the thing that made it also changes the value.

