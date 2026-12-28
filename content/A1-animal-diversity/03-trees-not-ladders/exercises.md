---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Draw each tree on paper, and use two fingers.

::: exercise exr:a1-03-read-six-animals {level=1 kind=context}
In a tree, a squid and an earthworm meet first. A crab and a roundworm meet in another place. Then the two pairs meet, and a shark joins them. A sea anemone joins last.

1. Draw the tree with time from the bottom to the top.
2. Is the crab nearer to the squid or to the shark? Name the node that decides.
3. Name the sister group of the shark.
4. Which of the six has the longest history?
:::

::: exercise exr:a1-03-brackets {level=1 kind=context}
Brackets can stand for a tree: ((cat, frog), fly) says that cat and frog meet first and the fly joins them. Which of these stand for the same tree?

1. (((cat, frog), fly), jellyfish)
2. (jellyfish, (fly, (frog, cat)))
3. ((cat, frog), (fly, jellyfish))
4. (((frog, cat), jellyfish), fly)
5. ((fly, (cat, frog)), jellyfish)
:::

::: exercise exr:a1-03-repair-sentences {level=1 kind=context}
Rewrite each sentence without the ladder. Keep what can be tested.

1. "Mammals are higher than reptiles."
2. "The sponge is a simple organism that never developed further."
3. "Humans descend from fishes such as the tuna."
4. "The earthworm is on the way to becoming an insect."
:::

::: exercise exr:a1-03-old-or-new {level=1 kind=data}
The table gives six traits of a hen, a platypus, a cat and a human. Use the tree in @fig:a1-03-platypus.

| Trait | hen | platypus | cat | human |
| --- | --- | --- | --- | --- |
| backbone | yes | yes | yes | yes |
| hair | no | yes | yes | yes |
| lays eggs | yes | yes | no | no |
| young born without a shell | no | no | yes | yes |
| bill with an electric sense | no | yes | no | no |
| walks upright on two legs with no tail | no | no | no | yes |

1. For the group of the three mammals, which traits are old, and which are new?
2. Which new traits are shared by exactly two of the mammals?
3. Count the new traits on the way from the last shared ancestor of the three mammals to the platypus. Do the same for the way to the human. Is this a fair count of change?
:::

::: exercise exr:a1-03-other-judges {level=2 kind=data}
In the text the judge is baker's yeast. Here are the same counts with three other yeasts as judges, over 103 places each: one from milk, one that causes thrush, and one that divides in the middle. We counted them from the chains in UniProt [@uniprotcytc].

| Judge | cat | compost worm | lowest and highest of nine animals |
| --- | --- | --- | --- |
| milk yeast | 42 | 42 | 40 and 45 |
| thrush yeast | 35 | 37 | 33 and 40 |
| fission yeast | 29 | 35 | 29 and 35 |

1. Which result would the ladder predict in each row?
2. Does any row fit the ladder?
3. A friend takes the last row and says: "So the worm is more evolved than the cat." What do you answer?
:::

::: exercise exr:a1-03-cat-and-others {level=2 kind=data}
The cytochrome c of the cat was laid beside that of eight other animals. The numbers of places that differ are: chicken 9, bullfrog 11, tuna 16, dogfish 16, starfish 18, fruit fly 16, silk moth 19, compost worm 24.

1. Which order of splits do the numbers for chicken, bullfrog and tuna suggest?
2. The outline tree puts the starfish nearer to the cat than the fly. Do these numbers agree?
3. Fly and silk moth are both insects, so their last shared ancestor with the cat is the same. Why can their numbers differ?
4. Would you build a tree of animals from this one protein?
:::

::: exercise exr:a1-03-eight-out-of-eight {level=2 kind=computation}
You look at a poster with a tree. On the way to the human lie eight nodes, and at all eight the human branch points to the right.

1. What is the chance of this if the drawer tossed a coin?
2. What is the chance of seven or more of eight?
3. The poster shows 9 animals and only one row. How many rows were possible?
:::

::: exercise exr:a1-03-generations {level=2 kind=estimation}
Suppose that the line of a small worm had a new generation every half year and the line of a large animal every five years, for 600 million years. These lengths are guesses for a rough count.

1. How many generations did each line have?
2. Changes in the DNA happen mostly when cells copy it. What would you expect for the two lines if nothing else mattered?
3. Why is the assumption of a fixed length of a generation the weakest point?
:::

::: exercise exr:a1-03-swap-predict {level=2 kind=context}
Use @ev:a1-03-lens-transplant. Predict the result of each test before you look at the solution, and say what it would tell you.

1. The lens of a surface fish is taken out of a surface fish and put back into the same cup.
2. The lens of one cavefish is put into the cup of another cavefish.
3. A cup of a surface fish gets no lens at all.
4. Which of these tests shows that the operation itself does no harm?
:::

::: exercise exr:a1-03-judge-headline {level=2 kind=context}
A headline reads: "Comb jellies, not sponges, are the oldest animals." The article below it reports a tree in which the comb jellies leave at the first node.

1. Correct the headline.
2. If the result holds, are sponges then younger than comb jellies?
3. Can the result tell us that the first animal looked like a comb jelly? What else would you need?
:::

::: exercise exr:a1-03-count-with-groups {level=2 kind=computation}
You want a tree of eight animals: four insects and four mammals.

1. How many rooted trees are possible for eight tips?
2. You are sure that the insects are a clade and that the mammals are a clade. How many trees are left?
3. By which factor did this knowledge shorten the search?
:::

::: exercise exr:a1-03-count-formula {level=2 kind=derivation}
Show that the product of the odd numbers in @eq:a1-03-count can be written as
$$ \frac{(2n-2)!}{2^{\,n-1}\,(n-1)!}. $$
Then test both forms for $n = 5$. The sign $k!$ means $1 \times 2 \times \dots \times k$.
:::

::: exercise exr:a1-03-more-than-two {level=3 kind=derivation}
Now a node may have two *or more* branches, as when lines part at one point. Find the number of rooted trees with four named tips. Then find a way to go from three tips to four that also covers these trees: at which places can the new tip join, if it may also join at a node? Check your way on the step from two tips to three.
:::

::: exercise exr:a1-03-poster-test {level=3 kind=context}
You want to know whether the place of the human in a drawing changes what readers think. Plan a study in a school. State the question, and make two drawings that differ in one thing only. Say how the students are divided, which questions they answer, what the control is, and which result would show that the place does not matter. Say how you ask for consent, and how you explain the study to the students at the end.
:::

::: exercise exr:a1-03-new-worm {level=3 kind=context}
A ship brings up a small unknown worm. It has no gut, no eyes and no blood vessels. A colleague says that it must be one of the first animals with two sides. Write a plan of one page to test this. Name the evidence that you would collect, the animals that must be in the tree, and the mistake that a fast-changing genome can cause. Which result would make you say "lost", and which one "never had"?
:::
