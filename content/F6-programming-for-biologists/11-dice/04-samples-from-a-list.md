---
title: Samples from a list
---

On the islands around Palmer Station in Antarctica live gentoo penguins, *Pygoscelis papua*, with a white patch over each eye. Between 2007 and 2009 people caught penguins there, weighed them and let them go [@gorman2014]. The open table [@horst2020], which you cleaned in Chapter 7, has the masses of 123 gentoo penguins.

Suppose there is time for ten. Which ten? If you take the ten that stand nearest to the hut, you get the ones that stand near huts. F4 gave the answer: a [[random-sample]], in which each bird has the same chance. Let our table be the colony, and let the dice choose.

On paper you would write each bird on a card, shuffle the cards, and take the first ten. The program does the same:

```go file=examples/F6/c11island/main.go region=take
// take gives k of the values, drawn by chance, none of them twice.
func take(dice *rand.Rand, xs []float64, k int) []float64 {
    mixed := make([]float64, len(xs))
    copy(mixed, xs)
    dice.Shuffle(len(mixed), func(i, j int) {
        mixed[i], mixed[j] = mixed[j], mixed[i]
    })
    return mixed[:k]
}
```

| Line | What the machine does |
| --- | --- |
| `copy(mixed, xs)` | Makes a second pile of cards. Without it, the shuffle would mix the table of the caller, as with the slices of Chapter 5. |
| `dice.Shuffle(len(mixed), ...)` | Goes through the pile and calls for one swap after another: the cards `i` and `j`. |
| `func(i, j int) { ... }` | A function without a name. It carries out the swap. |
| `mixed[:k]` | The first `k` cards. |

```text file=examples/F6/c11island/session.txt region=run
$ go run . penguins-raw.csv
123 Gentoo penguins, seed 11
[4700 5250 5800 5300 5300 4200 5550 4650 4600 4400]
```

Here are our ten birds, in g, drawn with the seed 11. They stay with us to the end of the chapter.

The same function deals out treatments. Shuffle the numbers of the pots, give light to the first half and shade to the second, and you have the [[random-assignment]] of F4. @exr:f6-11-mix-the-pots does it.

## With putting back

There is a second way to draw. Take one card, read it, *put it back*, mix, and draw again. Now the same card may come twice. This needs no shuffle. Choose an index by chance, as often as you like:

```go file=examples/F6/c11resample/main.go region=resample
// resample draws as many values as xs has. Each draw takes one of
// all the values, so a value can come twice or not at all.
func resample(dice *rand.Rand, xs []float64) []float64 {
    again := make([]float64, len(xs))
    for i := range again {
        again[i] = xs[dice.IntN(len(xs))]
    }
    return again
}
```

The function draws ten cards from ten cards. What sense does that make? The next section needs it. Here are three such rows, with their means:

```text file=examples/F6/c11resample/session.txt region=run
$ go run .
[4400 5550 4400 4600 5300 4400 4700 4200 5800 5250] mean 4860
[4600 4400 4400 5300 4600 5250 5300 4700 5250 4700] mean 4850
[5300 5800 5250 5300 5250 5800 4400 5800 5250 5300] mean 5345
seed 11
```

Take the first row and find its values among our ten birds, as @fig:f6-11-draw-again does. The bird with 4,400 g came three times. The bird with 4,650 g did not come at all, and of the two birds with 5,300 g only one did. Each row has its own mean.

::: figure fig:f6-11-draw-again {fig=f6-11-draw-again width=1 alt="Two rows of ten boxes. Above, the sample, with a penguin over each box. Below, the first resample. An arrow leads to each box below from the box that was drawn. Three thick arrows come from the box with index 9. The boxes with the indexes 4 and 7 are dashed and have no arrow."}
The first resample, draw by draw. Each arrow is one call of `dice.IntN(10)`.
:::

::: estimate est:f6-11-left-out (How many birds are left out?)
In one draw, a certain bird is missed with the chance $\frac{9}{10}$. In ten draws it is missed each time with the chance $0.9^{10} = 0.35$. So of ten birds, three or four are missing from a row on average.
:::

## The wrong way of drawing gives a perfect answer

What happens if you take the first function where the second one is needed? Here the ten values are shuffled in place of being drawn, three times:

```text file=examples/F6/c11shuffled/session.txt region=run
$ go run .
[4700 5800 5550 5300 5300 5250 4600 4650 4200 4400] mean 4975
[4700 5300 4400 4200 4600 5800 5550 5300 4650 5250] mean 4975
[5300 5800 5300 4200 5550 4600 4650 4400 4700 5250] mean 4975
seed 11
```

Three times the same mean, to the last digit. A reader who sees only the last column would call this a sure result. But ten cards in another order are the same ten cards, and their mean cannot move. A result without any spread, from a program that throws dice, is a sign to stop and look.

| | Without putting back | With putting back |
| --- | --- | --- |
| Function | `take` | `resample` |
| The same card twice | never | possible |
| How many you can draw | up to the size of the pile | as many as you like |
| Used for | choosing animals, dealing out treatments | the bootstrap of the next section |

**One line to change.** In `resample`, change `make([]float64, len(xs))` to `make([]float64, 1000)`. How many values does a row have now, and close to which number will its mean lie? Predict before you run it.

::: check chk:f6-11-which-way
Which way of drawing do you need? (a) Four of your twenty plants shall go to the window. (b) A program shall roll a die 50 times by choosing from the slice `[1 2 3 4 5 6]`. (c) Three of nine frogs shall get a new food, and three others the old one.
:::

