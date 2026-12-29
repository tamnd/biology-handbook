---
title: Penguins in three groups
---

Three kinds of penguin breed near Palmer Station. The Adélie penguin has a black head and a white ring round the eye. The chinstrap penguin (*Pygoscelis antarcticus*) has a thin black line under its chin. The gentoo penguin has a white patch over the eye and a bright beak. Which one is the heaviest, and by how much?

You have the output already. Look at its last three lines again: `Adelie` 3700.7 g, `Chinstrap` 3733.1 g, `Gentoo` 5076.0 g.

## Three sums in two maps

By hand you would take a sheet with three columns, one for each species. You go down the list of birds, write each mass into the column of its species, and add up at the end. The program keeps two maps in place of the sheet, one with the sum so far and one with the number of birds so far:

```go file=examples/F6/c07penguins/main.go region=mean-by
// meanBy gives the mean body mass of each species.
func meanBy(birds []penguin) map[string]float64 {
    sum := map[string]float64{}
    n := map[string]int{}
    for _, bird := range birds {
        sum[bird.species] += bird.mass
        n[bird.species]++
    }
    means := map[string]float64{}
    for species := range sum {
        means[species] = sum[species] / float64(n[species])
    }
    return means
}
```

Follow four birds: an Adelie of 3,750 g, a Gentoo of 5,000 g, an Adelie of 3,250 g and a Gentoo of 5,200 g.

| Bird | `sum` after it | `n` after it |
| --- | --- | --- |
| Adelie, 3750 | Adelie 3750 | Adelie 1 |
| Gentoo, 5000 | Adelie 3750, Gentoo 5000 | Adelie 1, Gentoo 1 |
| Adelie, 3250 | Adelie 7000, Gentoo 5000 | Adelie 2, Gentoo 1 |
| Gentoo, 5200 | Adelie 7000, Gentoo 10200 | Adelie 2, Gentoo 2 |

The means are 7,000 / 2 = 3,500 g and 10,200 / 2 = 5,100 g. The first Adelie meets a map without the name "Adelie". The map then gives 0, and 0 + 3,750 is right. The zero that was a trap before is a help here.

`main` prints the species from a fixed list and does not loop over the map. A loop over a map takes the names in an order that may change from run to run, as you saw in Chapter 5.

::: check chk:f6-07-one-line
Change one line of `meanBy` so that it gives the mean flipper length of each species. Which line, and what will the three numbers be near? Use @fig:f6-07-opening-plate for a guess.
:::

## What the numbers say

On average a gentoo weighs 1,343 g more than a chinstrap and 1,375 g more than an Adélie. Between the chinstrap and the Adélie the difference is 32 g, about two spoons of water. Are these differences large? The means do not say. Ask how far the birds of one species spread, as in Volume F4, Chapter 7. @fig:f6-07-three-groups shows every bird.

::: figure fig:f6-07-three-groups {fig=f6-07-three-groups width=1 alt="Body mass from 2,500 to 6,500 g, with one sign for each bird. The mean of the 151 Adélie penguins is 3,701 g, of the 68 chinstrap penguins 3,733 g and of the 123 gentoo penguins 5,076 g. The upper two rows lie over the same range, and the gentoo row lies to the right."}
The 342 birds that the program kept. Each sign is one bird, and the line in each row is the mean. Data from the penguins of the Palmer Archipelago [@horst2020].
:::

The lightest gentoo has 3,950 g, more than the mean of the other two species. The rows of the Adélie and the chinstrap lie one over the other. Between these two, the mass does not tell you the species.

What the table does not say belongs here too. The birds were caught when their nest held one egg, and the authors warn that body mass changes in the course of a year [@gorman2014]. And 342 birds at three islands are not all the penguins of Antarctica.

## Clean a table yourself

::: lab lab:f6-07-clean-the-penguins (Clean the penguins) {kind=data data=penguins hazard=0 minutes=60 people=none}
*Question.* Which faults of a table does the program of this chapter catch, and which walk past it?

*Your prediction.* Look at the table with eight birds under the steps before you run anything. Write down for each of its eight birds: kept or left out, and right or wrong.

::: safety
There is no hazard in this activity beyond a screen and a keyboard. Only the file is at risk: work in a new folder, and keep the raw file somewhere else as well.
:::

*You need.* A computer with Go, the program `c07penguins` of this chapter in two files, the file `penguins-raw.csv` from the folder `data/F6/penguins/extract` of this handbook, and a pencil.

*Steps.*

1. Run the program on the raw table. Compare the two notes with lines 5 and 273 of the file.
2. Type the eight birds below into a file `messy.csv`, under a header with the three names of rule 1. Write the species in full, as in the raw table, for example `Gentoo penguin (Pygoscelis papua)`. Only line 4 is different there: write `Adelie penguin` with a small p. The cell `217,5` needs quotation marks. It is an example with made-up numbers.
3. Run `go run . messy.csv` and read the notes and the means.
4. Write a rule 5 on paper: the smallest and the largest flipper length and mass that you would believe for an adult penguin of these species. Write down where your limits come from.
5. Put rule 5 into `toPenguin`, as a last check with its own message. Run both tables again.

| Line | Species | Flipper | Mass | Your guess | First run | With rule 5 |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | Adelie | 181 | 3750 | | | |
| 3 | Adelie | 186 | 37500 | | | |
| 4 | Adelie, small p | 195 | 3250 | | | |
| 5 | Gentoo | 217 | -999 | | | |
| 6 | Gentoo | 217,5 | 5200 | | | |
| 7 | Gentoo | 219 | NaN | | | |
| 8 | Gentoo | 221 | 5300 | | | |
| 9 | Gentoo | 221 | 5300 | | | |

*Analysis.* How many of the faults did the first program catch? Look at the three means that it printed. Which one shows at once that something is wrong, and which one says `0.0`, and why? Does rule 5 change anything for the raw table? It should not: if it does, your limits throw out real birds.

*What could be wrong.* Your limits may come from the same table that they check. Then they only say that the table agrees with itself. A limit from a bird book is better. And one fault passes every rule of this kind. Find it before you look at the solutions.

*Cleaning.* Delete `messy.csv` and `means.txt`, so that nobody takes made-up birds for real ones later.

*Next.* Ask someone to hide one more fault in the table, of a kind that is not there yet. Does your program find it?
:::

The exercises come back to this table, in the problem about the faults that pass.
