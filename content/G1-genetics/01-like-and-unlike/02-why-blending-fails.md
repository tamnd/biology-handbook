---
title: Why blending fails
---

Suppose you knew nothing of genetics and had to guess how a child comes to be like its parents. The simplest guess is that each parent gives the child a sort of essence, and that the two mix in the child as two liquids mix in a glass. A tall parent and a short one would then give a child of middle height; a red flower crossed with a white one would give pink. This guess has a name, blending inheritance, and for most of the nineteenth century it was the common view. It fits a good deal of what we see. Children often do fall between their parents, and the pink flower from a red and a white cross seems to prove the point.

::: definition def:blending-inheritance (Blending inheritance)
**Blending inheritance** is the idea that an offspring is a blend of its two parents, as though each parent gave a fluid and the two mixed. On this idea every offspring is the average of its parents, and once two features have been blended, neither parent's feature can come back unchanged.
:::

The trouble with blending is not that it never fits. It is that it makes two firm predictions, and both are false. The clearest attack on it came not from a biologist but from an engineer. In 1867 Fleeming Jenkin reviewed Darwin's book on evolution and pressed one hard point about blending [@jenkin1867]. Darwin's theory of natural selection needs variation to work on: some new, better form must appear and then spread. But if inheritance is a blend, Jenkin argued, a single new form cannot spread at all. It is swamped.

The reason is arithmetic. A new form, when it first appears, is rare: one plant among many. It can only breed with the ordinary plants around it, so its offspring are a blend of the new form and the common one, halfway between. Those offspring again breed with ordinary plants, and their young are halfway again, and so on. Each generation the new form is halved, mixed further into the crowd, until nothing of it is left. @fig:g1-01-blending-fade follows one new pale flower as it fades.

::: figure fig:g1-01-blending-fade {fig=g1-01-blending-fade width=0.85 alt="A row of five columns, one per generation, left to right. In the first column one white flower stands among many dark ones. In each column to the right the single different flower is drawn a step closer to the dark colour of the crowd: white, then pale, then light grey, then nearly dark, then the same dark as all the rest. A curve above the row drops by half at each step, labelled the share of the new form, from one half to one thirty-second."}
Blending swamps a new form. A single pale flower, bred only with its dark neighbours, gives offspring halfway in colour, then halfway again. Under blending the new colour is halved each generation and soon lost, and the whole population drifts to one average.
:::

::: estimate est:swamping (How fast blending swamps a new form)
One white-flowered plant appears in a large field of red-flowered plants of the same kind. Under blending, cross it with a red neighbour and the offspring are pink, halfway between. Cross those with red plants again and the next are paler still. Write the whiteness of the common red as $0$ and of the first white plant as $1$. Then the line of descendants carries
$$ 1,\ \tfrac12,\ \tfrac14,\ \tfrac18,\ \dots,\ \left(\tfrac12\right)^{n} $$
after $n$ generations of crossing with red. After ten generations the share is $(1/2)^{10} \approx 1/1000$: the white is gone to the eye. Blending does not keep a new form; it dilutes it away. Natural selection would have nothing left to act upon.
:::

That is the first failure: under blending, variation itself melts away. Mix any spread of forms freely for enough generations and everyone ends at the one average, like a bucket of many paints stirred to a single grey. Yet the living world is full of variation that does not melt away. Red flowers and white flowers persist side by side for generation after generation; blue eyes have not blended out of humankind. Something keeps the forms separate and whole, against all the mixing that breeding should do.

The second failure is sharper still, and it is the one this chapter turns on. Blending says that once a feature is mixed in, it cannot come back unchanged, any more than pink paint can give back pure white. So a feature that disappears in one generation should be gone for good, softened into the blend. But features do come back. A trait can skip a whole generation and then reappear, as sharp and whole as it ever was. If that happens even once, blending cannot be the right account, because a blend has no way to store a feature unseen and return it intact. @sec:a-trait-that-returns shows it happening, with Darwin's own counts.

::: check chk:g1-01-blend-predicts
Blending makes two predictions that turn out false. State both in your own words, and for each give one everyday observation that goes against it.
:::

::: check chk:g1-01-swamp-number
Use @est:swamping. A new form appears as a single plant and is crossed with the common form each generation. About what share of it is left after 5 generations? After 10? Why is this a problem for Darwin's theory?
:::

::: check chk:g1-01-paint-test
Why is pink paint a good picture of blending inheritance, and what is the one thing a trait would have to do that pink paint can never do?
:::
