---
title: A recipe for a machine
---

Put a drop of baker's yeast in water under a microscope, and you see cells like small eggs. Many carry a bud. You want a friend in another town to draw one of them, and you may send only words. You write:

1. Draw a large circle.
2. Draw a small circle.
3. Draw a dot in the middle.

You know what you mean: the mother cell, the bud that sits on top of it, the nucleus inside. Now read the three lines again as someone who has never seen yeast. Where does the small circle go? The middle of what? @fig:f6-01-recipe shows three drawings that all follow the recipe, word for word.

::: figure fig:f6-01-recipe {fig=f6-01-recipe width=1 alt="Three drawings side by side made from one recipe with a large circle, a small circle and a dot. In drawing a, what you meant, the small circle sits on top of the large one like a bud and the dot is in the middle of the large circle. In drawing b, the small circle is inside the large one, and the dot is in the small circle. In drawing c, the two circles stand far apart, and the dot lies in the empty space halfway between them."}
One recipe, three drawings. Each follows the three lines. The writer had the picture (a) in mind, but the words of the recipe also allow (b) and (c).
:::

A friend who knows yeast fills the gaps without a thought. A machine has nothing to fill them with. It does what the text says, in the order of the text, and nothing that the text leaves out. That is the whole difference between a recipe for a person and a program. A *program* is a text of instructions that a machine can carry out one after another.

So the work of a programmer begins before the computer is on. You take a task that you do without thought and say each step in words that leave no choice. For the yeast cell:

1. Draw a circle as wide as your hand.
2. Draw a circle as wide as your thumb. It touches the top of the first circle from outside.
3. Draw a dot at the centre of the first circle.

Now each drawing looks like (a). The recipe is longer, and this is the price. In return, anyone can follow it, on any day, and the drawing comes out the same. You know this wish from the methods part of a paper: write it so that a stranger can repeat it.

::: check chk:f6-01-gaps
A protocol for a school class says: "Add yeast to the sugar water and wait. Then count the bubbles." Name three things that a machine would need to be told.
:::

::: check chk:f6-01-order
A friend swaps lines 1 and 2 of the better recipe. Can a person still follow it? Can a machine that takes one line at a time?
:::

The next exercise is best done with a friend, and it brings much laughter. It is also the most honest lesson in programming that needs no computer.

::: lab lab:f6-01-be-the-machine (One of you is the machine) {kind=activity kit=kitchen hazard=0 minutes=20 people=none}
*Question.* Can you write a recipe for a drawing so that a person who follows it word for word draws what you see?

*Your prediction.* Choose a simple picture of a living thing: a leaf, a fish, a mushroom, a yeast cell with a bud. Guess how many lines your recipe needs, and how many tries until the drawing is right. Write both numbers down.

::: safety
There is no hazard in this activity beyond paper and pencils. Keep pencils away from small children.
:::

*You need.* One other person, two sheets of paper and two pencils.

*Steps.*

1. Do not show the picture. Write a recipe with one instruction on each line.
2. The other person is the machine. The machine reads one line, does it, and goes on to the next line. It asks nothing and guesses nothing. When a line has two meanings, the machine takes the one that you did not intend.
3. When the machine cannot do a line, it stops and says the number of the line and the word that it could not follow. It says nothing else.
4. Put the drawing beside your picture. Change one line of the recipe, and run the recipe again from the top on a clean piece of paper.
5. Go on until the drawing is right, then change places.

*What to look at.* Count the runs, and note for each one which line you changed. Which gaps did you find at once, and which only when you saw a strange drawing?

*What can go wrong.* The machine is too kind and fills a gap for you. Agree on a sign, such as a knock on the table, for "that was not in the recipe".

*Next.* Give the last recipe to a third person who knows nothing about it. If the drawing is right at the first run, your recipe is ready for a stranger.
:::

Rule 3 of the machine is the rule of a real one. When it stops, it names a line and a word. You will meet such a message in @sec:an-error-message-is-a-letter, and it will look less strange because you have played it.
