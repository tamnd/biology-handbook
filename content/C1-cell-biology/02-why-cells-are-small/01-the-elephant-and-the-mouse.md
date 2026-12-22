---
title: The elephant and the mouse
---

Look at the two drops of blood in @fig:two-bloods. On the left is the blood of an African savanna elephant (*Loxodonta africana*), and on the right that of a house mouse (*Mus musculus*). The discs are red blood cells, which carry oxygen. An elephant's red cell has a volume of about \qty{121}{\micro m^3}, measured in 23 free animals in South Africa [@steyrer2021]. A mouse's red cell has about \qty{51}{\micro m^3}, measured in males of one laboratory strain [@silvasantana2020].

::: figure fig:two-bloods {fig=c1-02-two-bloods width=0.9 alt="Two round fields of view at the same scale. The left field holds pale red discs of an elephant, the right field discs of a mouse that are a little smaller. A scale bar of 10 micrometres stands below both. Small outlines of an elephant and a mouse, not to scale, name the fields."}
The two fields have the same scale. The discs of the elephant are about one third wider. The outlines of the animals are not to scale: at the scale of this mouse, the elephant would not fit in the room.
:::

The volume of the elephant's cell is 2.4 times that of the mouse's cell. The body of the elephant is more than 200,000 times that of the mouse. So the cells take almost no part in the difference.

## Two ways to build a large animal

There are two ways to make a large body, and @fig:two-ways-to-build shows them. You can take the plan of a small body and make each cell larger. Or you can keep the cells as they are and use more of them. Let us see what the first way would give.

::: example ex:giant-cells (A mouse blown up to an elephant)
The mass of an elephant is \qty{4800}{kg}, and that of a mouse is \qty{0.0205}{kg} [@tacutu2018]. Their ratio is
$$ \frac{\qty{4800}{kg}}{\qty{0.0205}{kg}} = \qty{2.3e5}{}. $$
Suppose that the number of cells stays the same. Then the volume of each cell must grow by this factor. A body that is $k$ times as long, as wide and as high has $k^3$ times the volume. So the length of each cell grows by the cube root:
$$ k = \sqrt[3]{\frac{\qty{4800}{kg}}{\qty{0.0205}{kg}}} = \qty{62}{}. $$
A mouse cell that is $a = \qty{10}{\micro m}$ wide would become $k a = \qty{0.62}{mm}$ wide. You could see each cell of the elephant's skin with your eyes, like grains of sugar.
:::

::: figure fig:two-ways-to-build {fig=c1-02-two-ways-to-build width=0.9 alt="A small block of 8 cells stands on the left. Two arrows lead to two large blocks of the same size. The upper block has 8 large cells. The lower block has 64 cells of the first size, and a tick mark stands beside it."}
Two ways to make a body with eight times the volume. In the upper way the cells grow. In the lower way their number grows. Mammals use the lower way for most kinds of cells.
:::

No elephant looks like that under a lens. **Cell size** is the length, or the volume, of one cell of a given kind. It differs from kind to kind, a thousand times and more in volume, but it hardly changes with the size of the animal. How sure are we? Two drops of blood are not enough: we need many kinds of cells and many species.

::: evidence ev:cell-size-mammals (Do larger mammals have larger cells?)
*Question.* When we go from small mammals to large ones, does the volume of a cell grow, or only the number of cells?

*Method.* Van Savage and his co-workers collected published sizes of 18 kinds of cells from mammals between the mouse and the elephant. For each kind they drew the volume of the cell against the mass of the body. On both scales each step is a factor of ten. Then they took the slope of the best line. @fig:savage-slopes shows some of these slopes.

*Observation.* Nobody can make an elephant from a mouse and leave all else the same, so there is no control group. The comparison of many species takes its place. A slope of 0 means one size in all mammals. A slope of 1 means that the cell grows as much as the body.

*Result.* For red blood cells of 74 species the slope was 0, with a 95 percent confidence interval from -0.02 to 0.03. For liver cells and for the fibroblasts of the skin it was also 0 within the error. Two groups were different: Purkinje cells, large nerve cells of the brain, had a slope of 0.18, and fat cells had slopes of 0.13 and 0.17 [@savage2007].

*Rules out.* It rules out the first way to build a mammal, larger cells in the same number, for each kind of cell in the study.

*Open.* For many kinds of cells only a few species were measured. The study does not say why the size stays the same.
:::

::: figure fig:savage-slopes {fig=c1-02-savage-slopes width=0.8 alt="A chart of slopes with error bars. Red cells, liver cells and fibroblasts have points on the line at 0. Small nerve cells of the cerebellum stand at 0.14, Purkinje cells at 0.18, and two sets of fat cells at 0.13 and 0.17. A dashed line far to the right, at 1, is marked: the cell grows as the body."}
The slope of cell volume against body mass for seven sets of data from @ev:cell-size-mammals. The bars are 95 percent intervals where the paper gives them. Find the points that do not touch the line at 0.
:::

::: example ex:read-slopes (Read the figure)
What does the slope 0.18 of the Purkinje cells mean? It is the exponent: the volume of the cell grows as the mass of the body to the power 0.18. From mouse to elephant the mass grows by the factor \qty{2.3e5}{}, so the volume of the cell grows by the factor
$$ (2.3\times10^{5})^{0.18} = \qty{9.2}{}. $$
The width grows by the cube root of that, about 2.1 times. So the nerve cell is larger in the elephant. But its volume is 9 times as large in a body that is 230,000 times as large.
:::

::: principle prin:number-not-size (Large mammals have more cells, not larger ones) {scope="mammals, for most of the kinds of cells that were measured" evidence=ev:cell-size-mammals}
From mouse to elephant, a kind of cell keeps about the same size, and the number of cells grows with the mass of the body. Exceptions: some nerve cells and fat cells are larger in large mammals, but their growth is far less than that of the body.
:::

You are on this line too. A man of \qty{70}{kg} has about 36 trillion cells, and a child of ten has about 17 trillion [@hatton2023]. As you grew up, most of your cells did not swell to fill the larger body. You made more of them.

That is the fact, and it asks for a reason. What would go wrong in an elephant with cells as large as grains of sugar? The next two sections each find one thing that goes wrong.

::: check chk:whale-cell
A blue whale is many times as heavy as an elephant. About how wide do you expect its red blood cells to be: 8 µm, 25 µm or 240 µm? Say what your answer rests on.
:::

::: check chk:slope-one
Suppose that some kind of cell had a slope of 1 in @fig:savage-slopes. What would that say about the number of these cells in a mouse and in an elephant?
:::
