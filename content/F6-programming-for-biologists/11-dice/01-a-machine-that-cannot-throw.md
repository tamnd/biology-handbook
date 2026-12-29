---
title: A machine that cannot throw
---

A pea forms in its pod. Will it be round or wrinkled? That was settled when one pollen grain, out of many, met one egg cell. When you throw a die, the push of your hand, the air and the table settle it. In both cases so many small things have a part that nobody can say the result beforehand. We call that chance.

A computer is built the other way round. The same lines, with the same values in the same boxes, give the same result each time. So a computer cannot throw. The best that it can do is to follow a rule whose results look as if they had been thrown.

Here is such a rule, small enough for a pencil. Take a number from 0 to 15. Multiply it by 5, add 3, divide by 16, and keep the rest. This rest is your new number. Then do the same again.

::: example ex:f6-11-rule-by-hand (Four steps with a pencil)
Start with 7.

First step: $5 \times 7 + 3 = 38$. Take away 32, which is $2 \times 16$, and $38 - 32 = 6$ is left over.

Second step: $5 \times 6 + 3 = 33$, and $33 - 32 = 1$ is left over.

Third step: $5 \times 1 + 3 = 8$. That is less than 16, so 8 stays.

Fourth step: $5 \times 8 + 3 = 43$, and $43 - 32 = 11$ is left over.
:::

The row begins 7, 6, 1, 8, 11. Could you have guessed the next one? In Go the rest of a division is `%`, so the rule is one line:

```go file=examples/F6/c11rule/main.go region=next
// next gives the number that follows. The result is always one of
// the 16 numbers from 0 to 15.
func next(number int) int {
    return (5*number + 3) % 16
}
```

The program starts with 7 and takes 18 steps:

```go file=examples/F6/c11rule/main.go region=loop
number := 7
for range 18 {
    number = next(number)
    fmt.Print(number, " ")
}
fmt.Println()
```

```text file=examples/F6/c11rule/session.txt region=run
$ go run .
6 1 8 11 10 5 12 15 14 9 0 3 2 13 4 7 6 1
```

The first four steps agree with the work by hand. For a while the row hops about like the numbers of a lottery. Each of the 16 numbers from 0 to 15 comes once. Then 7 is back, and after 7 there must follow 6, because the rule has no other choice. @fig:f6-11-ring draws the row as what it is: a ring.

::: figure fig:f6-11-ring {fig=f6-11-ring width=0.86 alt="The numbers 0 to 15 stand in a circle. An arrow leads from each number to the next one of the rule: times 5, plus 3, rest of 16. The first four arrows are thick, from 7 to 6, 1, 8 and 11. Together the arrows form one closed path through all sixteen numbers."}
The rule as a path. There is one way out of each number, and after 16 steps you stand where you began.
:::

There is no chance in this ring at all. A person who knows the rule and one number knows all the others.

::: definition def:f6-11-pseudorandom-number (Pseudorandom number)
A **pseudorandom number** is a number that a program works out by a fixed rule from the state that it kept from the last step. A long row of such numbers passes for chance in the tests that we care about. The part of the program that holds the state and the rule is called a generator.
:::

The word *pseudo* means false. What matters for us is whether the row behaves like chance where we use it.

## The dice of Go

A ring of 16 numbers is far too short. Go comes with a package of generators, `math/rand/v2`, and we use the one called PCG. It keeps 128 bits in its memory [@gorandv2]. So it can be in $2^{128}$ states, which is a 3 with 38 digits after it. The idea is that of the ring, but nobody will ever walk round this one, and the rule mixes better.

```go file=examples/F6/c11throws/main.go region=throws
const seed = 11
dice := rand.New(rand.NewPCG(seed, 1))
for range 10 {
    fmt.Print(dice.IntN(6)+1, " ")
}
fmt.Println(" seed", seed)
```

| Line | What the machine does |
| --- | --- |
| `const seed = 11` | Gives a name to the number from which the row starts. The next section is about it. |
| `rand.New(rand.NewPCG(seed, 1))` | Makes a generator and sets its memory with two numbers, the seed and 1. We write the 1 in this place throughout the chapter. |
| `dice.IntN(6)+1` | Takes one step in the ring and gives a whole number from 0 to 5. The `+1` turns it into a face of a die, 1 to 6. |

The program imports `"math/rand/v2"` besides `"fmt"`. Run it:

```text file=examples/F6/c11throws/session.txt region=run
$ go run .
6 4 6 6 2 6 1 4 2 2  seed 11
```

Four sixes, no three and no five. Is this die loaded? In ten fair throws at least two of the six faces are missing in about 22 rows of 100. Ten throws say little about a die. @sec:does-the-dice-program-work shows how to ask this question well.

One warning comes from the authors of the package: do not use it where secrets must be kept safe [@gorandv2]. A password needs numbers that nobody can work out from the ones before.

**One line to change.** Turn `dice.IntN(6)+1` into `dice.IntN(4)`, and predict which numbers can come. With a letter for each, A, C, G or T, you have a piece of DNA made by chance.

::: check chk:f6-11-even-odd
A friend tosses a coin with the small rule: an even number is heads, an odd number is tails. Look at the 18 numbers of the output again. What is wrong with this coin?
:::

