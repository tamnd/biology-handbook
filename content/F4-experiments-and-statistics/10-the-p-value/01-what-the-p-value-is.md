---
title: What the p value is
---

Start where Chapter 9 left off. You gave a drug to one group of mice and a blank to a control group, then you measured the resting heart rate of every mouse. The drug group came out lower by 8 beats a minute. That gap of 8 is your result. The question is whether a gap that size is a sign of a real effect, or the kind of gap chance throws up when the drug does nothing and the two groups differ only by the luck of the draw.

The shuffle answered the second half of that question. You pooled all the mice, split them into two groups of the same sizes at random, worked out the gap, and did this many times. Each shuffle breaks any real link between the drug and the heart rate, so the gaps you collect are the gaps of a world where the drug does nothing. Together they make the null distribution: a mound of gaps centred on zero, wide or narrow depending on how much the mice vary. Your real gap of 8 sits somewhere on that mound.

Now read one number off the picture. Count the shuffles that gave a gap at least as far from zero as your 8, and divide by the number of shuffles. That share is how often chance on its own, with no real effect, reaches as far out as your result did. @fig:f4-10-tail shows it as the shaded tail of the null distribution.

::: figure fig:f4-10-tail {fig=f4-10-tail width=0.9 alt="A histogram of ten thousand shuffled differences in heart rate, in the shape of a mound centred on a gap of zero and running from about minus twelve to plus twelve beats a minute. A solid vertical line stands at plus eight, headed the gap you saw. The bars at plus eight and beyond, out in the right tail, are shaded, and a matching set of bars at minus eight and beyond in the left tail is shaded too. Labels with an arrow to each shaded tail read the p value is the share of shuffles out here, and out here. A note reads three hundred and twenty of ten thousand shuffles reached this far, so p is about zero point zero three."}
The p value as a tail of the null distribution. The mound is the ten thousand gaps that chance threw up with the labels shuffled. Your real gap of 8 is the vertical line. The shaded bars, from 8 out to the end on both sides, are the shuffles that reached at least as far from zero as your result. Their share of all the shuffles is the p value.
:::

The two shaded tails, not one, carry the idea of a result at least as far from no effect. Before the test you did not know which group the drug would favour, so a gap of 8 the other way would have surprised you the same. A result at least as extreme means at least as far from zero in either direction, so you count both tails. This is what a two-sided test does, and it is the honest default when you did not call the direction in advance.

::: definition def:f4-10-p-value (The p value)
The **p value** is the probability, worked out on the assumption that the treatment does nothing, of a result at least as far from no effect as the one you saw. In the shuffle it is the share of shuffled results that reach at least as far from zero as your real result. A small p value means that chance on its own, with no real effect, would rarely give a result so extreme, so the data sit badly with the idea of no effect. A large p value means the opposite: chance reaches that far often, and the data give no reason to rule out no effect.
:::

The assumption at the front of that sentence is the whole of it. The p value is computed in a made-up world where the treatment does nothing, the world of the shuffle. It asks how odd your data would be in that world. It says nothing, on its own, about whether that world is the real one. Keeping the assumption in view is what stops the readings that the next section warns against.

::: example ex:f4-10-count-tail (Reading a p value off the shuffle)
You shuffled the labels ten thousand times. Of those shuffles, 320 gave a gap at least as far from zero as your real gap of 8 beats a minute. The p value is the share that reached that far:
$$ p = \frac{320}{10000} = 0.032. $$
So in a world where the drug does nothing, about 3 shuffles in every 100 reach as far out as your data did. The gap you saw is on the uncommon side for that world, though it is not rare. Whether 0.032 counts as surprising enough to act on is the business of @sec:the-line-you-draw. The number itself is read straight off the tail, with no further test needed.
:::

A p value never comes out as exactly zero from a shuffle, because at the least your own result is one of the counts. The more shuffles you run, the finer the number you can read, down to a floor set by how many shuffles you did. For the tests of the chapters ahead you will often read the p value off a known curve rather than off a shuffle, but the meaning does not change: it is the tail share of the null distribution, the share of the no-effect world that lies at least as far out as your data.

::: check chk:f4-10-read-tail
A shuffle of 5,000 relabellings of a plant experiment gives 1,150 shuffles with a gap at least as far from zero as the real gap. Work out the p value, and say in one sentence what it tells you about how well the data sit with no effect.
:::

::: check chk:f4-10-small-large
Two experiments report p values of 0.002 and 0.4. For each, say whether chance on its own with no real effect would reach as far as the data often or rarely, and which result sits worse with the idea of no effect.
:::
