---
title: Solutions
---

## Are you ready?

::: answer chk:f6-12-ready
1. One. `clean` and `raw` are two names for the same row of boxes.
2. The same seed.
3. You worked it out by hand, so it shows whether the function gives what it should.
4. One of the two values `true` and `false`.
5. You expect 5. The number will differ from sample to sample, and only the mean of many samples is near 5.
:::

## Check yourself

::: answer chk:f6-12-corner-of-a-square
Each of the four has three living neighbours, so all four stay alive. An empty square beside the block touches at most two of them, too few to come alive. The block looks the same after each step.
:::

::: answer chk:f6-12-rule-with-chance
Two of six are green, so not more than half of the neighbours have its colour. The chance 0.01 holds. The program draws a number from 0 to 1 with `rng.Float64()` and changes the colour if the number is less than 0.01.
:::

::: answer chk:f6-12-without-its-top
At step 3 the block of six becomes a ring of six squares: two above, one on the left, one on the right, two below. Each of them has two living neighbours, and no empty square has exactly three. So the ring stays for ever. One square less, and nothing travels.
:::

::: answer chk:f6-12-end-of-the-world
It does not go on. A square on a side has 5 neighbours and one in a corner has 3, because `max` and `min` in the two loops leave out what lies outside. So the shape cannot renew itself there. On 6 by 6 squares the glider ends as a block of two by two in the corner, and this block stands still.
:::

::: answer chk:f6-12-faster-film
With 1/2 the snails eat 10 squares and $200 \times 0.1 = 20$ grow back, so the green grows. With 2/3 they eat about 13.3, and one tenth of the 133.3 bare squares grows back, also 13.3. So 2/3 can stay. The walking snails still meet their own tracks, so they leave more.
:::

::: answer chk:f6-12-jump-above-half
The square gives one meal, for the first snail that comes. The second finds it bare. So the snails eat a little less than the estimate says, and the green share is pushed up.
:::

::: answer chk:f6-12-single-copy
The share at the start is 1/12, and so is the chance of fixation. You expect about 833 of 10,000 islands. In the other 11 of 12 cases the new variant is lost again. This is the fate of most new neutral variants, and it says nothing against them.
:::

::: answer chk:f6-12-larger-island
The chance is $300/1200 = 0.25$, the same as on the island with 12 copies. The difference is the pace: from one generation to the next the share changes much less, and it takes far longer until one variant is left.
:::

::: answer chk:f6-12-mirror-the-blinker
It is turned by half a turn. The world is read backwards in both directions, and a blinker looks the same after half a turn. So everything that happened above and on the left now happens below and on the right.
:::

::: answer chk:f6-12-put-in-or-came-out
Put in: 1, the chance `regrow`, and 3, the edge in `walk`. Came out: 2 and 4. No line of the program speaks of bands or of the mean over the glass.
:::

::: answer chk:f6-12-work-by-hand
A day has 86,400 seconds, and $4000000 / 86400 \approx 46$ days. In one set there are $107 \times 32 = 3424$ copies, in 1,000 sets 3,424,000. Times 19 generations gives 65,056,000 draws.
:::

## Recall

::: answer chk:f6-12-recall
1. A living square stays alive with two or three living neighbours. An empty square comes alive with exactly three.
2. All squares must be judged by the same moment. In the old grid the machine would count neighbours that it has changed already.
3. The method works on the snail itself. Without the star it would change a copy.
4. That a snail meets a green square with a chance equal to the green share of the whole glass. A walking snail meets its own track.
5. 1/4, and 1/4.
6. Any two of these: play a small case by hand, turn the world, swap places or order, set the numbers so that the end is known, compare with an estimate or a proof.
7. For example: does it give the right state of a single scale, or the right number in an experiment from which no number was taken?
8. With `rng.Perm(100)`. Tomorrow you start with the same seed.
9. In no fixed order. If the order matters, sort the keys first.
10. The share in the sample changes from sample to sample. The share in the population is one fixed number, and the sample is used to estimate it.
:::

## Problems

::: answer exr:f6-12-three-in-a-corner
After one step there is a block of two by two, and after two steps the same block.
:::

::: solution exr:f6-12-three-in-a-corner
The three squares all touch each other, so each has two living neighbours and stays. The empty square touches all three and comes alive. Every other empty square touches at most two. In the block each square has three living neighbours, and nothing changes from then on.
:::

