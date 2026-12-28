---
title: Exercises
---

One star means a short problem, and three stars mean a small project. All of them are done with paper, a calculator or a computer. When a problem gives counts, compute the mean and the variance before you form an opinion. When a problem gives a story, ask first what each account predicts.

::: exercise exr:e1-04-which-account {level=1 kind=context}
For each statement, say whether it belongs to the contact account, to the growth account, or to both.

1. The daughters of a resistant cell are resistant.
2. Some cells are resistant before any phage is added.
3. If you never add phage, no cell ever becomes resistant.
4. Few cells of a large culture survive the phage.
5. The number of survivors in a culture depends on when a mutation came.
:::

::: exercise exr:e1-04-two-sets {level=1 kind=computation}
Here are two sets of five counts, made up for practice. Set A: 2, 5, 3, 4, 6. Set B: 0, 0, 19, 1, 0.

1. Compute the mean and the variance of each set. Divide by one less than the number of counts.
2. Compute the variance-to-mean ratio of each set.
3. Which set could be samples of one culture, and which looks like separate cultures?
:::

::: exercise exr:e1-04-family-size {level=1 kind=computation}
A culture grows from one cell through ten rounds of division, to 1024 cells. All cells divide in each round.

1. How many mutants are there at the end if one mutant is born in round 4, and no other mutation occurs?
2. How many are there if it is born in round 10?
3. A culture has 256 mutants that descend from one. In which round was the first of them born?
:::

::: exercise exr:e1-04-zeros-to-rate {level=1 kind=computation}
In a made-up experiment, 11 of 50 cultures have no mutant. Each culture has $3 \times 10^8$ cells.

1. What is the share of cultures with none?
2. Find the mean number of mutations in a culture.
3. Find the mutation rate per division.
:::

::: exercise exr:e1-04-nineteen-cultures {level=2 kind=data}
Another experiment of the paper of 1943 had 19 separate cultures. The counts of resistant colonies were 0, 0, 0, 0, 8, 1, 0, 1, 0, 15, 0, 0, 19, 0, 0, 17, 11, 0, 0 [@luria1943].

1. Compute the mean. The squares of the counts add to 1062; use this to find the variance.
2. Compute the variance-to-mean ratio. Which account does it fit?
3. Ten samples of one culture had a mean of 3.3 and a ratio of 1.0 in the same paper. Why is this the right comparison?
:::

::: exercise exr:e1-04-contact-none {level=2 kind=computation}
In the experiment with 87 cultures, the mean number of resistant cells was 28.6 and 29 cultures had none.

1. On the contact account, each resistant cell is an event of its own. What share of cultures would have none?
2. How many of the 87 would you expect to have none?
3. A friend says that the 29 zeros are bad luck in the counting. What do you answer?
:::

::: exercise exr:e1-04-prints {level=2 kind=data}
Three velvet prints of one plate, made up for practice, show resistant colonies at these places, given as squares on a grid. Print 1: B3, C7, E2, F6, H4. Print 2: B3, C7, F6, H4. Print 3: A5, B3, C7, E2, H4.

1. Which places agree on all three prints, and which on two?
2. What do the matching places say about the first plate?
3. Give two readings of the colony at A5.
4. From which place of the first plate would you take cells to find a resistant strain?
:::

::: exercise exr:e1-04-loaded-spectrum {level=2 kind=data}
The table gives the 233 base-pair changes of @fig:e1-04-spectrum [@lee2012].

| Change | Cases |
| --- | --- |
| G:C to A:T | 82 |
| A:T to G:C | 49 |
| A:T to C:G | 38 |
| G:C to T:A | 30 |
| A:T to T:A | 17 |
| G:C to C:G | 17 |

1. How many cases would each kind have if the six were equally frequent?
2. Compute $\chi^2$ for the hypothesis of equal kinds. With 5 degrees of freedom, a value above 11.1 comes by chance in less than 5 percent of cases.
3. Does your result say that mutation responds to need? Explain.
:::

::: exercise exr:e1-04-ages {level=2 kind=estimation}
In the Iceland study a child had about 70 new mutations [@jonsson2017]. Each further year of the father's age added 1.51, and each further year of the mother's age added 0.37.

1. Estimate the difference in new mutations between two children whose fathers were 20 and 40 at their conception, with mothers of the same age.
2. Estimate the difference for mothers of 20 and 40, with fathers of the same age.
3. The human genome that a child receives has about $6.4 \times 10^9$ letters in its two sets. Which share of them is new?
:::

::: exercise exr:e1-04-small-tube {level=2 kind=estimation}
A tube holds $5 \times 10^8$ bacteria that came from a few cells. A particular change of one letter gives resistance to a phage. The chance of any change at one letter is $2.2 \times 10^{-10}$ per division, and one change of three at that letter is the right one.

1. Estimate the mean number of times that the right change occurred in the tube.
2. In what share of such tubes did it never occur?
3. Many different changes can give resistance to a phage. How does this alter your answer?
:::

::: exercise exr:e1-04-wolf-numbers {level=2 kind=data}
Use the numbers of @ev:e1-04-one-wolf.

1. By what percent did the share of places with two different alleles fall between 1983 and the wolves born from 1985 to 1990?
2. What part of the loss was regained in the wolves born from 1991 to 1995?
3. What share of the 72 wolves born after 1993 carried an allele of the immigrant?
4. Why can the regained share fall again if no other immigrant comes?
:::

::: exercise exr:e1-04-leaf-cross {level=2 kind=derivation}
Two genes on different chromosomes add to the length of a leaf. Each raising allele, $A$ or $B$, adds 1 cm to a length of 10 cm. One pure line is $AAbb$ and the other is $aaBB$.

1. Give the leaf length of each line and of their hybrid.
2. Give the longest and the shortest leaf among the grandchildren, and the share of each.
3. Which share of the grandchildren lies outside the range of the two lines? What is this called?
:::

::: exercise exr:e1-04-equal-rounds {level=3 kind=derivation}
A culture grows from one cell through $n$ rounds of division. At each division of a cell there is the same small chance $u$ that one of the two new cells is a mutant.

1. How many divisions happen in round $k$? How many mutants at the end descend from one mutant born in round $k$?
2. Show that the expected number of mutants at the end that come from round $k$ is the same for each $k$.
3. Use this to find the mean number of mutants in a culture of 27 rounds with a mean of one mutation.
4. Explain from this why early mutations are rare and yet matter so much for the spread.
:::

::: exercise exr:e1-04-change-the-sim {level=3 kind=computation}
Work with the simulation `luria-delbruck` in `sims/E1/luria-delbruck/`, on paper or on a computer.

1. Predict the share of cultures with no mutant for a mean of 0.3 mutations and for a mean of 2. If you have the program, run it with `-m 0.3` and `-m 2` and compare.
2. Predict the size of the largest possible family for 10 rounds of division when the mutant is born in round 1. Why does the variance-to-mean ratio fall when the cultures are small?
3. Name one thing that the program leaves out, and say in which direction it would change the counts.
:::

::: exercise exr:e1-04-news-claim {level=3 kind=context}
A newspaper writes: "Insects in the cotton fields have reacted to the new spray by changing their genes. After five summers, most of them can now break it down."

1. Rewrite the two sentences so that they fit the growth account and claim nothing that is not known.
2. Describe data that would decide between the two accounts for the insects. Think of insects collected before the spray was first used and kept in a museum.
3. Say what result each account predicts for your data.
:::
