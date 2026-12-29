---
title: Solutions
---

## Are you ready?

::: answer chk:f6-04-ready
1. The first makes a new box with the name `width` and puts 5 into it. The second puts 6 into the same box, and the 5 is gone.
2. It is 3. A division of whole numbers drops the part after the point.
3. `s[0]` is the first letter and `s[3]` the fourth, the last one.
4. They run when the condition after `if` is true.
5. Probably not. Counts of the same flask spread around a mean, so 17 or 25 would be no surprise.
:::

## Check yourself

::: answer chk:f6-04-ten-wide
Twice as wide means $2 \times 2 \times 2 = 8$ times the volume: $8 \times 65.45 = \qty{523.6}{\micro m^3}$.
:::

::: answer chk:f6-04-trace-two
`widthMicro` is 2, `surface` is $3.14 \times 4 = 12.56$, and `volume` is $12.56 \times 2/6 = 4.19$.
:::

::: answer chk:f6-04-wrong-order
The compiler takes the line, because three numbers stand there. The time stands in the place of the first density, and all the others moved by one place. So the function works with a culture that grew from 180 to 520,000 cells per mL in 2,100,000 minutes, which is four years.
:::

::: answer chk:f6-04-one-job
1. One job. 2. Four jobs: for example `withoutSpaces`, `toNumber` and a function that says whether the number can be true, while the warning is printed by the caller. 3. One job.
:::

::: answer chk:f6-04-tenth
21,000 comes back: $21 \times 0.1 / 0.0001$. That is a hundred times too low. You notice it when you compare with the morning count of 520,000, or when you ask whether a dilution can be below 1. The function could refuse such a number.
:::

::: answer chk:f6-04-first-version-n
Nine of the twelve letters are G or C, so it gives 0.75. NaN looks strange and makes you stop. 0.75 looks like any other share, so nobody asks.
:::

::: answer chk:f6-04-zero-or-error
(a) 0 is right: no G and no C. (b) An error: there is no mean of no fish. (c) 0 is right. (d) An error: no doubling took place, so there is no time for one.
:::

::: answer chk:f6-04-four-rounds
`cells := 30` and `for round := range 4`. The last line is `round 4 cells 480`, since $30 \times 16 = 480$.
:::

::: answer chk:f6-04-inner-first
`doublings` ends first, then `doublingMinutes`, and `main` last. The outer function has to wait for the inner one.
:::

::: answer chk:f6-04-hundred-wide
$6/100 = 0.06$. It stands between yeast, 1.2, and the human egg, 0.05, close to the egg.
:::

## Recall

::: answer chk:f6-04-recall
1. The name, the inputs in brackets with their types, and the types of the results.
2. They are gone. Only the returned values come back.
3. It finds a wrong number of inputs and a wrong type. It does not find two inputs of the same type in the wrong order, or a wrong unit.
4. The printed number is on the screen, and the program cannot use it any more. The returned number can be used in the next line.
5. What comes back and in which unit, what the inputs mean, and when there is no answer.
6. There is no error, so the other result can be used.
7. 0 is a false answer that looks true. NaN shows that there is no number, but not why. An error says why.
8. It makes no program at all, so nothing runs, and it gives the place and the reason.
9. 12 times, and `i` goes from 0 to 11.
10. Counts vary by chance. The spread of 21 is large compared with 21 itself, and the spread of 210 is a smaller part of 210.
:::

## Exercises

::: answer exr:f6-04-lay-and-hatch
`hatch(lay(7))` is 17 and `lay(hatch(7))` is 15.
:::

::: solution exr:f6-04-lay-and-hatch
The inner call works first, because the outer one needs its result. 7 birds lay 35 eggs, and $35/2$ in whole numbers is 17 chicks. In the second, 7 goes into `hatch`, which gives 3, and 3 goes into `lay`, which gives 15. The types fit, since both functions take and give an `int`. But the 7 birds were treated as 7 eggs.
:::

::: answer exr:f6-04-five-doublings
20 minutes for one doubling.
:::

::: solution exr:f6-04-five-doublings
100, 200, 400, 800, 1,600, 3,200: these are five doublings. $100/5 = 20$. The function takes the same way: the factor is 32, `math.Log2(32)` is 5, and $100/5$ is 20.
:::

::: answer exr:f6-04-no-way-back
It promises a `float64`, and no line returns one. Either write `return volume` in place of the print, or take the second `float64` out of the first line.
:::

