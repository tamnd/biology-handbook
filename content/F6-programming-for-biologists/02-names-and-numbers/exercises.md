---
title: Exercises
---

Write your answer on paper before you run anything. For each number that comes out, ask two things: what is its unit, and can it be true?

::: exercise exr:f6-02-linked-boxes {level=1 kind=computation}
Predict the output, with the boxes drawn after each line. Then run it.

```go file=examples/F6/c02solcopy/main.go region=program
func main() {
    eggs := 5
    chicks := eggs
    eggs = 3
    fmt.Println(eggs, chicks)
}
```
:::

::: exercise exr:f6-02-two-kinds-of-division {level=1 kind=computation}
Work out by hand what Go gives, with all numbers as whole numbers.

1. `7 / 2` and `7 % 2`
2. `2 / 7` and `2 % 7`
3. `50 / 12` and `50 % 12`
4. You put 50 tubes into racks of 12. What do the two numbers of part 3 mean?
:::

::: exercise exr:f6-02-choose-type {level=1 kind=context}
Choose a type and a good name for each of these values. Put a unit in the name where there is one.

1. The number of petals of a hibiscus flower.
2. The mass of a mouse, about \qty{20.5}{g}.
3. The scientific name on a label in a museum.
4. Whether a seed has sprouted.
5. The temperature of a nest, \qty{36.4}{°C}.
6. The mean number of eggs in 12 nests.
:::

::: exercise exr:f6-02-read-the-message {level=1 kind=context}
A friend corrects the mass of a bird and gets this answer from the compiler:

```text file=examples/F6/c02solmessage/session.txt region=wrong
$ go run .
# solmessage
./main.go:7:14: cannot use "3950" (untyped string constant) as int value in assignment
```

1. In which line is the fault?
2. What did your friend type, and what should stand there?
3. What would have happened if the machine had accepted the line?
:::

::: exercise exr:f6-02-unit-names {level=1 kind=context}
A program about a honey bee has the names `m`, `t2`, `Time`, `wing` and `d`. In this order the values are \qty{0.1}{g} for the bee, \qty{120}{s} for a flight, 14 for the time of day, 230 wing beats in one second, and \qty{600}{m} for the distance.

1. Give each a name that a stranger understands.
2. Which two of the old names could be confused most easily, and what would happen?
:::

::: exercise exr:f6-02-mean-flipper {level=2 kind=data}
The first three birds of the penguin table have flippers of 181, 186 and \qty{195}{mm} [@gorman2014].

1. Work out the mean by hand to two decimals.
2. What does `(181 + 186 + 195) / 3` give in Go, and why?
3. Write a program that prints the mean with two decimals and the unit. How large is the error of part 2 in mm, and could you see it with a ruler that is good to \qty{1}{mm}?
:::

::: exercise exr:f6-02-percent {level=2 kind=computation}
Two friends want the percent of beans that sprouted, 17 of 20, with whole numbers only. One writes `sprouted / sown * 100`, the other `sprouted * 100 / sown`. The machine works from left to right.

1. Work out both by hand, one step at a time.
2. Run both. Which one can you defend, and what does it still lose for 1 of 3 beans?
:::

::: exercise exr:f6-02-plate {level=2 kind=computation}
A plate for samples has 8 rows with 12 holes each. The samples are numbered from 1 and fill row 1 from left to right, then row 2. In which row and column is sample 50?

1. Find it with paper, and find samples 12 and 13 too.
2. Somebody writes `sample / 12 + 1` for the row. For which of the samples 12, 13 and 50 is that wrong?
3. Write a program with `/` and `%` that is right for all three.
:::

::: exercise exr:f6-02-fast-bee {level=2 kind=context}
You find a program of another person about a honey bee that flew \qty{600}{m} in 2 minutes (made-up numbers). It has three lines: `distance := 600.0`, then `time := 2.0`, then `fmt.Printf("%.1f m/s\n", distance/time)`.

The output is `300.0 m/s`. Sound travels at about \qty{340}{m/s}.

1. Can the answer be true?
2. What is the unit of `distance/time` here?
3. Rewrite the program with units in the names, and run it.
:::

::: exercise exr:f6-02-read-the-table {level=2 kind=data}
Here are four rows and four columns of the penguin table, as the authors gave them [@gorman2014].

| Individual ID | Flipper Length (mm) | Body Mass (g) | Sex |
| --- | --- | --- | --- |
| N1A1 | 181 | 3750 | MALE |
| N1A2 | 186 | 3800 | FEMALE |
| N2A1 | 195 | 3250 | FEMALE |
| N2A2 | NA | NA | NA |

1. Give each column a name for a program and a type.
2. NA means that no value was taken. Why does it not fit into an `int`? What would go wrong if somebody wrote 0 in its place and worked out the mean mass of the four birds?
3. Work out the mean mass of the birds that were weighed.
:::

::: exercise exr:f6-02-exact-claim {level=2 kind=context}
Judge this claim: "Machines cannot even add 0.1 and 0.2, so I do my statistics by hand". Give the size of the error, and compare it with the error of an instrument you know. Name the one place where the person has a point.
:::

::: exercise exr:f6-02-point-that-does-not-help {level=3 kind=context}
A classmate has read this chapter and repairs the program for the beans. Both boxes were made from whole numbers, `sown := 20` and `sprouted := 17`. The new line is `share := sprouted / 20.0`, and the program still prints 0.

1. The value `20.0` stands in the text and has no box. Which type must it take when it meets `sprouted`?
2. Change the line so that it gives 0.85, in two different ways.
3. What would the compiler say to `share := sprouted * 0.5`, and why is that a better thing to happen?
:::

::: exercise exr:f6-02-colony {level=3 kind=computation}
A round colony of bacteria on a plate covers \qty{12.6}{mm^2}. The area of a circle with the diameter $d$ is $\pi d^2 / 4$.

1. Solve for $d$ and work it out by hand.
2. Write a program that prints the diameter with its unit. The kit `math` has `math.Pi` and `math.Sqrt`. Think about how to write "square millimetres" in a name.
3. Put the diameter back into the formula and see whether the area returns.
:::

::: exercise exr:f6-02-order-of-adding {level=3 kind=computation}
The whale has \qty{270000000}{g} and the bacterium \qty{0.000000000001}{g}.

1. Predict what `whaleGrams + bacteriumGrams - whaleGrams` prints, and what `whaleGrams - whaleGrams + bacteriumGrams` prints.
2. Run both. On paper the two are equal. Which rule of school arithmetic does a machine break here?
3. You have to add the masses of a whale, 40 fish and ten million small animals of the plankton. In which order do you add, and why?
:::

::: exercise exr:f6-02-mean-of-pictures {level=3 kind=computation}
Two pictures of one cell are averaged to make the noise smaller. A spot has 200 in the first and 100 in the second, both of type `byte`.

1. What does `(first + second) / 2` give? Work it out by hand.
2. Give two ways to get 150. One of them moves the numbers into a larger box.
3. Your two ways do not always agree. Try 201 and 101. What does each give, and which one would you use?
:::
