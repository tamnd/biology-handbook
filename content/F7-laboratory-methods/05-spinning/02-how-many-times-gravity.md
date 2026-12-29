---
title: How many times gravity?
---

Turn the handle of a salad spinner. Drops leave the leaves and hit the wall. Say that the basket has a radius of \qty{10}{cm} and makes ten turns in a second. At the end of this section you will know that the leaves at its edge are pressed against the wall forty times as hard as they press on a plate.

## Why the grain moves outward

A thing that moves goes straight on, unless a force changes this. To stay on a circle, the leaf must be pushed towards the axis all the time, and the wall of the basket does it.

Now look at one grain in a turning tube from above, as in @fig:f7-05-tube-turning. The water beside the grain is held in its circle by the pressure of the water farther out. The same pressure acts on the grain. For a grain as dense as water this push is exactly enough, and the grain turns with the water. A denser grain needs a larger push for the same circle, and it does not get it. So its path bends less than that of the water, and it winds slowly outward. Seen from the tube, the grain moves towards the bottom.

No force pulls the grain outward. If you ride on the rotor, it looks as if one did, and this seeming force has a name, the *centrifugal force*. The method is named after it.

::: figure fig:f7-05-tube-turning {fig=f7-05-tube-turning width=1 alt="Three moments of one tube that turns round an axis, seen from above. A grain starts near the axis, is in the middle of the tube at the second moment, and near the outer end at the third. A dashed line shows its spiral path. A dotted circle shows the path of a drop of water."}
One tube and one grain at three moments, seen from above. The drop of water stays on its circle (dotted). The denser grain bends less, and its path winds outward (dashed). It comes nearer to the end of the tube. In a real spin the tube makes thousands of turns before the grain arrives.
:::

## The number, step by step

How hard must a thing be pushed to stay on a circle? Its acceleration towards the axis is $a = \omega^2 r$. Here $r$ is the distance from the axis, and $\omega$ is the angular speed: the angle that the rotor turns in a second, counted so that a whole turn is $2\pi$.

A rotor makes 3,000 turns in a minute, and the grain is \qty{10}{cm} from the axis.

- In a second there are $3000/60 = 50$ turns.
- The angular speed is $2\pi \times 50 = 314$ in each second.
- The acceleration is $314^2 \times 0.10 = 9870$ metres per second in each second.
- Standard gravity is \const{g_n}. The acceleration is 1,006 times as large.

So the grain sinks to the end of the tube as if it had become 1,006 times heavier, and the water with it. This quotient is the number that belongs in a paper.

::: definition def:f7-05-relative-centrifugal-force (Relative centrifugal force) {lean="none: a quotient of two accelerations"}
The **relative centrifugal force** at a distance $r$ from the axis of a rotor is the acceleration on the circle divided by standard gravity:
$$ G = \frac{\omega^2 r}{\const{g_n}}. $$
It is a pure number. We write "1,000 times gravity" or $1000\,g$, with a sloping $g$ that is not the $\mathrm{g}$ of grams.
:::

You will also meet the short form RCF, and a cross before the letter, as in "$1000 \times g$". They mean the same.

Four steps each time are too many. So we put the steps that never change into one constant.

::: derivation der:f7-05-the-constant (The constant 0.00001118) {lean="none: unit conversion of a definition"}
Rotors are measured in centimetres, and their speed is given in turns per minute. Let the rotor make $n$ turns in a time. Each turn is an angle of $2\pi$, so the angular speed is
$$ \omega = 2\pi n. $$
Put this into the definition:
$$ G = \frac{4\pi^2 n^2 r}{\const{g_n}}. $$ {#eq:f7-05-relative-force}
Now take one turn in a minute and a radius of one centimetre:
$$ \frac{4\pi^2 \times \qty{0.01}{m}}{(\qty{60}{s})^2 \times \const{g_n}} = 1.118 \times 10^{-5}. $$
Any other rotor has more centimetres and more turns. The radius enters once, and the turns enter as a square.
:::

In words that you can use on paper:

$$ \text{times gravity} = 1.118 \times 10^{-5} \times (\text{radius in cm}) \times (\text{turns per minute})^2. $$

Check it with the case above: $1.118 \times 10^{-5} \times 10 \times 3000^2 = 1006$. It is the same number.

::: example ex:f7-05-tube-of-mud (Back to the tube of mud)
Our tube of mud turned at about 1,000 times gravity, and the grains had \qty{5}{cm} of water to cross. On the table a grain of quartz \qty{1}{\micro m} wide needs 15.5 hours for this way (@ex:f7-05-one-grain). A thousand times faster means 56 seconds. In five minutes grains of less than half this width arrive too, for five minutes are 5.4 times as long, and $\sqrt{5.4} = 2.3$. So all grains down to \qty{0.43}{\micro m} are in the pellet.
:::

Twice the turns give four times the force. So they give the same pellet in a quarter of the time, if nothing gets warm or breaks.

What do you assume when you use this number in @eq:f7-05-settling-speed? The force must be the same over the whole path of the grain. It is not, because the radius grows as the grain moves outward. And the grains must not disturb each other. In a thick soup they do, and all of them sink more slowly.

::: check chk:f7-05-salad
Calculate the relative force in the salad spinner: radius \qty{10}{cm}, 600 turns per minute. What would it be with half the turns?
:::

::: check chk:f7-05-wrong-force
A friend writes: "At 1,000 times gravity the grain is heavier than the water, so it is pulled outward." Which words are wrong, and what do you say in their place?
:::
