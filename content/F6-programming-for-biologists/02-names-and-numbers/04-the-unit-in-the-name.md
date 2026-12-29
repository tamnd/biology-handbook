---
title: The unit in the name
---

Baker's yeast (*Saccharomyces cerevisiae*) eats sugar and blows bubbles. For an afternoon with bubbles you want a cup of sugar water, \qty{250}{mL}, and your recipe says \qty{20}{g} of sugar in each litre. How much sugar goes on the scale?

In your head you do it like this: a litre needs \qty{20}{g}, a cup is a quarter of a litre, so \qty{5}{g}. That is about a teaspoon. Now a program, written in a hurry:

```go file=examples/F6/c02medium/main.go region=program
func main() {
    sugar := 20.0
    volume := 250.0
    fmt.Printf("weigh %.1f g of sugar\n", sugar*volume)
}
```

```text file=examples/F6/c02medium/session.txt region=run
$ go run .
weigh 5000.0 g of sugar
```

Five kilograms of sugar for one cup! @fig:f6-02-sugar draws both answers to the same scale.

::: figure fig:f6-02-sugar {fig=f6-02-sugar width=0.95 alt="A cup of 250 millilitres, a tiny cube of sugar of 5 g, and a block of 5000 g, more than twice as tall as the cup."}
The cup and the two answers, to one scale. A cube of \qty{5}{g} of sugar is as wide as a fingertip. A cube of \qty{5000}{g} would not go into the cup, and the cup would go into it.
:::

The arithmetic is right: 20 times 250 is 5000. The types are right too. But 20 belongs to a litre, and 250 counts millilitres, and nothing in the program says so.

## A name that can be checked

You cannot see a unit in `volume`. You can see it in `volumeMillilitres`. So this book has one rule for all its programs: *each quantity carries its unit in its name.* Look at what happens to the formula:

```go file=examples/F6/c02litre/main.go region=program
func main() {
    const millilitresPerLitre = 1000.0
    sugarGramsPerLitre := 20.0
    volumeMillilitres := 250.0
    volumeLitres := volumeMillilitres / millilitresPerLitre
    sugarGrams := sugarGramsPerLitre * volumeLitres
    fmt.Printf("weigh %.1f g of sugar\n", sugarGrams)
}
```

```text file=examples/F6/c02litre/session.txt region=run
$ go run .
weigh 5.0 g of sugar
```

Read the fifth line aloud: grams for each litre, times litres, gives grams. The litres cancel, and the words themselves show it. Now try the hurried line with honest names: `sugarGramsPerLitre * volumeMillilitres`. Grams for each litre times millilitres gives nothing that you could name.

The first line has a new word. `const` gives a name to a value that never changes while the program runs. A litre always has \qty{1000}{mL}, and the compiler refuses a later line that changes it.

On paper, with the units:

::: example ex:f6-02-sugar (Sugar for one cup)
The cup holds \qty{250}{mL}, which is \qty{0.25}{L}, and the recipe asks for \qty{20}{g/L}. The mass of sugar is

$$ \qty{20}{g/L} \times \qty{0.25}{L} = \qty{5}{g}. $$

The unit L cancels, and g is left. If the unit left over is not the unit of a mass, the formula is wrong, whatever the number says.
:::

Two questions catch most faults like this one. What is the unit of the answer? And can the answer be true?

::: pitfall pit:f6-02-name-is-a-promise (A name is a promise, not a proof)
The machine does not read names. If you write `volumeLitres := 250.0` for your cup, the program runs, and the name lies. So check the name at the one place where the number comes in.
:::

It is not only beginners who lose a unit. In September 1999 a spacecraft on its way to Mars came too close to the planet and was lost. The investigation found the root cause in one file of a program on the ground. The file gave the effect of the small engines in pounds of force, and the next program took the numbers as newtons. One pound of force is 4.45 newtons [@mcomib1999]. The number had travelled without its unit.

## Ten readings of your own

Now measure something yourself.

::: lab lab:f6-02-ten-readings (Ten leaves, with the unit in the name) {kind=home kit=kitchen hazard=0 minutes=40 days=1 replicates=10 people=none control="the ten lengths added by hand on paper, which must give the same mean as the program"}
*Question.* How long is a leaf of one plant near you, and does your program find the same mean as your pencil?

*Your prediction.* Choose the plant. Guess the mean length of ten of its leaves in mm, and write the guess down.

::: safety
There is no hazard beyond a walk to a plant. Do not touch a plant that you do not know, because some have sap that burns the skin. Leave the leaves on the plant. Wash your hands at the end.
:::

*You need.* A ruler with mm, paper, a pencil and a computer with Go.

*Steps.*

1. Fix the rule first: the length runs from the place where the blade meets the stalk to the tip.
2. Take ten leaves along one branch, one after another, so that you do not choose the pretty ones. Measure each to the nearest mm and write the ten numbers in a row, with the unit once at the top.
3. Add them by hand and divide by ten.
4. Type the program below with your own ten numbers. It has one box for the sum, and each line puts one leaf in.
5. Run it and compare it with your paper.
6. Now spoil it on purpose: write one of the ten in cm, as `6.1` for a leaf of \qty{61}{mm}. Run it again. Would you have noticed?

*What to write down.* The rule for the length, the ten readings with their unit, your guess, the mean from paper and the mean from the program.

*What can go wrong.* If the two means differ, one number was typed wrong or added wrong.

*Next.* Keep the ten numbers. Chapter 5, Many things, puts them into one list.
:::

This is the program with ten leaves that we made up.

```go file=examples/F6/c02leaves/main.go region=program
func main() {
    sumMillimetres := 0.0
    sumMillimetres = sumMillimetres + 61
    sumMillimetres = sumMillimetres + 58
    sumMillimetres = sumMillimetres + 67
    sumMillimetres = sumMillimetres + 72
    sumMillimetres = sumMillimetres + 55
    sumMillimetres = sumMillimetres + 63
    sumMillimetres = sumMillimetres + 60
    sumMillimetres = sumMillimetres + 69
    sumMillimetres = sumMillimetres + 64
    sumMillimetres = sumMillimetres + 57
    meanMillimetres := sumMillimetres / 10
    fmt.Printf("mean of 10 leaves: %.1f mm\n", meanMillimetres)
}
```

```text file=examples/F6/c02leaves/session.txt region=run
$ go run .
mean of 10 leaves: 62.6 mm
```

It starts with `0.0` and not with `0`, so that the box is a `float64`. The mean lies between the shortest leaf, \qty{55}{mm}, and the longest, \qty{72}{mm}, as a mean must. With one leaf in cm it falls to \qty{57.1}{mm}, which also lies in that range. Such a slip does not shout.

And were you bored while you typed ten lines that differ in one number? Good. Chapter 3, Choices and loops, has a way to say it once.

**Change one line.** In the program for the sugar, change the volume to `1500.0` for a large jug. Predict the mass in your head, and then run it.

::: check chk:f6-02-name-the-units
A program about a snail has the line `speed := distance / time`, with 50 in `distance` and 10 in `time`. Give the three names units that make sense for a snail, and say in words what the answer means.
:::

::: check chk:f6-02-cancel
Someone writes `heartBeats := beatsPerMinute * timeSeconds`. Use the names to say what is wrong, and write the missing line.
:::
