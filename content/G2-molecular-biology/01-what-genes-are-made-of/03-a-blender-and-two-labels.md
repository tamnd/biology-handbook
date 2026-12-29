---
title: A blender and two labels
---

A kitchen blender stands on a laboratory bench. In it is a cloudy fluid with bacteria, and on the bacteria sit viruses. Somebody presses the switch and lets it run for some minutes. Eight years after Avery's paper, Alfred Hershey and Martha Chase used this machine to ask what a virus puts into a cell [@hershey1952].

## A virus with two parts

::: definition def:g2-01-bacteriophage (Bacteriophage) {lean="none: a term of biology"}
A **bacteriophage**, or phage for short, is a virus that infects bacteria.
:::

Their phage was T2, *Enterobacteria phage T2*, which infects the gut bacterium *Escherichia coli*. A phage is not a cell. It has no membrane and no ribosomes, and it does nothing in a glass of water. @fig:g2-01-phage-in-section shows its two parts. Outside is a coat of protein, shaped as a head and a tail with thin fibres. Inside the head lies one long thread of DNA. T2 has \num{phage-t2-genome} base pairs [@enaphaget2], and stretched out they would be 56 µm long. The head of its close relative T4 is 0.12 µm long and 0.086 µm wide [@rao2010]. So the thread is folded several hundred times over.

::: figure fig:g2-01-phage-in-section {fig=g2-01-phage-in-section width=1 alt="Left: a phage cut open. A six-sided head with a wall of protein, filled with a folded thread of DNA, then a hollow tail in its sheath, a plate at the lower end and six bent fibres that stand on the wall of a bacterium. Labels: head, DNA, tail, tail fibre, wall of the cell. Right, two small panels. Above: a piece of protein chain in which one bead of twenty carries a letter S. Below: a piece of DNA in which each bead carries a letter P."}
Phage T2 on the wall of a bacterium, cut open, and where the two labels sit. Sulfur occurs in two of the twenty amino acids of protein and not in DNA. Phosphorus occurs in each nucleotide of DNA and hardly at all in the coat. The parts are not to scale with the wall.
:::

In the electron microscope one could see that phages stick to a cell by the tail. Half an hour later the cell bursts and sets free a hundred or more new phages. So something must go in that carries the instructions for a whole phage. Is it the protein, the DNA, or the phage as one piece?

You cannot see it go in. But you can mark it.

## One element for each part

::: definition def:g2-01-radioactive-label (Radioactive label) {lean="none: a term of laboratory work"}
A **radioactive label** is an unstable [[isotope]] that takes the place of the common isotope of the same element in a molecule. It behaves the same in chemistry, and its radiation shows where the molecule goes.
:::

Which element is in the protein and not in the DNA? Look at the building blocks. Carbon, hydrogen, oxygen and nitrogen are in both, so they are useless here. But methionine and cysteine contain sulfur, and DNA has none. And DNA has a phosphorus atom in each nucleotide, while the coat has next to none. So sulfur-35 marks the protein, and phosphorus-32 marks the DNA. One batch of phages was grown on bacteria that had fed on ³⁵S, and another batch on bacteria with ³²P.

::: example ex:g2-01-fading-labels (A label that fades)
Phosphorus-32 has a [[half-life]] of 14.3 days, and sulfur-35 one of 87.4 days [@uvmradionuclides]. A phage sample waits in the refrigerator for 28.6 days. What part of each label is left?

*Phosphorus.* The wait is $28.6/14.3 = 2$ half-lives. So $(1/2)^2 = 0.25$ is left, a quarter.

*Sulfur.* The wait is $28.6/87.4 = 0.327$ half-lives. So $(1/2)^{0.327} = 0.80$ is left.

If you compared raw counts of the two samples, you would think that phosphorus had got lost. The cure is to keep an untouched part of each batch and to count it on the same day as the rest. Then each result is a share of the total on that day, as the results in this section are.
:::

## What the blender does

The work has four steps, and @fig:g2-01-blender-strip draws them one after the other.

::: figure fig:g2-01-blender-strip {fig=g2-01-blender-strip width=1 alt="Four panels in a row. 1, stick: phages with a marked coat and marked DNA sit with their tails on a bacterium. 2, enter: the DNA has passed through the tail into the cell and the empty coats sit outside. 3, blend: a turning blade, and the empty coats are torn off and float in the fluid. 4, spin: a centrifuge tube with the bacteria as a pellet at the bottom, which holds most of the phosphorus, and the fluid above with the coats, which holds most of the sulfur."}
The experiment in four steps. In the real work each batch of phages had only one of the two labels. The drawing shows both parts in each phage so that you can follow them together.
:::

The phages stick to the cells. After a few minutes the blender runs. Its moving fluid pulls at everything that stands out from the cells, and thin tails break or let go. Then a centrifuge separates what is heavy from what is light. The bacteria go to the bottom, and the empty coats stay in the fluid above.

