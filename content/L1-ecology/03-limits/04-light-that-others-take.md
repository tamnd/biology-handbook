---
title: Light that others take
---

Two ponds lie side by side near a rice field. You have met them in Chapter 1. In one the water is clear, and plants grow on the bottom. The other has turned green. Why do no plants stand on the bottom of the green one?

## Conditions and resources

Salt, cold and heat have one thing in common. A plant that stands in salt water does not use the salt up. Its neighbour finds as much of it as before. Light is another matter. A leaf that catches light takes it away from the leaf below.

Ecologists therefore use two words. A *condition* is a feature of the place that acts on an organism and is not used up: temperature, salinity, acidity. A *resource* is something that an organism takes and uses, so that less is left for others: light, water, nitrate, prey, a hole to nest in.

::: compare cmp:l1-03-condition-resource (Two kinds of limit)
| | Condition | Resource |
| --- | --- | --- |
| Examples | temperature, salinity, acidity | light, water, minerals, prey, nest holes |
| Is it used up? | no | yes |
| What do neighbours change? | often little, sometimes much, as when a tree gives shade | they take a share |
| Too little | harm, as frost | hunger |
| Too much | harm, as heat | often no use, and sometimes harm |
| Question to ask | Which extreme comes here, and how often? | Who else takes it, and how much is left? |
:::

The border is not always sharp. Water is a resource when a plant drinks it, and it is a condition when it floods the roots and shuts out the air.

## Half, and half again

How fast does light fade under water? Clear water swallows little and green water much, but both follow one rule. Each layer of the same thickness takes the same *share* of the light that reaches it. So there is a depth over which the light falls to one half. We call it the halving depth. After one more such layer half of the half is left. Fill in the table, going down.

| Layers of one halving depth | Light left, percent |
| --- | --- |
| 0 | 100 |
| 1 | 50 |
| 2 | 25 |
| 3 | 12.5 |
| 4 | 6.25 |

Write $I_0$ for the light right under the surface, $z$ for the depth and $h$ for the halving depth. The number of layers above the depth $z$ is $z/h$, and each of them multiplies the light by one half.

::: model mod:l1-03-light (Light in water) {lean="none: a model of a physical law with an assumption about the water, tested by a light meter"}
*Assumptions.* The water is equally clear from top to bottom. The light comes straight down, and all of it fades at the same rate.

*Result.* The light at the depth $z$ is
$$ I = I_0 \left(\frac{1}{2}\right)^{z/h}. $$ {#eq:l1-03-light}

*Where it fails.* Red light fades faster than blue in clear water, so near the surface the light falls faster than further down. Green water is often thickest near the top. Waves and a low sun change the path of the light.
:::

Check the formula at two places. At the surface $z = 0$, the power is 1, and all the light is there. At $z = h$ exactly one half is left.

::: example ex:l1-03-two-ponds (The bottom of two ponds)
The numbers of this example are made up. In the clear pond the halving depth is \qty{1.0}{m}. In the green pond it is \qty{0.2}{m}. Both are \qty{1.0}{m} from the surface to the bottom.

*Clear pond.* The bottom lies $1.0/1.0 = 1$ layer down, so one half of the light arrives.

*Green pond.* The bottom lies $1.0/0.2 = 5$ layers down. The light is multiplied by one half five times: $(1/2)^5 = 0.031$. Only 3 percent of the light arrives.
:::

@fig:l1-03-light-in-ponds shows both ponds. To say whether 3 percent is enough, we need to know how much a plant must have.

::: figure fig:l1-03-light-in-ponds {fig=l1-03-light-in-ponds width=1 alt="Two drawings of ponds in section and a chart beside them. In the clear pond on the left the water is pale, and four plants with long leaves stand on the bottom. In the green pond in the middle the water is full of small green dots, and the bottom is bare. The chart on the right has light in percent across, from 0 to 100, and depth down, from 0 to 1 metre. The curve of the clear pond falls to 50 percent at the bottom. The curve of the green pond falls steeply, crosses a dashed line at 11 percent at 0.64 metres, and is near 3 percent at the bottom."}
Light in a clear pond and in a green one, an example with made-up numbers. The curves are @eq:l1-03-light with a halving depth of 1.0 m and of 0.2 m. The dashed line marks 11 percent of the light, the mean value at which seagrasses stop [@duarte1991].
:::

## How far down can a plant live?

Seagrasses are flowering plants that live fully under the sea. In 1991 Carlos Duarte compared the depths at which their meadows end in many places. In clear water they went far down, and in murky water they stopped close to the surface. On average, they reached down to the place with about 11 percent of the surface light [@duarte1991]. So the metres did not set the limit. The light did.

How many halvings are 11 percent? Three halvings leave 12.5 percent, so the answer is a little more than three. More exactly it is 3.2. If pond plants needed the same share, they could live down to $3.2 \times 1.0 = 3.2$ m in the clear pond. In the green pond they would reach only $3.2 \times 0.2 = 0.64$ m, and the bottom lies below that.

The 11 percent is a mean. Along the coast of Florida one species stopped where 8 to 10 percent of the light was left, and another needed 25 to 27 percent [@choice2014]. So use 11 percent as a first guess, and then measure.

Tiny algae made the water green. They live near the surface and catch the light first, and the plants on the bottom get what is left. A resource links neighbours in this way, and Chapter 8, Competition, follows the link. Why there are so many algae in one pond and so few in the other is a question of minerals, which come next.

::: check chk:l1-03-deeper-pond
The clear pond of @ex:l1-03-two-ponds is dug out until it is 4 m from the surface to the bottom. How much light arrives there? Would you expect plants, if they need about 11 percent?
:::

::: check chk:l1-03-condition-or-resource
Which of these are conditions, and which are resources? Give your reasons.

1. The acidity of a bog.
2. The holes in an old tree where owls nest.
3. The oxygen in a crowded fish pond.
4. The wind on a mountain top.
:::
