---
title: Functions across scales
---

A function does not care about the size of its input. So let `ballSizes` of @sec:what-goes-in-and-what-comes-out walk through life, from a ribosome of $\qty{25}{nm}$ to the egg of the frog *Xenopus laevis*, which is more than a millimetre wide [@milo2015]. A small function prints one row for each call: the width in µm, the surface for each $\qty{1}{\micro m^3}$ of volume, and the name.

```text file=examples/F6/c04balls/session.txt region=run
$ go run .
0.025  240.0000  ribosome
1  6.0000  round bacterium
5  1.2000  yeast
120  0.0500  human egg
1250  0.0048  frog egg
```

Read the second column from the top down. The width grows by a factor of 50,000, and the surface for each bit of volume falls by the same factor. The surface is $\pi d^2$ and the volume $\pi d^3/6$, so their ratio is $6/d$. @fig:f6-04-across-scales draws it.

::: figure fig:f6-04-across-scales {fig=f6-04-across-scales width=1 alt="Panel a, three cells at one scale: a human egg fills the panel, a yeast cell is a dot, and a bacterium is a speck. Panel b, a graph with powers of ten on both axes: the surface for each cubic micrometre against the width. Five points lie on one falling straight line: ribosome 240, bacterium 6, yeast 1.2, human egg 0.05 and frog egg 0.0048."}
In (a) three cells at the same scale. In (b) one function, called five times: ten times as wide means a tenth of the surface for each piece of volume.
:::

For a living cell the second column is a matter of food and air, which come in through the surface. A bacterium has five times as much door for each piece of room as a yeast cell. The frog egg has so little that it could not live like a bacterium. It has yolk inside, enough for the first days. After fertilisation it divides again and again without growing, and each division makes new surface.

Now the limits. The function gave 240 for the ribosome without a pause. But a ribosome is a lump of molecules and not a bag with food inside, so its 240 is a fact about balls and says nothing about feeding. Whether the question makes sense for this living thing is yours to ask.

## Functions have scales too

One line does a step. One function gathers a few lines under a name. One kit, such as `math`, gathers functions that belong together, written by people whom you will never meet. You have used `math.Log2` without a look inside. One program calls functions from several kits and from you. At each scale you can use a part when you know its name, its inputs, its result and its limits.

::: check chk:f6-04-hundred-wide
A round cell of an alga is $\qty{100}{\micro m}$ wide. Work out its surface for each $\qty{1}{\micro m^3}$ of volume in your head, and say between which two rows of the output it belongs.
:::
