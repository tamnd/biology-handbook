---
title: A tree from one shared molecule
---

Twelve strands of letters lie in one small file. Each came from a public library of sequences. Four belong to bacteria: *Escherichia coli* from the gut, the hay bacillus, the thread former *Streptomyces coelicolor* from the soil, and a *Synechocystis* that lives on light. Four belong to archaea: the rod from the sludge, *Haloferax volcanii* from the Dead Sea, *Saccharolobus solfataricus* from hot acid springs, and *Promethearchaeum syntrophicum* from the mud of the deep sea. Four belong to eukaryotes: a yeast, the thale cress, the slipper-shaped pond cell *Paramecium caudatum*, and a person.

Open the file, and you see 19,260 letters of four kinds. How do you get from there to a tree? There are two ways. The first cuts, as Woese's group did, and needs no computer in principle. The second lines the letters up.

## Count what two strands share

Cut each strand after each G, and keep the pieces of six letters or more. Now take two strands and look for equal pieces. How alike are the two? Woese and Fox used a simple measure. Count the letters in the pieces that both have, twice, and divide by the letters in all the counted pieces of both [@woese1977]:

$$ S_{AB} = \frac{2 N_{AB}}{N_A + N_B} . $$

Two equal strands have the value 1. Two strands with no piece in common have the value 0.

::: example ex:b1-10-count-two (Two pairs, counted)
In our file *Escherichia coli* has pieces with 585 letters in all, the hay bacillus 582, and the rod from the sludge 597.

*Escherichia coli* and the hay bacillus share 19 pieces with 138 letters:
$$ S_{AB} = \frac{2 \times 138}{585 + 582} = 0.237 . $$

*Escherichia coli* and the rod from the sludge share 9 pieces with 59 letters:
$$ S_{AB} = \frac{2 \times 59}{585 + 597} = 0.100 . $$

*Is 0.1 much?* Shuffle the letters of both strands, as you shuffle cards, and count again. We did this 100 times for each pair. Shuffled strands share about 0.02 on average, and seldom more than 0.06. So 0.1 is more than chance, and still less than half of 0.237.
:::

Now do it for all pairs. @fig:b1-10-shared-pieces shows the 66 counts as dark and pale squares. Three dark blocks stand on the diagonal, and pale fields lie between them. This is the picture of 1977 again.

::: figure fig:b1-10-shared-pieces {fig=b1-10-shared-pieces width=1 alt="A square table of twelve rows and twelve columns with grey squares, darker for a larger share. The rows are E. coli, hay bacillus, Streptomyces, Synechocystis, Methanothermobacter, Haloferax, Saccharolobus, Promethearchaeum, human, yeast, thale cress and Paramecium. Three framed blocks of four by four squares on the diagonal are dark: bacteria with values of 0.22 to 0.30, archaea with 0.12 to 0.30, eukaryotes with 0.25 to 0.34. All squares outside the frames are pale, from 0.03 to 0.10."}
How much do two ribosomal RNAs share? Each square is one pair, and the number is $S_{AB}$ times 100. Darker means more. The frames show the three domains. Counted from the data set of this chapter.
:::

Look at the pale fields. Bacteria and archaea share 0.08 on average, archaea and eukaryotes 0.07, bacteria and eukaryotes 0.05. The three numbers are nearly equally small. If the archaea were odd bacteria, the first field should be much darker than the other two.

## Line the letters up

Counting pieces wastes much. One changed letter in the middle destroys a whole piece. The better way is to write the strands below each other, so that letters with the same place in the ribosome stand in one column. Where a strand has lost some letters or gained some, you leave a gap. A computer finds the arrangement with many equal letters and few gaps. @fig:b1-10-same-stretch shows a short part.

::: figure fig:b1-10-same-stretch {fig=b1-10-same-stretch width=1 alt="Six rows of letters below each other: E. coli, hay bacillus, the methane maker from the sludge, Haloferax, yeast and human. A long stretch in the middle, GUGCCAGC then A or C then GCCGCGGUAA, is nearly the same in all six rows and is shaded where all six letters agree. To the left the bacteria have GCUAACU and the others GGCAAG. To the right the letters differ between the three groups."}
The same place in six ribosomes. The shaded columns have one letter in all six rows. A dash is a gap. Rows of one domain look alike outside the shaded part too.
:::

The shaded middle hardly differs between a bacterium and a person. Here the ribosome reads the message, and a change would harm the cell. In the whole file, 1,152 columns have a letter in all twelve strands, and 364 of them, about a third, show the same letter in all twelve.

## From differences to distances

Between *Escherichia coli* and you, 542 of the 1,152 places differ, which is 47 percent. Is that the number of changes that happened? No, it is fewer. A place can change twice, and then you see one difference or none. Two strands of pure chance would still agree at a quarter of their places, because there are only four letters. A formula of Jukes and Cantor corrects for this. It assumes that each letter changes into each other one equally often:

$$ d = -\tfrac{3}{4} \ln\!\left(1 - \tfrac{4}{3} p\right), $$

where $p$ is the share of differing places and $d$ the estimated number of changes for each place.

::: example ex:b1-10-hidden-changes (How many changes are hidden?)
*Near relatives.* *Escherichia coli* and the hay bacillus differ at 210 of 1,152 places, so $p = 210/1152 = 0.1823$. Then
$$ d = -\frac{3}{4} \ln\left(1 - \frac{4}{3} \times 0.1823\right) = 0.209 . $$
Few changes are hidden: about 0.03 for each place.

