---
title: Solutions
---

## Are you ready?

::: answer chk:f6-03-ready
1. It makes a box with the name `massMilligrams` and puts 420 into it.
2. `7 / 2` is 3, because the division of two whole numbers leaves out the rest. `7 % 2` is 1, which is this rest.
3. From the top line to the bottom line, one after another.
4. Add the four masses and divide by 4.
5. You know that the machine could carry out each line. You do not know that the lines say what you meant, so you compare the result with a value that you know.
:::

## Check yourself

::: answer chk:f6-03-at-the-limit
A bean of 400 mg goes to "middle": 400 is not more than 400, but it is more than 300. A bean of 300 mg goes to "small", because 300 is not more than 300 either.
:::

::: answer chk:f6-03-join-questions
`massMilligrams > 350 && holes == 0`. Both parts must be true, so they are joined with `&&`. The question "is it 0?" has two equals signs.
:::

::: answer chk:f6-03-inside-or-outside
The box would be made new, with 0 in it, in each round, and it would be gone at the end of the round. The last line stands outside the loop and cannot see it. So the compiler refuses the program with the words `undefined: heavy`: at this place there is no box with that name.
:::

::: answer chk:f6-03-last-seed
The last bean has the number 9999. $9999 \times 93 = 929907$. Take away 929789, and 118 is left over. The mass is $200 + 118 = 318$, in mg.
:::

::: answer chk:f6-03-index-or-letter
`dna[3]` is C, the fourth letter. A biologist who says "letter 3" means the G before it, which is `dna[2]` in Go.
:::

::: answer chk:f6-03-only-g
Only the condition changes: `if dna[i] == 'G' {`. The count is 2. The last line would now print "2 of 6 letters are G or C", and that is false. So you change the words as well.
:::

::: answer chk:f6-03-before-inside-after
You need a box for the sum and one for the count, both made before the loop with 0. The mass is worked out inside the loop. Inside the `if` you add the mass to the sum and 1 to the count. After the loop you divide the sum by the count, with `float64` around both. If there were no heavy bean, the count would be 0, so ask that first.
:::

::: answer chk:f6-03-which-for
(a) The number of rounds is known: `for leaf := range 24`. (b) Nobody knows the number of rounds: the form with only a condition. (c) One round for each letter: `for _, letter := range dna`, or the form with `i` if you need the place.
:::

::: answer chk:f6-03-does-it-end
No. After the rounds the box holds 2, 4, 8, 16, 32, 64, 128, 256, 512 and 1024. It steps over 1000 without hitting it, so `cells != 1000` stays true. Write `cells < 1000`, and the loop ends after ten rounds.
:::

::: answer chk:f6-03-first-and-last
Letter 10 has index 9, and letter 20 has index 19. The number of letters is $20 - 10 + 1 = 11$.
:::

::: answer chk:f6-03-lambda-by-hand
$48502 / 3600 \approx 13.5$ hours. With eight hours a day you finish on the second day.
:::

## Recall

::: answer chk:f6-03-recall
1. `=` puts a value into a box that is there already. `==` asks whether two values are equal, and the answer is `true` or `false`.
2. The upper one. The machine asks from the top down and stops at the first yes.
3. 0, 1, 2 and 3.
4. `i := 0` once before the first round, `i < len(dna)` before each round, `i++` after each round.
5. Before the loop. Inside the loop it would be emptied in each round.
6. `continue` skips the rest of this round and goes on with the next one. `break` ends the loop.
7. Index 19. The program stops with a panic, "index out of range".
8. Both are whole numbers, so Go leaves out what comes after the point. The true value 0.5 becomes 0.
9. The compiler refuses a text that breaks the grammar, and no program is made. The other program was made and ran, and it stopped at a step that it could not carry out.
10. Take a larger sample, chosen by chance.
:::

## Problems

::: answer exr:f6-03-water-the-pots
Pots 0 and 1 wait, pots 2 and 3 get some water, and pot 4 gets much water.
:::

::: solution exr:f6-03-water-the-pots
The dryness is 0, 20, 40, 60 and 80 percent. For pot 3, `60 > 60` is false, so the second question is asked, and `60 >= 40` is true. With `>= 60` only pot 3 changes, and it gets much water.
:::

