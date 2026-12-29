---
title: Does the dice program work?
---

A gardener empties 8,000 peas out of their pods, and a program does the same on a screen. How many are wrinkled? In Chapter 6, Tests, each answer was worked out by hand. Here the answer changes with the seed. But F4 tells us the middle of all possible answers, and how far from it chance usually goes.

::: example ex:f6-11-room-for-chance (How far may 8,000 peas go?)
Expected: a quarter of 8,000, which is 2,000 wrinkled peas.

For one pea, count 1 if it is wrinkled and 0 if not. The variance of this number is $\frac{1}{4} \times \frac{3}{4} = \frac{3}{16}$. For 8,000 peas that do not influence each other, the variances add up to $8000 \times \frac{3}{16} = 1500$.

The standard deviation is the root of it, $\sqrt{1500} = 38.7$ peas. Four of them make 155.
:::

So a right program gives between 1,845 and 2,155 wrinkled peas nearly always. That is something to test:

```go file=examples/F6/c11peas/main_test.go region=test
func TestWrinkled(t *testing.T) {
    const seed, peas = 1, 8000
    dice := rand.New(rand.NewPCG(seed, 1))
    n := wrinkled(dice, peas)
    // 2,000 expected. Four standard deviations are 155.
    if n < 2000-155 || n > 2000+155 {
        t.Errorf("seed %d: %d wrinkled, want 1845 to 2155", seed, n)
    }
}
```

```text file=examples/F6/c11peas/session.txt region=pass
$ go test
PASS
ok      peas    0.454s
```

Why four standard deviations, and not two? A limit of two would let a right program fail with 1 seed in 22, and you would soon stop listening to the alarm. With four it is about 1 seed in 17,000. And since the seed stands in the test, the same test passes today and next year.

## A fault that the test finds

Does the test find anything? People say of Mendel's peas that they come "three to one". In a hurry that turns into one third:

`if dice.Float64() < 1.0/3 {`

The pods still look like pods. The test counts:

```text file=examples/F6/c11peas/session.txt region=fail
$ go test
--- FAIL: TestWrinkled (0.93s)
    main_test.go:16: seed 1: 2624 wrinkled, want 1845 to 2155
FAIL
exit status 1
FAIL    peas    1.444s
```

That is about 16 standard deviations too many. "Three to one" means three round peas for one wrinkled pea, so one in four. @fig:f6-11-spread shows both programs with their chance.

::: figure fig:f6-11-spread {fig=f6-11-spread width=1 alt="A graph over the number of wrinkled peas. A narrow hill around 2,000, chance 1 in 4, lies inside a pale band marked the test passes. A second hill around 2,667, chance 1 in 3, lies far outside."}
What chance does to 8,000 peas, worked out exactly. The band is the room that the test allows.
:::

With 8 peas the two hills would lie on top of each other. A test with too few throws has the same trouble as an experiment with too few animals: it says that all is well, because it could not have seen anything else. @exr:f6-11-small-test shows how many peas a test needs.

Not all of a dice program is a matter of chance. A pod of 0 peas is empty, and a pod of 8 peas has 8 letters. The same seed gives the same pod twice. Test such things first, because there the answer is exact.

## Back to the zoologist

Weldon's 26,306 throws of twelve dice are 315,672 dice. For a fair die, a five or a six has the chance $\frac{1}{3}$. The standard deviation of the share among so many dice is

$$\sqrt{\frac{\frac{1}{3} \times \frac{2}{3}}{315672}} = 0.00084 .$$

He found 0.3377 in place of 0.3333, which is 0.0044 more [@dimitriadis2016dice]. That is 5.2 standard deviations. Fair dice would stray so far about twice in ten million such series. So it was not the play of chance: something leaned a little towards the large faces. The numbers do not say whether that was the dice, the hand or the notes. In 2009 Zacariah Labby let a machine repeat all 26,306 throws [@labby2009dice], and the shares came out close to those of fair dice [@dimitriadis2016dice].

## A real die against the program

Here are 120 throws of the machine's die, five times over. The function counts in a slice with seven places, so that the face 6 has the index 6 and the place with the index 0 stays empty:

```go file=examples/F6/c11die/main.go region=count
// countFaces throws a die and counts how often each face comes up.
// counts[1] belongs to the face 1, and counts[0] must stay 0.
func countFaces(dice *rand.Rand, throws int) []int {
    counts := make([]int, 7)
    for range throws {
        face := dice.IntN(6) + 1
        counts[face]++
    }
    return counts
}
```

```text file=examples/F6/c11die/session.txt region=run
$ go run .
seed    1    2    3    4    5    6
   1   22   21   20   22   12   23
   2   19   25   17   20   22   17
   3   18   19   21   25   21   16
   4   13   23   13   25   28   18
   5   24   13   15   22   27   19
```

Expected are 20 of each face. The machine's own die gives once 12 and once 28. Keep that in mind when you judge your own die.

:::: lab lab:f6-11-real-die (A real die against the program) {kind=home kit=kitchen hazard=0 minutes=40 replicates=2 control="the same 120 throws by the program, with five seeds chosen beforehand" people=none}
*Question.* Can you tell a real die from the die of the program by the counts of 120 throws?

*Your prediction.* Write down the largest and the smallest count that you expect.

::: safety
A die is small enough to choke on. Keep it away from children under four and from pets, and look for it on the floor at once when it falls. There is no other danger.
:::

*You need.* One die, a cup, a plate with a rim, paper and a pencil, and the program of this section.

*Steps.*

1. For each throw, shake the cup three times, turn it over on the plate, and read the upper face. Decide now what you do with a die that leaves the plate or leans on the rim.
2. Throw 60 times and make a stroke for each face in a table with six columns. Rest your hand, then throw 60 times more, with strokes in a second row.
3. Write down five seeds. Only then run the program with them.
4. Copy your six counts on one strip of paper and the five rows of the program on five more. Mix them. Ask another person which one is the real die.

*Analysis.* The standard deviation of one count is $\sqrt{120 \times \frac{1}{6} \times \frac{5}{6}} = 4.1$. Three of them on each side of 20 give the room from 8 to 32. A fair die leaves it with one of its faces in about 14 labs of 1,000. Is one of your counts outside? If a face is high in the first 60, is it high in the second 60 too?

*What could be wrong.* A short shake leaves the die near its last face. A tired eye makes strokes in the wrong column. And the test is weak: a die that shows the six in one throw of five would pass it nearly always.

*Cleaning.* Put the die back into its game. There is no waste.

::::

::: check chk:f6-11-red-test
A friend's test of a dice program fails about once a week and passes when it is run again. Name two things in the test that could be the cause.
:::

