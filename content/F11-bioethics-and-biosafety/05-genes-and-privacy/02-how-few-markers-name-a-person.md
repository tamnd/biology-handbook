---
title: How few markers name a person
---

In the DNA database of the state of Arizona, two people had the same profile at nine places of the genome. The database held 65,493 profiles, and the estimate for that profile was 1 in 754 million [@weir2007]. Had somebody made a mistake? Bruce Weir, a statistician, answered in 2007 that the finding was not unexpected.

## One marker, nine cells

A *marker* is a place in the genome where people differ, and where it is known which forms exist. Take the plainest case, two forms, $A$ and $B$, that are equally common. You got one from your mother and one from your father. So your [[genotype>]] is $AA$, $AB$ or $BB$, with the chances 1/4, 1/2 and 1/4, like two throws of a coin.

How large is the chance that a stranger agrees with you? Write your genotype down the side of a table and the genotype of the stranger along the top. You two are not related, so the chance of each cell is the product of its row and its column.

| | $AA$, 1/4 | $AB$, 1/2 | $BB$, 1/4 |
| --- | --- | --- | --- |
| $AA$, 1/4 | **1/16** | 1/8 | 1/16 |
| $AB$, 1/2 | 1/8 | **4/16** | 1/8 |
| $BB$, 1/4 | 1/16 | 1/8 | **1/16** |

You agree on the diagonal, in the cells with thick numbers, and they add up to 6/16, or 3/8.

So one marker says next to nothing. A second marker on another chromosome is a new throw of the coins ([[independent-assortment>]]). Of the 3/8 who agree at the first, again 3/8 agree at the second, and 9/64 are left.

::: definition def:random-match-probability (Random match probability) {lean="none: a term in words; the counting is in the proposition below"}
The **random match probability** of a set of markers is the chance that two people taken at random from a population, who are not relatives, have the same genotype at each of the markers.
:::

