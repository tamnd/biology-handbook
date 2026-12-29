---
title: Two clocks in one crystal
---

A traveller with one watch believes the watch. A traveller with two watches can find out that one of them is wrong. Zircon carries two watches, wound at the same moment and running at different speeds.

The second watch is uranium-235. It is rare: natural uranium has about 138 atoms of uranium-238 for each atom of uranium-235 [@condon2024]. It decays by a chain of its own to lead-207, and it is more than six times as fast, with a half-life of 704 million years. Both kinds of uranium enter the crystal together, and if lead leaks out, both daughters leak in the same proportion.

## When the two agree

Zircon 91500 has 1.8502 atoms of lead-207 for each atom of uranium-235 [@wiedenbeck1995]. The formula is the same, with the faster decay constant.

::: example ex:e4-01-second-clock (The second clock of zircon 91500)
The decay constant of uranium-235 is $9.8485 \times 10^{-10}$ for each year, and the ratio is 1.8502.
$$ \frac{\ln(1 + 1.8502)}{9.8485 \times 10^{-10}} = \frac{1.04739}{9.8485 \times 10^{-10}} \approx 1.0635 \times 10^{9} \text{ years.} $$
The first clock gave 1,062.4 million years, and the second gives 1,063.5.

*What does this rule out?* The two parents have different half-lives and different chains. If much lead had leaked, or if decay had been faster long ago, the two numbers would lie far apart.

*What is left?* The gap of 1.1 million years is larger than the errors of the counting. The decay constants have ranges too, and a trace of lead may be missing.
:::

::: definition def:e4-01-concordant-ages (Concordant ages) {lean="none: a rule of judgement about measured ranges, with no formal content"}
Two ages of one crystal from two different clocks are **concordant ages** when they agree within their ranges, the ranges of the decay constants included.
:::

## When they do not

Now let some lead leak out. Suppose that zircon 91500 had lost a tenth of its lead last week. Both ratios would fall by a tenth, to 0.16125 and 1.66518. The first clock would then give 964 million years, and the second 995. Both would be too young, and they would no longer agree. The slow clock suffers more. So a leak betrays itself. With a single clock you would have believed the 964.

The grain of the opening plate shows this in a real crystal. @fig:e4-01-two-clocks sets the two clocks against each other. On the sloping line both give the same age. The three spots of the core stand on the line. One spot of the rim does too, at 3,400 million years. The two others lie below it: they have lost lead.

::: figure fig:e4-01-two-clocks {fig=e4-01-two-clocks width=0.9 alt="A graph with the age from uranium-235 on the horizontal axis and the age from uranium-238 on the vertical axis, from 2,600 to 4,600 million years. A sloping line marks equal ages. Three filled dots, the core, lie on the line near 4,400. Of three hollow dots, the rim, one lies on the line near 3,400 and two lie below it, near 3,285 and 3,053, and near 3,155 and 2,798."}
Six spots of the zircon of the opening plate, three in the core and three in the rim. The ages from uranium-235 were worked out for this figure from the two ages of each spot in table 2 of [@valley2015]. The vertical bars show twice the error of the slow clock.
:::

Three things go wrong most often, and each has its remedy.

*Lead gets out.* Uranium damages its own crystal. Each decay shoves atoms out of their rows, and after a long time the damaged parts let lead pass. The remedy is rough. The grains are heated and bathed in strong acid, which eats the damaged parts, and the sound rest is dated [@condon2024].

*An old core sits in a young crystal.* A zircon can survive when rock melts, and new zircon then grows around it. If the whole grain is dissolved, the result is a mixture, an age at which nothing happened. The remedy is to look first, and to date core and rim apart with a thin beam.

*The grain is older than its bed.* A sandstone is made of grains from older rocks. A zircon in it tells when that crystal grew, not when the sand came to rest. The grain of the opening plate grew 4,374 million years ago and lies in a rock that settled about 3,000 million years ago [@valley2015]. The bed is younger than its youngest grain.

## The oldest crystal, questioned

In 2001 Simon Wilde and co-workers reported an age of 4,404 million years, with a range of 8 million, for a spot in another grain from the same hills [@wilde2001]. The claim met a serious doubt. A crystal that is four billion years old has been damaged for a long time. Suppose that lead had moved around inside it and gathered in one place. A beam that struck this place would find too much lead, and the age would be too old. The two clocks do not catch this fault well, because both leads gather together.

::: evidence ev:e4-01-atom-probe (Did the lead stay in its place?)
*Question.* Had lead moved so far in the zircon of the opening plate that a beam 20 thousandths of a millimetre wide could give a false age?

*Method.* John Valley and co-workers cut needles from the crystal, each about a thousand times thinner than a hair. An electric field pulled atoms from the tip, one after another, and a detector recorded the kind and the place of each. This is atom probe tomography [@valley2014; @valley2015].

*Control.* They compared the ratio of the two leads inside and outside the places where lead had gathered, and compared both with the ratio that the wide beam had found.

*Result.* Lead had moved. It sat in clusters about 10 millionths of a millimetre across, 10 to 40 millionths apart. The lead in the clusters came from the first billion years. The clusters formed about 3,400 million years ago, when the crystal was heated and the rim grew. But the lead had moved less than 50 millionths of a millimetre, and the spot of the beam is some 400 times as wide.

*Rules out.* It rules out that the old age of this spot came from lead that had gathered from far away. Over the width of the beam, the crystal had stayed closed.

*Open.* The test was made on a few needles from one crystal. Another grain of the Jack Hills shows clusters from more than one event [@taylor2023].
:::

That is how a date becomes strong: somebody names a way in which it could be wrong, and somebody builds a test that could show it.

What does the old grain tell? What is seen is a crystal, its bands and its atoms. What is inferred is that, 4,374 million years ago, some rock on the Earth had melted and was cooling, so that zircon could grow. The oldest crystal is not the oldest rock, and it is not the birth of the Earth.

::: check chk:e4-01-sand-grains
A sandstone has zircon grains with ages of 2,700, 1,800 and 1,100 million years. All are concordant. What can you say about the age of the sandstone?
:::
