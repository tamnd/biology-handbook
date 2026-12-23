---
title: How to use a benchmark
---

A benchmark earns its keep in two ways. First, it catches a wrong claim. You meet a number, set it beside the benchmark you hold, and if the two are many factors apart, one of them is wrong. Second, it starts an estimate. You chain a few benchmarks together and reach a rough answer for something no one has told you. This section does each in turn, and answers the two questions you predicted.

Start with the first predicted question. A headline says the body holds "ten times as many bacterial cells as human cells." You hold two benchmarks: about \qty{3e13}{} human cells and about \qty{3.8e13}{} bacteria in a reference body [@sender2016]. The two counts are about equal, near one to one. So the ratio in the headline is about ten times too large. The old ten-to-one story, repeated for decades, was never measured with care; the careful count put it right (@sec:the-number-in-the-news). A reader who held the two benchmarks caught the error in a moment.

Now the second predicted question, and the clearest catch of all. A claim is "a bacterium makes a million protein molecules each second." Hold it against two benchmarks: an *E. coli* has about three million proteins, and it doubles in about twenty minutes. To double, it must build about three million proteins in twenty minutes, so its true rate is far below a million a second.

::: example ex:f1-04-protein-rate (Can a bacterium make a million proteins a second?)
An *E. coli* holds about \qty{3e6}{} proteins and doubles in about \qty{20}{min}, which is \qty{1200}{s} [@milo2015]. To double its proteins in that time, it builds them at a rate of about
$$ k_\mathrm{p} = \frac{\qty{3e6}{}}{\qty{1200}{s}} = \qty{2500}{1/s}. $$
So a growing *E. coli* makes about two to three thousand proteins a second, not a million. The claim is too large by a factor of
$$ \frac{\qty{1e6}{1/s}}{\qty{2500}{1/s}} = 400. $$
A benchmark you hold in the head, set against the claim, shows in one line that the claim is wrong by more than two orders of magnitude.
:::

@fig:f1-04-sanity-check draws the catch. On an axis of powers of ten, the true rate and the claimed rate sit more than two rungs apart. That gap is the whole point. A benchmark does not need to be exact to catch a claim, because a wrong claim is usually wrong by orders of magnitude, not by a careful percent. A benchmark good to a factor of two is enough to catch an error of a factor of four hundred.

::: figure fig:f1-04-sanity-check {fig=f1-04-sanity-check width=0.85 alt="A horizontal axis of proteins made each second, marked in powers of ten from one hundred to ten million. A dot at about two thousand five hundred is labelled the true rate, worked out from the benchmarks: three million proteins built in twenty minutes. A dot at one million is labelled the claim. A bracket between the two dots spans about two and a half powers of ten and is labelled a factor of four hundred. The claim sits far to the right of the true rate, so the benchmark catches it at once."}
A wrong claim caught with two benchmarks. The true rate, from three million proteins built in twenty minutes, sits near \qty{2500}{1/s}. The claim of \qty{1e6}{1/s} sits more than two rungs higher. The gap is the error.
:::

The second use is to build an estimate. Here benchmarks are not a test but a starting stock. You name the factors you need, reach into the set for each, and multiply. This is the back-of-the-envelope reckoning of [[fermi-estimate>]], and when a factor is unsure you guess it with a low and a high limit and take their [[geometric-mean>]], as the next chapter sets out. The estimate below uses four benchmarks at once to work out something that is hard to measure directly: how many ribosomes a fast-growing bacterium needs.

::: estimate est:f1-04-ribosome-count (How many ribosomes does a growing *E. coli* need?)
A fast-growing *E. coli* must build all its proteins in one doubling time. Name the factors, and take each from the set of benchmarks. The cell holds about $N_\mathrm{p} = \qty{3e6}{}$ proteins [@milo2013]. A mean protein is about $N_\mathrm{aa} = \qty{300}{aa}$ long [@milo2015]. A ribosome builds at about $k_\mathrm{r} = \qty{20}{aa/s}$ [@milo2015]. The doubling time is about $t = \qty{1200}{s}$ [@schaechter1958]. In one doubling the ribosomes must build $N_\mathrm{p}$ proteins, each needing $N_\mathrm{aa} / k_\mathrm{r}$ seconds of ribosome time, so the number of ribosomes is about
$$ N_\mathrm{r} = \frac{N_\mathrm{p} \, N_\mathrm{aa}}{k_\mathrm{r} \, t} = \frac{\qty{3e6}{} \times \qty{300}{aa}}{\qty{20}{aa/s} \times \qty{1200}{s}} \approx \qty{4e4}{}. $$
So a fast-growing *E. coli* needs on the order of forty thousand ribosomes. Measured counts run from about \qty{1e4}{} in slow growth to about \qty{7e4}{} in fast growth [@milo2015], so the estimate from four benchmarks lands inside the real range. The answer is good to about a factor of two, which is all a benchmark estimate promises.
:::

This is the pattern of the whole volume. Hold a few trusted numbers; reach for them to check a claim, or chain them to reach an answer. Now check a benchmark with your own hands.

::: lab lab:f1-04-count-cells (Count the cells in an apple with a kitchen scale) {kind=home kit=kitchen adult=true hazard=1 minutes=30 replicates=3 people=none}
Weigh a whole apple on a kitchen scale, in grams. Take the apple as mostly water, so its density is about \qty{1}{g/mL}, and work out its volume in cubic centimetres. A plant storage cell is larger than one of your cells. Take it as a cube about \qty{20}{\micro m} on a side, so its volume is about \qty{8000}{\micro m^3}, a benchmark in the spirit of @sec:the-twenty-to-know. Cut the apple to look at the flesh, and see that it is built of many tiny grains. Work out the number of cells as the volume of the apple divided by the volume of one cell. You should reach a number near \qty{1e13}{}, close to the count of human cells in a whole body. Repeat with two more fruits, write all three counts, and say how many orders of magnitude they span. Say which benchmarks you used, and whether your answer sits within a factor of ten of the body-cell count in @sec:the-twenty-to-know.

::: safety
An adult cuts the apple with any knife. Do not eat the apple after you have handled it for the activity. Wash your hands and the board after.
:::
:::

::: check chk:f1-04-catch-claim
A website says one human cell holds "a trillion protein molecules." Which benchmark do you set beside it, and by about what factor is the claim wrong?
:::

::: check chk:f1-04-start-estimate
You want to estimate how many water molecules are in one *E. coli*. Which two benchmarks from @sec:the-twenty-to-know would you reach for first, and why?
:::

::: check chk:f1-04-factor-two
The ribosome estimate is good only to about a factor of two, yet it still catches a claim that is wrong by a factor of four hundred. Why is a rough benchmark enough to catch a large error?
:::
