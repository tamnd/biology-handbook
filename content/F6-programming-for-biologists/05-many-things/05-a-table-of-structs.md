---
title: A table of structs
---

One box for one bird, and a row of such boxes for a colony. That is a table: each row of the table is one struct, and the table is a slice of them. Here are five birds, typed by hand from the real table of 344 [@gorman2014; @horst2020]. A question goes with them: which of these are gentoos?

```go file=examples/F6/c05table/main.go region=table
birds := []penguin{
    {"Adelie", 181, 3750},
    {"Chinstrap", 192, 3500},
    {"Gentoo", 211, 4500},
    {"Adelie", 186, 3800},
    {"Gentoo", 230, 5700},
}
gentoos := []penguin{}
for _, b := range birds {
    if b.species == "Gentoo" {
        gentoos = append(gentoos, b)
    }
}
fmt.Println(gentoos)
```

It prints `[{Gentoo 211 4500} {Gentoo 230 5700}]`, two whole birds.

The type `[]penguin` is a slice of penguins. Inside it you may leave out the word `penguin` for each bird, and also the names of the fields, if you give all values in the order of the plan.

The loop looks at each row, asks a question, and puts the rows with the answer yes in a new slice. The table stays as it was. Change the question and you have another program: `b.mass > 4000`, or `b.flipper < 190`. No mass has lost its flipper on the way, because a bird moves from slice to slice as one box.

## A correction that is lost

Suppose you find out that the scale showed \qty{25}{g} too much on that day (made up, like the bag). Each mass in the table needs a correction. The first loop below looks right. Predict what the two lines will show for the first bird, which has \qty{3750}{g}:

```go file=examples/F6/c05lostchange/main.go region=lost
for _, b := range birds {
    b.mass -= 25
}
fmt.Println("first loop: ", birds[0].mass, "g")
for i := range birds {
    birds[i].mass -= 25
}
fmt.Println("second loop:", birds[0].mass, "g")
```

```text file=examples/F6/c05lostchange/session.txt region=run
$ go run .
first loop:  3750 g
second loop: 3725 g
```

The first loop did its work five times and changed nothing in the table. In each round `b` is a copy of the bird, and the correction goes to the copy. The second loop has no copy. It walks along the numbers of the boxes, and `birds[i].mass` is the mass in the table.

So read the rows with `for _, b := range birds`, and change them with `for i := range birds` and `birds[i]`.

In @sec:two-slices-one-row-of-boxes you wanted a copy and had none. Here you had a copy and wanted none. When you are not sure which you have, change one value and print the original.

## The lightest first

To sort a table you must say what comes first. For numbers and for texts the machine has an order. For penguins it has none: by mass, by flipper, or by name? You give the rule as a small function that compares two birds:

```go file=examples/F6/c05sorted/main.go region=by-mass
func byMass(a, b penguin) int {
    return cmp.Compare(a.mass, b.mass)
}
```

`cmp.Compare`, from the kit `cmp`, gives a number below 0 when the first value is smaller, 0 when they are equal, and a number above 0 when the first is larger. `slices.SortFunc` asks your function about pairs of birds until the whole row is in order. You write `slices.SortFunc(birds, byMass)`, with no brackets behind the name `byMass`, since you do not call it yourself.

@fig:f6-05-table shows the row before and after. Here each mass has kept its bird. The sort works in place, so if the old order meant something, such as the order of the nests, sort a copy.

::: figure fig:f6-05-table {fig=f6-05-table width=1 alt="Two rows of five boxes, each with the species, the flipper length and the mass of one penguin. Before the sort the masses are 3750, 3500, 4500, 3800, 5700. After it they are 3500, 3750, 3800, 4500, 5700. Lines join each box to its new place."}
The slice `birds` before and after `slices.SortFunc(birds, byMass)`. Whole boxes move, so the mass, the flipper and the name of a bird stay together.
:::

::: check chk:f6-05-question-in-the-loop
Which rows does the first loop of this section keep when the condition is `b.species != "Gentoo" && b.mass > 3600`? Do it by hand on the five birds.
:::

::: check chk:f6-05-heaviest-first
You want the heaviest bird first. What do you change in `byMass`?
:::
