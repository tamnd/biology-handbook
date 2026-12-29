---
title: Feedback stops the first step
---

The bacterium *Escherichia coli* needs isoleucine, one of the twenty amino acids of its proteins. In water with sugar and salts it makes its own. Now put isoleucine into the water. The cells take it up, and they stop making it, though the enzymes are all still there.

## The last product turns down the first enzyme

The cell makes isoleucine from another amino acid, threonine, in five steps [@nelson2021]. Each step has an enzyme, and the product of one is the substrate of the next. The first enzyme is called threonine deaminase. In 1956 Edwin Umbarger added isoleucine to this enzyme in a test tube and saw it slow down [@umbarger1956]. The four enzymes in between are not needed for this. The last molecule of the row acts on the first enzyme of the row, straight away.

In the same year Richard Yates and Arthur Pardee found the same pattern in another row, the one that makes the letters C and U of RNA [@yates1956]. It has since turned up in so many pathways that it has a name.

::: definition def:m1-15-feedback (Feedback inhibition) {lean="none: a name of a way of control in a cell"}
**Feedback inhibition** is the slowing of an early enzyme of a pathway by the end product of the same pathway.
:::

@fig:m1-15-isoleucine-path shows what follows from it. Suppose that the cell uses little isoleucine. The pool of it grows, more molecules sit on the first enzyme, and less threonine enters the row. Suppose that the cell starts to grow fast and uses much. The pool shrinks, the molecules come off the enzyme, and the row speeds up. Nobody measures anything, and nobody decides. The pool itself is the signal.

::: figure fig:m1-15-isoleucine-path {fig=m1-15-isoleucine-path width=1 alt="Three panels, each with a row from threonine at the top through four small dots to a pool of isoleucine at the bottom. The first enzyme is a plum shape at the first arrow. Panel a, little isoleucine: two molecules in the pool, a thick arrow through the enzyme. Panel b, much isoleucine: eight molecules in the pool, one of them on the enzyme, and a thin arrow. Panel c, too sensitive an enzyme: two molecules in the pool, one on the enzyme, and a thin arrow."}
The end product slows the first enzyme. (a) With little isoleucine the first enzyme runs. (b) With much of it, isoleucine sits on the enzyme and few molecules enter the row. (c) A changed enzyme holds isoleucine so well that a small pool already stops it. The dots are the molecules between threonine and isoleucine. Not to scale.
:::

Look at which step is slowed. It is the first one after which the molecules have nowhere else to go. If the last step were slowed, the molecules in front of it would pile up, and threonine would be spent on them for nothing.

::: example ex:m1-15-steady-pool (How large does the pool get?)
An example with made-up numbers. With a pool of the size $I$ the rate of the first enzyme is

$$v = \frac{V_\mathrm{max}}{1 + I/K}$$

In words: with no isoleucine the rate is $V_\mathrm{max}$, and at the pool $K$ it is half of this. Let $V_\mathrm{max}$ be 100 molecules in a second, and $K$ 0.1 millimoles per litre.

*Slow growth.* The cell uses 20 molecules in a second. The pool stops changing when as many come in as are used, so $1 + I/K = 100/20 = 5$. Then $I/K = 4$, and the pool is 0.4 millimoles per litre.

*Fast growth.* The cell now uses 40 in a second. So $1 + I/K = 100/40 = 2.5$, and the pool is 0.15 millimoles per litre.

The use doubled, and so did the making. The price is a smaller pool, 0.15 in place of 0.4.
:::

::: check chk:m1-15-food
In the same example the cell now gets isoleucine from outside, and its pool rises to 1.9 millimoles per litre. How many molecules in a second does the first enzyme still let in?
:::

## How strong should a brake be?

A brake can be too weak. In a cell line of a rose, threonine deaminase had become less sensitive to isoleucine. These cells held two to three times as much free isoleucine as usual [@strauss1985].

A brake can also be too strong, and here the test is sharper. If nothing but the brake decides how much isoleucine a cell has, then an enzyme that is braked too easily must starve the cell of it, though nothing is broken.

::: evidence ev:m1-15-too-sensitive (Can a brake that is too good starve a cell?)
*Question.* Some mutants of *Salmonella* bacteria grow only when they are fed. Is an enzyme of the isoleucine row missing, or is its brake too strong?

*Method.* W. Springer and co-workers measured the first enzyme in extracts of such mutants, with and without isoleucine. They also tried what food let the cells grow, and they looked at descendants that could grow again without help [@springer1972].

*Control.* The bacteria before the mutation, with the same tests.

*Result.* The mutants had the normal amount of the first enzyme, but far less isoleucine was enough to stop it. The cells grew when they were given isoleucine, and they also grew when they were given threonine. Of the descendants that grew without help, nine had the normal enzyme back. Four still had the sensitive enzyme and made too much threonine.

*Rules out.* That a step of the row was missing. With a missing step, more threonine at the start would not help.

*Open.* The brake was measured in a test tube. How far it is pressed at each moment in a growing cell is another question, which needs the size of the pool inside the cell.
:::

The four odd ones are the best part. They kept the bad brake and pushed harder at the front.

::: check chk:m1-15-threonine-helps
Why does extra threonine rescue a cell whose first enzyme is too sensitive, but not a cell that has lost the enzyme of step 4?
:::

One thing should bother you. Isoleucine slows an enzyme whose substrate is threonine. Does it sit where threonine should sit, like the blockers of Chapter 14? The next section asks this of the enzyme that Yates and Pardee worked on.
