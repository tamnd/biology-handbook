---
title: Ten thousand seeds in a loop
---

One bean took you a few seconds. Behind you stands a cabinet of a seed bank, and one of its drawers holds ten thousand beans. You would not write ten thousand programs. You would do the same thing again and again: take the next bean, weigh it, ask, count, until the drawer is empty.

We have no such drawer, so we make one up. All masses in this chapter are made-up numbers, and nobody weighed these beans. Each bean has a number, 0, 1, 2 and so on, and a rule gives it a mass: multiply the number by 93, divide by 301, keep what is left over, and add 200. In Go this is `200 + seed*93%301`. What is left over lies between 0 and 300, so each mass lies between 200 and 500 mg. The rule has nothing to do with a living plant. It is there because it hops about like a handful of beans, and because you can check it by hand.

::: example ex:f6-03-masses-by-hand (The first beans by hand)
Bean 0: $0 \times 93 = 0$, nothing is left over, and the mass is \qty{200}{mg}.

Bean 1: $1 \times 93 = 93$. That is less than 301, so all of it is left over, and $200 + 93 = 293$.

Bean 4: $4 \times 93 = 372$. Take away 301 once, and $372 - 301 = 71$ is left over. The mass is $200 + 71 = 271$, in mg.
:::

Let the program weigh five beans first. Five are few enough to check. From here on we print only the lines that matter. `package main`, `import` and `func main` stay as they were.

```go file=examples/F6/c03fiveseeds/main.go region=loop
for seed := range 5 {
    massMilligrams := 200 + seed*93%301
    fmt.Println("bean", seed, "has", massMilligrams, "mg")
}
```

```text file=examples/F6/c03fiveseeds/session.txt region=run
$ go run .
bean 0 has 200 mg
bean 1 has 293 mg
bean 2 has 386 mg
bean 3 has 479 mg
bean 4 has 271 mg
```

Beans 0, 1 and 4 agree with the work by hand. The new line is `for seed := range 5`. It makes a box with the name `seed` and carries out the lines between the braces five times. We call each time a round. In the first round `seed` holds 0, in the next one 1, and in the last one 4.

::: definition def:f6-03-loop (Loop)
A **loop of a program**, or loop for short, is a part of a program that the machine carries out again and again. Each time is called a round. Something must change from round to round, and something must end the loop. In Go a loop begins with the word `for`.
:::

Notice where the numbers start. Go counts from 0, so five beans have the numbers 0 to 4, and there is no bean 5. @sec:one-step-too-many comes back to this.

Now put the question inside the loop. Only a box for the count is new:

```go file=examples/F6/c03drawer/main.go region=loop
heavy := 0
for seed := range 10000 {
    massMilligrams := 200 + seed*93%301
    if massMilligrams > 350 {
        heavy++
    }
}
fmt.Println(heavy, "beans of 10000 are heavy enough to sow")
```

```text file=examples/F6/c03drawer/session.txt region=run
$ go run .
4983 beans of 10000 are heavy enough to sow
```

The line `heavy++` adds 1 to the number in the box `heavy`. It stands inside the `if`, and the `if` stands inside the loop. So for each bean the machine asks, and only for a heavy bean it counts. @fig:f6-03-drawer-loop shows the way of the program as a round trip.

::: figure fig:f6-03-drawer-loop {fig=f6-03-drawer-loop width=1 alt="An arrow leads from an open drawer of beans to a round path with three stations. At the top a bean on a balance, marked weigh the next bean. On the right the question more than 350? At the bottom a box with the name heavy, marked add 1 if yes. From the top a second arrow, marked no bean left, leads to a sheet with the words 4983 beans."}
The machine comes back to the same lines each time, with the next bean. When no bean is left, it goes on below the loop.
:::

::: estimate est:f6-03-how-many-heavy (Can 4983 be true?)
The masses run from 200 to 500 mg and are spread evenly, by the way we made them. There are $500 - 200 + 1 = 301$ possible masses. Of these, 351 to 500 are heavy, which is 150. So the share of heavy beans should be about $150 / 301 = 0.498$, and among 10,000 beans about $10000 \times 150 / 301 \approx 4983$.
:::

The estimate and the program agree. If the program had said 498 or 9,966, you would have looked for a fault, although no message had come. Real beans would not agree so well with a sum on paper, because their masses crowd around a middle value.

::: check chk:f6-03-inside-or-outside
What would the program print if the line `heavy := 0` stood inside the loop, as its first line? Think of what happens to the box in each round, and of what the last line of the program can see.
:::

::: check chk:f6-03-last-seed
The loop runs with `range 10000`. What is the number of the last bean? Work out its mass by hand. You may use $301 \times 3089 = 929789$.
:::
