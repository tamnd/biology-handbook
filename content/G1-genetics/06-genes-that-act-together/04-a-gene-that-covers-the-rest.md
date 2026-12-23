---
title: A gene that covers the rest
---

The fruit of summer squash comes in white, yellow and green. Two genes set the colour, and again they act in one pathway, but this time the masking gene does its work through its dominant allele, not its recessive one. Call the colour gene $Y$: a plant that is $Y\_$ makes yellow pigment and a plant that is $yy$ makes green. Call the second gene $W$. A plant with at least one $W$ makes a blocker that stops any pigment from being laid down, so the fruit is white whatever the $Y$ gene would have made. Only a $ww$ plant lets the colour through [@griffiths2020].

Read that as a pathway, as in the left of @fig:g1-06-dominant-epistasis. Gene $W$ sits above the colour step. In its dominant form it makes a blocker, and the blocker switches the colour step off. So a $W\_$ plant lays down no pigment and the fruit is white, whether the $Y$ gene is $YY$, $Yy$ or $yy$. Only when the plant is $ww$, with no blocker, does the colour step run; then gene $Y$ sets the shade, yellow for $Y\_$ and green for $yy$. So the dominant genotype $W\_$ hides gene $Y$. One dominant allele of $W$ is enough to do it, and that is the mark of this case.

::: definition def:dominant-epistasis (Dominant epistasis)
**Dominant epistasis** is epistasis in which the dominant allele of one gene hides the effect of a second gene. One dominant allele of the masking gene is enough; only the homozygous recessive genotype lets the second gene show. In summer squash, $W\_$ is epistatic to gene $Y$: a $W\_$ plant is white whatever its $Y$ alleles. A cross of two double heterozygotes gives the ratio twelve to three to one.
:::

Work the cross in @fig:g1-06-dominant-epistasis. Both parents are $WwYy$, white plants that each carry a hidden $w$ and a hidden $y$. The sixteen boxes sort into the usual groups. The nine $W\_Y\_$ and the three $W\_yy$ all carry a $W$, so all twelve make the blocker and all twelve are white. That is nine plus three, twelve white. The three $wwY\_$ plants have no blocker and make yellow: three yellow. The one $wwyy$ plant has no blocker and is $yy$, so it is green: one green. The four groups of the dihybrid cross fuse into three classes: twelve white to three yellow to one green.

::: figure fig:g1-06-dominant-epistasis {fig=g1-06-dominant-epistasis width=1 alt="On the left, a pathway: gene W in its dominant form makes a blocker that switches the colour step off; below it the colour step, run when the plant is w w, with gene Y setting yellow or green. A note says any W makes the fruit white. On the right, a four by four Punnett square for W w Y y crossed with W w Y y, the sixteen cells labelled with their genotypes. The nine cells with W and Y and the three cells that are W with y y are all filled white and marked white, twelve in all; the three cells that are w w with Y are filled yellow and marked yellow; the one w w y y cell is filled green and marked green. Below, the counts read twelve white to three yellow to one green."}
Left: the squash colour pathway. A dominant $W$ makes a blocker that switches the colour step off; only a $ww$ plant runs the step, and gene $Y$ then sets yellow or green. Right: the cross $WwYy \times WwYy$. All twelve plants that carry a $W$ are white, so the nine $W\_Y\_$ and the three $W\_yy$ join into one class. Nine to three to three to one becomes twelve to three to one.
:::

::: example ex:g1-06-squash-count (Expected counts for twelve to three to one)
Suppose a grower raises $N = 640$ plants from $WwYy \times WwYy$ crosses. The white class takes $12/16$, the yellow class $3/16$ and the green class $1/16$. So
$$ 640 \times \tfrac{12}{16} = 480 \quad\text{white}, $$
$$ 640 \times \tfrac{3}{16} = 120 \quad\text{yellow}, $$
$$ 640 \times \tfrac{1}{16} = 40 \quad\text{green}. $$
The three add to $480 + 120 + 40 = 640$. The white class is large because a dominant allele of the masking gene, present in twelve plants of sixteen, is enough to hide the colour.
:::

The mark of dominant epistasis is a large masked class of twelve sixteenths, built from the nine $W\_Y\_$ joined to the three $W\_yy$. Compare it with recessive epistasis of @sec:a-colour-that-hides-a-colour, where the masked class was only four sixteenths. The size of the masked class tells you which kind of epistasis you have. A ratio of twelve to three to one points to a dominant allele that switches a pathway off; a ratio of nine to three to four points to a recessive genotype that does the same. The masking gene is the same idea in both; what differs is how many alleles it takes to mask.

::: check chk:g1-06-squash-white
A summer squash plant is $Wwyy$. Is its fruit white, yellow or green? Which gene is hiding which, and how many $W$ alleles does it take?
:::

::: check chk:g1-06-twelve-three-one-genotypes
Split the twelve to three to one ratio back into sixteenths. Which genotypes make up the twelve-sixteenths white class, and which make up the one-sixteenth green class?
:::

::: check chk:g1-06-dominant-vs-recessive
Both a twelve to three to one ratio and a nine to three to four ratio come from a masking gene. From the size of the masked class, how can you tell which ratio has a dominant masking allele and which has a recessive one?
:::
