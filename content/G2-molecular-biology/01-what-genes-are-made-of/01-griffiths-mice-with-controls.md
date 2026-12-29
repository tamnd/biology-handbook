---
title: Mice, dead cells and controls
---

Two kinds of colony grow on a plate. The first kind is smooth and shines like a drop of water. The second is small, dull and rough at the edge. Both are pneumococcus, *Streptococcus pneumoniae*, a bacterium that can cause pneumonia. The smooth cells wear a slimy coat of sugar chains, the *capsule*, and the rough cells have none. We write S for smooth and R for rough.

The coat matters to a mouse. White blood cells catch and eat the naked R cells. An S cell slips away in its coat, multiplies and kills. The coat is also inherited: S cells give S colonies, and R cells give R colonies.

There is one more fact, and the whole experiment hangs on it. S cells come in *types*, called I, II, III and so on. Each type has a coat of its own chemistry, and a serum can tell them apart. An R cell that comes from a type II strain has lost its coat. Now and then such a cell gets the coat back, and then it is a coat of type II, the one that its ancestors wore.

## Four questions to four groups of mice

Fred Griffith worked for the Ministry of Health in London and studied why patients carry different types. In a long paper of 1928 there are tables in which each mouse has its number and its fate [@griffith1928]. @fig:g2-01-four-groups shows the ones we need.

::: figure fig:g2-01-four-groups {fig=g2-01-four-groups width=1 alt="Four rows. Each row shows what a group of mice received, a mouse, and what was found. Row 1: living smooth cells of type III; the mouse dies; type III is found. Row 2: heat-killed smooth cells of type III; seven of seven mice well; no smooth colonies, apart from one odd colony on one plate. Row 3: living rough cells that come from type II; mice well; no smooth colonies. Row 4: heat-killed type III together with living rough cells from type II; five of eight mice have living smooth cells of type III, and three of these five died of blood infection."}
What went in, and what came out. Smooth cells have a coat, rough cells have none, and dead cells are drawn with a broken line. The counts in rows 2 and 4 are those of Table XII in the paper of 1928.
:::

Read the rows as questions. Row 1 asks whether these S cells are dangerous. They are. Row 2 asks whether the heat killed all of them. Row 3 asks whether the R cells are harmless by themselves. Rows 2 and 3 are the controls. Without them, row 4 would tell you nothing.

Row 4 is the surprise. Dead S cells of type III and living R cells went in together. Living S cells of type III came out.

::: evidence ev:g2-01-four-groups (Dead cells change living ones)
*Question.* Can living R cells take on the coat of dead S cells of another type?

*Method.* Eight mice received heated type III cells together with living R cells from a type II strain. Later Griffith looked for S colonies and tested their type with serum.

*Control.* Seven mice received the heated type III cells with nothing else. Other mice received the living R cells with nothing else.

*Result.* In five of the eight mice there were living S cells of type III, and three of the five died of blood infection. The seven mice with heated cells stayed alive until they were killed for the test on day 7. The mice with R cells stayed well [@griffith1928].

*Rules out.* That heat-killed cells by themselves do it, and that R cells by themselves do it.

*Open.* What passes from the dead cells to the living ones.
:::

We read these numbers in a text that a machine made from the scanned pages, and we checked them against the words of Griffith around the tables.

## Three explanations, and what each one predicts

Think like a doubter. How else could living type III cells get into those mice?

*Some heated cells were still alive.* Then the mice of row 2 should also show S cells. Six of the seven plates stayed empty. On the seventh grew one single pneumococcus colony, and Griffith thought that it had fallen onto the plate during the work. A careful author prints such a colony, and a careful reader remembers it.

*The R cells went back to their old coat.* That does happen. But then the coat would be of type II, for these R cells came from type II. What Griffith found was type III. This is why the types matter so much, and why a story of "smooth and rough" without the types has lost its best control.

*The dead cells changed the living ones.* Then the new coat should be of the type of the dead cells, and it should be inherited. Both were seen. And when the types were swapped, so was the result: dead type I cells with the same R cells gave living type I cells.

Griffith also tried heated R cells in place of heated S cells. They never changed a type. So it is not dead bacteria as such that do it. Something in the S cells is needed, and it survives a heat that kills the cell.

::: example ex:g2-01-five-of-eight (Could five of eight be chance?)
Five of 8 mice with the mixture had living S cells, and 0 of 7 with heated cells, if we trust that the odd colony was a stray. Suppose that the mixture made no difference. Then the five mice with S cells fell among the 15 by chance. How often would all five lie in the group of 8?

There are 3,003 ways to choose 5 mice from 15. There are 56 ways to choose 5 from the 8. So the chance is
$$ \frac{56}{3003} = 0.019. $$
That is about 1 in 54.

*Now count the odd colony as real.* Then 6 of 15 mice had S cells, and the chance of 5 or more in the group of 8 rises to
$$ \frac{28 + 7 \times 56}{5005} = 0.084, $$
which is 1 in 12. One colony on one plate has made a strong table weak.

*What saves the experiment* is the type, and the many other mice. Pure chance does not turn type II into type III, and Griffith saw the change again with type I.
:::

## What was changed, and what it was not

::: definition def:g2-01-transformation (Transformation) {lean="none: a term of biology"}
In bacteria, *transformation* is a change of an inherited trait that happens when a living cell takes up material from outside that came from another cell.
:::

Volume B3 treats [[bacterial-transformation>]] as something that bacteria do in nature. Here we use it as a test. A substance that transforms cells carries a trait from one cell to another, and that is what we expect of a gene.

::: pitfall pit:g2-01-griffith-and-dna (Griffith did not look for a substance)
DNA plays no part in the argument of 1928. Griffith's own guess was a kind of feeding: the R cell uses the coat material of the dead cells as food, and builds a similar coat from it. The experiment shows *that* something passes. It cannot show *what*.
:::

The mouse was only a tool in all this. It killed the R cells that stayed naked, and so the few changed cells could take over. In 1931 Martin Dawson and Richard Sia did without the mouse and got the change in a glass tube [@dawson1931]. A year later Lionel Alloway broke S cells open and filtered the juice, so that no cell was left in it, dead or alive. The juice was enough [@alloway1932]. From then on the question had a new form, and a chemist could work on it: which substance in the juice does it?

::: check chk:g2-01-why-types
A friend tells the story like this: "Dead smooth cells and living rough cells were mixed, and living smooth cells came out." Which other explanation does this story leave open? What has to be added?
:::

::: check chk:g2-01-missing-group
Another laboratory repeats row 4 and leaves out row 2 to save mice. Five of eight mice have S cells of type III. What can a doubter say now?
:::
