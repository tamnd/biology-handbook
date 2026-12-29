---
title: Is there a direction?
---

Early in the record all life that we can see is small. Late in it there are whales. Between the two lie thousands of millions of years. The mind draws a line from one to the other, and an arrowhead on the line. Is there an arrow in the rocks?

Do not answer yet. Play a game with sixteen counters first.

## Sixteen lines and a wall

Lay sixteen counters on step 1 of a stair. A counter is a line of descent, and the step is the size of its body. There is a wall below step 1: nothing can be smaller. In each round half of the counters on each step go up by one and half go down by one. A counter that should go below step 1 stays there. Nobody likes the top, and up and down are equally likely.

| Round | Step 1 | Step 2 | Step 3 | Step 4 | Step 5 | Mean step |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 16 | | | | | 1.00 |
| 1 | 8 | 8 | | | | 1.50 |
| 2 | 8 | 4 | 4 | | | 1.75 |
| 3 | 6 | 6 | 2 | 2 | | 2.00 |
| 4 | your answer | ? | ? | ? | ? | ? |

Work out round 4 before you look at @fig:e4-16-wall. You get 6, 4, 4, 1 and 1 counters, and a mean of $35/16 = 2.19$.

::: figure fig:e4-16-wall {fig=e4-16-wall width=1 alt="Five groups of 16 counters, one for each round from 0 to 4, on steps 1 to 5 above a hatched wall. Round 0: all 16 on step 1. Round 1: 8 and 8. Round 2: 8, 4, 4. Round 3: 6, 6, 2, 2. Round 4: 6, 4, 4, 1, 1. A short line marks the mean, which climbs from 1 to 2.19. The lowest step always holds counters."}
Sixteen counters beside a wall. The short line in each round is the mean. It climbs although no counter is pushed. The lowest step never empties.
:::

The mean rises. The largest rises faster, from step 1 to step 5. And there is no push in the rules at all. The counters started at a wall, and there was only one way to spread.

::: model mod:e4-16-wall (Spreading away from a wall) {lean="none: a game with simple rules, worked out by hand"}
*Assumptions.* Each line starts at the smallest possible size. In each round it grows or shrinks by one step, with equal chance. A line at the wall cannot shrink and stays. No line ends, and none splits.

*Result.* The mean and the largest rise, and the smallest stays at the wall.

*Where it fails.* Real lines split and end, and they do so at different rates in different groups. Those rates can carry the mean up or down with no change inside a line.
:::

Daniel McShea gave the two cases names. In a *driven* trend each line has a push, and the whole crowd moves. In a *passive* trend the crowd spreads, and only the space is uneven [@mcshea1994]. How can you tell them apart? Look at the *smallest*. If all are pushed up, the smallest rise too. If the crowd only spreads, the smallest stay where they were.

## Life has a wall

Now look at the living world. The smallest and simplest bodies have one cell without a nucleus. Did they go away when larger ones came? Weigh them. Of the carbon in all living things, bacteria hold about 70 gigatonnes and all animals together about 2 [@baron2018]. The lowest step is as full as ever. So the rise of the largest body, over the whole history of life, looks to a great part like spreading away from a wall. There was not much room below.

But a wall need not explain everything. For the animals of the sea, someone measured.

::: evidence ev:e4-16-body-size (Larger animals in the sea)
*Question.* Did sea animals grow larger over 542 million years, and can random steps explain it?

*Method.* Noel Heim and co-workers took the body sizes of 17,208 genera of sea animals from books and papers and turned them into volumes [@heim2015].

*Control.* A computer model in which sizes only drift at random from a small start. If the real curve lay inside the range of the model, no other cause would be needed.

*Result.* The mean volume grew by a factor of 150. The smallest fell by less than a factor of 10, and the largest rose by more than a factor of 100,000. The model of random drift did not reach this.

*Rules out.* Drift from a small start as the whole cause.

*Open.* Why groups with large bodies did better. Most of the rise came because classes of larger animals gained more genera than others, and not because each line grew.
:::

Read the result with the test of the smallest. The smallest did not rise. So this is no push on every line. It is a third thing: groups differ in how many genera they gain and lose, and in this sea, over this time, groups of large animals gained more. That is a trend with a cause and still no goal, and it does not make a tuna better than a snail.

This answers the second question of your prediction. A rising mean does not show that larger is better. First ask for the smallest, then ask which groups gained.

## And we?

On our strip of ten metres the whole time of our own species is the last 0.66 millimetres. The oldest known bones that are placed near its beginning come from Jebel Irhoud in Morocco and are 315,000 years old, give or take 34,000 [@hublin2017]. Volume E5 tells that story ([[hominin>]]).

It is tempting to put us at the tip of the arrow. But each living species stands at the end of an unbroken line that is as long as ours: the bacterium on your skin, the snail, the grass. The record shows a bush whose tips all reach today. If the asteroid had missed, or if the Permian had ended without the lavas of Siberia, other tips would be here. We cannot run it again to see.

::: check chk:e4-16-minimum-test
In a family of beetles the mean size doubled in 20 million years. The smallest species doubled in size too. Which kind of trend is that, and what would you look for next?
:::

::: check chk:e4-16-start-in-the-middle
Play the game with all counters on step 50 of a stair with a hundred steps. What happens to the mean in the first rounds?
:::

You have now read the record at the scale of eras. The next short section goes through all its scales.
