---
title: What the tilde means
---

A field team stands at a nest with a ruler, and the spring scale is broken. They can measure the flipper. What mass should they expect? You solved this kind of task in Chapter 5, Many things, with aspen trees and a function of your own, `fitLine`. For the penguins you would call it with two slices, the flipper lengths and the masses.

In R you do not name the two slices. You write a question:

```r file=examples/F6/c15birds/tilde.R.txt region=tilde
source("birds.R")

line <- lm(mass ~ flipper, data = birds)
line
```

```text file=examples/F6/c15birds/session.txt region=tilde
$ Rscript tilde.R

Call:
lm(formula = mass ~ flipper, data = birds)

Coefficients:
(Intercept)      flipper
   -5780.83        49.69
```

`lm` is short for "linear model". It fits a line by [[least-squares]], as `fitLine` does, and `data = birds` says in which table the names `mass` and `flipper` are to be found.

::: definition def:f6-15-model-formula (Model formula) {lean="none: a notation of a programming language, not a statement of mathematics"}
A **model formula** is an expression of R with a tilde, `~`. The variable on its left is modelled by the terms on its right.
:::

Read the tilde as "is modelled by" [@rformula2026]. The formula `mass ~ flipper` says: the mass is modelled by the flipper length. It is not an equation, and nothing is computed when R reads it. It names the roles. On the left stands what you want to explain or to foretell. On the right stands what you use for it.

## From the formula to the numbers

The formula has no numbers, and `lm` finds them. The output gives two, under the word `Coefficients`:

- `flipper`, 49.69: this is the slope. For a flipper longer by 1 mm the line rises by 49.69 g.
- `(Intercept)`, -5780.83: this is the start, the height of the line where the flipper has the length 0.

So the output stands for the line

$$
\text{mass} = -5780.83 + 49.69 \times \text{flipper}.
$$

Try it for a flipper of 200 mm: $49.69 \times 200 = 9938$, and $9938 - 5780.83 = 4157.17$. The team should expect about 4,160 g, and a single bird can be some hundred grams away from this.

And the start? A penguin without a flipper that weighs less than nothing lives nowhere. The smallest flipper in the table has 172 mm, and at 0 mm the line has long left the birds behind. This is [[extrapolation]], and the row `(Intercept)` is there because a line needs a start, not because it describes a bird.

You did not write the start in the formula, and it came all the same. R adds it to each formula, and `mass ~ flipper - 1` takes it out [@rformula2026].

## The two sides are not equal

With an equals sign you may swap the sides. Try it with the tilde:

```r file=examples/F6/c15birds/swapped.R.txt region=swapped
swapped <- lm(flipper ~ mass, data = birds)
coef(swapped)
```

```text file=examples/F6/c15birds/session.txt region=swapped
$ Rscript swapped.R
 (Intercept)         mass
136.72955927   0.01527592
```

The slope is 0.0153 mm for 1 g now. If this were the same line, seen from the side, then 1 divided by 0.01527592 would give 49.69 back. It gives 65.46. So this is another line.

@fig:f6-15-two-sides shows why. Least squares makes the gaps small on the side that stands left of the tilde. With `mass ~ flipper` the gaps are misses in g, drawn upwards or downwards. With `flipper ~ mass` they are misses in mm, drawn sideways. A line that is best for one kind of miss is not best for the other, unless all points lie on it.

::: figure fig:f6-15-two-sides {fig=f6-15-two-sides width=1 alt="Two plots with the same pale cloud of 342 penguins, flipper length to the right and body mass upwards, and the same eight dark points. In the left plot, mass tilde flipper, a line rises through the cloud and each dark point is joined to it by a vertical stroke. In the right plot, flipper tilde mass, the line is steeper and the strokes are horizontal."}
The same birds and two questions. Eight birds are marked, with their gaps to the line. Left: how far is the mass from the line? Right: how far is the flipper from the line?
:::

So the first question to any formula is: which side did they want to know? The team with the ruler needs `mass ~ flipper`. A team with a scale and no ruler needs `flipper ~ mass`.

One thing the tilde does not say. "Modelled by" is not "caused by". A long flipper does not make a bird heavy. Large birds have more of both.

::: check chk:f6-15-in-kg
You change the formula to `mass / 1000 ~ flipper`, so that the mass is in kg. Predict the two coefficients.
:::
