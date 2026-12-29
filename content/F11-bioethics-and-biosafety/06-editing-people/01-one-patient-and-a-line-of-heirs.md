---
title: One patient and a line of heirs
---

On 16 November 2023 the medicines agency in London sent out a page of news. Its title spoke of a "world-first gene therapy that aims to cure sickle-cell disease" [@mhra2023]. It leaves one question to the reader. What happens to the children of a person who is treated?

You know the disease from Volume G1. A person has it when both copies of one gene for haemoglobin, the red protein of the blood, are altered. The condition is [[autosomal-recessive>]]: with one altered copy you are a carrier, and with two you are ill. The red cells become stiff and block small vessels, and that hurts.

In the treatment, doctors collect [[stem-cell>|stem cells]] of the blood. In a laboratory a tool of [[gene-editing>]] makes one change in their DNA. The cells go back, settle in the bone marrow and make blood with haemoglobin that works. Volume G21 tells the biology. For this chapter one fact is enough: only cells of the blood were changed.

## Two kinds of cells

Nearly all cells of your body end with you: skin, muscle, blood, brain. A small group in the ovaries or the testes makes eggs or sperm. Only their DNA can go to a child.

::: definition def:somatic-editing (Somatic editing) {lean="none: a term in words and not a mathematical statement"}
**Somatic editing** is gene editing in cells of the body that do not make eggs or sperm. The change stays with the person who was treated.
:::

::: definition def:germline-editing (Germline editing) {lean="none: a term in words and not a mathematical statement"}
**Germline editing** is gene editing in an egg, in a sperm, in the cells that make them, or in an early embryo. The change can go to the person's children and to later generations. Reports call it *heritable editing* when a pregnancy is planned.
:::

An early embryo stands in the second box because all cells of the later body come from it, also the eggs or the sperm.

## Two families

Read @fig:f11-06-body-or-heirs from top to bottom. A square is a man and a circle is a woman. A diamond is a person whose sex does not matter for the story. The dot is our mark for the change.

::: figure fig:f11-06-body-or-heirs {fig=f11-06-body-or-heirs width=1 alt="Two family trees with three generations each. Left, the change ends here: a woman with a dot and a man without one; their two children and four grandchildren have no dot. Right, the change goes on: a woman with a dot, edited as an embryo in both copies, and a man without one; both children have a dot, and two of the four grandchildren."}
On the left a woman was treated as a grown person. On the right the change was made in an embryo, in both copies of the gene. Each child then has one changed copy, and each grandchild gets it with a chance of one half.
:::

On the left, the DNA in the woman's eggs is what it was. Each of her children still gets one altered copy from her. If the father is a carrier too, a child can have the disease. This answers the first question of your prediction: the treatment helps the person and not the line.

On the right, somebody made the change before the woman could be asked. Her children have it, and her grandchildren may have it.

::: example ex:f11-06-heirs (How many heirs carry one changed copy?)
A person carries the change in one of two copies. Each child gets it with the chance $s = 0.5$. Say that each person in the line has $k = 3$ children, and that no partner carries the change. After $n = 3$ generations the number of great-grandchildren is
$$ N = k^n = \qty{27}{}. $$
The number of them that we expect to carry the change is
$$ C = (k s)^n = \qty{3.4}{}. $$
With two children for each person the expected number stays at one in each generation: the change neither spreads nor goes away.
:::

So "it changes the whole of humanity" says too much, and "it is one child" says too little. The number of carriers may stay small, but nobody can call the change back.

## Where the line is not sharp

A medicine for one organ may reach other cells. In 2025 a team in Philadelphia treated a baby with an editing medicine for the liver. They wrote openly that they could not find out, in a living infant, whether any germline cells had changed [@musunuru2025].

And some changes go to heirs with no editing at all. The United Kingdom allows a treatment in which an embryo gets its mitochondria, small parts of the cell with some DNA of their own, from a donor's egg [@zou2025]. A girl born after it would pass them on. So "it goes to heirs" cannot be the whole reason to treat germline editing as a case of its own.

::: check chk:f11-06-which-room
A man is treated for a blood disease with edited stem cells. A year later he and his partner expect a child. Friends say: "Good, now the child is safe too." What is wrong in this sentence?
:::

::: check chk:f11-06-three-halves
A person carries a change in one copy and has two children. What is the chance that neither of them gets it?
:::
