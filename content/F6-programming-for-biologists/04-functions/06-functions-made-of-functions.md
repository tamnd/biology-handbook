---
title: Functions made of functions
---

Now the flask as a whole. In the morning you count 52 yeast cells in the chamber, undiluted. At noon you count 21, diluted ten times. How long does one doubling take, and is there a doubling time at all?

One function turns a count into a density. One should say how many doublings lie between two densities. One divides the time by the doublings. The new ones are short, because each leaves a job to another:

```go file=examples/F6/c04flask/main.go region=functions
// doublings says how many times a culture doubled while it grew
// from start to end. It gives an error when it did not grow.
func doublings(start, end float64) (float64, error) {
    if start <= 0 || end <= start {
        return 0, fmt.Errorf("no growth from %.0f to %.0f",
            start, end)
    }
    return math.Log2(end / start), nil
}

// doublingMinutes gives the time of one doubling in minutes.
func doublingMinutes(start, end, minutes float64) (float64, error) {
    n, err := doublings(start, end)
    if err != nil {
        return 0, fmt.Errorf("doubling time: %v", err)
    }
    return minutes / n, nil
}
```

The first function asks for the hard cases before it works. A culture that starts with no cells, or that ends with no more cells than it had, did not double. The sign `||` means "or", as in Chapter 3. The second function has no such question of its own. It calls `doublings` and looks at the error. If there is one, it puts its own words in front, "doubling time:", and passes it on. The `%v` in the text is the gap for the error.

In `main` we count, call, and call once more with morning and noon in the wrong order. The function that prints has the same form as `report` in @sec:when-a-function-cannot-answer.

```text file=examples/F6/c04flask/session.txt region=run
$ go run .
one doubling in 89 min
no answer: doubling time: no growth from 2100000 to 520000
```

Remember the 89 minutes below zero of @sec:what-goes-in-and-what-comes-out. The same mix-up now gives a sentence. Read it from the left, and it leads you inward: no doubling time, because no growth, from this number to that number. And you see that the two numbers stand the wrong way round.

@fig:f6-04-call-tree shows who calls whom. A number travels up from each box to the one above it. An error travels up the same way, and each function on the way can add a few words.

::: figure fig:f6-04-call-tree {fig=f6-04-call-tree width=1 alt="Two trees of boxes. In a, main calls cellsPerMl twice, which gives 520000 and 2100000, and doublingMinutes, which calls doublings. The number 2.01 goes up to doublingMinutes, and 89 min to main. In b, doublings sends up no growth, doublingMinutes puts doubling time in front, and main prints no answer with both."}
The functions of the flask, with two calls. In (a) numbers come up. In (b) the lowest function has no answer, and the reason comes up, with a few words more at each step.
:::

## Is 89 minutes true?

Ask three questions.

**Does it agree with the work by hand?** Yes: 2.01 doublings in 180 minutes, so a little less than 90 minutes each.

**Can it be true for the living thing?** For a common laboratory strain of baker's yeast in a rich medium, about 90 minutes is the usual value [@sherman2002]. Our counts are made up, and we chose them close to life. If your flask gave 9 minutes or 900, you would look for a fault first, in the counts or in the program.

**How sure is it?** The program prints 89 and not a word about doubt. Yet 21 cells is a small count. Another drop from the same flask could well have 16 cells or 26. Call the function with these two counts, and the answers are 111 minutes and 78 minutes. So do not write "89.38 minutes" in a report. Give the counts, and count more squares, as Volume F4 told you.

## Small parts, one after another

One question about a flask became three small questions, and each has a function that you can read at one glance and check by hand. `doublings(100, 800)` must be 3. `cellsPerMl(1, 1)` must be 10,000. When the parts are right and the whole is wrong, the fault is in the way they are joined. Chapter 6, Tests, makes a method out of this.

How long may a function be? A guide for scientists who write programs says: no longer than a page, which is about 60 lines [@wilson2017]. Most of ours have fewer than ten.

::: check chk:f6-04-inner-first
In which order does the machine finish the functions in the first call of the program: `main`, `doublings`, `doublingMinutes`?
:::