::: solution exr:f6-04-no-way-back
The machine names the last brace, the place where the function ends without having kept its promise. With `return volume` the function gives its number to the caller, and the caller may print it. Without the type it is a function that prints. The first repair is better, since the volume can then be compared and divided.
:::

::: answer exr:f6-04-judge-the-names
For example: `func leafGrams(areaCm2, gramsPerCm2 float64) float64`; `func kelvin(celsius float64) float64`; `func onlyACGT(s string) bool`.
:::

::: solution exr:f6-04-judge-the-names
1. You must guess what is calculated, what `a` and `b` are, and in which units. 2. You must guess the unit that goes in and the unit that comes out, and a wrong guess is wrong by 273. 3. You must guess what is checked, and whether `true` means good or bad.
:::

::: answer exr:f6-04-duckweed
Nobody catches the result. Write `leaves = nextWeek(leaves)`, and the output is `after 4 weeks: 1620`.
:::

::: solution exr:f6-04-duckweed
The function multiplies its copy by 3 and returns 60, four times over, and each 60 is lost. The box `leaves` in `main` keeps its 20. With the repair it holds 60, 180, 540 and 1,620. By hand: $20 \times 3^4 = 20 \times 81 = 1620$.
:::

::: answer exr:f6-04-share-of-nothing
The whole numbers are divided first, and `43 / 50` is 0. The answer is right for 0 and for 50 sprouts only. Write `float64(sprouts) / float64(sown)`.
:::

::: solution exr:f6-04-share-of-nothing
`float64(sprouts / sown)` changes the type after the division, when the fraction is already lost. For 1 to 49 sprouts the division of whole numbers gives 0. The two tests were the only two inputs for which the fault does not show. So test 25 of 50 as well, where 0.5 must come out.
:::

::: answer exr:f6-04-a-rod
One possible function:

```go file=examples/F6/c04sol1/main.go region=program
// rodVolume gives the volume (µm³) of a rod with round ends:
// a cylinder, and two half balls that make one ball.
// long is the whole length and wide the width, both in µm.
func rodVolume(long, wide float64) float64 {
    cylinder := math.Pi / 4 * wide * wide * (long - wide)
    ball := math.Pi / 6 * wide * wide * wide
    return cylinder + ball
}
```

It gives 0.52 for `rodVolume(1, 1)` and 4.60 for `rodVolume(3.9, 1.3)`.
:::

::: solution exr:f6-04-a-rod
A rod that is as long as it is wide is a ball, so the known answer is the 0.52 of our round bacterium. For *Escherichia coli* the cylinder has $\pi/4 \times 1.3^2 \times 2.6 = \qty{3.45}{\micro m^3}$, and the two half balls together have $\pi/6 \times 1.3^3 = \qty{1.15}{\micro m^3}$. The sum is $\qty{4.60}{\micro m^3}$, which is 5 percent above the measured mean of 4.4. That is close, since the mean volume of many cells is not the volume of a cell with the mean length and the mean width.
:::

::: answer exr:f6-04-seeds-with-errors
One possible function:

```go file=examples/F6/c04sol2/main.go region=program
// germinated gives the share of the seeds that germinated.
func germinated(sprouts, sown int) (float64, error) {
    if sown <= 0 {
        return 0, fmt.Errorf("%d seeds were sown", sown)
    }
    if sprouts < 0 || sprouts > sown {
        return 0, fmt.Errorf("%d sprouts from %d seeds",
            sprouts, sown)
    }
    return float64(sprouts) / float64(sown), nil
}
```

The four calls give 0.86, then 0, then the error `50 sprouts from 43 seeds`, then the error `0 seeds were sown`.
:::

::: solution exr:f6-04-seeds-with-errors
Three things cannot be true: no seeds or fewer than none were sown, fewer than no sprouts, and more sprouts than seeds. The second call shows why 0 must not mean "no answer": 0 of 50 is a sad result, and a true one. The third call is what happens when the two numbers change places. The comment should say: "It gives an error when sown is not above 0 or when sprouts is not between 0 and sown."
:::

::: answer exr:f6-04-a-strangers-function
The length of the longest run of one letter. For `ACCGTTTTGA` it is 4.
:::

::: solution exr:f6-04-a-strangers-function
The table, with `i` counted from 0:

| `i` | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| letter | A | C | C | G | T | T | T | T | G | A |
| `now` | 1 | 1 | 2 | 1 | 1 | 2 | 3 | 4 | 1 | 1 |
| `best` | 1 | 1 | 2 | 2 | 2 | 2 | 3 | 4 | 4 | 4 |

