---
title: The error that stays
---

Go back to Blagden with the thermometer under the tongue. The room is at 92 °C. The reading is \qty{36.7}{°C}, a bit more than half a degree above the usual [@blagden1775]. This small number is the subject of the section. Why was it not zero?

## Why zero is impossible

The heat from the room comes in all the time. To keep the core steady, the cooling must be as large as this load. But in a feedback loop the cooling is called up by the error. If the error were zero, nothing would call for extra cooling, and the core would warm up. So a load that goes on needs an answer that goes on, and that needs an error that goes on.

It is like leaning on a door with a spring. As long as you lean, the door stands a little open, and a stiffer spring makes the gap smaller.

Now we write this down. We need four letters.

- $x$ is the distance of the condition from its set point.
- $L$ is the *load*: how fast the value would move away if nothing acted against it.
- $k$ is the *leak*: the part that comes back with no control at all, for each unit of distance. A warmer body loses a little more heat to the air, as a flask does.
- $g$ is the *answer* of the loop for each unit of distance.

::: model mod:a2-02-leaky-loop (A loop with a leak and a steady load) {lean="none: the assumptions are about a living body; the mathematics is in the two propositions"}
*Assumptions.* The load $L$ is steady. The leak and the answer are both in proportion to the distance $x$, in both directions. The answer has no delay and no upper limit.