Now each idea makes its prediction, and that is the beauty of the plan.

::: compare cmp:g2-01-rival-ideas (Three ideas, three predictions)
| | Sulfur after the blender | Phosphorus after the blender | Infection afterwards |
| --- | --- | --- | --- |
| The protein goes in | with the cells | in the fluid | goes on |
| The DNA goes in | in the fluid | with the cells | goes on |
| The whole phage goes in | with the cells | with the cells | goes on |
:::

The last column matters as much as the other two. If the blender stopped the infection, it could have torn off the thing that counts. So the bacteria must be tested after the treatment: do they still burst and give phages?

## The real numbers

@fig:g2-01-blender-chart is the famous experiment as a chart. Look at the start of each line first, and then at its end.

::: figure fig:g2-01-blender-chart {fig=g2-01-blender-chart width=1 alt="A line chart. Across: running time of the blender from 0 to 8 minutes. Up: percent, 0 to 120. Three lines. Sulfur-35 in the fluid rises fast from about 5 to 73 at 1.5 minutes and ends at 81. Phosphorus-32 in the fluid starts at 16, reaches 30 at 2 minutes and ends at 36. Infected bacteria that still give phages stay between 86 and 111 and end at 94."}
What came off the cells as the blender ran. We read the points from Figure 1 of the paper of 1952 and drew them again, so each may be wrong by one or two.
:::

::: evidence ev:g2-01-blender (Most of the coat stays out, most of the DNA goes in)
*Question.* Which part of the phage enters the cell, the protein or the DNA?

*Method.* Phages with ³⁵S or with ³²P stuck to bacteria. The blender ran for up to 8 minutes. A centrifuge separated cells and fluid, and the label in each was counted.

*Control.* Samples that never went through the blender, and a count of the infected bacteria that could still give phages.

*Result.* The blender set free 75 to 80 percent of the sulfur, and 21 to 35 percent of the phosphorus. Nearly all infected bacteria went on to give phages. Of the sulfur of the parents, less than 1 percent was found in the new phages. Of their phosphorus it was 30 percent or more [@hershey1952].

*Rules out.* That the whole phage goes in, and that the bulk of its protein is needed inside.

*Open.* The sulfur that did not come off, and whether a little of something else goes in with the DNA.
:::

Read the last two numbers again, for they are stronger than the famous ones. A gene is what parents give to their offspring. The new phages had phosphorus atoms of their parents in them, and practically no sulfur.

## The part that did not fit

Schoolbooks often say that the sulfur stayed outside and the phosphorus went inside. The paper does not say that. Here is what is untidy in it.

*A fifth of the sulfur stayed with the cells.* The blender took off 75 to 80 percent, so 20 to 25 percent was still there. Had it gone in, or did it stick outside? A second trial helps. Both batches of cells were allowed to finish, one with its coats torn off and one without that treatment. In the part of the fluid that held most new phages was 0.7 percent of the old sulfur in the first case, and 9.4 percent in the second. Old coats that stick to the cells turn up among the new phages, and the blender takes them away. So most of the sulfur that looked inherited was dirt on the outside.

*A part of the phosphorus came off.* Of the 21 to 35 percent, about half came off without the blender. It may have come from phages that stuck and never injected. The authors had a test for this. Phages treated with formaldehyde still stick, but cannot inject. From those the blender took 70 percent of the phosphorus.

*Too many phages spoil it.* With 0.6 phages for each cell, 16 percent of the sulfur was in the fluid before the blender ran. With 6 for each cell it was 46 percent. So the result depends on how the experiment is done, and the authors said how.

*Not all sulfur was phage.* About a fifth of the sulfur in their preparations belonged to pieces of cell wall and membrane.

So how sure may we be? The authors were again more careful than their fame. Of the protein their last lines say that it "probably has no function in the growth of intracellular phage", and of the DNA that it "has some function". They add that "further chemical inferences should not be drawn from the experiments presented" [@hershey1952].

::: pitfall pit:g2-01-cleaner (Famous is not the same as clean)
The blender left a fifth of the protein unexplained. Avery's threads gave no sign of protein in the tests. Yet it is the experiment of 1952 that is often said to have convinced people. It came later, when many had begun to think about DNA. It used another organism and another method, and it pointed the same way. Two different arguments with different holes are worth more than one argument twice.
:::

::: check chk:g2-01-why-not-carbon
Why did Hershey and Chase not mark the phages with radioactive carbon?
:::

::: check chk:g2-01-survival-line
In @fig:g2-01-blender-chart the line of the infected bacteria stays near 100. What would you have to say if it had fallen to 20 together with the rise of the sulfur?
:::

::: check chk:g2-01-parents-atoms
Less than 1 percent of the old sulfur and 30 percent or more of the old phosphorus are found in the new phages. Why is it not 100 percent for the phosphorus, even if DNA is the only thing that is inherited?
:::