::: answer exr:f6-03-zero-percent
0 percent is impossible when 24 letters were found by hand. The first division gives 0. Use `100 * float64(gc) / float64(len(dna))`.
:::

::: solution exr:f6-03-zero-percent
The machine works from left to right: first `gc/len(dna)`, which is `24/48`. Both are whole numbers, so the result is 0, and `0*100` is still 0. The repair turns both numbers into floating-point numbers before the division.
:::

::: answer exr:f6-03-read-the-message
Line 8, sign 11. The person meant `==`. The program did not run.
:::

::: solution exr:f6-03-read-the-message
The address `main.go:8:11` names line 8 and the sign number 11 in it, which is the `=`. With one `=` the person ordered the machine to put 0 into the box, and an order is neither true nor false. The message comes from the compiler, so no program was made and nothing ran. The repair is `if holes == 0 {`.
:::

::: answer exr:f6-03-count-the-rounds
A makes 6 rounds, B 6, C none, and D 3. The program prints 15.
:::

::: solution exr:f6-03-count-the-rounds
In A the box `i` holds 0 to 5, in B it holds 1 to 6: six rounds each. In C the condition `6 < 6` is false before the first round, so there is no round at all. In D `i` holds 0, 2 and 4. The next value is 6, and `6 < 6` is false. The sum is $6 + 6 + 0 + 3 = 15$.
:::

::: answer exr:f6-03-exactly-at-the-limit
One program has `>` and the other `>=`. $5016 - 4983 = 33$ beans have exactly 350 mg.
:::

::: solution exr:f6-03-exactly-at-the-limit
The student with 4,983 used `massMilligrams > 350`, and the other one used `massMilligrams >= 350`. The difference of 33 beans fits the estimate: one mass of 301 should occur about $10000 / 301 \approx 33$ times. A sentence without doubt is: "We counted the beans with a mass of more than 350 mg; beans of exactly 350 mg were not counted."
:::

::: answer exr:f6-03-middle-size
101 masses, so about 3,355 beans. The program counts 3,355. With `||` it counts all 10,000.
:::

::: solution exr:f6-03-middle-size
From 300 to 400 with both ends there are $400 - 300 + 1 = 101$ masses, and $10000 \times 101 / 301 \approx 3355$. Only the question in the loop changes, and the name of the box: `if massMilligrams >= 300 && massMilligrams <= 400 {`. With `||` one yes is enough. Each number is at least 300 or at most 400, so each bean is counted.
:::

::: answer exr:f6-03-to-a-billion
30 doublings, which take 10 hours.
:::

::: solution exr:f6-03-to-a-billion
Ten doublings give about 1,000. Three times ten doublings give about $1000 \times 1000 \times 1000$, a billion. The number of rounds is not needed before the loop, so the form with only a condition fits:

```go file=examples/F6/c03soldoubling/main.go region=loop
cells, doublings := 1, 0
for cells < 1000000000 {
    cells += cells
    doublings++
}
```

After the loop, `doublings` holds 30 and `cells` holds 1073741824. $30 \times 20 = 600$ minutes are 10 hours. In a dish the food runs out and waste piles up, so the doublings become slower and stop.
:::

::: answer exr:f6-03-a-colleagues-loop
It finds the length of the longest run of one and the same letter. The start at 1 is right. It prints 4.
:::

::: solution exr:f6-03-a-colleagues-loop
The first eight letters are `GGGCGGCG`. Before the loop both boxes hold 1. For `i` from 1 to 7, `here` holds 2, 3, 1, 1, 2, 1, 1, and `best` holds 2, 3, 3, 3, 3, 3, 3. So `here` is the length of the run in which the finger stands, and `best` is the longest run so far. Better names are `runLength` and `longestRun`. The loop compares each letter with the one before it, `dna[i-1]`. For index 0 there is none, so the walk must begin at 1. In the 48 letters the first run of length 4 is TTTT.
:::

::: answer exr:f6-03-lightest-bean
Each bean has at least 200 mg. The box starts at 0, and no bean is lighter than 0. Start with a number larger than each bean, for example 501. The answer is then 200 mg.
:::

