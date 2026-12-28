---
title: Do the witnesses agree?
---

Suppose that two people saw a car drive away, one from a window and one from a bus. They have never met. Both say that the car was green, with a dent in the left door. You would believe them, because two separate mistakes seldom match. If you learn that the two had talked before, the agreement loses its worth.

The six lines of evidence in this chapter are witnesses of this kind. The people who sorted animals by hair and feathers in the eighteenth century knew nothing of rock ages or chromosomes. The ages of rocks come from physics, the traces of the fusion from the reading of DNA, and the frogs of Hawaii from ships. An error in one of these fields would not spread to the others. Yet all six lead to the same groups: humans nearest to chimpanzees, then the other apes, then monkeys, then other mammals, then all animals with four limbs.

How much is agreement worth? Count how many answers there could have been. A set of nested groups can be drawn as a tree with branches, and the number of possible trees for a few species is easy to find.

Begin with two species. There is one way to join them. Now add a third. It can branch off from the line to the first, from the line to the second, or from the stem below both: three ways. A tree of three species has five such lines, so the fourth species can join in five places, and there are $3 \times 5 = 15$ trees. The fifth can join in seven places. Each new species finds two more places than the one before.

::: principle prin:e1-03-count-trees (The number of possible trees) {scope="trees with a root, in which each branch point has two branches" evidence=ev:e1-03-five-proteins lean="none: a count of trees that the text explains by steps; the Lean partner of the volume may take it up"}
The number of different trees for $n$ species is the product of the odd numbers from $1$ to $2n - 3$:
$$T_n = 1 \times 3 \times 5 \times \dots \times (2n - 3).$$
:::

::: example ex:e1-03-ten-species (How many trees for ten species?)
For $n = 5$ the last factor is $2 \times 5 - 3 = 7$, so there are $1 \times 3 \times 5 \times 7 = 105$ trees. For $n = 10$ the last factor is $17$, and the product is $34{,}459{,}425$.

So if two methods with no link between them each pick one tree for ten species at random, they pick the same tree with a chance of about 1 in 34 million. Real methods can agree on most branches and differ on one, so nobody asks for a perfect match. A result close to a match is already far from chance.
:::

In 1982 David Penny, Leslie Foulds and Michael Hendy turned this into a test of evolution [@penny1982].

::: evidence ev:e1-03-five-proteins (Do different molecules give the same tree?)
*Question.* If species share ancestors, each protein should carry traces of the same history. If they do not, there is no reason for trees from different proteins to agree. Do they agree?

*Method.* The team took five proteins from the same eleven species [@penny1982]. For each protein by itself they searched for the trees that need the fewest changes. Then they measured how different the five sets of trees were.

*Control.* The comparison is chance. For eleven species there are more than 34 million trees without a root, and the team worked out how alike two trees picked at random would be.

*Result.* The trees of the five proteins were far more alike than random trees. They were not all the same.

*Rules out.* It rules out that the order in each protein is noise, or a pattern that belongs to that protein only.

*Open.* The test could have failed, and the authors stressed this. It shows that the species share a history, and not every branch of that history. How to find the best tree, and how sure to be of it, is the subject of Chapter 13.
:::

Now set the lines of evidence side by side. For each, read the last column first.

| Line of evidence | Common descent expects | Separate creation or chance expects | Would count against common descent |
| --- | --- | --- | --- |
| Groups | groups inside groups | any pattern; chance gives crossing groups | feathers and milk glands mixed freely |
| Bones of limbs | one plan under different tasks | a plan for each task | a whale flipper built on fin rays |
| Fossils | mixtures in rocks of the right age | no order in time | a rabbit in rocks of 385 million years |
| Islands | good travellers, relatives on the nearest land | the animals that suit the place | frogs and deer on most remote volcanoes |
| Chromosome 2 | a joint, a silent centromere, two matching parts | no traces | no human chromosome that matches two of an ape |
| Broken genes | the same break in close relatives | no broken genes, or breaks at random places | the guinea pig's break in the human gene |

The third column shows why "separate creation" is hard to test. If a maker may do anything, then no finding can count against the idea, and none can support it. Such an idea does not tell a team where to dig. Science can work with an idea only when the idea can be caught out.

You can feel the difference between free and linked features with things from your home.

::: lab lab:e1-03-two-sorters (Two sorters, one pile) {kind=home kit=kitchen hazard=0 minutes=50 days=1 replicates=3 people=none control="eight objects from the home, whose features a maker could combine freely, against eight animals, whose features were passed down"}
*Question.* Do two people who sort by different features get the same groups, for things from the home and for animals?

*Your prediction.* Write down first: how many of the groups of the first sorter will the second sorter find again, for the objects and for the animals?

::: safety
Choose objects that are not sharp, hot or made of thin glass. There is no other hazard.
:::

*What you need.* Eight objects from a kitchen, eight cards, a pencil, and two people. Good objects are a wooden spoon, a metal spoon, a plastic cup, a metal pan, a wooden board, a plastic bowl, a glass jar and a metal lid. Write one animal on each card: cat, bat, dolphin, hen, duck, frog, trout, shark.

*Steps.*

1. Sorter 1 sorts the objects by *material*, and writes down the groups. Sorter 2 may not look.
2. Sorter 2 sorts the same objects by *use*, and writes down the groups.
3. Compare. Count the pairs of groups that cross.
4. Now the cards. Sorter 1 sorts by the *covering of the body*: hair or bare skin with milk, feathers, bare wet skin, scales.
5. Sorter 2 sorts by *how the young are fed and born*: milk, hard-shelled egg, soft eggs in water or young without milk.
6. Compare again, and count the crossing pairs.
7. Repeat steps 1 to 6 twice, with other objects and other animals of the same kinds.

*Control.* The kitchen objects are the control. They show what two free features give.

*What to write down.* For each run: the number of crossing pairs for objects and for animals.

*What it can and cannot show.* It can show that features of animals are linked and those of objects are not. It cannot show why, and eight cards that you chose yourself are not a fair sample of all animals. Ask who chose the features, and whether another choice would change the count.
:::

What is still open, when the witnesses agree so well? Not whether species share ancestors, but the details: dates, the order of some branches, and which features were lost where. The dates of the first limbs and of the fusion are two examples from this chapter. A court, too, can be sure who drove the car and unsure of the minute.

::: check chk:e1-03-independent
Two teams sequence the same gene from the same eight species and get the same tree. A third team uses the bones of the species and gets the same tree again. Which agreement is worth more, and why?
:::

::: check chk:e1-03-six-species
How many different trees with a root are there for six species? Show the step from five to six.
:::

::: check chk:e1-03-risky-claim
Which of these claims can be caught out by a finding, and by which: "all mammals share an ancestor"; "each species was made in the form that its maker wanted"?
:::
