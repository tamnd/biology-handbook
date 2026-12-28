---
title: One tree, drawn three times
---

Hang a mobile over a baby's bed. A stick carries a paper fish on one side and a second stick on the other, and the second stick carries two birds. Now blow on it. The sticks turn, the fish hangs left and then right, and the birds change places. Nobody has untied a thread, so it is still the same mobile.

A tree of relationship is such a mobile. Each node can turn. What is tied to what stays, and the order of the tips changes. @fig:e1-13-three-drawings shows one tree in three such positions.

## Turn a node

::: figure fig:e1-13-three-drawings {fig=e1-13-three-drawings width=1 alt="Three drawings of one tree. In the first, the tips from left to right are pig, cow, hippo, whale. In the second, the node of hippo and whale and the node of the cow have been turned, and the tips are pig, whale, hippo, cow. In the third the tree lies on its side with time from left to right and square corners, and the tips from top to bottom are hippo, whale, cow, pig. In all three a ring marks the node of hippo and whale."}
One tree, drawn three times. The arrows show time. From the first drawing to the second, two nodes have turned. In the third the tree lies on its side and has square corners. The ring is the same ancestor each time.
:::

Read the three drawings with your fingers. In each drawing the hippopotamus and the whale meet at the ring. In each drawing the cow joins them next and the pig last. So the three say exactly the same thing.

Look at the second drawing again. The pig and the whale stand side by side. If you read the row of tips from left to right, you would call them neighbours. The lines tell you that they are not: from the pig you must go down to the oldest node to meet the whale.

Here is the rule. **Two drawings show the same tree when each node has the same tips above it.** The order of the tips in the row says nothing about relationship.

How many rows are possible for one and the same tree? Each node can stand in two ways, turned or not turned. A tree in which each node has two branches has one node fewer than it has tips. So we multiply by two for each node.

::: example ex:e1-13-count-the-rows (How many rows for five tips?)
The tree of camel, pig, cow, hippopotamus and whale has five tips, so it has $5 - 1 = 4$ nodes. Each can stand in two ways, which gives $2 \times 2 \times 2 \times 2 = 2^4 = 16$ rows. For ten species there are $2^9 = 512$ rows. All of them are the same claim about the past.

So whoever draws a tree must choose one of the rows. If a human stands at the right end, that is a choice of the person who drew it.
:::

This is the reason why no tip is the goal of the tree. A tip at the right end or at the top of the page can be moved to the middle with a turn of one or two nodes, and nothing has been lost. The rows in this chapter often put the hippopotamus in the middle, for the same reason: somebody had to choose.

## Tips are cousins

Turn to four animals that people care about more: a macaque, a gorilla, a chimpanzee and a human. The lines of the human and the chimpanzee meet first. The gorilla joins next, and the macaque last. The genome of the gorilla gives dates of about 6 million years for the first meeting and 10 million for the second [@scally2012].

Now read the node where the human and the chimpanzee meet. It was a population of apes some six million years ago. Its young had young, and one part of them led to us, the other to the chimpanzees. That population was not a population of chimpanzees. Chimpanzees stand at a tip, today, and a tip cannot be the ancestor of its neighbour.

Test the sentence "humans come from chimpanzees" on the mobile. It would need a line from the tip "chimpanzee" up to the tip "human". No such line is in the picture. By the same mistake a chimpanzee could say that chimpanzees come from humans. Both sentences take a cousin for a grandmother.

Has the chimpanzee stood still in the meantime? Its line had the same six million years, and its alleles went through mutation, chance and selection like ours. In chromosome 2 the human line changed and the chimpanzee line kept the older number (Chapter 3). In other traits it went the other way round. No tip as a whole is "older" than another. A *trait* can be older.

::: compare cmp:e1-13-what-counts (What to read in a tree, and what to leave)
| | Does it show relationship? | Why |
| --- | --- | --- |
| two lines meet at a late node | yes | they are near relatives |
| two tips stand side by side | no | turn a node and they part |
| a tip stands at the right end or at the top | no | the drawer chose the row |
| many nodes lie on the way to a tip | no | it depends on which species were put in |
| slanted lines or square corners | no | it is a style of drawing |
| long and short lines | not by themselves | a scale must say what the length means |
:::

The last row needs care. In most trees of this chapter the lines show only the order. In other trees a long line means many changes in the DNA, or many years. The caption must say which.

::: check chk:e1-13-same-or-new
In one tree the row is A, B, C, D. In another it is D, C, A, B. In both A and B meet first, then C joins, then D. Are the two trees the same? What would have to change to make a new tree?
:::

::: check chk:e1-13-side-by-side
In a tree in a museum the frog stands next to the trout. A visitor says that frogs are therefore the nearest relatives of trout. Which movement of the fingers would you show the visitor?
:::

::: check chk:e1-13-chimpanzee-in-museum
A newspaper writes: "Our ancestor, the chimpanzee, lives in African forests." Correct the sentence in two ways.
:::
