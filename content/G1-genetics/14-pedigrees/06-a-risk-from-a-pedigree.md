---
title: A risk from a pedigree
---

A family that has had one affected child wants to know the chance for the next, or the chance that a healthy brother carries the allele. Reading the pattern is the first half of the work; the second half is a number. Here the rules of chance from Chapter 3 do the work, applied to the genotypes the pedigree lets you infer. One result from this reasoning is worth knowing by heart, because it surprises almost everyone the first time, and because it is the plainest example of the method.

Take an autosomal recessive trait. Two unaffected parents have had an affected child, so you know at once that both parents are carriers, $Aa$ and $Aa$: each must have supplied an $a$ to the affected child. Now ask about a healthy brother or sister of that child. What is the chance that this healthy sibling is a carrier of the allele?

::: figure fig:g1-14-risk-tree {fig=g1-14-risk-tree width=1 alt="A Punnett square for two carrier parents, each with genotype capital A over small a. The father's two gametes, A and a, head the two columns; the mother's two gametes, A and a, head the two rows. The four cells are, clockwise from top left: capital A capital A, capital A small a, small a small a, and capital A small a. The small a small a cell is filled to show the affected child. The three other cells are the healthy children: one capital A capital A and two capital A small a. A note on the right reads: a healthy sibling is one of these three, and two of the three carry one small a, so the chance that a healthy sibling is a carrier is two thirds."}
Why a healthy sibling is a carrier with chance two thirds. Two carriers give children in the ratio one $AA$ to two $Aa$ to one $aa$. A healthy sibling is not affected, so is not the $aa$ cell. Among the three remaining, equally likely genotypes, two are carriers and one is not. So the chance that a healthy sibling is a carrier is two in three, not one in two.
:::

The first thought is one-half, and it is wrong. @fig:g1-14-risk-tree shows why. Two carriers give children in the ratio one $AA$ to two $Aa$ to one $aa$: a quarter homozygous unaffected, a half carrier, a quarter affected. A healthy sibling is, by definition, not affected, so they are not the $aa$ quarter. Cross that quarter out. Three equally likely genotypes remain, $AA$, $Aa$ and $Aa$, and two of the three carry the allele. So the chance that a healthy sibling is a carrier is two out of three.

::: principle prin:g1-14-two-thirds (A healthy sibling of an affected child of two carriers) {scope="an autosomal recessive trait, two carrier parents, a sibling known to be unaffected"}
When two carriers have children, the genotypes come in the ratio $1\,AA : 2\,Aa : 1\,aa$. A sibling known to be unaffected cannot be $aa$, so only the $AA$ and $Aa$ children remain, in the ratio one to two. Two of these three are carriers, so the chance that a healthy sibling carries the allele is $\tfrac{2}{3}$. Knowing a fact about a person, here that they are unaffected, changes the odds: you count only the outcomes that agree with what you know.
:::

The move that gives two-thirds, rather than one-half, is to drop the outcomes you have ruled out and count among those that remain. You knew the sibling was healthy, so you threw away the affected quarter and re-counted. This is conditional reasoning, and it is the heart of reading a risk from a pedigree. The pedigree tells you some genotypes for certain and narrows others to a few possibilities; chance then does the rest.

With the product rule from Chapter 3 you can chain such chances together. Each independent step multiplies.

::: example ex:g1-14-chain-the-risk (The chance of an affected grandchild)
The healthy sibling above is a carrier with chance $\tfrac{2}{3}$. Suppose they have children with a partner known to be a carrier, $Aa$. For an affected child, three independent things must line up: the sibling is a carrier, chance $\tfrac{2}{3}$; the sibling passes the $a$, chance $\tfrac{1}{2}$; the carrier partner passes the $a$, chance $\tfrac{1}{2}$. By the product rule the chance of an affected child is
$$ \tfrac{2}{3} \times \tfrac{1}{2} \times \tfrac{1}{2} = \tfrac{1}{6}. $$
Had the sibling been a carrier for certain, the chance would be $\tfrac{1}{2} \times \tfrac{1}{2} = \tfrac{1}{4}$. The uncertainty about the sibling's genotype lowers the risk from a quarter to a sixth.
:::

The same method reads a risk for any pattern. For an autosomal dominant trait, a child of one affected heterozygous parent is affected with chance one-half, straight from the cross, and an unaffected adult in such a family can pass nothing on. For an X-linked recessive trait, a son of a carrier mother is affected with chance one-half, while her daughters are unaffected but carriers with chance one-half. In each case you read the certain genotypes from the pedigree, attach a chance to the uncertain ones, and multiply along the independent steps.

::: estimate est:g1-14-carrier-son (The chance a carrier mother has an affected son)
A woman's brother has an X-linked recessive disease, so their mother was a carrier, $X^{A}X^{a}$. The woman herself is unaffected. From her carrier mother she is a carrier with chance $\tfrac{1}{2}$: she took either the $X^{A}$ or the $X^{a}$. If she is a carrier and has a son, that son is affected with chance $\tfrac{1}{2}$. So before the son is born, the chance that she has an affected son is
$$ \tfrac{1}{2} \times \tfrac{1}{2} = \tfrac{1}{4}. $$
If a test later shows she is a carrier for certain, the chance rises to $\tfrac{1}{2}$ for each son. The pedigree sets the starting odds; a test can sharpen them.
:::

A risk is only ever a chance, not a verdict. It says what fraction of many such families would see the outcome, not what this one family will. A couple told their next child has a one-in-four chance of a recessive disease may have four healthy children or two affected ones; the quarter is the long-run rate, as Chapter 3 set out. What the pedigree and the rules of chance give you is an honest number to reason with, read from the family itself, with no sight of a single gene.

::: check chk:g1-14-two-thirds-why
Two carriers have an affected child and several healthy ones. Explain why a healthy child is a carrier with chance two-thirds, not one-half. Which outcome did you rule out, and how did that change the count?
:::

::: check chk:g1-14-chain
A healthy sibling of an affected child of two carriers is a carrier with chance two-thirds. They have a child with a partner who is a known carrier. Using the product rule, find the chance that this child is affected.
:::

::: check chk:g1-14-risk-is-chance
A couple are told their next child has a one-in-four chance of a recessive disease. Their first two children were both affected. Does that change the chance for the third child? Explain in terms of independent events.
:::