::: answer exr:f6-12-count-the-looks
About 10,800 looks, and about a hundredth of a second.
:::

::: solution exr:f6-12-count-the-looks
There are $30 \times 40 = 1200$ squares, and for each one up to 9 looks: $1200 \times 9 = 10800$. At the edge there are fewer. The exact number is 10,384, and the estimate is 4 percent above it. For 100 steps the machine does about 1.1 million looks, and $1.1 \times 10^6 / 10^8 \approx 0.01$ seconds.
:::

::: answer exr:f6-12-a-generation-by-hand
The second generation is a, c, e, e, e, f, and b and d are lost. The third is c, e, e, e, e, f. The chance is 4/6.
:::

::: solution exr:f6-12-a-generation-by-hand
The numbers 4, 0, 4, 2, 5, 4 point to e, a, e, c, f, e. Sorted: a in place 0, c in 1, e in 2, 3 and 4, f in 5. The numbers 3, 2, 5, 3, 1, 4 now point to e, e, f, e, c, e. The letter a is lost. Four of six copies are an e, so the chance for a new e is $4/6 \approx 0.67$.
:::

::: answer exr:f6-12-corner-and-edge
Rows 0 and 1, columns 0 and 1. Three neighbours in a corner, five on an edge. The program stops with a panic, index out of range.
:::

::: solution exr:f6-12-corner-and-edge
`max(-1, 0)` is 0 and `min(1, 5)` is 1, for the rows and for the columns. That makes four squares, one of which is the corner itself, so three neighbours are left. On an edge there are $2 \times 3 = 6$ squares without the ones outside, and five neighbours. Without `max` the first question for a square in row 0 is `g[-1]`, and there is no such row.
:::

::: answer exr:f6-12-plus-sign
The left and the right arm of the plus are wrong. The missing piece is `&& !itself`: the square counts itself as its own neighbour.
:::

::: solution exr:f6-12-plus-sign
After step 1 only the standing column of three should be alive. The two ends of the old row are wrong. The left end has one living neighbour, the middle one. If it counts itself too, it gets 2 and stays alive. An empty square adds nothing by counting itself, so the squares above and below the middle are right.
:::

::: answer exr:f6-12-read-the-islands
1,707 after 20 generations and 138 after 50. The mean share lies from 0.2524 to 0.2526.
:::

::: solution exr:f6-12-read-the-islands
$10000 - 6591 - 1702 = 1707$ and $10000 - 7408 - 2454 = 138$. After 100 generations 2,524 islands have the share 1 and 7,474 the share 0. Together they give $2524/10000 = 0.2524$. The two undecided islands add at most $2/10000$. The program printed 0.2525.
:::

::: answer exr:f6-12-camouflage-claim
At best the program shows that a rule for single scales is enough to make such a pattern. There is no hawk in it.
:::

::: solution exr:f6-12-camouflage-claim
A world can say nothing about a thing that is not in it. The program supports the sentence "a rule that looks only at neighbours can make a maze". For the sentence about hawks somebody must watch what hawks find: for example, lay out models with and without the pattern in the field and count the attacks.
:::

::: answer exr:f6-12-forty-snails
One third. The jumping snails should be near it.
:::

::: solution exr:f6-12-forty-snails
With 1/2 the 40 snails eat about 20 squares in an hour and 10 grow back, so the green falls. With 1/3 they eat 13.3, and one of 20 of the 266.7 bare squares grows back, also 13.3. In the program you change the number of snails in `const`. The jumping snails should come out a little above 1/3, because two of them now meet on one square more often. The walking ones leave more, because they meet their own tracks and those of the others.
:::

::: answer exr:f6-12-no-young
For $m = 12$ the chance is 0.352, so about 4.2 letters should be lost. In the run it was five.
:::

::: solution exr:f6-12-no-young
A new copy takes one of $m$ old copies, and $m - 1$ of them are not ours. So the chance to miss ours is $\frac{m-1}{m}$. All $m$ new copies must miss it. The draws do not depend on each other, so the chances are multiplied, $m$ times the same factor. With $m = 12$: $(11/12)^{12} \approx 0.352$. The mean number of lost letters is $12 \times 0.352 \approx 4.2$. The letters a, c, f, h and i were lost, one more than you can expect on average, which is no surprise.
:::

::: answer exr:f6-12-which-colour-wins
$28/58 \approx 0.48$, against a prediction of 0.5. In the second room about a quarter of the bottles should be orange.
:::

