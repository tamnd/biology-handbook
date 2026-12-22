---
title: The blood family tree
---

Blood is the tissue where the ideas of this chapter are best understood, because its family tree has been drawn with care. Every cell in your blood, red or white, comes from one kind of multipotent stem cell in the marrow of your bones: the blood stem cell, or haematopoietic stem cell. From this one root grows a tree whose tips are all the kinds of blood cell. @fig:c1-16-blood-tree draws it.

::: figure fig:c1-16-blood-tree {fig=c1-16-blood-tree width=0.95 alt="A tree. At the root, one blood stem cell with a loop arrow for self-renewal. It splits into two main branches, myeloid and lymphoid. The myeloid branch leads to red blood cells, platelets, and several white cells: a neutrophil, an eosinophil, a basophil and a macrophage. The lymphoid branch leads to a B cell, a T cell and a natural killer cell. Cells get more specialised from root to tip. A note marks that the stem cell divides about once a year while the cells near the tips divide in hours."}
The blood family tree. One stem cell at the root renews itself and feeds two main branches. The myeloid branch makes red cells, platelets and most white cells. The lymphoid branch makes the cells that fight infection by recognising it. The deeper a cell sits, the narrower its potency and the faster it divides.
:::

Read the tree from the root. The blood stem cell is multipotent (@sec:potency): it can make every kind of blood cell, but nothing else. Its first daughters commit to one of two main branches. One branch, the myeloid, leads to the red cells that carry oxygen, the platelets that seal wounds, and most of the white cells that eat invaders. The other branch, the lymphoid, leads to the white cells that recognise an invader and remember it. Each step down the tree is a step of differentiation: the cell commits to a narrower branch, its potency falls, and it comes closer to a single job. This path from a stem cell to a mature cell is a **cell lineage**.

::: definition def:cell-lineage (Cell lineage)
A **cell lineage** is the line of descent from one cell to the cells that come from it by division. In a tissue with a stem cell, a lineage runs from the stem cell at the root, through the dividing cells that commit step by step, to the mature cells at the tip.
:::

Now the number that makes the tree worth drawing. Your body makes blood cells at a great rate, most of them red cells.

::: example ex:red-cells-per-second (How many red cells a second?)
The body replaces about \qty{3.3e11}{} cells each day, and about nine in ten of them are blood cells, most of these red cells [@sender2021]. Take the blood cells by themselves: about \qty{3e11}{} a day. There are $24 \times 3600 = \qty{86400}{s}$ in a day, so the rate is
$$ \frac{\qty{3e11}{}}{\qty{86400}{s}} \approx \qty{3.5e6}{} \text{ per second}. $$
About three million new blood cells each second, of which some two to three million are red cells. The marrow runs the largest cell factory in your body, all day, for life.
:::

Here is the puzzle you met in the Predict box. A blood stem cell divides only about once every 40 weeks [@catlin2011], not far from once a year. How can a reserve that divides so slowly supply three million cells a second? @fig:c1-16-amplify holds the answer.

::: figure fig:c1-16-amplify {fig=c1-16-amplify width=0.9 alt="A diagram in two parts. At the top, a single stem cell divides slowly, shown by one division over a long time bar. Below it, each daughter that commits enters a cascade: it divides again and again over short time bars, doubling at each step, so that one committed cell becomes thousands of mature cells. A bracket labels the lower part amplification."}
Why a slow root feeds a fast factory. The stem cell divides rarely, just often enough to keep its reserve full and send off a daughter now and then. Each committed daughter then divides many times on its way down the tree, doubling at each step. A few slow divisions at the root become millions of cells at the tips.
:::

The trick is that the stem cell is not the factory. It is the seed of the factory. When a stem cell sends off a committed daughter, that daughter and its children divide fast, doubling perhaps ten or twelve times before they stop and mature. Ten doublings turn one committed cell into about a thousand, twelve into about four thousand. So a slow trickle from the root becomes a flood at the tips. The body gets the best of both: a reserve that is used up slowly and lasts a lifetime, and an output that meets the body's need each second.

Why does the stem cell divide so rarely? A cell that divides often runs a higher risk of a copying mistake in its DNA, and a mistake in a stem cell is passed to its whole lineage (Chapter 15). By dividing rarely, the stem cell keeps its DNA safe and lets its short-lived daughters take the strain. The mouse shows the other side of the trade: its blood stem cells divide far more often, about once every 2.5 weeks [@catlin2011], for a smaller, shorter-lived body.

For the reserve to last, the stem cells must replace themselves at just the right rate. Too fast, and they crowd the marrow; too slow, and they run out. @prop:renewal-balance gives the balance point.

::: proposition prop:renewal-balance (A steady reserve needs half the daughters to stay)
Suppose each time a blood stem cell divides, each of its two daughters stays a stem cell with probability $p$, or else sets off to differentiate. Then the mean number of stem-cell daughters from one division is $2p$. For the size of the reserve to hold steady over time, this mean must be 1, so
$$ 2p = 1, \qquad p = \tfrac{1}{2}. $$
If $p > \tfrac{1}{2}$ the reserve grows; if $p < \tfrac{1}{2}$ it shrinks and in time runs out.
:::

::: derivation der:renewal-balance (Why the balance is at one half)
Count the stem cells. Start with $N$ of them, and let each divide once. Each division gives two daughters, and each daughter stays a stem cell with probability $p$, on its own. The mean number of stem-cell daughters from one division is therefore $p + p = 2p$. Across all $N$ divisions the mean number of stem cells in the next round is $2pN$. The reserve holds steady when the next round equals this one, $2pN = N$, which needs $2p = 1$. Divide by two: $p = \tfrac12$. If $p$ is larger, each round leaves more stem cells than the last and the pool grows without limit; if smaller, each round leaves fewer and the pool dies out. Only $p = \tfrac12$ holds the line. The body reaches this balance not by luck but through the niche of @sec:stem-cells, which has room for only so many stem cells and returns the extra to the differentiating path.
:::

This is the chapter in one tissue. One stem cell, multipotent and slow, sits in its niche and renews itself at the balance of @prop:renewal-balance. Its committed daughters differentiate down the branches of @fig:c1-16-blood-tree, dividing fast, each reading the genes of its chosen path by the switches of @sec:the-same-dna-read-differently, until the tips are the mature cells that carry your oxygen and guard your body. The data set `blood-lineage` holds the numbers behind the tree, and the lab at the end of this chapter asks you to work them.

::: check chk:c1-16-slow-root
In one sentence, say how a stem cell that divides only once a year can help make three million cells a second. Name the step that does the multiplying.
:::

::: check chk:c1-16-renewal-grow
In @prop:renewal-balance, suppose $p = 0.6$ for a long time. What happens to the number of blood stem cells? What might such an unchecked growth lead to? (Recall Chapter 15.)
:::
