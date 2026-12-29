---
title: A plot built in layers
---

In the breeding season of 2008 a female chinstrap on Dream Island weighed 2,700 g. She is the lightest bird of the whole table, though her flipper of 192 mm is as long as that of many others. In a list of 342 rows your eye runs past her. In a plot she stands by herself, below all the rest. Can you find her in @fig:f6-15-one-or-three?

In Chapter 10, Pictures of data, you drew such a plot with your own scales and circles. Many R scripts end with a plot too, and most of what they say is *which column goes where*:

```r file=examples/F6/c15birds/plot.R.txt region=one-line
source("birds.R")
library(ggplot2)

picture <- ggplot(birds, aes(x = flipper, y = mass)) +
  geom_point(aes(colour = species, shape = species)) +
  geom_smooth(method = "lm", formula = y ~ x) +
  labs(x = "flipper length (mm)", y = "body mass (g)")

ggsave("penguins.png", picture, width = 6, height = 4)
```

It prints nothing. The last line writes a picture into the file `penguins.png`, 6 inches wide and 4 inches high.

## Read the plus signs as layers

The package `ggplot2` follows an idea of Leland Wilkinson, who described each plot as a sum of parts [@ggplot2book]. This way to describe a plot is a **grammar of graphics**: the data, a rule that ties columns to things that you can see, and layers of points, lines or bars.

Go through the listing with @fig:f6-15-layers.

1. `ggplot(birds, aes(x = flipper, y = mass))` takes the table and ties two columns to the two axes. The result is an empty field. The letters `aes` stand for "aesthetics", the things that the eye can see: place, colour, shape, size.
2. `geom_point(...)` lays one point for each row on the field. Its own `aes` ties the column `species` to the colour and to the shape. The scales and the legend are made for you.
3. `geom_smooth(method = "lm", formula = y ~ x)` lays a line on top. Here is the tilde again: y is modelled by x, with `lm`. The grey band is a 95 percent confidence interval for the line [@geomsmooth2026].
4. `labs(...)` writes the names of the axes, with their units.

::: figure fig:f6-15-layers {fig=f6-15-layers width=1 alt="Four small plots. One, only two axes on an empty field, from ggplot with aes. Two, the 342 penguins as circles, squares and triangles, from geom_point. Three, one line with a pale band through all of them, from geom_smooth. Four, the same layers with the colour in the first line: three lines, one for each species."}
A plot grows by layers, 1 to 3. Plot 4 has the same layers as plot 3, with the species tied to the colour in another place. Drawn again for this book from the same numbers.
:::

The layers are joined with `+`, and not with the pipe. A pipe hands a table on, and a plus lays one sheet on another. If you mix the two up, the package asks whether you used `|>` in place of `+`.

## Where the colour stands

Now one change. The colour and the shape move from the points into the first line:

```r file=examples/F6/c15birds/plot.R.txt region=three-lines
picture <- ggplot(birds, aes(x = flipper, y = mass,
                             colour = species, shape = species)) +
  geom_point() +
  geom_smooth(method = "lm", formula = y ~ x) +
  labs(x = "flipper length (mm)", y = "body mass (g)")
```

Predict the picture before you read on. How many lines will it have?

It has three. What stands in the `aes` of the first line holds for all layers. The points were in groups before, and now the line layer sees the groups too, and it fits one line for each [@geomsmooth2026]. This is plot 4 of the figure, and its three slopes are those of `mass ~ flipper * species`. In the first version only the points knew of the species, so one line went through all birds.

Thus the place of a word in the code decides which statement the picture makes about penguins. When you see a plot with a line in a paper, ask the two questions of the last section: through which birds, and with which formula?

There is a third question. For a table of fewer than 1,000 rows, `geom_smooth()` with nothing between the brackets draws a bending curve and no straight line [@geomsmooth2026]. A slope in the text of the paper did not come from it.

::: check chk:f6-15-lines-only
You delete the line `geom_point() +` from the second version. What is left in the picture? Which fact about the data can nobody see any more?
:::
