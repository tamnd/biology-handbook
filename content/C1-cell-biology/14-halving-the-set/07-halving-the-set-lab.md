---
title: Build it yourself
---

You cannot watch your own meiosis, but you can build it. Beads make chromosomes, and a coin makes the choice that each pair settles on its own. From a few throws you get the same two mixings that a real cell uses, and you can count the gametes you make.

## Beads and coins

Each chromosome here is a string of beads. A pair of homologues is two strings of the same length, one in each of two colours, say red for the mother and blue for the father. The coin stands for the line-up: it decides which member of a pair faces the top of the cell.

::: lab lab:bead-meiosis (Make gametes with beads and coins) {kind=home kit=kitchen number=45 hazard=0 minutes=45 days=1 replicates=10 people=none organisms="homo-sapiens" control="a run with no crossing over, to see the line-up alone"}
*Question.* How many different gametes can you make from a cell with a few pairs of chromosomes? What does crossing over add?

*Your prediction.* For a cell with 3 pairs, write down how many different gametes you expect from the line-up on its own, before you start.

::: safety
This lab has no hazard. Small beads can be swallowed: keep them from small children and pets. Clear them from the floor when you finish.
:::

*You need.* From the kitchen or a craft box: beads or dried beans in two colours, string or pipe cleaners, a coin, and paper to record on. Use three lengths of string so that the three pairs are easy to tell apart.

*Steps.*

1. Build 3 pairs. For each pair make two strings of the same length, one all red and one all blue. This is the cell after the DNA has been copied, drawn as single strings for now.
2. Lay the 3 pairs in a row. For each pair, throw the coin. Heads means the red member faces the top; tails means the blue member faces the top. Write down the three results.
3. Read off the top gamete: the three members now facing the top, by colour. This is one gamete from the line-up on its own.
4. Do steps 2 and 3 ten times, throwing fresh each time. Write down each gamete as a string of three colours, such as red-blue-red.
5. Now add crossing over. Before you read a gamete, pick one pair and swap the beads of the lower third between its red and blue strings. The member is now part red and part blue. Read the gamete again.

*Analysis.* From step 4, count how many different gametes you got in ten throws, and compare with the number you predicted. List every gamete the line-up could in principle make, and check your count against $2^3$. From step 5, note how the swap makes gametes that no line-up on its own could give.

*What could be wrong.* Ten throws will not show all eight line-ups, and some will repeat. That is the point: chance does not fill every box in a few tries. A real cell has 23 pairs, not 3, so its number of line-ups is far past anything you can list by hand.

*Cleaning.* Take the strings apart and keep the beads for next time.

*Next.* Add a fourth pair and a fifth. Each new pair doubles the number of line-ups. How many pairs would you need to pass one million gametes?
:::

@fig:bead-model shows the setup and one throw.

::: figure fig:bead-model {fig=c1-14-bead-model width=0.85 alt="Three bead strings in pairs, a long red and long blue, a medium pair and a short pair, laid in a row. A coin beside each pair shows heads or tails. Above, the three members chosen by the coins form one gamete, with one string drawn part red and part blue to show a swap."}
The bead model of @lab:bead-meiosis. Each coin sets which member of a pair goes to the gamete. The part-coloured string shows one crossing over. Not to scale.
:::

## A model that throws for you

A coin is slow. The simulation throws for a whole cell of 23 pairs, many times over, and counts.

::: simulation sim:assort (Deal the pairs into gametes) {sim=assort}
The program lines up 23 pairs, throws a fair choice for each pair, and reads off a gamete, as in the bead lab but for all 23 pairs at once. Run it many times and it counts how many gametes repeat. With $2^{23}$ possible line-ups, repeats are rare until the run is long, which shows how large that number is. Switch crossing over on, and each chromosome becomes a patchwork, so even two identical line-ups give different gametes. Change the number of pairs and watch the count of possible gametes rise as a power of two.
:::

::: check chk:ten-throws
In the lab you made ten gametes from 3 pairs by coin throws. The line-up can make eight different gametes in all. Is it likely that your ten throws gave all eight? Say why or why not.
:::
