---
title: Whole numbers and measured numbers
---

Put 20 mung beans (*Vigna radiata*) on wet paper in a dish. Two days later you look under the lid. White roots have come out of 17 of them, and three lie there as before. (The counts in this section are an example with made-up numbers.)

You have two jobs now. The seedlings go into pots, five to a pot. And your notebook wants the share of the beans that sprouted. Both jobs are a division. Do them by hand first.

| Question | On paper | The answer you want |
| --- | --- | --- |
| How many pots can you fill with 17 seedlings, five to a pot? | 17 divided by 5 | 3 full pots, and 2 seedlings are left over |
| Which share of 20 beans sprouted? | 17 divided by 20 | 0.85 |

Nobody would say "3.4 pots". Nobody would say "0 of the beans, and 17 left over" either. You choose the kind of division from the question without noticing. The machine has to be told.

## Pots: a division with a rest

From now on we print only the part from `func main() {` to the last brace. The lines above it, `package main` and `import "fmt"`, stay as they were, and your file needs them.

```go file=examples/F6/c02pots/main.go region=program
func main() {
    seedlings := 17
    fullPots := seedlings / 5
    leftOver := seedlings % 5
    fmt.Println(fullPots, "full pots and", leftOver, "left over")
}
```

```text file=examples/F6/c02pots/session.txt region=run
$ go run .
3 full pots and 2 left over
```

The sign for multiply is `*`, and the sign for divide is `/`. Between two whole numbers, `/` gives how many times the second fits into the first, and it drops the rest. The sign `%` gives that rest. It has nothing to do with percent here. Together they lose nothing: 3 pots of 5 and 2 more make 17 again.

## The share: a program that lies politely

The second job looks the same, so a beginner writes the same thing.

```go file=examples/F6/c02seeds/main.go region=program
func main() {
    sown := 20
    sprouted := 17
    share := sprouted / sown
    fmt.Println("share that sprouted:", share)
}
```

```text file=examples/F6/c02seeds/session.txt region=run
$ go run .
share that sprouted: 0
```

Zero! You saw 17 white roots with your own eyes. The program ran, no message came, and the answer is wrong. How many times does 20 fit into 17? Not once. The rest, 17, was dropped without a word. @fig:f6-02-two-divisions shows both answers.

::: figure fig:f6-02-two-divisions {fig=f6-02-two-divisions width=1 alt="A dish with 20 beans, 17 of them with a root. Beside it square boxes with 17 and 20 give 0, and rounded boxes with 17.0 and 20.0 give 0.85."}
One dish, two divisions. Between whole numbers (square boxes) the machine drops the rest and gives 0. Between floating-point numbers (rounded boxes) it gives 0.85.
:::

This is the most dangerous fault of all, because nothing on the screen warns you. Only the beans do. A share of 0 in a table of 300 dishes would pass for a bad bag of seed.

## Every box has a type

The sign `/` did its work. The box was the wrong one. When you wrote `sown := 20`, the machine made a box for whole numbers, because 20 is written as a whole number. A **data type** says which values a box can hold and what the signs `+`, `-`, `*` and `/` do with them. Four types carry most of the work of this book:

| Type | Holds | Example from the field |
| --- | --- | --- |
| `int` | whole numbers, with or without a minus sign | 17 seedlings |
| `float64` | numbers with a decimal point | a beak of \qty{39.5}{mm} |
| `string` | text | the code `N1A2` |
| `bool` | `true` or `false` | the clutch was complete |

A number with a decimal point is a **floating-point number** when it sits in a machine. The odd name means that the point can move: the machine keeps a fixed count of digits and notes where the point belongs.

The types follow the way you got the number. You *count* eggs, cells and beans, and there is nothing between 17 and 18. You *measure* a beak, and between \qty{39.5}{mm} and \qty{39.6}{mm} there is always room for a finer tool. So counts go into `int` and measured numbers into `float64`. Shares and means are not counts, even when they are made from counts.

## The repair

`float64(sown)` takes the whole number out of the box `sown` and gives the same value as a floating-point number. The box itself stays an `int`. This is called a conversion.

```go file=examples/F6/c02share/main.go region=program
func main() {
    sown := 20
    sprouted := 17
    share := float64(sprouted) / float64(sown)
    fmt.Println("share that sprouted:", share)
}
```

```text file=examples/F6/c02share/session.txt region=run
$ go run .
share that sprouted: 0.85
```

Now the answer is 0.85, and it fits the dish: most of the beans sprouted, but not all. A share has no unit, and it must lie between 0 and 1. When a program gives you a share, ask at once whether it can be one.

And if you convert only one of the two? The compiler refuses to mix the types, and here the strictness is a kindness.

```text file=examples/F6/c02share/session.txt region=mixed
$ go run .
# share
./main.go:8:11: invalid operation: float64(sprouted) / sown (mismatched types float64 and int)
```

"Mismatched types" means that the two sides of the sign do not match.

::: pitfall pit:f6-02-type-from-writing (The point decides)
`massGrams := 3800` makes an `int`, and `massGrams := 3800.0` makes a `float64`. The mass of a penguin is measured, so the second one is the right one.
:::

A conversion can also lose the end of a number. When `beakMillimetres` holds 39.9, `int(beakMillimetres)` gives 39. It cuts and does not round.

**Change one line.** In the program for the pots, change `17` to `20`. Predict both numbers before you run it.

::: check chk:f6-02-which-type
Which type fits each of these facts about a millipede: the number of its legs, its length in millimetres, the date and place on its label, whether it was alive when you found it?
:::

::: check chk:f6-02-mean-eggs
Three nests hold 2, 1 and 2 eggs, so that `eggs` is 5 and `nests` is 3, both of type `int`. What does `eggs / nests` give, and what is the mean on paper? Write the line that gives the right mean.
:::
