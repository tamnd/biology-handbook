---
title: What diffusion can feed
---

Two rules are on the table: skin falls behind bulk, and wandering takes time. Now join them. Put one round cell in still water that holds food, and let it eat all the food that touches its skin. How large can it be before it starves?

::: model mod:fed-cell (A round cell in still water)
The cell is a ball with the radius $r$. Nothing stirs the water. Far away the food has the concentration $c$, and at the skin it is zero, because the cell takes in each molecule that arrives. Each cubic metre of the cell uses the amount $m$ of food in each second. The model leaves out currents and swimming. It also leaves out the way from the skin to the middle.
:::

## Supply against need

The need is simple: use for each volume, times the volume, which is $\frac{4}{3}\pi r^3 m$.

The supply is less simple. Food moves from where there is much to where there is little, and the flow is larger when the concentration falls more steeply. Around a small cell the food runs out within a short distance, so the fall is steep. Around a large cell it is spread over a long distance. For a ball, the fall at the skin is $c/r$. So the flow through each square metre is $Dc/r$. The skin has $4\pi r^2$ square metres, and the two together give the supply:

$$ 4\pi r^2 \cdot \frac{Dc}{r} = 4\pi Drc. $$ {#eq:supply}

Look at what is left: $r$, not $r^2$. The large cell has more skin, but each patch of its skin is fed more slowly. A cell twice as wide gets twice the food, and it needs eight times as much. @fig:supply-need draws both.

::: figure fig:supply-need {fig=c1-02-supply-need width=0.8 alt="Two curves against the radius of the cell. Supply is a straight line from zero. Need starts below it and bends upwards ever more steeply. They cross at one radius, marked as the largest fed cell. To the left the area between them is marked enough, to the right hungry."}
Supply and need of a round cell, as the radius grows. Left of the crossing there is food to spare. Right of it the cell uses more than it gets.
:::

::: theorem thm:largest-fed-cell (The largest cell that diffusion can feed)
In the model of @mod:fed-cell, the supply $4\pi Drc$ covers the need $\frac{4}{3}\pi r^3m$ exactly when
$$ r \le \sqrt{\frac{3Dc}{m}}. $$
:::

::: proof
The supply covers the need when $\frac{4}{3}\pi r^3 m \le 4\pi Drc$. Divide both sides by $4\pi r$, which is positive: $r^2m/3 \le Dc$. Multiply by 3 and divide by $m$: $r^2 \le 3Dc/m$. Take the square root.
:::

## Try it with oxygen

Do not take the theorem on trust. Put in numbers for a real cell and see what it says.

::: example ex:oxygen-limit (Oxygen for a cancer cell)
Cells from a cancer of the human bowel, grown in the laboratory, are balls with a radius of about \qty{7}{\micro m}. From the measured use of oxygen, each cubic metre of them uses about $m = \qty{0.037}{mol/(m^3 s)}$ [@grimes2014]. Water in contact with air holds $c = \qty{0.23}{mol/m^3}$ of oxygen, which moves with $D = \qty{2.0e-9}{m^2/s}$ [@kihara2014]. The largest fed cell has the radius
$$ r = \sqrt{\frac{3Dc}{m}} = \qty{1.9e-4}{m}. $$
That is \qty{0.19}{mm}, about 27 times the radius of the real cell.
:::

Did you expect that? The cell could be 27 times as wide before the oxygen in the water around it became too little. So a lack of oxygen is not what keeps this cell at \qty{14}{\micro m}. Keep that in mind: @sec:the-limits-of-the-rule comes back to it.

A lump of such cells does meet the limit. The same researchers grew the cells as balls of tissue and looked where oxygen reached, as in @fig:spheroid. A ball with a radius of up to \qty{233}{\micro m} had oxygen to its centre, with an uncertainty of 22. Larger balls had a dead core [@grimes2014]. Our model gives 190. The two numbers do not answer the same question: we asked how much reaches a skin, and they asked how far oxygen goes into tissue. But both come from the same contest, and both say about \qty{0.2}{mm}.

::: figure fig:spheroid {fig=c1-02-spheroid width=0.8 alt="Two balls of cells, cut through the middle, with a bar of 200 micrometres. The smaller ball, with a radius of 200 micrometres, is alive to the centre. The larger, with a radius of 400 micrometres, has a living rim and a dead core with a different pattern."}
Balls of cancer cells, cut in half. Past a radius of about \qty{230}{\micro m} oxygen is used up before it reaches the middle. Drawn from the numbers in the paper; the single cells are not drawn.
:::

That is one reason why a body of many cells cannot live on diffusion and nothing else. In your body, blood brings oxygen close to almost each cell, so the last part of the way is short.

## When food is rare

Oxygen in air and water is plentiful. Many foods are not. How does the limit change when food is rare?

::: example ex:rare-food (Food a thousand times rarer)
Keep the same cell, with $D = \qty{2.0e-9}{m^2/s}$ and $m = \qty{0.037}{mol/(m^3 s)}$. Let the food be a thousand times rarer than oxygen, $c = \qty{2.3e-4}{mol/m^3}$. Then
$$ r = \sqrt{\frac{3Dc}{m}} = \qty{6.1e-6}{m}. $$
The limit is \qty{6.1}{\micro m}, a little less than the real radius of \qty{7}{\micro m}. This cell would now be too large.
:::

A thousand times less food gives a limit only $\sqrt{1000} \approx 32$ times smaller. Still, 32 times is the step from a dot that you can see to an ordinary cell. This is why size matters most for cells that live free in poor water, as many bacteria do. The small ones are fed where the large ones starve.

::: check chk:double-need
A cell doubles its use of food, and all else stays the same. By what factor does the largest radius change?
:::

::: check chk:supply-r
In @eq:supply the supply grows with $r$ and not with $r^2$, although the skin grows with $r^2$. Why?
:::

::: check chk:stir
You stir the water around a cell. Which assumption of @mod:fed-cell breaks, and does the limit become larger or smaller?
:::
