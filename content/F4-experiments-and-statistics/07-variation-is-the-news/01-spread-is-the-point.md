---
title: Spread is the point
---

Here are the lengths of five leaves from one tree, in centimetres: 8, 9, 10, 11, 12. The mean is \qty{10}{cm}. If you report only the mean, you hand over one number and throw five away. You lose the fact that the shortest leaf was \qty{8}{cm} and the longest \qty{12}{cm}, that the leaves ranged over four centimetres, that they sat fairly evenly around the middle. For a pile of leaves that may not matter. For a biologist it often does, because the spread of a living group carries its own message.

Consider two woods. In the first, the oak leaves cluster tightly around \qty{10}{cm}, almost all between \qty{9}{cm} and \qty{11}{cm}. In the second, the oak leaves also average \qty{10}{cm}, but they run from \qty{4}{cm} to \qty{16}{cm}. The two woods have the same mean leaf length and could not be more different. The first wood is uniform, perhaps one clone, perhaps one steady set of growing conditions. The second is varied, perhaps a mix of young and old trees, or of sun and shade. The mean hides this difference completely. Only the spread shows it, as in @fig:f4-07-same-mean-different-spread.

::: figure fig:f4-07-same-mean-different-spread {fig=f4-07-same-mean-different-spread width=0.85 alt="Two histograms stacked, both centred on the same mean value marked by a dashed vertical line. The upper histogram is tall and narrow, with almost all the bars close to the mean, and is labelled a tight group. The lower histogram is low and wide, with bars spread far to the left and right of the same mean, and is labelled a varied group. A note reads same mean, different spread, and the mean alone cannot tell the two groups apart."}
Two groups with the same mean. The upper group is tight, the lower one varied. The mean cannot tell them apart, so a report that gives only the mean throws away a real difference between the two groups.
:::

The spread also sets the scale for judging a difference. Suppose a new fertiliser raises the mean leaf length by \qty{2}{cm}. Is that a large effect? You cannot say from the \qty{2}{cm} on its own. If leaves of this kind vary by only half a centimetre from one to the next, a shift of two centimetres moves the whole group well clear of where it sat, and the fertiliser has done something plain. If the leaves already vary by five centimetres from one to the next, a shift of two centimetres is lost inside the ordinary scatter, and you would struggle to see it at all. The same \qty{2}{cm} reads as a strong effect against a tight group and a weak one against a varied group. This is why every later chapter of this book measures an effect against the spread, and never on its own.

::: check chk:f4-07-two-woods
Two ponds hold frogs with the same mean body mass, \qty{30}{g}. In pond A the masses run from \qty{28}{g} to \qty{32}{g}. In pond B they run from \qty{10}{g} to \qty{50}{g}. Which pond holds the more varied frogs, and name one thing about pond B that the mean on its own would have hidden.
:::

The first measure of spread anyone reaches for is the range, the gap from the smallest value to the largest. For the five leaves it runs from \qty{8}{cm} to \qty{12}{cm}, a range of \qty{4}{cm}. The range is easy to work out and easy to picture, and it has one bad weakness: it rests on the two most extreme measurements and ignores everything in between. Add one unusually long leaf, perhaps a leaf from a low branch that caught the sun, and the range jumps, though the bulk of the leaves have not changed at all. A measure that a single odd value can throw is a poor summary of a whole group. You want a measure that listens to every measurement, not only the two at the ends.

That measure is the one the rest of the chapter builds. It asks a plain question of the data: how far, on average, does a measurement sit from the mean? A group whose members all sit close to the mean is tight, and the number will be small. A group whose members sit far from the mean is varied, and the number will be large. Every measurement has its say, because every measurement has a distance from the mean. The next section turns that plain question into arithmetic.

::: check chk:f4-07-range-weak
You measure the height of nine plants, all close to \qty{20}{cm}, and work out a range. A tenth plant, grown by mistake in richer soil, reaches \qty{40}{cm}. What happens to the range when you add the tenth plant, and why does this show the range to be a weak measure of how the first nine plants were spread?
:::
