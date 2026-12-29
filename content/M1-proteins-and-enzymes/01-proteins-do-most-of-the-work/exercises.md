---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Where a problem gives made-up numbers, it says so.

::: exercise exr:m1-01-read-the-beads {level=1 kind=context}
Use @fig:m1-01-same-chain.

1. How many cysteines (C) are among the first 24 residues of each chain?
2. Which of the three pieces has the most residues with a charge, and how many of them are negative?
3. A chain starts with S-V-F-H-L-F. Is it one of the three? Give the reason.
:::

::: exercise exr:m1-01-antibody-numbers {level=1 kind=computation}
An antibody has four chains with 1,316 residues together.

1. How many peptide bonds does it have?
2. Estimate its molar mass.
3. How wide would it be as a compact ball? In @fig:m1-01-size-gallery it reaches about \qty{15}{nm}. Explain the difference.
:::

::: exercise exr:m1-01-name-the-job {level=1 kind=context}
Give the job of each protein, from the eight jobs of @fig:m1-01-jobs. One of them fits in two.

1. A protein in tears that cuts the wall of bacteria.
2. A protein in blood that takes iron to the cells.
3. A protein that walks along a thread in a nerve, burns fuel, and pulls a bag behind it.
4. A protein in the skin of a tomato cell that lets water pass.
:::

::: exercise exr:m1-01-short-and-long {level=1 kind=data}
In the lists behind @fig:m1-01-length-histogram, 750 of 20,414 human proteins have fewer than 100 residues, and 556 of 4,403 of *E. coli*. With 1,000 residues or more there are 2,410 human ones and 57 of *E. coli*.

1. Calculate the four shares in percent.
2. Write one sentence that compares the two species.
3. The lists come from programs that read genes. Why are the shortest chains the least certain part of the picture?
:::

::: exercise exr:m1-01-blue-blood {level=2 kind=computation}
A made-up blue protein holds 0.17 percent copper, with a molar mass of \qty{63.55}{g/mol} for copper. A solution with \qty{10}{g} of the protein in a litre has an osmotic pressure of \qty{303}{Pa} at \qty{0}{°C}.

1. What is the smallest molar mass that the copper allows?
2. What molar mass follows from the pressure?
3. How many copper atoms are in one molecule?
:::

::: exercise exr:m1-01-double-the-chain {level=2 kind=derivation}
Compact proteins follow the ball model (@mod:m1-01-smooth-ball).

1. Show that a chain with twice the residues gives a ball that is $2^{1/3}$ times as wide. Give the number.
2. The surface of a ball is $\pi d^2$. How does the surface for each residue change when the chain gets eight times as long?
3. Oily side chains lie mostly inside and polar ones mostly outside. What does your answer to part 2 let you expect for the mix of side chains in large compact proteins?
:::

::: exercise exr:m1-01-paper-trials {level=2 kind=context}
Predict what the starch paste of @sec:a-shape-that-fits-the-job does, and give the reason. (These are experiments on paper.)

1. Amylase is added, and the paste stands in ice water.
2. The amylase was boiled for ten minutes before it was added.
3. Half as much amylase is added.
4. The paste is thin already. More starch paste is stirred in, but no more amylase.
:::

::: exercise exr:m1-01-changed-amylases {level=2 kind=data}
These are made-up numbers. In an enzyme that cuts sugar chains, six residues were changed one at a time. The activity of the unchanged enzyme is 100.

| Changed residue | Activity on a long chain | Heat that the enzyme survives |
| --- | --- | --- |
| A | 98 | \qty{60}{°C} |
| B | 0.5 | \qty{60}{°C} |
| C | 0.02 | \qty{60}{°C} |
| D | 60 | \qty{41}{°C} |
| E | 102 | \qty{60}{°C} |
| F | 4 | \qty{42}{°C} |

1. Which residues probably lie in the cleft? Which one is the best candidate for a residue that does the chemistry?
2. What is the likely part of D?
3. Why is the case of F harder to read?
4. Name one experiment that would help with F.
:::

::: exercise exr:m1-01-washing-powder {level=2 kind=context}
A company says that its washing powder removes stains of sauce at \qty{30}{°C}, "because it contains amylase". You have the powder, the same powder without the enzyme, cotton cloth and a sauce thickened with starch.

1. Plan a test of the claim. Name the groups, what stays the same, how many pieces of cloth, and what you measure.
2. Which result would speak against the claim?
3. Add one group that shows whether the enzyme or the starch in the stain matters.
:::

::: exercise exr:m1-01-more-genes-more-amylase {level=2 kind=data}
People have different numbers of copies of the gene for salivary amylase. In 50 people George Perry and co-workers compared the number of gene copies with the amount of the protein in saliva. The straight line explained 35 percent of the variation, $R^2 = 0.351$ [@perry2007]. Seventy percent of the people in groups that eat much starch had at least six copies of the gene, and 37 percent in groups that eat little.

1. What is the correlation $r$?
2. A newspaper writes: "Your genes decide how much amylase you make." Judge this with the number 0.351.
3. A second one writes: "Eating bread gives you more copies of the gene." Is this what the comparison of groups shows? Give another explanation.
:::

::: exercise exr:m1-01-judge-the-shampoo {level=2 kind=context}
An advert says: "Our shampoo with wheat protein feeds your hair. The protein repairs each hair from the inside, because hair is protein too." Find three weak points. Then write two sentences that you could defend with this chapter.
:::

::: exercise exr:m1-01-one-of-each {level=3 kind=estimation}
Imagine that you make one molecule of each possible chain of 100 residues.

1. How many chains are there? Write the answer as a power of ten.
2. What is the mass of all of them together?
3. The Earth has a mass of $6 \times 10^{27}$ grams. Compare.
4. What does this say about the sentence "evolution has tried out all proteins"?
:::

::: exercise exr:m1-01-twenty-minutes {level=3 kind=estimation}
A bacterium with 3 million proteins doubles in 20 minutes. So it has to make 3 million new ones in this time. Take 300 residues for a mean chain.

1. How many peptide bonds does it make in a second?
2. Take 20 residues in a second for one ribosome. How many ribosomes must work all the time?
3. Volume C1 gives up to about 70,000 ribosomes for a fast cell. Does your answer fit? Name two things that you left out.
4. Why does this explain a part of the last paragraph of @sec:counting-proteins-in-a-cell?
:::

::: exercise exr:m1-01-your-own-three {level=3 kind=data}
Open UniProt, free on the web, and choose three proteins: one that you eat, one that holds something, and one that speeds up a reaction.

1. Note the entry number, the number of residues and the mass for each. If the entry shows a part that is cut off later, say which length you use.
2. Divide the mass by the number of residues. How close do you come to 110?
3. Count cysteine, glycine and tryptophan in each. Which protein is the odd one out?
:::

::: exercise exr:m1-01-count-without-a-tag {level=3 kind=context}
You want to know the copy number of one protein in liver cells. You have an antibody that holds on to it, and a tube with a known amount of the pure protein.

1. Plan the measurement in five steps. How do you get from a signal to the count of molecules, and from there to copies in a cell?
2. Which two controls do you need?
3. Your result is 40,000 copies. A mass spectrometer gives 90,000. Name three possible reasons, and say which you would test first.
:::
