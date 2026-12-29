---
title: The seed of the dice
---

In a monastery garden in Brünn, Gregor Mendel let some pea plants fertilise themselves. The parents of these plants had come from round peas on one side and from wrinkled ones on the other. In the pods that followed, about one pea in four was wrinkled: 1,850 of 7,324 [@mendel1866]. For each single pea, chance decides.

Let the machine fill pods. For each pea it throws once. `Float64` gives a number from 0 up to 1, without the 1, and all parts of this stretch are equally likely. So a quarter of the numbers lie below 0.25, and those peas we make wrinkled:

```go file=examples/F6/c11peas/main.go region=pod
// pod gives a row of peas: o is a round pea, w a wrinkled one.
func pod(dice *rand.Rand, peas int) string {
    row := ""
    for range peas {
        if dice.Float64() < 0.25 {
            row += "w"
        } else {
            row += "o"
        }
    }
    return row
}
```

| Line | What the machine does |
| --- | --- |
| `dice *rand.Rand` | The function gets your generator. The star is a pointer, as in Chapter 5: the function throws your dice, not a copy of them. |
| `for range peas` | One round for each pea. We do not need the number of the round, so it has no name. |
| `dice.Float64() < 0.25` | One throw, and the question whether it fell into the first quarter. |
| `row += "w"` | Puts a letter at the end of the text. |

In `main` we fill four pods with eight peas each. Each pod gets a new generator, and we choose the seeds 1, 2, 3, and then 1 once more. The type `uint64` stands for whole numbers that are never negative, and `rand.NewPCG` asks for this type.

```go file=examples/F6/c11peas/main.go region=seeds
for _, seed := range []uint64{1, 2, 3, 1} {
    dice := rand.New(rand.NewPCG(seed, 1))
    fmt.Println("seed", seed, "gives", pod(dice, 8))
}
```

```text file=examples/F6/c11peas/session.txt region=run
$ go run .
seed 1 gives oooooooo
seed 2 gives woowwoow
seed 3 gives oowowowo
seed 1 gives oooooooo
```

Look at the first line and at the last one. They have the same seed, and they have the same pod, pea by pea. The seed is the place where the walk through the ring begins. The same beginning and the same rule give the same walk, today, tomorrow and on another computer. So the answer to your first prediction is: all ten.

::: definition def:f6-11-random-seed (Random seed)
A **random seed** is the number from which a generator sets its first state. The same program with the same seed gives the same row of pseudorandom numbers. Another seed gives a row that looks unrelated.
:::

The pod of the seed 1 has no wrinkled pea at all. Is something broken?

::: estimate est:f6-11-all-round (A pod with only round peas)
A pea is round with the chance 0.75. All eight peas are round with the chance $0.75^8 = 0.10$. So one pod in ten looks like this.
:::

## What a seed is good for

Chance that can be repeated is something that no garden and no laboratory has.

- You find a strange result. Run the program again with the same seed, and it comes back, so that you can look for its cause.
- You send your program to a colleague. She gets your numbers and not similar ones. That is [[reproducibility]] of the strictest kind.
- You ask how much of a result is chance. Change the seed and nothing else, and look at what moves.

So we follow two habits. Each program with chance prints its seed beside its result. And we choose the seed before we see the result. A person who tries seeds until the penguins say what they hoped has not found anything out. In this chapter the seed of the main runs is 11, the number of the chapter.

## The same throw again and again

Here is a mistake that nearly everybody makes once. It seems tidy to make the dice where they are needed, inside the loop:

```go file=examples/F6/c11samepea/main.go region=fault
for range peas {
    dice := rand.New(rand.NewPCG(seed, 1))
    if dice.Float64() < 0.25 {
```

```text file=examples/F6/c11samepea/session.txt region=run
$ go run .
seed 1 gives oooooooo
seed 2 gives wwwwwwww
seed 3 gives oooooooo
seed 4 gives oooooooo
seed 5 gives wwwwwwww
seed 6 gives oooooooo
```

Each pod has only one kind of pea. The machine did what the lines say: in each round it made a new generator, set it to the same seed, and threw once. The first throw after the same start is always the same. @fig:f6-11-one-hand shows both programs step by step.

::: figure fig:f6-11-one-hand {fig=f6-11-one-hand width=1 alt="Above, one seed leads through four boxes, state 1 to state 4, and below them hang a wrinkled, a round, a round and a wrinkled pea. In the lower row a new seed stands above each of four boxes, each box holds state 1, and below each hangs a wrinkled pea."}
One generator for all peas, above, and a new one for each pea, below. The peas are those that our two programs form with the seed 2. Below, the walk never gets past its first step.
:::

Make the generator once, before the loop, and hand it to the functions that need it. That is why `pod` takes `dice` and not a seed.

**One line to change.** In `main`, move the line `dice := ...` up, so that it stands before the loop, with the seed 1. Which of the four pods stays the same, and will the first and the last pod still be alike? Predict, then run it.

::: check chk:f6-11-one-throw-more
You and a colleague have the same program and the same seed, and you get the same ten pods. Then she makes her generator throw one die for fun, before the first pod. What do you expect of her ten pods?
:::