*Equation.* The rate of change is the load minus the leak minus the answer:
$$ \frac{dx}{dt} = L - k\,x - g\,x = L - (k + g)\,x. $$ {#eq:a2-02-loop}

*Where it fails.* A real answer has an upper limit and a delay, and many answers begin only beyond a threshold. The model holds for small distances and slow changes.
:::

In Volume F5, Chapter 3, an equation of this form counts birds that come and go. The new point is the sum $k + g$: the leak and the control pull on the same side.

::: proposition prop:a2-02-error-that-remains (The error that remains)
Let $L > 0$ and $k + g > 0$, and let $x$ change as in @eq:a2-02-loop. Then there is exactly one distance at which $x$ stays at rest:
$$ x^{*} = \frac{L}{k + g}. $$
It gets smaller when $g$ gets larger, and it is never zero.
:::

::: proof
*Step 1: what rest means.* The value stays at rest at $x^{*}$ when its rate of change there is zero: $L - (k + g)\,x^{*} = 0$.

*Step 2: solve.* Add $(k + g)\,x^{*}$ to both sides: $(k + g)\,x^{*} = L$. The number $k + g$ is above zero, so we may divide by it. This gives $x^{*} = L/(k + g)$ and no other value.

*Step 3: a larger answer.* Take two answers $g_1 < g_2$, both with $k + g_1 > 0$. Then $0 < k + g_1 < k + g_2$. Of two fractions with the same positive top, the one with the larger bottom is smaller. So $L/(k + g_2) < L/(k + g_1)$.

*Step 4: never zero.* A positive number divided by a positive number is positive. So $x^{*} > 0$, however large $g$ is.
:::

The proof is about the model. Whether a body is like the model, only measurements can say.

::: example ex:a2-02-how-strong (The same load with four answers)
*In words.* Divide the load by the sum of leak and answer.

The easy ride has the load $L = \qty{4}{K/h}$. The leak is $k = \qty{0.2}{1/h}$. With the answer $g = \qty{7.8}{1/h}$ the distance at rest is
$$ x^{*} = \frac{L}{k + g} = \qty{0.50}{K}. $$

With no answer at all, only the leak is left, and $x^{*} = L/k = \qty{20}{K}$. No body lives through this.

*What to see.* An answer of 1.8 for each hour gives 2.0 °C, and one of 15.8 gives 0.25 °C. To halve the distance you must double $k + g$.
:::

@fig:a2-02-error-that-stays shows the way to these values, and the whole curve of the formula.

::: figure fig:a2-02-error-that-stays {fig=a2-02-error-that-stays width=1 alt="Two graphs. Left: distance from the set point in degrees against minutes from 0 to 120. A load begins at 0. Three curves rise and level off, at 2.0 for a weak answer, at 0.5 for a middle one and at 0.25 for a strong one. None comes back to the line at zero. Right: distance at rest against the strength of the answer g from 0 to 20 per hour. The curve falls steeply at first and then flattens, and stays above zero."}
A load that goes on, with three strengths of the answer. Left: each curve levels off above zero. Right: the distance at rest from the formula. The load is 4 °C in an hour, and the leak is 0.2 for each hour. Round numbers of the model.
:::

::: simulation sim:a2-02-setpoint (How near to rest a body stays) {sim=setpoint}
The program `setpoint` follows the temperature of a made-up body that rests at 37 °C. A steady load warms it by 2 °C each hour. For each degree away from rest, a leak takes back 0.5 °C each hour, and the answer of the body takes back 3.5 °C more. The program waits until the temperature stays the same, and writes its course to `sims/A2/setpoint/out/`. The body comes to 37.5 °C, so 0.5 °C remain. With no answer it comes to 41 °C. Now make leak and answer together twice as strong, with an answer of 7.5. The distance that remains falls to 0.25 °C, and it is not zero. When the load stops, half of the way back takes 10.4 minutes with the standard answer and 83.2 minutes with none. This is a teaching model with made-up numbers. It is no medical instrument, and it gives no advice about fever, heat or cold.

*What it leaves out.* The answer comes at once, but a real sensor and a real answer need time. A strong answer that comes late can make the temperature swing to and fro. The answer has no limit here, and a real body can make only so much sweat. The temperature at rest never moves, although in a real body it changes with the time of day and in a fever.

*What to change.* In the folder `sims`, run `go run ./A2/setpoint -load -2`. The load now cools the body, and it stays at 36.5 °C. Then run it with `-gain 7`, an answer twice as strong. Before you look, say whether the distance that remains is half of 0.5 °C, more than half or less.
:::

## Then why not a huge answer?

If a larger $g$ makes the error smaller, why does a body not have an enormous one? One reason is the delay that the model leaves out. A strong answer to old news goes too far. Then the value lies on the other side, and the strong answer to *that* comes late too. The value swings. You know this from a shower with a long pipe. Volume F5, Chapter 8, shows when such a loop turns into a rhythm, and @exr:a2-02-too-strong lets you see it with a pencil.

A second reason is that answers have a price. Sweat costs water and salt. Shivering costs food.

## Test the model on fourteen cyclists

The formula says something that can be tested. The rise of the core should depend on the heat load, and it should grow in proportion to it. There is a rival idea: the core rises with the *effort*, that is with the share of your own best performance. To tell the two apart, we need people who differ in fitness.

::: evidence ev:a2-02-heat-not-effort (Is it the effort or the heat that sets the rise?)
*Question.* Two people of the same mass cycle side by side, one trained and one not. Does the core rise with the heat that the body makes, or with the share of the person's own peak?

*Method.* Ollie Jay and co-workers chose 14 men with a mass of about \qty{78}{kg}. Seven had a high peak uptake of oxygen and seven a low one. All cycled for 60 minutes in air at \qty{24.8}{°C}. Once they made the same heat, and once they worked at 60 percent of their own peak [@jay2011].

*Control.* The mass was matched, because a larger body warms less from the same heat. Each man did both rides.

*Result.* At the same heat, 542 W and 535 W, the core rose by \qty{0.87}{°C} in both groups. At the same effort, the fit men made 834 W and rose by \qty{1.43}{°C}. The less fit men made 600 W and rose by \qty{0.89}{°C}.

*Rules out.* If effort set the rise, the second ride would give equal rises. If fitness itself set it, the first ride would give different ones. Neither happened.

*Open.* These were men in one mild climate, and an hour. In hot wet air sweat stops working long before, and then no steady value exists.
:::

@fig:a2-02-heat-and-rise puts both rides on one graph.

::: figure fig:a2-02-heat-and-rise {fig=a2-02-heat-and-rise width=0.8 alt="A graph of the rise of core temperature in degrees against the heat made in watts. Four points with vertical bars: two close together near 540 watts and 0.87 degrees, one at 600 watts and 0.89, one at 834 watts and 1.43. A straight line starts at zero rise at 80 watts and passes near all four points. Filled marks are the fit men, open marks the less fit men."}
Rise of the core after 60 minutes on a bicycle. Each mark is the mean of seven men, and each bar is one standard deviation. The line is the model. Its one free number was set on the two marks at the left and was not changed for the others.
:::

::: example ex:a2-02-fit-and-test (Set the number once, then test it)
*Set it.* The mean mass is \qty{78}{kg}, so 1 °C takes $78 \times 3.0 = 234$ kJ. A man at rest makes about 80 W, and his loop is in balance with that. So the load of the first ride is $542 - 80 = 462$ W. In one hour this is 1,663 kJ, enough for a rise of $1663/234 = 7.1$ °C. The measured rise was 0.87 °C. So $k + g$ is about $7.1/0.87 = 8.2$ for each hour. We take 8.

*Test it.* The fit men at 834 W have a load of $834 - 80 = 754$ W, or 11.6 °C in an hour. The formula gives $11.6/8 = 1.45$ °C. Measured: 1.43. The others at 600 W have a load of 520 W, or 8.0 °C in an hour. The formula gives $8.0/8 = 1.0$ °C. Measured: 0.89, with a standard deviation of 0.19.

*What it means.* One number, set on one ride, comes close on two others. It does not show that the body has no threshold and no delay.
:::

This answers your first prediction. The core of a cyclist settles a little higher and stays there, as long as the sweat can evaporate.

::: check chk:a2-02-double-load
The load doubles, and the leak and the answer stay the same. What happens to the distance at rest?
:::

::: check chk:a2-02-half-answer
A loop with $k = 1$ and $g = 9$ for each hour loses half of its answer, so $g$ falls to 4.5. The load is \qty{2}{°C} in an hour. Calculate the distance at rest before and after. By which factor did it grow, and why is it not 2?
:::

The ride ends, and the load is gone. How long does the body take to come home?
