---
title: Check from a second direction
---

An estimate from a single chain of guesses could be wrong if one factor is badly off, and nothing inside the chain would warn you. The guard against this is to estimate the same quantity a second way, through a different split, and see whether the two answers agree. If they do, both are probably sound, because it is unlikely that two unrelated sets of guesses would err in just the way needed to meet at the same wrong number. Agreement from a second direction is the strongest check an estimate can have, and it costs only a little more work.

Estimate the leaves on the tree again, this time not by counting up the branching but by area. The crown catches sunlight with its leaves, and foresters know that a tree carries a few square metres of leaf for each square metre of ground it shades, because the leaves overlap in layers. So the total leaf area is a few times the ground area of the crown, and dividing by the area of one leaf gives the number of leaves. Not one factor of this split is shared with the branch-by-branch count, so it is a true second direction.

::: estimate est:f1-03-leaf-area (The leaves on a tree, by area)
Take a crown about ten metres across, so a radius of about five metres, shading a patch of ground of area
$$ A = 4 \times \pi \times (\qty{5}{m})^2 \approx \qty{3e2}{m^2}, $$
where the factor 4 is the few layers of leaf stacked over each patch of ground, a quantity foresters call the leaf area index. One broad leaf covers about fifty square centimetres,
$$ A_\mathrm{leaf} = \qty{50}{cm^2} = \qty{5e-3}{m^2}, $$
so the number of leaves is the total leaf area divided by the area of one:
$$ N = \frac{A}{A_\mathrm{leaf}} = \frac{\qty{3e2}{m^2}}{\qty{5e-3}{m^2}} = 6 \times 10^{4}. $$
About sixty thousand leaves, by a route that shares nothing with the branch count.
:::

The two estimates agree. The branching count gave about $1 \times 10^{5}$ leaves, and the area count gives about $6 \times 10^{4}$. These differ by a factor of less than two, well within the honest range of either, and they were reached through entirely separate guesses. @fig:f1-03-two-directions draws the two routes meeting at the same place on the ladder. When two honest estimates of a quantity land within a factor of a few of each other, you may trust the order of magnitude firmly, far more firmly than either estimate on its own would warrant.

::: figure fig:f1-03-two-directions {fig=f1-03-two-directions width=0.85 alt="A central vertical band on a logarithmic scale of leaves, around 100000. From the left, an arrow labelled by the branches, 1 times ten to the fifth, points into the band. From the right, an arrow labelled by the leaf area, 6 times ten to the fourth, points into the same band. The two arrows meet inside the band, showing two independent estimates agreeing to within a factor of two."}
Two routes to one answer. The branch-by-branch count comes in from one side at about $10^{5}$; the leaf-area count comes in from the other at about $6 \times 10^{4}$. They meet within a factor of two. Agreement from two independent directions is the surest sign that an estimate is sound.
:::

This is how estimates earn trust when no count is possible, which is most of the time in biology. You saw the idea already in Chapter 2, where a rough estimate of the body's cells from its mass agreed with the careful tissue-by-tissue count, and that agreement is what let us trust the order of magnitude. The habit is the same: reach the number twice, by routes that share no guesses, and believe it only as far as the two routes agree. Where they disagree by more than a factor of ten, one of the splits hides a bad factor, and the disagreement itself is the useful finding, pointing at the step to examine.

::: check chk:f1-03-second-route
Give a second, independent way to estimate the number of grains of rice in the jar from @lab:f1-03-grains-in-a-jar, sharing no factor with "grains per spoon times spoons per jar". Name the factors of your second route.
:::

::: check chk:f1-03-agree
Two students estimate the ants in a field. One gets $2 \times 10^{6}$, the other $5 \times 10^{8}$. Do these agree in the sense of this section? Say what the gap tells them to do next.
:::
