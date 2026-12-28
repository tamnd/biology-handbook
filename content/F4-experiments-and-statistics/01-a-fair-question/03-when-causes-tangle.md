---
title: When causes tangle
---

The most common way a test goes wrong is that two things change together. You meant to change one thing, but a second thing came along with it, hidden in the plan, and now the two move as a pair. When the result arrives, you cannot say which of the pair caused it. The two causes are tangled.

Look again at the warm tadpoles, but done badly. You put one tank on a warm windowsill and keep the other in a cool cupboard. You think you are testing warmth. But the windowsill is also bright, and the cupboard is dark. Warmth and light now change together: the warm tank is the bright tank, and the cool tank is the dark tank. If the windowsill tadpoles grow faster, was it the warmth or the light? The test cannot tell. The two causes rode together, so the result splits between them and pins nothing.

@fig:f4-01-tangled-cause draws the tangle. You wanted a clean arrow from warmth to growth. Instead a third thing, the place, drives both the warmth and the light, and the light has its own arrow to growth. The growth you measure could flow down either path. A cause that rides along with the one you meant to study, and could explain the result on its own, is a confounder, and later volumes give it close study [[confounder>]].

::: figure fig:f4-01-tangled-cause {fig=f4-01-tangled-cause width=0.8 alt="A diagram of tangled causes. On the left a box reads warmth, on the right a box reads light, and at the bottom a box reads growth. A dashed arrow from warmth to growth is marked the link you want to measure. At the top a fourth box reads the place, windowsill or cupboard. Two solid arrows run down from the place, one to warmth and one to light, and a solid arrow runs from light to growth. Because the place sets both the warmth and the light, the warmth and the light change together, and the growth could flow down either path. A note in the middle reads warmth and light are tangled, so the test cannot tell them apart."}
Why the windowsill test fails. You want the dashed arrow from warmth to growth. But the place sets both the warmth and the light at once, so the two change together, and the growth you measure could come from either. The causes are tangled.
:::

The mend is the rule of the last section: change one thing. Keep both tanks in the same light, and change only the warmth, with a heater on one and not the other. Now light is held the same, so it can no longer explain a difference, and warmth is the one thing that differs. The tangle is cut by holding the second cause still.

Tangles you can name, like the light, you cut by holding them the same. The harder case is the tangle you cannot name. Two groups of seedlings, grown side by side with the same care, still differ in a hundred small ways you never see: a little more of one mineral in this pot, a seed with a stronger start in that one. You cannot hold still what you cannot name. The tool for the unseen differences is chance: if you let a coin decide which seedlings go in which group, the unseen differences fall on both groups alike, and none of them can ride with the treatment. That is the work of @sec:what-an-experiment-cannot-settle to point at and of Chapter 3 to build in full.

::: example ex:f4-01-ward-tangle (The busy ward)
A hospital finds that patients given a new painkiller recover faster than patients given the old one. But the new painkiller was tried first on the general ward, where patients are less ill, while the old one stayed on the intensive ward, where patients are more ill. The drug and the ward change together: the new drug is the less ill group, the old drug is the more ill group. Faster recovery could come from the drug or from the patients being less ill to start with. The two are tangled, and the comparison cannot separate them. A fair test would give the two drugs to alike patients on the same ward.
:::

::: check chk:f4-01-name-tangle
A study reports that towns with more ice cream sales have more cases of sunburn, and suggests ice cream causes sunburn. Name the third thing that drives both, and say how it tangles the two.
:::

::: check chk:f4-01-cut-tangle
In the busy ward example, state the one change to the plan that would cut the tangle between the drug and how ill the patients are.
:::
