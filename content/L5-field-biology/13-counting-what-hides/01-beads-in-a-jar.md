---
title: Beads in a jar
---

A page of a notebook, with made-up numbers: "Garden 1, 14 May 2026, 06:40. SEEN: six snails on the wall. Put a dot of white paint on each shell. 15 May, 06:30. SEEN: eight snails, two of them with a dot. GUESS: many more snails than eight."

Can you say more than "many more"? A jar of beads shows how.

## The share of red

Take a jar with white beads that nobody has counted, and do the four things of @fig:l5-13-bead-strip.

::: mechanism mech:l5-13-share (How two handfuls give a number)
1. *Take a first handful and count it.* It has 12 beads. Colour them red.
2. *Put them back and mix.* The jar now has 12 red beads among the white ones.
3. *Take a second handful without looking.* It has 10 beads, and three of them are red.
4. *Compare the shares.* In the hand, 3 of 10 beads are red. If the hand is a fair sample, then about 3 of 10 beads in the jar are red, too. You know that there are 12 red ones, and 12 is three tenths of 40. So the jar holds about 40 beads.

::: figure fig:l5-13-bead-strip {fig=l5-13-bead-strip width=1 alt="Four panels. Panel 1, first handful: a jar with white beads, and twelve red beads beside it. Panel 2, mix: the jar with forty beads, twelve of them red. Panel 3, second handful: ten beads, three red and seven white. Panel 4, compare: a short bar with three of ten parts red above a long bar with 12 of 40 parts red."}
Four steps from two handfuls to a number. The share of red in the hand stands for the share in the jar. Made-up numbers.
:::
:::

That is the whole idea. You know the number of red beads, because you put them there. The second handful tells you what part of the jar they are.

For the snails, two of eight is one quarter. The six painted snails are about one quarter of all, so there are about 24.

::: definition def:l5-13-mark-recapture (Mark and recapture) {lean="none: a definition in words; no formal statement is made"}
**Mark and recapture** is a way to estimate how many animals live in a place. You catch some, mark them and let them go. After they have mixed with the others, you make a second catch. The share of marked animals in it stands for their share in the whole place.
:::

A *mark* is any sign by which you know an animal again: a dot on a snail, a ring on the leg of a bird, or a spot that the animal was born with. A *recapture* is a marked animal in a later catch.

## From words to letters

Give each count a letter.

| Letter | What it counts | In the strip |
| --- | --- | --- |
| $N$ | all animals in the place; nobody knows it | ? |
| $M$ | animals marked in the first catch | 12 |
| $C$ | animals in the second catch | 10 |
| $R$ | marked animals in the second catch | 3 |

The share in the place is $M/N$, and the share in the hand is $R/C$. Set them equal and solve. The hat on $\hat N$ says "this is an estimate of $N$".

$$ \frac{M}{\hat N} = \frac{R}{C} \quad\Longrightarrow\quad \hat N = \frac{M C}{R} $$

People call this the [Lincoln-Petersen estimate]{.idx}.

::: example ex:l5-13-forty-and-fifty (The jar of your prediction)
$$ \hat N = \frac{40 \times 50}{10} = 200 $$

One fifth of the hand is red, and 40 is one fifth of 200. With only 5 red ones the estimate would be 400. Few marked animals in the second catch mean many animals in the place.
:::

This answers the first prediction. The step from the hand to the jar needs one thing above all: the hand must not care about colour. Each *animal* must have the same chance to be in the second catch, marked or not, like the squares of a field in Chapter 12, A fair sample. Volume F4 calls this a [[random-sample>|random sample]]. You can shake a jar. You cannot shake a pond.

## Ten minutes at a table

Take a cup of dry beans, and do not count them. Take out 20, make a pencil line on each, put them back and shake. Without looking, take out 25. Work out the estimate. Then tip out the cup and count. How far apart are the two numbers? Any kitchen will do, in the city, by a rice field or in a garden town.

::: check chk:l5-13-which-number
A team puts a dot of paint on 80 beetles. Two days later it catches 60 beetles, and 16 of them have a dot. Which number is $M$, which is $C$ and which is $R$? What is the estimate?
:::

What do you write when the second handful has no red bead? The rule then tells you to divide by zero.
