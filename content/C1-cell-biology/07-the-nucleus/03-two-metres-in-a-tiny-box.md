---
title: Two metres in a tiny box
---

Now open the book and measure the thread. The DNA of a human cell is written in base pairs, the rungs of the double helix. The first gap-free reading of a human genome counted about 3.055 billion base pairs in one set of 23 chromosomes [@nurk2022]. A body cell holds two sets, one from each parent, so it holds about 6.1 billion base pairs. How long is that as a thread?

The helix has a fixed rise: each base pair adds \qty{0.34}{nm} to the length, a value that has been known since the first X-ray pictures of DNA [@watson1953]. Multiply the number of base pairs by the rise.

::: derivation der:dna-length (The length of the DNA in one cell)
One set of chromosomes holds about 3.055 billion base pairs, and a body cell holds two sets:
$$ N = 2 \times 3.055\times10^{9} = 6.1\times10^{9}\ \text{base pairs}. $$
Each base pair adds \qty{0.34}{nm}. So the thread, stretched straight, has the length
$$ L = 6.1\times10^{9} \times \qty{0.34}{nm} = \qty{2.1e9}{nm} = \qty{2.1}{m}. $$
:::

So the DNA of one of your cells, pulled into a single straight line, would be about two metres long [@nurk2022]. Taller than you. And a cell has about thirty trillion of them.

## The box

That thread is folded into the nucleus, a ball only a few micrometres across. Take out your prediction. The thread is about \qty{2}{m} long and the nucleus is about \qty{6}{\micro m} wide, so the length must be folded by a factor of
$$ \frac{\qty{2}{m}}{\qty{6}{\micro m}} = \frac{2}{6\times10^{-6}} \approx 3\times10^{5}. $$
That is a few hundred thousand. If you guessed about ten thousand you were low; if you guessed a million you were a little high. @fig:c1-07-two-metres draws the scale.

::: figure fig:c1-07-two-metres {fig=c1-07-two-metres width=0.9 alt="Left: a human figure beside a two-metre line marked the DNA of one cell. A tiny arrow points to a dot marked the nucleus, six micrometres. Right: the same ratio scaled up, a ball about 0.6 metres across next to a long coil of fine thread marked 200 kilometres, with a city map behind the coil to show the distance."}
The scale of the folding. Two metres of thread fit in a ball six micrometres across. Scale the ball up to a beach ball, and the thread becomes a fine line about 200 kilometres long.
:::

::: example ex:thread-in-a-ball (A thread the width of sewing thread)
A line two metres long in a ball six micrometres wide is hard to picture, because both are far from everyday sizes. So scale them up together. The DNA helix is about \qty{2}{nm} thick. Blow it up until it is as thick as a fine sewing thread, \qty{0.2}{mm}. That is a factor of
$$ \frac{\qty{0.2}{mm}}{\qty{2}{nm}} = 1\times10^{5}. $$
At the same scale the thread's length becomes $\qty{2}{m} \times 10^{5} = \qty{200}{km}$, and the nucleus becomes a ball $\qty{6}{\micro m} \times 10^{5} = \qty{0.6}{m}$ across, the size of a beach ball. So the problem is like packing 200 kilometres of fine thread into a beach ball, and still being able to find and pull out any one metre of it on demand.
:::

Does the thread even fit by bulk? Yes, with room to spare. The helix is a cylinder about \qty{2}{nm} thick, so two metres of it take up a volume of only about \qty{6}{\micro m^3}, while a nucleus \qty{6}{\micro m} across holds about \qty{110}{\micro m^3}. The DNA fills only a few parts in a hundred of the room. So the hard part is not the bulk. The hard part is to fold two metres of thread without a hopeless tangle, and to keep every page reachable. A tangle would be a death sentence: the cell could not read its genes, and when it divided it could not pull the two copies apart. The next section shows how the cell folds the thread on purpose, in order, so that it never knots.

::: check chk:c1-07-fly-length
A fruit fly cell holds about 120 million base pairs in each set, in two sets. How long is its DNA thread? Use \qty{0.34}{nm} for each base pair, and compare with the two metres of a human cell.
:::

::: check chk:c1-07-volume-not-length
The DNA fills only a few parts in a hundred of the nucleus by volume, yet the thread is two metres long. Explain to a friend why "it does not fit" is the wrong worry, and say what the real problem is.
:::