::: solution exr:f6-12-which-colour-wins
Of 58 decided bottles 28 went to orange, 0.48. The rule says $16/32 = 0.5$, that is 29 of 58. For 8 of 32 copies the chance of fixation is $8/32 = 0.25$. The counts 28 and 30 fit a neutral variant well. They do not prove it, for a small advantage would hardly show in 58 bottles. Volume E1, Chapter 7, tells what else Buri tested.
:::

::: answer exr:f6-12-how-long
It grows by a factor of about 2. For 960 copies expect roughly 1,900 generations.
:::

::: solution exr:f6-12-how-long
$21.4/9.7 = 2.2$, $45.1/21.4 = 2.1$, $92.3/45.1 = 2.0$. So the time grows about as the number of copies. The 960 copies are $960/48 = 20$ times as many as 48, and $20 \times 92.3 \approx 1850$. For 12 copies the shortest run took 3 generations and the longest 168, and the mean is 21.4. A single run could have shown any of these. For the program, put a loop over 10,000 worlds around the one with the letters, count the rounds until all copies are the same, and divide the sum by 10,000. The whole program is `c12sol3`.
:::

::: answer exr:f6-12-world-without-edges
5, 3 and 0. The glider is home after 24 steps on 6 by 6 squares and after 40 steps on 10 by 10.
:::

::: solution exr:f6-12-world-without-edges
$(-1 + 6) \mathbin{\%} 6 = 5$, $(3 + 6) \mathbin{\%} 6 = 3$, $(6 + 6) \mathbin{\%} 6 = 0$. So no index is ever outside, and the loops can run from `row - 1` to `row + 1` everywhere. The question for one square becomes `g[(r+rows)%rows][(c+cols)%cols] && !itself`. In 4 steps the glider moves one square down and one to the right. To cross 6 squares it needs $4 \times 6 = 24$ steps, and for 10 squares 40. The program `c12sol2` counts the same.
:::

::: answer exr:f6-12-lizard-skin
At the start about 0.5. It falls: 0.49, 0.46, 0.39 and 0.34 after 0, 1, 10 and 100 steps in our run with the seed 1.
:::

::: hint exr:f6-12-lizard-skin
Read the old skin and write a new one, as in `next` of @sec:gliders-on-the-grid. A square in a corner has 3 neighbours, so divide by the number that you have counted and not by 8. A scale in a crowd of its own colour flips often, and one among strangers hardly ever, so the share must fall. One step can look like this:

```go file=examples/F6/c12sol1/main.go region=change
// next gives the skin one step later, in a new grid.
func next(skin [][]bool, rng *rand.Rand) [][]bool {
    after := make([][]bool, size)
    for row := range after {
        after[row] = make([]bool, size)
        for col := range after[row] {
            chance := 0.01
            if sameShare(skin, row, col) > 0.5 {
                chance = 0.2
            }
            change := rng.Float64() < chance
            after[row][col] = skin[row][col] != change
        }
    }
    return after
}
```

`!=` between two values of the type `bool` turns the colour if `change` is `true`. For the last question think of the shape and the number of neighbours of a scale, of growth, and of where the two chances came from.
:::

::: answer exr:f6-12-generation-in-place
$20000/12 \approx 1667$ for each place. The wrong program lets the last place win ten times as often as the first one.
:::

::: hint exr:f6-12-generation-in-place
Place 0 is overwritten first. From then on its old letter is gone unless it was drawn, and eleven more draws take from a row that has already changed. The old letter of place 11 is there until the last draw, so it can be taken twelve times. A single run ends with one letter in both programs, and any letter may win. Only a count over the places shows the slope. Swap the places at the start, and ask if the result changes with them. The program is `c12sol4`.
:::

::: answer exr:f6-12-two-copies
A letter is lost in 2 of 4 pairs. $T = 2$ generations, and $2(m - 1)$ gives the same for $m = 2$.
:::

::: hint exr:f6-12-two-copies
The pairs are aa, ab, ba and bb, each with the chance 1/4. One generation goes by in any case. After it you are done with the chance 1/2, and with the chance 1/2 you stand where you began and need $T$ more on average. For the test work out $2(m - 1)$ for 6, 12, 24 and 48 and put it beside 9.7, 21.4, 45.1 and 92.3. The guess is good to a few percent and always a little too large. That is a guess checked by a program, and no proof.
:::