::: proposition prop:f11-05-match-over-markers (Agreement over many markers)
A population mates at random, and two people are taken from it who are not relatives. They agree at marker 1 with chance $m_1$, at marker 2 with chance $m_2$, and so on up to marker $k$, and the markers are independent of each other. Then the chance that the two agree at all $k$ markers is
$$ P_k = m_1 m_2 \cdots m_k. $$ {#eq:f11-05-product}
When each marker has two equally common forms, this is $P_k = (3/8)^k$.
:::

::: proof
The markers are independent, so the two people agree at markers 1 and 2 with chance $m_1 m_2$. Suppose that they agree at all of the first $k-1$ markers with chance $m_1 \cdots m_{k-1}$. Marker $k$ is independent of the others, so this chance is multiplied by $m_k$. Step by step this gives the product for each $k$.

Now let a marker have two forms with share 1/2 each. With random mating the genotypes have the shares 1/4, 1/2 and 1/4 ([[hardy-weinberg-principle>]]), and the genotype of one stranger says nothing about the other. So they are both $AA$ with chance 1/16, both $AB$ with chance 1/4 and both $BB$ with chance 1/16. No two of these can happen together, so the chances add up to 3/8. Each of the $k$ factors is 3/8, and the product is $(3/8)^k$.
:::

::: example ex:f11-05-thirty-markers (Thirty markers and everybody else)
At 30 markers of this kind two strangers agree with chance
$$ (3/8)^{30} = 1.66 \times 10^{-13}, $$
about 1 in 6 million million. Among 8 thousand million others, about as many as are alive, the count of strangers who agree with one person is on average
$$ 8 \times 10^{9} \times 1.66 \times 10^{-13} = 0.0013. $$
So thirty places, chosen well, name one person among all people (@fig:f11-05-how-many-markers). The genome has three thousand million places.
:::

::: figure fig:f11-05-how-many-markers {fig=f11-05-how-many-markers width=1 alt="A graph: the count of markers from 0 to 30 along the bottom, and upright the chance of agreeing at all of them, from 1 down to 10 to the minus 14. A steep line, two strangers, ends at 1.7 times 10 to the minus 13. A flatter line, full siblings, ends at 1.6 times 10 to the minus 7. The steep line crosses a dashed level line, 1 in 8 thousand million, between 23 and 24 markers."}
The chance of agreeing at all markers. Each line down is a factor of 100. Strangers cross "one among all people" between 23 and 24 markers, and siblings are far above it even at 30.
:::

::: simulation sim:f11-05-whois (How many markers point to one person?) {sim=whois}
The program `whois` makes invented people with genetic markers. Each marker has two forms that are equally common, and the markers are independent. Two unrelated people agree at one marker with the chance $3/8$, and at $k$ markers with the chance $(3/8)^k$. A crowd of 1,000,000 people makes almost 500,000 million pairs. With 10 markers one expects 27,496,806 pairs that agree, with 20 markers 1,512, and with 30 markers 0.0832. At 30 markers the chance for one pair is about $1.7 \times 10^{-13}$. Relatives change the answer. Two full siblings agree at one marker with the chance $19/32$, and at 30 markers with about $1.6 \times 10^{-7}$. This is about a million times as often as two unrelated people. The program also drew 200,000 pairs for each number of markers from 1 to 8. At 8 markers 74 unrelated pairs agreed, where one expects 78, and 3,056 pairs of siblings, where one expects 3,089.

*What it leaves out.* Real forms are not equally common, and markers that lie close together on a chromosome are handed on together. A real crowd holds many relatives, and a real reading has errors. The program compares only pairs that it has made itself. It cannot decide whether anyone may collect, keep or share the markers of a person.

*What to change.* In the folder `sims`, run `go run ./F11/whois -q 1/10`. One form of each marker is now rare. Before you look, say whether two people agree more often or less often. They agree at one marker in 0.689 of the cases, because most people have two copies of the common form. At 30 markers 6,886,208 pairs of the crowd are now expected to agree.
:::

## One person against a list, or everybody against everybody

Back to Arizona. The number 1 in 754 million is the chance for *one* pair. But the whole database was compared with itself, and 65,493 people form about 2,145 million pairs. Of these you expect between two and three to agree. Weir worked out that at least one appears with a chance of about 94 percent [@weir2007]. So one pair in a large database does not show that the estimate is false.

"Nobody else has your profile" and "no two people have the same profile" are two different sentences. At thirty markers the first is true on average, and more than five million of all pairs of people alive still agree.

## Brothers, sisters, and what the formula hides

The formula holds for strangers. Full siblings draw their forms from the same four of their parents, and they agree at one marker with chance 19/32, more than half (@exr:f11-05-siblings-by-hand). At eight markers the chance is about 1 in 65 for siblings, and 1 in 2,557 for strangers.

So a court should hear about four things before it hears a tiny number.

- *Relatives.* Could a brother have been there?
- *Groups.* A form that is rare in a country can be common in one valley.
- *Linked markers.* Places that lie close together on a chromosome are inherited together ([[linkage>]]), so the product must not count them twice.
- *Faults.* Two tubes can be exchanged. If this happens once in 10,000 tests, an invented number, then a false match has a chance of about 1 in 10,000, whatever the formula says.

The small number answers "how likely is it that a stranger agrees by chance?" It does not answer "how likely is a mistake?", and still less "how likely is it that this person did it?"

::: lab lab:f11-05-cards-of-markers (Ten cards and a coin) {kind=home kit=kitchen hazard=0 minutes=40 days=1 replicates=10 people=none control="the count that the formula gives for each number of markers"}
*Question.* After how many markers do no two of ten cards agree?

*Your prediction.* Write it down first.

::: safety
All people in this lab are invented. Do not use a real test result, your own or that of anybody else.
:::

*You need.* Ten paper cards, a pen, two coins.

*Steps.*

1. Number the cards from 1 to 10. Write the numbers 1 to 8 down the side of each, for eight markers.
2. For each marker of each card, throw both coins. Two heads is $AA$, one head and one tail is $AB$, two tails is $BB$.
3. Lay the cards in a row and cover all lines but the first. Count the pairs of cards that agree. Ten cards form 45 pairs.
4. Uncover the second line, and count the pairs that agree at both. Go on to the eighth line.

| Markers uncovered | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Pairs that agree, expected | 45 | 16.9 | 6.3 | 2.4 | 0.9 | 0.3 | 0.1 |
| Pairs that agree, your cards | 45 | | | | | | |

*Analysis.* After which marker did card 1 stand by itself, and after which one did all ten? Why is the second number not smaller?

*What it can and cannot show.* Ten cards are few, so your counts will differ from the row above. The lab has no relatives, no linked markers and no faults of a laboratory in it.

:::

::: check chk:f11-05-pairs-not-people
Why does a list of 65,493 people hold thousands of millions of chances for a match, and not 65,493?
:::