*Far relatives.* *Escherichia coli* and you: $p = 542/1152 = 0.4705$, and
$$ d = -\frac{3}{4} \ln\left(1 - \frac{4}{3} \times 0.4705\right) = 0.740 . $$
More than a third of the changes left no visible difference.
:::

With a distance for each pair, a computer can build a tree. It looks for the two tips that are neighbours, joins them, and repeats until one tree is left. The method is called neighbour joining [@saitou1987]. The lengths of the lines are the estimated changes.

::: tree tree:b1-10-twelve (Twelve living things and one molecule) {data=twelve-rrna fig=fig:b1-10-tree-of-twelve}
Source: twelve public sequences of ribosomal RNA, lined up by our own program. Method: distances of Jukes and Cantor on 1,152 places, and neighbour joining. The support of each branch, from 1,000 repeats, is on the figure. The method gives no root. The root in the figure comes from pairs of old genes [@iwabe1989; @gogarten1989].
:::

::: figure fig:b1-10-tree-of-twelve {fig=b1-10-tree-of-twelve width=1 alt="A tree on its side with twelve tips in three groups. Bacteria: Synechocystis, E. coli, hay bacillus and Streptomyces. Archaea: Methanothermobacter, Haloferax, Promethearchaeum and Saccharolobus. Eukaryotes: human, Paramecium, yeast and thale cress, on a long line of their own. The branch of each group has the support 100. Inside the groups the support is 93 and 43 for the bacteria, 98 and 81 for the archaea, 67 and 84 for the eukaryotes. A dashed line at the left marks the root. A bar shows 0.1 changes for each place."}
The tree that our program draws from one molecule. The length of a line from left to right counts changes. Each number stands beside a fork, and is the support of the branch that leads to it, in percent. The dashed root is not from these data.
:::

## Which branches may you trust?

The numbers at the branches are the *support*. The program draws 1,152 columns out of the 1,152 by lot, so that some come twice and some not at all. It builds the tree again, 1,000 times in all. A support of 100 means that the branch came back each time.

Each of the three domains has the support 100. Inside the domains it is different. In our tree yeast and thale cress stand together with the support 84, and you stand outside. This is wrong. Comparisons of many proteins put yeast beside animals, and the plants outside [@baldauf1993]. So a support of 84 can stand on a wrong branch. One molecule holds too little to settle every question. Support tells you how firmly *these data* speak, and not whether they speak the truth.

## Likeness and kinship

Now your first prediction. Count the differing places for the three cells. The two rods differ at 32 percent of the places. You and the rod from the sludge differ at 42 percent, you and the hay bacillus at 46 percent. So the two rods are most *alike*.

Are they also nearest *kin*? The line to the eukaryotes is long: this strand has changed much on the way to you, and that makes you unlike everybody. Kinship asks for something else: which two shared an ancestor last? For this you need the root, and a tree of one molecule from living cells has none. In 1989 two groups found a way round. Some genes were doubled before the last common ancestor of all life, so all cells have both copies. The tree of one copy can then serve as the outside for the tree of the other. With such pairs the root fell between the bacteria on one side and the archaea and eukaryotes on the other [@iwabe1989; @gogarten1989]. By that root the rod from the sludge is nearer kin to you than to the hay bacillus. Volume E15 asks how firm this root is.

::: lab lab:b1-10-a-tree-of-twelve (A tree of twelve, by hand) {kind=data data=twelve-rrna hazard=0 minutes=75 replicates=3 people=none control="the same count with shuffled letters, in the table chance.csv"}
*Question.* Can you find the three domains from a table of shared pieces, without a computer program for trees?

*Your prediction.* Write down which of the twelve you expect to join first, and which domain you expect to be the most mixed inside.

*Work.*

1. Open `shared-pieces.csv`. Take these six: *Escherichia coli*, hay bacillus, the rod from the sludge (*Methanothermobacter*), *Haloferax*, human, yeast. Write the 15 values into a small table.
2. Find the largest value. Join the two on paper with a bracket at this height.
3. Treat the joined pair as one. Its value with each other one is the mean of its two values. Go back to step 2, until all six hang together.
4. *Control.* Open `chance.csv`. For each pair there is the mean value after 100 shuffles, and the value that 95 of the 100 stay below. Which of your joins lie above it?
5. Do steps 1 to 3 again with two other choices of six.
6. Now compare with the tree in @fig:b1-10-tree-of-twelve, and with your prediction.

*What you should see.* In the first choice, human and yeast join at 0.33, the two archaea at 0.30, and the two bacteria at 0.24. Then nothing more comes until about 0.09, far lower. So the three groups are firm, and the order in which they join is not.

*What could be wrong.* Two strands can share a short piece by chance. And we chose the twelve, so a kind of life that is missing here cannot show up.
:::

The file has two more strands. The green bodies in the cells of the thale cress, its chloroplasts, have ribosomes of their own. If the chloroplast was once a free bacterium, by [[endosymbiosis]], where should its RNA fall? It shares 0.33 with *Synechocystis*, which lives on light, and 0.06 with the RNA from the nucleus of the *same plant*. In the tree of all fourteen strands it stands beside *Synechocystis* with the support 100. The strand from its mitochondria falls among the bacteria too. One leaf cell holds the letters of three lines of life.

::: check chk:b1-10-share-or-differ
Two strands share no piece of six letters or more, so $S_{AB} = 0$. Does this mean that they differ at each place?
:::

::: check chk:b1-10-support-of-84
A friend reads "support 84" as "this branch is true with a chance of 84 percent". What is wrong, and which branch of our tree shows it?
:::
