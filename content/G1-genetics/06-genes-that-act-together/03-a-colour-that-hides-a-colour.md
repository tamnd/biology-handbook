---
title: A colour that hides a colour
---

Labrador retrievers come in three coat colours: black, chocolate brown and yellow. Two genes set the colour, and they act in a short pathway, so this is a clean case of epistasis. The first gene, call it $B$, decides the shade of the dark pigment: $B\_$ dogs make black pigment and $bb$ dogs make brown. The second gene, call it $E$, decides whether that dark pigment is laid down in the coat at all. A dog with at least one $E$ lays the dark pigment down; a dog that is $ee$ cannot, so its coat shows only the pale yellow pigment underneath, whatever the $B$ gene would have made [@griffiths2020].

Read that as a pathway, as in the left of @fig:g1-06-recessive-epistasis. Gene $E$ runs an early step: it switches the dark-pigment pathway on. Gene $B$ runs a later step: it sets the shade of the dark pigment to black or brown. If the early switch is off, because the dog is $ee$, the later step never runs, and the shade set by gene $B$ cannot show. The dog is yellow whether it is $BB$, $Bb$ or $bb$. So $ee$ hides gene $B$. The recessive genotype of one gene masks the other, and that has a name.

::: definition def:recessive-epistasis (Recessive epistasis)
**Recessive epistasis** is epistasis in which the recessive genotype of one gene, present as two recessive alleles, hides the effect of a second gene. The masking gene must be homozygous recessive to hide the other; one dominant allele is enough to let the second gene show. In the Labrador, $ee$ is epistatic to gene $B$: an $ee$ dog is yellow whatever its $B$ alleles. A cross of two double heterozygotes gives the ratio nine to three to four.
:::

Work the cross in @fig:g1-06-recessive-epistasis. Both parents are $BbEe$, black dogs that each carry a hidden brown allele and a hidden yellow one. The sixteen boxes sort into the usual groups. The nine $B\_E\_$ dogs make dark pigment and lay it down, and it is black: nine black. The three $bbE\_$ dogs lay dark pigment down, but it is brown: three chocolate. That leaves the three $B\_ee$ and the one $bbee$. All four of these are $ee$, so none of them lays any dark pigment down, and all four are yellow. Three plus one is four. The four groups of the dihybrid cross fuse into three classes: nine black to three chocolate to four yellow.

::: figure fig:g1-06-recessive-epistasis {fig=g1-06-recessive-epistasis width=1 alt="On the left, a two-step pathway: gene E switches the dark-pigment step on, then gene B sets the shade to black or brown; a note says if e e, the switch is off and the coat is yellow. On the right, a four by four Punnett square for B b E e crossed with B b E e, the sixteen cells labelled with their genotypes. Nine cells with B and E are filled black and marked black; three cells that are b b with E are filled brown and marked chocolate; the four cells that are e e are filled pale yellow and marked yellow. Below, the counts read nine black to three chocolate to four yellow."}
Left: the coat-colour pathway. Gene $E$ switches the dark pigment on, and gene $B$ sets its shade. Right: the cross $BbEe \times BbEe$. The nine $B\_E\_$ dogs are black and the three $bbE\_$ are chocolate, but all four $ee$ dogs are yellow, because the switch is off. The one $bbee$ dog joins the three $B\_ee$ dogs in the yellow class, so nine to three to three to one becomes nine to three to four.
:::

::: example ex:g1-06-labrador-count (Expected counts for nine to three to four)
Suppose a kennel raises $N = 640$ puppies from $BbEe \times BbEe$ crosses. The black class takes $9/16$, the chocolate class $3/16$ and the yellow class $4/16$. So
$$ 640 \times \tfrac{9}{16} = 360 \quad\text{black}, $$
$$ 640 \times \tfrac{3}{16} = 120 \quad\text{chocolate}, $$
$$ 640 \times \tfrac{4}{16} = 160 \quad\text{yellow}. $$
The three add to $360 + 120 + 160 = 640$. The yellow class is the largest single-colour group after black, because it gathers two groups of the dihybrid cross into one.
:::

The mark of recessive epistasis is that one class of the dihybrid cross swallows another. The yellow class, four sixteenths, is the three $B\_ee$ plus the one $bbee$: a group of three joined to the lone double recessive. Whenever a ratio reads nine to three to four, look for a gene whose recessive genotype switches a pathway off, so that the one double recessive is hidden among a larger group. That is the reverse reading, from ratio to pathway, and @sec:one-gene-one-enzyme makes a drill of it.

::: check chk:g1-06-why-yellow
Why is a $bbee$ Labrador yellow and not brown, even though it carries two $b$ alleles for brown pigment? Which gene is hiding which?
:::

::: check chk:g1-06-recessive-which-homo
In recessive epistasis, how many recessive alleles must the masking gene have before it hides the other gene? What colour is a $Bbee$ dog, and what colour is a $BbEe$ dog?
:::

::: check chk:g1-06-nine-three-four-genotypes
Split the nine to three to four ratio back into sixteenths. Which genotypes make up the four-sixteenths yellow class?
:::
