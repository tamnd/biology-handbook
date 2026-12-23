---
title: Wrong ideas to watch for
---

Each idea below is common, and each has a grain of sense in it. Say first what is wrong, and then read on.

::: misconception mis:f1-04-more-digits (A benchmark should be as precise as possible)
The opposite is true. A benchmark trades false precision for a value you can hold in the head and trust across a range. "A bacterium is about a micrometre" is a good benchmark; "\qty{1.372}{\micro m}" is not, because the cell has no single size. A benchmark keeps only the figures that stay true across its honest range, which is usually one or two. Extra digits do not make it more useful; they make it wrong more often and harder to remember. @sec:a-handful-of-numbers sets out why an order-of-magnitude anchor beats a false point.
:::

::: misconception mis:f1-04-bare-number (The organism and the condition are extra detail you can drop)
They are the number, not a trimming. "\qty{20}{nm}" on its own could be a ribosome, a membrane, or a virus spike. "\qty{20}{min}" could be a bacterium doubling or a signal fading. Strip the organism and the condition, and the value is right only by luck, for the one case it came from. A benchmark is a value, an organism, a condition and a source together. @sec:every-number-has-a-condition shows the same cell giving two sizes in two conditions.
:::

::: misconception mis:f1-04-memorise-hundreds (To be good at this you must memorise hundreds of numbers)
Twenty well-chosen numbers reach most of the rest. The numbers of biology are joined by multiplication, so a number you do not hold can be built from ones you do. You reach cells in a body from body volume and cell volume, and proteins in a body from proteins in a cell and cells in a body. A short set that you truly carry beats a long list you half remember. @sec:rules-of-thumb-across-scales shows how the twenty multiply up the ladder.
:::

::: misconception mis:f1-04-ten-to-one (The body holds ten bacteria for every human cell)
This was repeated for decades, and it is wrong. The careful count puts the two numbers at about one to one, near \qty{3e13}{} human cells and \qty{3.8e13}{} bacteria, almost all in the gut [@sender2016]. The old ratio came from a loose guess that no one had checked against a measurement. A benchmark you hold, set against the claim, catches it at once. @sec:how-to-use-a-benchmark works the catch.
:::

::: misconception mis:f1-04-any-website (Any number off a website is a benchmark)
A number with no source and no condition is not a benchmark, however exact it looks. A benchmark is traceable to a primary measurement or to a trusted compilation such as *Cell Biology by the Numbers* [@milo2015], and it carries the organism and the condition it was measured in. Cite the paper or the compilation, not a bare database entry copied without its context. @sec:every-number-has-a-condition explains why the source carries the condition with it.
:::

::: misconception mis:f1-04-too-rough (A rough benchmark is too crude to catch anything)
A benchmark good only to a factor of two still catches an error of a factor of four hundred, because wrong claims are usually wrong by orders of magnitude, not by a careful percent. You do not need a precise number to see that a claim sits three rungs too high on the ladder. The roughness that makes a benchmark easy to carry does not stop it doing its work. @sec:how-to-use-a-benchmark shows a factor-of-two anchor catching a hundredfold error.
:::
