---
title: A loop that waits
---

Lay a dry bean in water in the evening, and in the morning it is large and smooth. A dry seed takes up water fast at first and then ever more slowly, until nearly no more goes in. Later, if the seed is alive, the young root pushes out and the uptake begins again [@waterworth2019]. How long would you leave a bean in the bowl? You would not say "six rounds". You would say "until it is nearly full".

So this loop has no number of rounds to begin with. It has a condition. Take a bean with made-up numbers: dry it has 200 mg, and full it has 400 mg. Our made-up rule is that in each hour it takes up a tenth of the water that it still lacks. By hand:

- Hour 1: it lacks 200, takes up 20, and has 220.
- Hour 2: it lacks 180, takes up 18, and has 238.
- Hour 3: it lacks 162, takes up 16.2, and has 254.2.

The third form of `for` has only the condition. Read it as "as long as":

```go file=examples/F6/c03soak/main.go region=loop
massMilligrams, fullMilligrams := 200.0, 400.0
hours := 0
for massMilligrams < 390 {
    gap := fullMilligrams - massMilligrams
    massMilligrams += 0.1 * gap
    hours++
    if hours <= 3 {
        fmt.Printf("hour %d: %.1f mg\n", hours, massMilligrams)
    }
}
fmt.Printf("%d hours, %.1f mg, stop\n", hours, massMilligrams)
```

```text file=examples/F6/c03soak/session.txt region=run
$ go run .
hour 1: 220.0 mg
hour 2: 238.0 mg
hour 3: 254.2 mg
29 hours, 390.6 mg, stop
```

The line before `hours` fills two boxes at once, the left name with the left value. The first three hours agree with the work by hand. After that the program printed nothing until the condition was false, in hour 29. @fig:f6-03-water-curve shows all the hours.

::: figure fig:f6-03-water-curve {fig=f6-03-water-curve width=1 alt="A graph of the mass of the bean in mg, from 200 to 400, against the time in hours, from 0 to 40. The points climb steeply at first and then flatten. A dashed level line at 400 mg is marked full, and a solid one at 390 mg is marked stop here. The points cross the lower line at hour 29. A small wrinkled bean stands near the start and a large smooth one near the end."}
One bean with made-up numbers, hour by hour. The points cross the line at 390 mg in hour 29, and they never cross the line at 400 mg.
:::

Is it plausible? After each hour 90 percent of the gap is left. The gap began at 200 mg and must shrink to 10 mg or less, a twentieth. And $0.9^{28} = 0.0523$ is still above $0.05$, while $0.9^{29} = 0.0471$ is below it. So 29 hours is right for this rule. Whether the rule is right for a bean is another question, and only a balance and a bowl can answer it.

## A loop that never ends

What if you wait until the bean is completely full? It sounds like a small change. The next program has the line `for massMilligrams < fullMilligrams {`, and it reports after each hundred hours. We make the program with `go build` and start it. `| head -3` shows only the first three lines, and after them the program is stopped.

```text file=examples/F6/c03endless/session.txt region=run
$ go build
$ ./endless | head -3
hour 100: 400.0 mg
hour 200: 400.0 mg
hour 300: 400.0 mg
```

Without `head` it would print until you stop it. The screen says `400.0`, and still the loop goes on. Two things come together here. First, a tenth of what is missing never closes the gap: something is always missing. Second, the numbers have only so many digits, as you saw in Chapter 2. After some hundred hours the step is so small that adding it no longer changes the box. The box stands a tiny bit below 400, `%.1f` rounds it when it prints, and the condition stays true for ever.

If this happens to you, nothing is broken. Hold down Ctrl and press C, and the program stops. Then ask the two questions for each loop that waits:

- What makes the condition false one day? Something in the loop must move toward it. Here the mass moves, but it never arrives.
- Does the condition ask for an exact hit? With measured numbers, ask for "near enough", such as 390 of 400.

## Skip one, or leave early

`continue` ends this round and goes on with the next. `break` ends the whole loop. Here you fill a tray with 100 heavy beans. You skip the beans that a beetle has eaten into, and you stop when the tray is full, although the drawer is not empty. The beetle is made up too: it takes each ninth bean.

```go file=examples/F6/c03tray/main.go region=loop
sown, pickedUp := 0, 0
for seed := range 10000 {
    pickedUp++
    if seed%9 == 4 { // made up: a beetle has eaten into it
        continue
    }
    if 200+seed*93%301 > 350 {
        sown++
    }
    if sown == 100 { // the tray is full
        break
    }
}
fmt.Println(sown, "beans sown,", pickedUp, "picked up")
```

```text file=examples/F6/c03tray/session.txt region=run
$ go run .
100 beans sown, 224 picked up
```

Check it with a rough sum. About half of the beans are heavy, and eight of nine are whole. So a share of about $0.498 \times 8/9 = 0.443$ of the beans can be sown, and for 100 of them you pick up about $100 / 0.443 \approx 226$. The program picked up 224.

Notice where `pickedUp++` stands. A bean with a hole was picked up as well, so the line comes before `continue`.

::: check chk:f6-03-which-for
Which form of `for` fits each task? (a) Measure each of 24 leaves. (b) Feed a culture until it has reached a given density. (c) Look at each letter of a gene.
:::

::: check chk:f6-03-does-it-end
A box `cells` holds 1. A loop goes on as long as `cells != 1000`, and in each round the number of cells doubles. Does this loop end when it should? Follow the first ten rounds.
:::
