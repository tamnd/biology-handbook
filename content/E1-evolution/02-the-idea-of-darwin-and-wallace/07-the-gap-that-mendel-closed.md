---
title: The gap that Mendel closed
---

Darwin crossed white fantail pigeons with black barbs. The young were neither white nor black, but mottled brown and black. He crossed these birds with each other, and one grandchild came out blue, with the white rump and the two black bars on the wing that the wild rock pigeon has [@darwin1859]. No grandparent was blue. Where had the blue been in between?

Darwin saw the blue bird, and he could not say. He knew *that* young resemble their parents, and his argument needs no more than that to begin. The first chapter of the *Origin* says openly that the laws of inheritance are unknown [@darwin1859]. But most people of his time had a silent answer: the young are a mixture of the parents, as pink paint is a mixture of red and white. Volume G1 calls this [[blending-inheritance]]. And if it were true, natural selection would soon have nothing to work on.

## How blending eats the differences

Take a trait that you can measure, such as the length of a leaf. Suppose that each young plant is exactly the mean of its two parents, and that parents meet at random. A long parent will mostly meet a parent that is less long, and a short one a parent that is less short. So the young lie closer to the middle than their parents did. After each generation the whole population stands closer together.

How fast? Volume F4 measures the spread of a population by its variance, the mean of the squared distances from the mean. In words: under blending, the variance of the young is half the variance of the parents.

::: proposition prop:e1-02-blending-halves (Blending halves the variance) {lean="none: the proof is one line of arithmetic with the variance of a sum, shown in full in the text"}
Let each member of a generation be the mean of two parents that are drawn at random and apart from each other from the generation before. If that generation has the variance $V_0$, then after $n$ generations the variance is
$$ V_n = \frac{V_0}{2^n}. $$
:::

::: proof
Write $X$ and $Y$ for the values of the two parents. Both have the variance $V_0$, and they are independent, so the variance of $X+Y$ is $2V_0$. The young have the value $\frac{X+Y}{2}$. Half the size means a quarter of the variance, so $V_1 = \frac{2V_0}{4} = \frac{V_0}{2}$. The same step again gives $\frac{V_0}{4}$, and so on.
:::

::: example ex:e1-02-ten-generations (Ten generations of blending)
Let the leaves of a population have a variance of \qty{16}{mm^2}, so that the standard deviation is \qty{4}{mm}. After one generation the variance is \qty{8}{mm^2}. After ten it is $16/2^{10} = 16/1024$, which is about \qty{0.016}{mm^2}, and the standard deviation is about \qty{0.13}{mm}. The plants have become as alike as printed copies. These are made-up numbers, but the factor of 1024 holds for any start.
:::

R. A. Fisher worked this out in 1930 as the opening of his book on natural selection. If the differences halve in each generation and a population still has the same spread year after year, then half of all differences must be new in every generation. Less than one part in a thousand would be ten generations old [@fisher1930]. Nobody has ever seen inherited differences pour in at such a rate. So a theory of blending is in conflict with every meadow that stays as mixed as it was.

## The engineer's attack

In 1867 the engineer Fleeming Jenkin turned this into an attack on the *Origin*. Think of one new form in a large population. It must pair with the common form, and its young have half of its advantage, their young a quarter. "The sport will be swamped by numbers," he wrote, "and after a few generations its peculiarity will be obliterated" [@jenkin1867]. A sport was the word for a single plant or animal that differs much from the rest. Volume G1 puts numbers to this in @est:swamping.

Darwin took it seriously. In February 1869 he wrote to Wallace that Jenkin had convinced him that single variations are preserved much more rarely than he had thought [@darwin1869letter]. He leaned more on small differences that many members show at once. That helps against swamping, but it does not stop the halving. He also kept the inherited effects of use and disuse in his theory, beside selection. In 1868 he had printed a guess about small particles that gather from the whole body into the eggs and the pollen, and it was to explain both [@darwin1868; @burkhardt2013]. No test supported it.

So the first two premises of the argument pulled against each other. Selection needs variation, and inheritance as people pictured it destroyed variation. This is what an honest gap in a good theory looks like: the facts of the breeders and of the wild said that differences last, and no one could say how.

## What the peas said

One year before Jenkin's review, in 1866, Gregor Mendel had printed the answer in Brno [@mendel1866]. Volume G1 tells the story of his peas. A parent hands on units, now called alleles. The units meet in the young plant, and they part again, unchanged, when it makes its own pollen and eggs. A white flower that is absent in one generation comes back in the next as white as before.

Now run the same population with units in place of paint, as in @fig:e1-02-blend-vs-units. Take a trait with two alleles, and let each copy of the red allele add 1 to the colour. The parents have the values 0, 1 and 2 in the shares $\frac14$, $\frac12$ and $\frac14$. Half of all pollen and eggs carry the red allele. So the young again have the values 0, 1 and 2 in the shares $\frac14$, $\frac12$ and $\frac14$. The spread is the same, and it stays the same.

::: figure fig:e1-02-blend-vs-units {fig=e1-02-blend-vs-units width=1 alt="Two rows of three bar charts. All charts have the colour value from 0 to 2 on the horizontal axis and the share of the population on the vertical axis. Both rows start with bars at 0, 1 and 2 with shares of one quarter, one half and one quarter. In the top row, blending, the bars crowd towards the middle after one generation and still more after two, and the outer bars shrink almost to nothing. In the bottom row, units, the three bars are the same in all three generations."}
Two pictures of inheritance, run from the same start with parents that pair at random. Top: under blending the young are the mean of the parents, and the spread halves each time. Bottom: with Mendel's units the three classes come back in the same shares. The charts are calculated, not measured.
:::

Here is the blue pigeon again. Its wild colour was not made new. The units for it had been in the white and in the black grandparents, hidden by other units, and the second cross brought them together [@darwin1859]. What he lacked was a law that lets a trait hide and return whole.

::: remark rem:e1-02-fisher-link (What the units save)
Three things follow from units that do not mix. Differences last, so selection has something to work on in every generation. A rare form is not diluted, so a good allele keeps its full effect in each carrier. And the supply of new differences can be small. The changes that supply them are [[mutation>]], and Chapter 4 is about them.
:::

The maize of Illinois tests the two pictures. If blending were true, less than one part in a thousand of the spread of 1896 would be left after ten generations, and the choice of parents would soon do nothing. The oil went on rising for a hundred generations, and the store of inherited differences was still not used up (@ev:e1-02-maize-oil).

## Two halves of one theory

Did Darwin have Mendel's paper on his shelf unread? The story is often told, and it is wrong. There is no sign that he knew of Mendel's results [@berry2022]. Mendel, on the other hand, had read the *Origin* in German [@berry2022].

The two halves met only after 1900, when Mendel's paper was found again. Even then many people saw them as rivals. Mendel's peas were yellow or green, and Darwin's differences were small and smooth. In 1918 Fisher showed that many units, each with a small effect, give the smooth curves that the measurers of bodies had found [@fisher1918]. From then on one theory held both. Volume E2 does its mathematics.

What does the gap teach about science? Darwin's argument was sound with a hole in it, because the argument needs only the fact of inheritance and not its cause. The hole was still a real danger, and his critics were right to press on it. A theory can be right in its main line before all of its parts are known. But one must say which parts are missing, and Darwin did.

::: check chk:e1-02-paint-or-beads
Mix red and white paint. Then mix red and white beads. In which mixture can you get the pure red back, and what does each stand for in this section?
:::

::: check chk:e1-02-halving
A trait has a variance of 64 in some unit. What is it after three generations of blending? After three generations with Mendel's units and no selection?
:::
