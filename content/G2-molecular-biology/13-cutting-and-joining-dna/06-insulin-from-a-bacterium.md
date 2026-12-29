---
title: Insulin from a bacterium
---

In 1923 it took about 10,000 pounds of glands from animals, some 4,500 kg, to make one pound of insulin [@nsfinsulin]. The glands came from slaughterhouses, from pigs and cattle. The hormone from these animals helps people, since it differs from ours in only a few amino acids (Volume M1, Chapter 3). But could there be enough of it for all who need it, and for how long? And would the human hormone itself not be better to have?

By 1975 the way seemed open: put the human gene into a plasmid and let bacteria do the work. It took seven more years, and the gene was the smaller part of the trouble.

## Three problems

*The message is too long.* The human gene for insulin has introns, and *E. coli* cannot take them out (Chapter 6, RNA processing). Moreover, the ribosome does not make insulin. It makes a longer chain, *proinsulin*, and an enzyme of the gland cuts the middle out. What is left are two short chains, A with 21 amino acids and B with 30, held by [[disulfide-bond|disulfide bonds]]. Bacteria have no such enzyme.

*The signals are foreign.* A gene from a human cell has the wrong promoter for *E. coli*, and nothing in its message for the ribosome of a bacterium to hold on to.

*The chain is short.* A cell breaks down short, loose chains.

Two groups, in San Francisco and at Harvard, went for the gene through the message: they took the RNA of rat cells and copied it into DNA. A third group took a road that sounds mad. They wrote the gene themselves.

## A gene made in a flask

The code tells which codons stand for which amino acid. So if you know the chain, you can write a DNA for it. Frederick Sanger had read the chains of insulin twenty years before (Volume M1, Chapter 3). You need no human cell.

::: example ex:g2-13-many-genes-for-one-chain (How many genes fit one chain?)
Chain A begins G, I, V, E: glycine, isoleucine, valine, glutamic acid. The code has 4, 3, 4 and 2 codons for them. So these four can be written in $4 \times 3 \times 4 \times 2 = 96$ ways.

For all 21 amino acids of chain A the product is about $3.1 \times 10^{9}$, and for the 30 of chain B it is about $8.0 \times 10^{14}$. Each of these DNAs gives the same chain. The chemists could choose. They took codons that *E. coli* uses often.
:::

Keiichi Itakura, Arthur Riggs, Roberto Crea and co-workers at the City of Hope hospital in California tried it first with a small hormone, somatostatin, of 14 amino acids. They worked with Boyer and with a new company, Genentech. In 1977 a gene from a flask gave a working product in a cell for the first time [@itakura1977].

David Goeddel, Dennis Kleid and others then made the two chains of human insulin in the same way. Their paper came out in January 1979 [@goeddel1979]. @fig:g2-13-insulin shows the plan.

::: mechanism mech:g2-13-insulin (From two rings to one hormone)
1. Two genes are made from nucleotides, one for chain A and one for chain B. Each gets, in front, one extra codon for methionine.
2. Each gene goes into pBR322, behind the start of the gene *lacZ* with its promoter. The bacterial signals now read the foreign gene too. Each ring goes into its own strain.
3. The cells make a long protein: beta-galactosidase, then methionine, then the human chain. The long front part protects the short chain from the enzymes of the cell.
4. The cells are broken. A chemical that cuts a chain only behind methionine sets the human chain free.
5. The two chains are cleaned, mixed and brought to air. The sulfur atoms find partners, and a part of the chains becomes insulin.

::: figure fig:g2-13-insulin {fig=g2-13-insulin width=1 alt="Above, two cells with rounded ends. The left one holds a ring with a blue piece, the gene for chain A, and the right one a ring with an orange piece, the gene for chain B. An arrow leads down from each cell, with the words break the cells, cut off the chain, purify, mix. Below, chain A as a row of 21 blue beads with letters, and chain B as a row of 30 orange beads. Two red lines join the rows, and a third red line joins two beads inside chain A. Circles with the numbers 1 to 5 mark the steps."}
Two strains, two chains, one hormone. Green in the cells is beta-galactosidase and its gene. The letters below are the amino acids of human insulin, and the red lines are its three sulfur bridges. The numbers are the steps. This is a drawing and not to scale.
:::
:::

Step 4 works by a gift of the sequence. The chemical, cyanogen bromide, cuts behind *every* methionine. Look along both chains in the figure for an M. There is none [@riggs2021]. So the hormone comes out whole, while beta-galactosidase falls into many pieces.

::: check chk:g2-13-methionine
Suppose that a hormone has a methionine at place 7 of its 25 amino acids. What would step 4 give? Name one other way to cut the front part off.
:::

## Is it the real thing?

A cell that is told to make insulin, and an extract that looks right, are not yet a proof.

::: evidence ev:g2-13-real-insulin (Insulin, by three tests)
*Question.* Do the two chains from bacteria join to insulin?

*Method.* Goeddel and co-workers cleaned the chains, opened all sulfur bridges, mixed them and let new bridges form. To find insulin they used a radioimmunoassay: antibodies against insulin bind to it, and a radioactive label shows how much [@goeddel1979].

*Control.* What the test shows without joined chains. We read only the abstract, so we cannot say which controls the paper lists. A good one is chain A by itself and chain B by itself, treated in the same way.

*Result.* The antibodies found insulin after the chains had been mixed and joined.

*Rules out.* That bacteria break such short chains down in each case, or that chains from bacteria cannot fold into the hormone.

*Open.* Whether it works in the body, and whether it is pure enough. In 1980 the product was given to healthy volunteers, and their blood sugar fell as with insulin from pigs [@keen1980].
:::

The two chains have six sulfur atoms, and they can pair in many ways. In the first trials, at most 20 percent of the chains became right insulin [@riggs2021]. The yields of the cells were too low at the start as well. A better promoter and a shorter front part helped.

From a milligram to a medicine is a long way. The company Eli Lilly, a large maker of insulin from animals, grew the bacteria in large tanks and cleaned the product [@johnson1983]. In October 1982 human insulin from *E. coli* was approved in the United States, the first protein medicine made with recombinant DNA [@riggs2021].

## What was new, and what was not

The hormone was not new. Whoever needed insulin had it before from animals, and it worked. New was the *source*. A tank of bacteria can be made larger, and a herd of pigs cannot be made larger only for its glands. New was also that a protein that is rare in the body, and rare in animals, could now be made at all.

The rules after Asilomar are part of this story too. They asked for special rooms for the cloning of hormone genes from mammals, and this slowed the two groups with the rat cells [@riggs2021]. Whether it decided the race, nobody can say.
