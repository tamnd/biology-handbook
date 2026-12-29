---
title: A struct for one animal
---

A gentoo penguin stands at its nest on an island near Antarctica. People measure its flipper with a ruler, \qty{211}{mm}, and weigh it, \qty{4500}{g}. On two other islands not far away they weigh an Adelie penguin of \qty{3750}{g} and a chinstrap penguin of \qty{3500}{g}. These are real birds from the table of @gorman2014, and the table also gives the names of the species in this form: Adelie, Chinstrap and Gentoo.

You could keep the names in one slice and the masses in another, with each bird in the same place of both. It works, until you want the names in the order of the alphabet:

```go file=examples/F6/c05lists/main.go region=lists
species := []string{"Gentoo", "Adelie", "Chinstrap"}
masses := []float64{4500, 3750, 3500}
slices.Sort(species)
for i, name := range species {
    fmt.Println(name, masses[i], "g")
}
```

```text file=examples/F6/c05lists/session.txt region=run
$ go run .
Adelie 4500 g
Chinstrap 3750 g
Gentoo 3500 g
```

Compare this with the birds above. The Adelie penguin has the mass of the gentoo, and the gentoo has become the lightest of the three. `slices.Sort` put the names in order. It did nothing to the masses, because no line told it that the two rows belong together. @fig:f6-05-drifted shows it in panel (a). The same happens when you sort one column of a spreadsheet.

The facts about one animal should stand in one box.

::: definition def:f6-05-struct (Struct)
A **struct** is one value made of several named parts, and each part has its own type. The parts are called fields.
:::

You describe the box once, outside of `main`, and give it a name:

```go file=examples/F6/c05bag/main.go region=penguin
type penguin struct {
    species string  // "Adelie", "Chinstrap" or "Gentoo"
    flipper float64 // flipper length in mm
    mass    float64 // body mass in g
}
```

This is a plan for a box, and it holds no bird yet. From now on `penguin` is a type, like `int` or `string`. The comments give the units, because a field called `mass` can hold grams or kilograms and nobody can see which.

::: figure fig:f6-05-drifted {fig=f6-05-drifted width=1 alt="(a) Name boxes, Gentoo, Adelie, Chinstrap, over mass boxes, 4500, 3750, 3500. After the sort the names are Adelie, Chinstrap, Gentoo, and the masses have not moved. (b) A gentoo penguin beside a box with the name bird and three parts, species Gentoo, flipper 211, mass 4500."}
(a) Two lists that only you know to be a pair. After the sort each mass stands under a wrong name. (b) A struct keeps the facts about one bird in one box, so nothing can pull them apart.
:::

You make a bird by filling in the parts, and you reach a part with a point and its name:

```go file=examples/F6/c05bag/main.go region=use
bird := penguin{species: "Gentoo", flipper: 211, mass: 4750}
takeOffCopy(bird, 250)
fmt.Println(bird.species, bird.mass, "g")
takeOff(&bird, 250)
fmt.Println(bird.species, bird.mass, "g")
```

Why does this bird weigh \qty{4750}{g} and not 4500? The field workers weighed each penguin with a spring scale and a bag [@gorman2014]. Suppose that the scale showed \qty{4750}{g} for bird and bag, and that the bag weighs \qty{250}{g}. (These two numbers are made up.) The bag must come off. The program has two functions for it, and the output shows that only one of them works:

```text file=examples/F6/c05bag/session.txt region=run
$ go run .
Gentoo 4750 g
Gentoo 4500 g
```

## A copy, or the bird itself

Here are the two functions. Look for the difference before you read on.

```go file=examples/F6/c05bag/main.go region=take-off
func takeOffCopy(bird penguin, bag float64) {
    bird.mass -= bag
}

func takeOff(bird *penguin, bag float64) {
    bird.mass -= bag
}
```

The difference is one star. The first function gets a copy of the whole box, as each function in Chapter 4, Functions, got copies. It takes \qty{250}{g} off the copy, the function ends, and the copy is gone. The bird of `main` still weighs 4750.

The second function has the type `*penguin` for its input. This is a pointer: a note that says where in the memory the bird stands. The caller writes the note with the sign `&`, and you can read `&bird` as "the place of `bird`". Now `bird.mass` inside the function means the mass of the bird at that place, and there is only one.

You need a pointer when a function must change a box of its caller. When a function only reads, give it the value. The small box of a slice holds such a place as well. That is why `clean := raw` gave two names for one row.

::: check chk:f6-05-which-form
A program keeps, for one plant, its species, its height in cm and whether it flowers. Write the type. Which three types do the fields have?
:::