::: solution exr:f6-03-lightest-bean
In the first three rounds the machine asks `200 < 0`, `293 < 0` and `386 < 0`. All are false, and so it goes on to the end. The starting value 0 is right for a sum, and wrong for a smallest value. With `smallestMilligrams := 501` the first bean goes into the box, and later a lighter one would replace it.
:::

::: answer exr:f6-03-beans-in-a-bed
8 gaps and 9 beans. With `<` it counts 8, and the bean at 200 cm is missing.
:::

::: solution exr:f6-03-beans-in-a-bed
$200 / 25 = 8$ gaps, and one bean more than gaps, so 9. The loop begins with `for place := 0; place <= 200; place += 25 {`, and in it stands `beans++`. With `<` the last question, `200 < 200`, is false, and the bean at the far end is not counted.
:::

::: answer exr:f6-03-boxes-of-a-tray
At the end `pickedUp` holds 6 and `sown` holds 3. Bean 6 is never picked up.
:::

::: solution exr:f6-03-boxes-of-a-tray
| seed | mass, mg | pickedUp | sown | continue or break? |
| --- | --- | --- | --- | --- |
| 0 | 200 | 1 | 0 | |
| 1 | 293 | 2 | 0 | |
| 2 | 386 | 3 | 1 | |
| 3 | 479 | 4 | 2 | |
| 4 | 271 | 5 | 2 | continue |
| 5 | 364 | 6 | 3 | break |

After bean 5 the tray is full, so the loop ends and bean 6 stays in the drawer.
:::

::: answer exr:f6-03-mendel-by-a-rule
5,493 round and 1,831 wrinkled. Each number is 19 away from Mendel's. It shows nothing about inheritance, because the rule was put in by hand.
:::

::: solution exr:f6-03-mendel-by-a-rule
A pea is wrinkled when `seed%4 == 3`, so the loop asks this, with `wrinkled++` after `if` and `round++` after `else`. The program prints `5493 round, 1831 wrinkled`. By hand, $7324 / 4 = 1831$. The friend goes in a circle: we wrote "each fourth pea is wrinkled" into the program, so it comes out again. The comparison only says that Mendel's numbers lie near three to one. To learn why, one has to cross plants.
:::

::: answer exr:f6-03-same-for-all
The equal treatment is right. "Free of errors" does not follow. Ask for the program and for its result on a small case that was sorted by hand.
:::

::: solution exr:f6-03-same-for-all
The program does ask each seed the same question, without getting tired. But a wrong question is asked of each seed too. Two silent faults: the cases of a `switch` in the wrong order, and a walk that begins at 1 and leaves out the first seed. The authors should say what the rule is, also for a seed at the limit, and give the program to the reader.
:::

::: answer exr:f6-03-find-a-word
The largest `i` is 45 for the 48 letters. ATG begins at letter 31, and only there. The hit does not show that a gene begins at this place.
:::

::: hint exr:f6-03-find-a-word
The third letter has index `i+2`, and the last index is `len(dna)-1`. So `i+2` must be less than `len(dna)`. Join three questions with `&&`. The two short texts have the word at the first and at the last possible place. For the last question, think of how often three given letters turn up by chance in a long text.
:::

::: answer exr:f6-03-map-of-the-tray
The inner line runs 96 times. The number of the bean is `12*row + column`. About 48 beans should be heavy, and the program counts 46. The map has slanted lines, so it does not look like chance.
:::

::: hint exr:f6-03-map-of-the-tray
In each round of the outer loop the inner loop makes all its rounds. Before bean 0 of row 1 there are 12 beans, before row 2 there are 24. `fmt.Printf("#")` prints without ending the line, and `fmt.Println()` ends it. Compare with this output:

```text file=examples/F6/c03soltray/session.txt region=run
$ go run .
..##.##..#..
#..##.##..#.
.#..##.##.##
..#..##.##.#
#..#..##.##.
##..#..#..##
.##..#..#..#
#.##..#..#..
46 heavy beans in the tray
```

Then follow the slanted lines of the map with a finger. Would beans from a real drawer make such lines?
:::
