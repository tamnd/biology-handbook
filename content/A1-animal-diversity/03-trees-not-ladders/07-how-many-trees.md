---
title: How many trees are possible?
---

Lay three cards on the table: jellyfish, worm, cat. In how many ways can you join them into a tree? Try it before you read on. The worm and the cat can meet first, and the jellyfish joins them. Or the jellyfish and the worm meet first. Or the jellyfish and the cat. That makes three trees, and there is no fourth. Three claims about the past, and evidence must choose one.

Now lay down a fourth card, the fly. How many trees are there now? Many people say four, or six. The answer is fifteen, and this section shows how to count them without missing one.

## Two rules for the count

What do we count as one tree? We take trees in which each node has two branches, and each tip has a name. Two drawings that differ only by turned nodes are the same tree and count once (@sec:read-the-animal-tree).

## Add one tip at a time

Start with two tips. There is one tree: both hang on one node, and a short line, the *stem*, leads down from the node to older times.

Now a third tip is added. It must be tied to some line of the tree. Which lines are there? The line of the first tip, the line of the second tip, and the stem. That gives three places, and so three trees with three tips.

Take one of these three trees, and let a fourth tip join. The tree now has three lines to the tips, one line between its two nodes, and the stem. That is five places. Each of the three trees offers five places, so we get $3 \times 5 = 15$ trees with four tips. @fig:a1-03-add-a-tip draws them all.

::: figure fig:a1-03-add-a-tip {fig=a1-03-add-a-tip width=1 alt="A drawing in three rows that reads from left to right. At the left stands the one tree with the two tips A and B; dots marked 1, 2 and 3 on its two branches and its stem show the three places for a new tip. Arrows lead to the three trees with the tips A, B and C, one in each row. Each of these has five dots, for the five places for tip D. To the right of each stand five trees with four tips, fifteen in all. In each of them the new branch of D is drawn in the accent colour."}
All trees with two, three and four tips: 1, 3 and 15. Dots mark the places where a new tip can be tied on. The branch that was added last is in the accent colour.
:::

Look at the numbers of places: 3 for a tree with two tips, 5 for a tree with three. Each new tip brings two new lines, its own, and one more because the line where it was tied on is now cut into two parts. So the number of places goes up by two each time: 3, 5, 7, 9, and so on. For the number of trees we multiply.

::: example ex:a1-03-five-tips (Count the trees for five tips)
There are 15 trees with four tips. Each has four lines to the tips, two lines between its three nodes, and the stem, which makes $4 + 2 + 1 = 7$ places. So there are $15 \times 7 = 105$ trees with five tips. In one line: $1 \times 3 \times 5 \times 7 = 105$.
:::

Now we write the rule with a letter. Let $n$ be the number of tips. The last factor for five tips was 7, and $2 \times 5 - 3 = 7$. For four tips the last factor was $2 \times 4 - 3 = 5$. So the last factor is $2n - 3$.

::: proposition prop:a1-03-count-rooted-trees (The number of rooted trees)
Let $n$ be at least 2. The number of rooted trees with two branches at each node and $n$ tips with names is
<!-- bhb:allow U003 n is a number of tips here, a count without a unit -->
$$ 1 \times 3 \times 5 \times \dots \times (2n - 3), $$ {#eq:a1-03-count}
where two drawings that differ only by turned nodes count as one tree.
:::

::: proof
*Two tips.* There is one tree, and $2 \times 2 - 3 = 1$. The rule holds.

*The places of a tree.* A tree with $n$ tips has $n - 1$ nodes, for each joining of two lines into one takes away one line, and we begin with $n$ lines and end with one. Now count the lines by their upper ends. Each tip is the upper end of one line, and each node is the upper end of one line, where the line of the root node is the stem. So there are $n + (n - 1) = 2n - 1$ lines. A new tip can be tied to each of them.

*Different places give different trees.* Take the new tip off again and you see the old tree. So trees that come from different old trees differ. Within one old tree, the tips that stand on the other side of the new node are the tips above the line that was cut. Two different lines have different tips above them, for each node has two branches. So the new trees differ too.

*No tree is missed.* Take any tree with $n + 1$ tips and cut off the last tip with its node. What is left is a tree with $n$ tips and two branches at each node. If we tie the tip on again at the same line, we get our tree back. So each tree with $n + 1$ tips comes from one old tree and one of its lines.

*Together.* The number of trees with $n + 1$ tips is $2n - 1$ times the number with $n$ tips. And $2n - 1 = 2(n + 1) - 3$, the next factor in the rule. We begin with 1 for two tips and multiply by 3, by 5, by 7, and so on.
:::

## How fast it grows

| Tips | Factor | Number of trees |
| --- | --- | --- |
| 2 | 1 | 1 |
| 3 | 3 | 3 |
| 4 | 5 | 15 |
| 5 | 7 | 105 |
| 6 | 9 | 945 |
| 7 | 11 | 10,395 |
| 8 | 13 | 135,135 |
| 9 | 15 | 2,027,025 |
| 10 | 17 | 34,459,425 |
| 20 | 37 | about $8.2 \times 10^{21}$ |

Joseph Felsenstein worked out such numbers for biologists in 1978, also for trees whose nodes have more than two branches [@felsenstein1978].

Set the last rows beside each other. Ten tips give 34 million trees. Ten more tips do not double the number. They multiply it by more than a hundred million million.

Do not mix this number with the $2^{n-1}$ rows of @sec:read-the-animal-tree. For seven tips one tree can be drawn in 64 rows, and these 64 drawings make one claim. The 10,395 trees for seven tips are 10,395 *different* claims.

## What this means for the search

::: example ex:a1-03-try-them-all (Can a computer try them all?)
Let a computer test a thousand million trees in each second, which is $10^9$. For 10 tips it needs $34\,459\,425 / 10^9 = 0.034$ seconds. For 20 tips it needs $8.2 \times 10^{21} / 10^9 = 8.2 \times 10^{12}$ seconds. A year has about $3.2 \times 10^7$ seconds, so this takes about $2.6 \times 10^5$ years, or 260,000 years. The outline tree of this chapter stands for more than a million named species (Chapter 16).
:::

So programs do not try all trees. They take one tree, change it a little, and keep the change when the data fit better. Then they change it again. A search of this kind can stop at a tree that is better than its neighbours and still not the best. It is like a walker in fog who stands on a small hill and takes it for the top. Volumes E1 and E3 tell how a program scores a tree.

The large number has a good side too. If you pick one tree for ten tips blindly, your chance of the right one is 1 in 34 million. Now suppose that two genes, read by two teams, give the same tree for the same ten animals. Luck is no serious explanation for that. This is why agreement between different kinds of evidence counts for so much. Volume E1, Chapter 3, tells how this was tested with five proteins [@penny1982].

::: check chk:a1-03-places-for-a-tip
A tree has six tips. How many nodes does it have, and at how many places can a seventh tip be tied on?
:::

::: check chk:a1-03-rows-or-trees
Two students each draw a tree for the same seven animals. The drawings look different. Give the two possible reasons.
:::

::: check chk:a1-03-one-known-pair
You have five tips, and you are sure that two of them, cat and human, meet first. How many trees are left? (Treat the pair as one tip.)
:::
