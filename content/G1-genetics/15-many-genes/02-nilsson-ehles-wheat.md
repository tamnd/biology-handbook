---
title: Nilsson-Ehle's wheat
---

The puzzle of the smooth hill was solved with a crop, not with people. In 1909 the Swedish plant breeder Herman Nilsson-Ehle crossed wheat plants whose grains were red with plants whose grains were white, and he counted the second generation with care [@nilssonehle1909]. In some of his crosses the result was the plain Mendelian one. One gene set the colour, red was dominant to white, and the second generation gave close to three red grains to one white. That is Chapter 2 again, and no surprise.

Other crosses behaved in a stranger way. The red and white parents gave a first generation that was all one medium red, midway between the two. When he let the first generation self-fertilise, the second generation did not fall into two or three classes. It spread in a graded run, from grains as dark as the red grandparent, through several middle shades, down to grains as white as the white grandparent. The white grandparent form came back in about one grain in sixteen, and the darkest in about one in sixteen, with the middle shades far more common.

Nilsson-Ehle read this at once. The colour was set not by one gene but by two, each with a red allele and a white allele, and each red allele added about the same small amount of red to the grain. A gene whose alleles add a fixed like amount to a quantitative trait, rather than one simply hiding the other, carries an [[allele|additive allele]].

::: definition def:g1-15-additive-allele (Additive allele)
An **additive allele** adds a fixed amount to a quantitative trait, and the trait follows the total number of such alleles the organism carries. Two additive alleles add twice the amount of one; none gives the base value. Dominance does not come into it: the heterozygote lies midway, because one additive allele adds half of what two add. The phenotype is a sum of small like contributions.
:::

When several genes act together on one trait in this way, each adding its small part, the trait shows [[quantitative-trait|polygenic inheritance]].

::: definition def:g1-15-polygenic-inheritance (Polygenic inheritance)
**Polygenic inheritance** is when several genes act together on one trait, each allele adding a small like amount. The phenotype follows the total count of trait-raising alleles across all the genes. Each gene on its own obeys Mendel exactly; it is the sum over several genes that makes the trait vary in a smooth range rather than a few sharp classes.
:::

Work Nilsson-Ehle's two-gene cross and the graded run falls out. Call the two genes $A$ and $B$. The dark-red parent is $AABB$, with four red alleles, and the white parent is $aabb$, with none. The first generation is $AaBb$, with two red alleles, so every plant is the same medium red. Now cross two of these. Each parent gives four kinds of gamete, $AB$, $Ab$, $aB$ and $ab$, in equal numbers, so the second generation has sixteen equally likely combinations. What matters for the colour is only the number of red alleles, $A$ or $B$, that a plant ends up with, from zero to four. @fig:g1-15-wheat-cross counts them.

::: figure fig:g1-15-wheat-cross {fig=g1-15-wheat-cross width=0.95 alt="At the top, a cross: a dark-red grain labelled A A B B, four red alleles, a cross sign, a white grain labelled a a b b, no red alleles, giving an arrow down to a medium-red grain labelled A a B b, two red alleles, all alike. Below, a bar chart of the second generation with five bars. From left to right the bars stand for grains with four, three, two, one and zero red alleles; their heights are one, four, six, four and one out of sixteen; each bar is topped by a grain drawn darker on the left and paler to the right. Under the bars a line reads 1 dark : 4 : 6 : 4 : 1 white, and the darkest and the whitest each one in sixteen."}
The two-gene cross. The dark parent has four red alleles and the white parent none; the first generation has two and is all medium red. In the second generation the number of red alleles runs from four down to zero, in the ratio one to four to six to four to one. Each extra red allele adds one step of colour, so five shades appear where the parents showed only two.
:::

The sixteen combinations sort by their count of red alleles into five classes. One of the sixteen has all four red alleles and is as dark as the red grandparent. Four have three red alleles, six have two, four have one, and one has none and is as white as the white grandparent. The ratio is one to four to six to four to one. These are five shades, and only the two at the ends match a grandparent. The three shades between are new to the second generation, yet nothing has been blended: each grain carries a whole number of whole red alleles, and the shade simply reports that number.

::: evidence ev:g1-15-wheat-units (Is the graded wheat colour a blend, or a sum of discrete alleles?)
*Question.* The second generation of a red-by-white wheat cross runs smoothly from dark red to white. Is the colour a blend of the two parents, which cannot un-mix, or the sum of a few discrete alleles that are still whole?

*Method.* Nilsson-Ehle crossed red and white wheat, raised a large second generation, and sorted the grains by shade. He then grew on the extreme grains, the darkest and the whitest, and tested whether they bred true [@nilssonehle1909].

*Control.* The parent lines are the controls: a pure red line stays red when selfed, and a pure white line stays white. Only the cross between them gives the graded run.

*Result.* The second generation gave graded shades close to one to four to six to four to one, so about one grain in sixteen was as white as the white parent. Those white grains, grown on, bred true for white, as did the darkest for dark.

*Rules out.* It rules out a blend. A blend could not give back a pure white, true-breeding line from two coloured parents. The clean return of the white extreme, in the one-in-sixteen share that two genes predict, shows the colour is a sum of discrete alleles, not a mixture.

*Open.* The cross shows how many genes act and that they add, but it does not say what each red allele makes in the grain. That is a question for the chemistry of the pigment.
:::

Notice how close this is to the pink snapdragon of Chapter 5. There, one gene with no dominance gave a heterozygote midway between two homozygotes, in a one to two to one of three shades. Here the same idea is spread over two genes. One gene would give three shades in one to two to one; two genes give five shades in one to four to six to four to one. Each gene is an incomplete-dominance gene, and the trait is their sum. The next section turns this into a rule you can use for any number of genes.

::: check chk:g1-15-why-additive
Explain in your own words what it means for an allele to be additive. How does an additive allele differ from the dominant alleles of Chapter 2, in the way it sets the phenotype of a heterozygote?
:::

::: check chk:g1-15-medium-f1
The first generation of Nilsson-Ehle's two-gene cross is all the same medium red, with no spread. Explain why the first generation is uniform, while the second generation spreads into five shades.
:::

::: check chk:g1-15-white-returns
About one grain in sixteen of the second generation is as white as the white grandparent, and those grains breed true for white. Explain why this result rules out blending inheritance.
:::
