---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Write down your prediction before you run anything.

::: exercise exr:f6-04-lay-and-hatch {level=1 kind=computation}
Two functions follow a small colony of birds. `lay(birds int) int` returns `birds * 5`, the number of eggs. `hatch(eggs int) int` returns `eggs / 2`, the number of chicks.

Predict `hatch(lay(7))` and `lay(hatch(7))`. Which function works first in each of them? What does the second one say about the birds, if it says anything?
:::

::: exercise exr:f6-04-five-doublings {level=1 kind=computation}
A culture of the bacterium *Escherichia coli* grows from 100 to 3,200 cells per mL in 100 minutes, an example with made-up numbers. What does `doublingMinutes(100, 3200, 100)` give? Work it out by hand by doubling, without a logarithm.
:::

::: exercise exr:f6-04-no-way-back {level=1 kind=data}
A friend sends you this function. The machine answers `missing return`.

```go file=examples/F6/c04skin/testdata/noreturn.go region=noreturn
func ballVolume(widthMicro float64) float64 {
    volume := 0.52 * widthMicro * widthMicro * widthMicro
    fmt.Println(volume)
}
```

What does the first line of the function promise? Give two repairs, and say which one you prefer and why.
:::

::: exercise exr:f6-04-judge-the-names {level=1 kind=context}
Three functions come without a comment. Say for each what you must guess, and give a better first line.

1. `func calc(a, b float64) float64`, which returns the mass of a leaf from its area and its mass for each cm².
2. `func temperature(t float64) float64`, which turns degrees Celsius into kelvin.
3. `func check(s string) bool`, which tells whether all letters are A, C, G or T.
:::

::: exercise exr:f6-04-duckweed {level=1 kind=data}
Duckweed covers ponds. In this example with made-up numbers its leaves become three times as many each week, and `nextWeek(leaves)` returns `leaves * 3`. The program has these lines in `main`, and it prints `after 4 weeks: 20`:

```go file=examples/F6/c04lost/main.go region=loop
leaves := 20
for range 4 {
    nextWeek(leaves)
}
fmt.Println("after 4 weeks:", leaves)
```

Where did the leaves go? Change one line, and work out the right output by hand.
:::

::: exercise exr:f6-04-share-of-nothing {level=2 kind=data}
You sow 50 seeds and 43 germinate. This function should give the share:

```go file=examples/F6/c04whole/main.go region=program
// germinated gives the share of the seeds that germinated.
func germinated(sprouts, sown int) float64 {
    return float64(sprouts / sown)
}
```

For `germinated(43, 50)` the program prints `0`, and for `germinated(50, 50)` it prints `1`. Find the fault. For which numbers of sprouts out of 50 is the answer right? Why did a person who tested the function with 50 out of 50 and with 0 out of 50 find nothing?
:::

::: exercise exr:f6-04-a-rod {level=2 kind=computation compute=true}
Many bacteria are rods with round ends. Such a rod of the length $L$ and the width $d$ is a cylinder of the length $L - d$ and two half balls.

1. Write the function `rodVolume(long, wide float64) float64` for sizes in µm.
2. Test it with a rod that is as long as it is wide. Which value must come out?
3. Cells of *Escherichia coli* that grew fast were $\qty{3.9}{\micro m}$ long and $\qty{1.3}{\micro m}$ wide on average, and had a volume of $\qty{4.4}{\micro m^3}$ [@volkmer2011]. What does your function give, and is it close?
:::

::: exercise exr:f6-04-seeds-with-errors {level=2 kind=computation compute=true}
Write `germinated(sprouts, sown int) (float64, error)`. It gives the share, and an error for each pair of numbers that cannot be true. Which pairs are these? Write a comment that names them. Call the function with 43 and 50, 0 and 50, 50 and 43, and 0 and 0.
:::

::: exercise exr:f6-04-a-strangers-function {level=2 kind=context}
You find this function in the folder of a person who has left the laboratory:

```go file=examples/F6/c04stranger/main.go region=program
func f(s string) int {
    best, now := 0, 0
    for i := range len(s) {
        if i > 0 && s[i] == s[i-1] {
            now++
        } else {
            now = 1
        }
        if now > best {
            best = now
        }
    }
    return best
}
```

Follow it with `ACCGTTTTGA`: write `i`, the letter, `now` and `best` in a table. What does it work out? Give it a name and a comment.
:::

::: exercise exr:f6-04-a-flask-in-numbers {level=2 kind=estimation}
You count 37 yeast cells in the middle square of the chamber, after a dilution of 20 times. The flask holds 250 mL.

1. How many cells are in each mL, and how many in the flask?
2. Estimate the volume of all these cells together, in mL. Take $\qty{65}{\micro m^3}$ for one cell; $\qty{1}{mL}$ is $10^{12}\,\unit{\micro m^3}$.
3. Compare it with something in a kitchen.
:::

::: exercise exr:f6-04-minus-one {level=2 kind=context}
A colleague writes `gcFraction` with one result and returns `-1` for an empty text or a strange letter. "A share is never below 0," they say, "so everyone will see it."

Think of a program that calls the function for 1,000 pieces of DNA and prints the mean share. What happens to 20 empty pieces in it? Is the colleague right in some case?
:::

::: exercise exr:f6-04-cut-a-task {level=3 kind=context}
A group measures how much leaf a young tree has. Its members count the twigs of the tree. On five twigs they count the leaves. Of ten leaves they measure length and width in cm. A leaf has about 0.7 of the area of the rectangle around it, which is a rule of thumb for this problem. They want the leaf area of the tree in m².

Cut the task into functions. Write the first line and the comment for each, but no instructions inside. Every function has one job, and every name of an input shows its unit. Which functions need an error? Then draw the tree of calls as in @fig:f6-04-call-tree.
:::

::: exercise exr:f6-04-letters-n {level=3 kind=computation compute=true}
Write a function that accepts the letter N. It gives the share of G and C among the known letters, the number of letters N, and an error when another sign comes or when no letter is known. So there are three results.

Decide what the first two results are when there is an error, and say it in the comment. Test it with `GGNAAT`, `NNN` and `GGXA`, and write down the right answers before you run it.
:::

::: exercise exr:f6-04-six-over-width {level=3 kind=derivation}
In @sec:functions-across-scales the surface of a ball for each piece of volume is $6/d$.

1. Derive this from $\pi d^2$ and $\pi d^3/6$.
2. Show that a cube with the edge $d$ has the same ratio.
3. Find the ratio for a long thread of the width $d$, such as a hair of a root, when you leave out its two ends. Which of the three shapes has the smallest ratio for the same width?
4. A round cell needs $\qty{0.5}{\micro m^2}$ of surface for each $\qty{1}{\micro m^3}$, an assumed number. How wide can it be at most?
:::

::: exercise exr:f6-04-find-the-sign {level=3 kind=context}
A function `difference(plus, minus float64) float64` of a program should return `plus - minus`. In fact it returns `minus - plus`. It is called for thousands of pairs of measurements, and later steps turn the differences into the shape of a protein.

1. Why does the compiler not help?
2. Name three checks, each of which one person could do in an hour, and say for each whether it would have found the fault.
3. The shape came out as a mirror image. Why is it hard to see in the picture that something is wrong? Think of a photograph of a stranger's hand.
:::