`now` counts how long the current run is. It goes back to 1 when the letter changes. `best` keeps the largest value so far. A good first line is `func longestRun(s string) int`, with the comment "longestRun gives the length of the longest run of one letter in s, and 0 for an empty text."
:::

::: answer exr:f6-04-a-flask-in-numbers
1. 7.4 million in each mL, and about 1.9 billion in the flask. 2. About 0.12 mL. 3. A few drops.
:::

::: solution exr:f6-04-a-flask-in-numbers
$37 \times 20 / 0.0001 = 7.4 \times 10^6$ cells in each mL. Times 250 mL this is $1.85 \times 10^9$ cells. Times $\qty{65}{\micro m^3}$ it is $1.2 \times 10^{11}\,\unit{\micro m^3}$, and divided by $10^{12}$ it is $\qty{0.12}{mL}$. That is about two drops, if a drop has $\qty{0.05}{mL}$. More than 99.9 percent of the cloudy liquid is not yeast.
:::

::: answer exr:f6-04-minus-one
The 20 empty pieces pull the mean down without a message. The colleague is right only when a person looks at each number.
:::

::: solution exr:f6-04-minus-one
Say that the other 980 pieces have a mean share of 0.50. The sum is $980 \times 0.5 - 20 = 470$, and the mean over 1,000 is 0.47. This looks like a share, and nothing tells you that 20 values were never shares. With an error the calling function has to decide: leave the piece out and count how many were left out, or stop. In a list of ten numbers a -1 does catch the eye. But nobody can say today who will call the function.
:::

::: answer exr:f6-04-cut-a-task
One possible cut has four functions: the area of one leaf in cm², the mean of the leaf areas, the leaves of the tree, and the leaf area of the tree in m².
:::

::: hint exr:f6-04-cut-a-task
Begin at the end: which two numbers would you multiply to get the answer? Each of them is the result of a function. One is `leavesOnTree(leavesCounted, twigsCounted, twigsOnTree int) (float64, error)`. It needs the error, because the number of counted twigs could be 0. The leaves and the tree have `leafCm2(longCm, wideCm float64) float64` and `treeM2(leaves, meanLeafCm2 float64) float64`. The change from cm² to m², a division by 10,000, belongs into one function only. The mean of ten areas needs a list of values, which is the subject of Chapter 5.
:::

::: answer exr:f6-04-letters-n
`GGNAAT` gives 0.4 and one N. `NNN` gives an error, since no letter is known. `GGXA` gives an error for the letter X at place 3.
:::

::: hint exr:f6-04-letters-n
Use three boxes for whole numbers: one for G and C, one for the known letters, one for N. A letter G adds 1 to two of them. Divide by the known letters and not by `len(s)`, and ask before you divide whether there are any. In `GGNAAT` five letters are known and two are G or C. The first line is `func gcOfKnown(s string) (float64, int, error)`. With an error, let the share be 0, and say so in the comment.
:::

::: answer exr:f6-04-six-over-width
1. $\pi d^2 / (\pi d^3/6) = 6/d$. 2. $6 d^2/d^3 = 6/d$. 3. $4/d$, the smallest of the three. 4. $\qty{12}{\micro m}$.
:::

::: hint exr:f6-04-six-over-width
A cube has six faces of the area $d^2$. For the thread, unroll the side of a cylinder of the length $L$: it is a rectangle of $\pi d$ by $L$, and the volume is $\pi d^2 L/4$. The length falls out of the ratio. For the last question set $6/d$ equal to 0.5. Yet roots and fungi use threads. A thread can grow longer without a loss, because its ratio does not depend on $L$. A ball that grows gets wider.
:::

::: answer exr:f6-04-find-the-sign
1. Both inputs have the same type, and a subtraction in either order is good Go. 2. For example a call with known numbers, a run with simulated data, and a run with a protein whose shape is known; all three find it. 3. A mirror image has the same distances and the same angles as the real thing.
:::

::: hint exr:f6-04-find-the-sign
For the second question, start small. `difference(5, 3)` must be 2, and this takes a minute. Then go up: a data set for which you know the whole answer. Think also of a check that does *not* find it: running the program twice gives the same wrong result twice. For the third question, hold your left hand in front of a mirror. Everything about the hand in the mirror is right, except which hand it is. Only knowledge from outside can decide.
:::
