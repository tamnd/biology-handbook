---
title: Votes in the DNA
---

A camel gives milk, and so do a sow, a cow, a hippopotamus and a whale. In all five milks swims a protein with the name kappa-casein, which keeps other milk proteins from clumping. So all five have the gene for it. They got it from a shared ancestor with milk, and since then small changes have gathered in each line. These changes are traits, too. Each place in the gene is one trait, with four possible states: A, C, G and T.

Gatesy's team read this gene in the hippopotamus and in the fin whale in 1996 [@gatesy1996]. Their letters lie in an open database, where anybody may take them [@insdcpolicy]. We took them, together with those of other teams for the camel, the pig and the cow [@kappeler1998; @levine1992; @stewart1984]. In this section you count.

## Put the letters one above another

Before you can compare two genes, each letter must stand above the letter that it matches. This is called an *alignment*. When one animal has lost a letter, all later letters slip by one, and a gap must be put in. A computer does this work: it counts equal letters as good and gaps as bad, and looks for the best sum. @fig:e1-13-alignment shows a short stretch.

::: figure fig:e1-13-alignment {fig=e1-13-alignment width=1 alt="Four rows of thirty DNA letters, for camel, pig, hippopotamus and whale. In most columns all four letters are equal and printed in grey. Eleven columns differ. Under eight of them stands a small dot, because one animal only has another letter. Under three columns stands a vote. At place 92 pig and hippopotamus share a C where camel and whale have a T. At places 98 and 101 hippopotamus and whale share a letter that camel and pig do not have."}
Thirty letters of the kappa-casein gene, places 79 to 108. The camel is the outgroup. A dot marks a place where one animal differs from the other three. The three votes are in the shaded columns. We chose this stretch because it holds votes of two kinds.
:::

The camel is the outgroup, because its line left early (@sec:the-hippopotamus-and-the-whale). So we take the letter of the camel as the old one. Now go through the columns one by one, and ask of each: who has a *new* letter, and who shares it?

1. *All four letters are equal.* Nothing changed that we can see. The column says nothing about the branches.
2. *One animal differs.* Something changed in its line after it parted from the others. The change fits every tree with one mark, so it does not choose between them.
3. *Two animals share a new letter.* This is a shared new trait. It is a vote for these two as nearest relatives.

At place 98 the camel and the pig have T, and the hippopotamus and the whale have C. At place 101 the camel and the pig have C, the other two T. That makes two votes for hippopotamus and whale. At place 92 the camel and the whale have T, and the pig and the hippopotamus have C: one vote for pig and hippopotamus.

## Count the whole gene

Two votes to one is nothing to build on. The whole stretch that all four animals share has 431 places. In 12 of them two animals share a new letter: 8 for hippopotamus and whale, 4 for pig and hippopotamus, and none for pig and whale.

So the votes do not agree, and no tree makes all of them true. Why? A place in DNA has four states and no more. When two lines change at the same place, they can come to the same letter by chance. A letter can also change back. Such columns vote for a pair that is not one. They are the DNA form of the trait that lied in the last section.

But false votes have a mark by which you can know them. If they come by chance, they do not favour one wrong pair over the other. True votes all fall on one pair. So we expect one pair far in front and the two others about equal. To see this well we need more letters. The gene *BRCA1*, which helps to mend broken DNA, gives them [@madsen2001; @meredith2011].

| Gene | places compared | hippopotamus and whale | pig and hippopotamus | pig and whale |
| --- | --- | --- | --- | --- |
| kappa-casein | 431 | 8 | 4 | 0 |
| *BRCA1*, a part | 2,753 | 31 | 12 | 10 |
| both | 3,184 | 39 | 16 | 10 |

In *BRCA1* the pair of hippopotamus and whale has 31 votes. The two others have 12 and 10, about the same. That is the pattern of one true pair with some noise.

::: example ex:e1-13-fewest-from-votes (From votes to changes)
On the tree that joins hippopotamus and whale, each of their 39 votes needs one change: it happened once, in their shared ancestor. Each of the $16 + 10 = 26$ other votes needs two changes. That makes $39 + 2 \times 26 = 91$ changes for these 65 places.

The tree that joins pig and hippopotamus makes 16 votes cheap and $39 + 10 = 49$ dear: $16 + 2 \times 49 = 114$ changes. The third tree needs $10 + 2 \times 55 = 120$. The tree with the most votes is the tree with the fewest changes. Counting votes is the counting of the last section, in short.
:::

## Do it yourself

::: lab lab:e1-13-hippo-votes (Who is nearest to the whale?) {kind=data data=hippo-whale-genes minutes=60}
*Question.* Which of three animals, pig, cow and hippopotamus, shares most new letters with the whale?

*Your prediction.* The cow is a nearer relative of the hippopotamus and the whale than the pig is. Write down first: will the votes of cow, hippopotamus and whale be clearer or less clear than those of pig, hippopotamus and whale?

*Work.*

1. Open the table of kappa-casein. Each row is one place, with the letters of camel, pig, cow, hippopotamus and whale. In *BRCA1* a llama stands in for the camel, and a grey whale for the fin whale.
2. Leave out each row that has a gap or an unclear letter in one of your four animals.
3. Keep the rows in which exactly two of pig, hippopotamus and whale share a letter that the camel does not have. In a table program you can do this with one formula in a new column.
4. Count. Check that you get 8, 4 and 0 for the first gene, and 31, 12 and 10 for the second.
5. Now put the cow in the place of the pig. Count again for both genes and add up.
6. Compare the lead of hippopotamus and whale in the two tests.

*What you should see.* With the cow you get 23 votes for hippopotamus and whale, 18 for cow and hippopotamus, and 17 for cow and whale. The right pair is in front, but only by a little.

*What could be wrong.* We took the camel's letter as the old one. At a place where the camel's own line has changed, that is a mistake, and an old letter then looks new. Also, a computer lined up the letters. Look at the rows next to a gap with special care.

*Next.* The lines of the cow and of the hippopotamus with the whale parted soon after one another. How does a short time between two nodes lead to few true votes? Which kind of evidence would you add?
:::

The last count is a good lesson. If somebody had shown you these two genes and the cow, you would have had to say: the letters lean to the hippopotamus and the whale, and they do not settle it. The copies of @ev:e1-13-jumping-dna and longer sets of genes settle it. How strong a lean must be before you trust it is the next question.

::: check chk:e1-13-which-column-votes
Four columns, in the order camel, pig, hippopotamus, whale: G G A A; C C C T; A G A G; T T T T. Which of them vote, and for which pair?
:::

::: check chk:e1-13-old-letters
In a column the camel has A, the pig has A, the hippopotamus A and the whale G. A classmate says: "Pig and hippopotamus share the A, so this is a vote for them." What is wrong?
:::

::: check chk:e1-13-chance-votes
Suppose a gene gave 20, 19 and 21 votes for the three pairs. What would you conclude about the tree? And about the gene?
:::
