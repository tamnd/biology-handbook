---
title: When helping spreads
---

Go back to the two males on the hill. The helper gives up 0.9 young of his own. His brother gets 6.1 young more. If you ask who has more young, the helper loses, and that seemed to be the end of the matter. Now ask another question. Which allele has more *copies* in the next generation: one that makes a male help his brother, or one that makes him display by himself?

## The sum in words

Each young of the helper carries a copy of the allele with the chance one half. Each young of the brother does too, but only if the brother has the allele. That is where relatedness comes in. The brother has it with the chance 0.42. So a young of the brother counts 0.42 as much as one of the helper's own.

- What the allele loses: 0.9 young of the helper.
- What it gains: 6.1 young of the brother, each counted at 0.42, which makes $0.42 \times 6.1 = 2.6$.

The gain is larger than the loss by about 1.7 young. An allele for helping leaves more copies than an allele for displaying by himself, although the helper has no young. Nothing in this sum is a wish. No turkey calculates. Males who joined a brother left more copies of their alleles, through him, and that is the whole event.

::: principle prin:e1-11-hamilton (Help to a relative spreads when the relatives gain enough) {scope="acts whose effects on young add up; costs and benefits counted in lifetime young; selection weak enough that relatedness stays the same" evidence=ev:e1-11-turkey-test}
An act that costs the one who acts $c$ young, and gives $b$ more young to another individual with the relatedness $r$, spreads by selection when
$$ rb > c. $$
:::

Read the letters aloud: benefit, weighted by relatedness, above cost. W. D. Hamilton published this in 1964, and the statement is called [[hamiltons-rule>|Hamilton's rule]] [@hamilton1964]. The spread of help through relatives is called [[kin-selection>]]. Volume E8 derives the rule with full care, and Volume N9 uses it on behaviour. Here a count of copies is enough to see where it comes from.

::: proposition prop:e1-11-copies (Counting the copies of a helping allele) {lean="none: a sum of expected copies with the assumptions in words; the general form is in Volume E8"}
An allele is rare, and it makes its carrier do one act. The act takes $c$ young from the carrier and gives $b$ young to a partner, who carries the allele with the chance $r$. Each carrier has one copy. Then the act changes the expected number of copies in the next generation by $\frac{1}{2}(rb - c)$.
:::

::: proof
A carrier with one copy passes it to a young with the chance one half. So $c$ lost young mean $c/2$ lost copies. The partner carries the allele with the chance $r$, and then each of the $b$ extra young gets it with the chance one half. That makes $rb/2$ copies on average. The difference is $rb/2 - c/2$. It is above 0 when $rb$ is larger than $c$.
:::

## The rule as a line you can draw

Divide both sides by $b$. The rule then says $r > c/b$. The right side is the price for each young gained. For the turkeys it is $0.9/6.1 = 0.15$. So the helping would spread even among males who are related by 0.2, and it could not spread among strangers. @fig:e1-11-turkey-rule shows the counts and the line.

::: figure fig:e1-11-turkey-rule {fig=e1-11-turkey-rule width=1 alt="Two panels. Panel a: a bar chart of the mean number of young for each male: dominant male 7.0, single male 0.9, helper 0. Panel b: a square graph with the cost divided by the benefit from 0 to 1 on the horizontal axis and relatedness from 0 to 1 on the vertical axis. A diagonal line runs from corner to corner. The area above it is shaded and marked helping spreads; the area below is marked helping is lost. A dot for the turkeys stands at 0.15 and 0.42, above the line."}
The rule and the turkeys. (a) Young for each male by role. (b) Each act of help is one point. Above the line $rb$ is larger than $c$, and helping spreads. The dot is the turkey team, from the numbers of Krakauer [@krakauer2005].
:::

| Partner | $r$ | Helping spreads when $b$ is more than |
| --- | --- | --- |
| full sibling | $1/2$ | 2 times $c$ |
| half sibling, niece, grandchild | $1/4$ | 4 times $c$ |
| first cousin | $1/8$ | 8 times $c$ |
| stranger | 0 | no benefit is enough |

The last line explains the squirrels. A call in a circle of sisters and daughters saves copies of the alleles of the caller. A call by a young male among strangers saves none. So the rule expects the pattern of @fig:e1-11-who-calls: females call, and males are mostly silent. It also expects more. A female with a living mother or sister but no daughters should still call. She does: such females gave the call at 13 times, where 8 were expected if all squirrels called equally often [@sherman1977].

## How we know

It is easy to tell a story in which the rule comes out right. A test must measure $r$, $b$ and $c$ apart from each other, and it must be able to fail.

::: evidence ev:e1-11-turkey-test (Can the turkeys break the rule?)
*Question.* Is $rb$ larger than $c$ for a male turkey that helps?

*Method.* Krakauer measured the relatedness from DNA, and the young of each male from tests of fathers. He took the difference between dominant and single males as $b$, and the young of a single male as $c$ [@krakauer2005].

*Control.* The males who display by themselves show what a male gets without a team, in the same years and on the same hills.

*Result.* $rb - c = 0.42 \times 6.1 - 0.9 = +1.7$. When only the males with at least one young are counted, the result is smaller and still positive, 1.5.

*Rules out.* It rules out that a male helps because he does better himself by it, since helpers had no young. It also rules out that relatedness is too low for the gain to matter.

*Open.* Single males may be weaker males. Then a helper would have got less than 0.9 by himself, or a strong male more, and the numbers for $b$ and $c$ would change. Krakauer discussed this and found it unlikely to turn the sign. The sample is small.
:::

One species is one case. Andrew Bourke collected the studies that had put numbers on both sides of the rule for a social act in nature. He found 12. In 10 of them the act was altruism. The rule held in 5 of these, and in 3 more it held under some of the conditions [@bourke2014]. So the rule does well, and it has not been tested often. Counting lifetime young is slow work.

## What the rule does not say

- It does not say that animals know their relatives. The squirrels need no list of kin. In a species whose daughters settle near their mothers, "call when neighbours are near" already helps mostly kin.
- It does not say that relatives always help. When $b$ is small, a brother is a rival like any other.
- It does not say that help is for the good of the family. Alleles spread or do not spread, and the family has no vote.
- It does not say how people ought to treat their cousins. @sec:cooperation-wrong-ideas says why.

::: check chk:e1-11-cousin-help
An act costs 1 young and gives 6 young to a first cousin. Does it spread? Does it spread when the partner is a half sister?
:::

::: check chk:e1-11-what-is-c
A bird helps at the nest of its parents for one year. The parents raise 2 more young in that year. By itself the bird would have raised 1.5 young. Its parents' young are its full siblings. What does the rule say? What would change if half of all birds found no free place for a nest of their own?
:::
