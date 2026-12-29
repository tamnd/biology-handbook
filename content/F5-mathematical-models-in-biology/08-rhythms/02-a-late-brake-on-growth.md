---
title: A late brake on growth
---

Goats come to an island with good grass. At first they multiply. When they are many the grass gets short, and a goat with less to eat has fewer kids. But the grass that is eaten today is missed later, when the kids of the next season are not born. The brake works, and it works late.

In 1948 G. Evelyn Hutchinson wrote this into the equation of growth with a limit [@hutchinson1948]. Chapter 4, Limits to growth, has that equation: each head adds at the rate $r$ when there is room, and the rate falls to zero when the number $N$ reaches $K$.

## One letter more

Draw it as boxes and arrows. There is one box, $N$, and one flow into it. A dashed arrow with a minus sign goes from the box back to the flow, because a crowd slows the growth. Hutchinson's change is a pipe in that dashed arrow. The crowd that slows the growth now is the crowd of a time $\tau$ ago, $N(t - \tau)$.

::: model mod:f5-08-late-logistic (Growth with a late brake) {lean="none: a set of assumptions about a population, written as an equation"}
*Assumptions.* All animals are alike. The growth per head falls in a straight line with the number of animals one delay ago. The delay is the same for each effect, and nothing outside changes.

*The equation.*
$$ \frac{dN}{dt} = r N(t) \left( 1 - \frac{N(t - \tau)}{K} \right) $$ {#eq:f5-08-late-logistic}

*Where it fails.* A single sharp delay stands for many slow effects. And if the crowd of long ago was large, the equation lets animals vanish at any rate, however few could die in a day.
:::

To run the equation you need more than a first number. You need the numbers of the whole last delay, because the brake looks at each of them in turn. This is the price of a delay.

When $\tau$ is zero, this is the old equation again. The resting numbers have not changed either: at $N = 0$ and at $N = K$ nothing grows, whatever the delay. A delay does not move the balance. It decides whether the balance can hold.

@fig:f5-08-late-brake shows three runs from a tenth of $K$. What counts is neither the delay nor the growth rate but the two together, the product $r\tau$. It says by what power of $e$ a population with room would grow within one delay.

::: figure fig:f5-08-late-brake {fig=f5-08-late-brake width=1 alt="Three curves of a population against time in delays, all from a tenth of K. The solid curve for 0.3 climbs to K and stays. The dashed curve for 1.0 passes K, swings a few times and settles. The dotted curve for 1.8 keeps swinging between 0.2 and 2.3 times K."}
Growth with a late brake, computed for three values of $r\tau$. The number was a tenth of $K$ all the time before the start.
:::

With $r\tau = 0.3$ the curve is hard to tell from the old one. With 1.0 the population goes over $K$ by 28 percent and comes to rest after some swings. With 1.8 it does not rest at all. It climbs to 2.3 times $K$, falls to a fifth of $K$, and does the same again every 4.2 delays.

## Near the balance

Where does the change happen, between 1.0 and 1.8? You can find it exactly. Look at a population close to $K$, and follow the gap.

::: derivation der:f5-08-gap (The rule for a small gap) {lean="none: one product is dropped as small, which is a step of modelling and not of proof"}
Write $N = K + x$, where $x$ is the gap. The gap one delay ago is $x(t - \tau)$, so $N(t-\tau) = K + x(t - \tau)$. Put both into @eq:f5-08-late-logistic. The bracket becomes
$$ 1 - \frac{K + x(t-\tau)}{K} = -\frac{x(t-\tau)}{K}. $$
The left side is $\frac{dN}{dt} = \frac{dx}{dt}$, because $K$ does not change. So
$$ \frac{dx}{dt} = -r \left(K + x(t)\right) \frac{x(t-\tau)}{K} = -r\, x(t-\tau) - \frac{r\, x(t)\, x(t-\tau)}{K}. $$
When the gap is a hundredth of $K$, the last term is a hundredth of the one before it. Leave it out:
$$ \frac{dx}{dt} = -r\, x(t - \tau). $$ {#eq:f5-08-small-gap}
:::

This is the shower. The speed of the correction is set by the gap of one delay ago. A gap above zero then lowers the number now.

::: remark rem:f5-08-waves (What you need of sine and cosine)
Think of a hand that goes round a circle. The angle is measured so that a full turn is $2\pi$, about 6.28. If the hand turns by $\omega$ in each unit of time (the Greek letter omega), the angle after the time $t$ is $\omega t$, and a full turn takes the time $2\pi/\omega$. This time is the period. The height of the hand goes as a sine and its place from left to right as a cosine. They are the same wave, a quarter turn apart: $\cos(a - \frac{\pi}{2}) = \sin a$. The derivative of $\cos \omega t$ is $-\omega \sin \omega t$.
:::

Now think of a swing of $x$ that neither grows nor dies, a pure wave. When the gap passes zero on its way up, it changes fastest. By the equation the gap one delay ago must then have been at its lowest. From the lowest point to the zero is a quarter of a turn. So the delay must be a quarter of the period, as in @fig:f5-08-quarter-turn.

::: figure fig:f5-08-quarter-turn {fig=f5-08-quarter-turn width=1 alt="A solid wave is the gap now, and a dashed wave of the same form lies one delay to the right. At a dotted line the solid wave crosses zero on its way up, and the dashed wave is at its lowest point there."}
A swing that keeps itself alive. At the dotted line the number is right, but the brake still feels the gap of one delay ago, at its lowest. So the number goes on rising. The full wave is four delays long.
:::

::: proposition prop:f5-08-quarter-turn (A swing of constant size) {lean="none: a calculus statement about a delay equation; the library has no equations with a delay at this level"}
Let $r$ and $\tau$ be above zero. The wave $x(t) = A \cos \omega t$, with $A \neq 0$ and $\omega > 0$, obeys $\frac{dx}{dt} = -r\, x(t - \tau)$ at all times exactly when $\omega = r$ and $r\tau$ is one of the numbers $\frac{\pi}{2}, \frac{5\pi}{2}, \frac{9\pi}{2}$ and so on. For the smallest of them the period is $4\tau$.
:::

::: proof
The left side is $-\omega A \sin \omega t$. For the right side use the rule for the cosine of a difference:
$$ -r A \cos(\omega t - \omega\tau) = -r A \left( \cos \omega\tau \, \cos \omega t + \sin \omega\tau \, \sin \omega t \right). $$
Both sides are to agree at all times. At $t = 0$ the sine is 0 and the cosine 1, which leaves $0 = \cos\omega\tau$. A quarter turn later the cosine is 0 and the sine 1, which leaves $\omega = r \sin\omega\tau$. If these two hold, the sides agree at each time.

The cosine is zero at the angles $\frac{\pi}{2}, \frac{3\pi}{2}, \frac{5\pi}{2}$ and so on. There the sine is $1, -1, 1$ in turn. Since $\omega$ and $r$ are above zero, only the angles with sine 1 remain, and then $\omega = r$. So $r\tau = \omega\tau$ is one of $\frac{\pi}{2}, \frac{5\pi}{2}, \frac{9\pi}{2}$ and so on. For the first, $\omega = \frac{\pi}{2\tau}$, and the period is $2\pi/\omega = 4\tau$.
:::

The proof finds the border and says nothing of its two sides. That small gaps die when $r\tau$ is below $\frac{\pi}{2}$, about 1.57, and grow when it is above, needs more work, and it has been proved [@bianca2014]. The runs agree: at 1.4 the swings die, and at 1.6 they stay.

::: example ex:f5-08-goats (Goats with a late brake)
Goats on an island grow by $r = \qty{0.7}{yr^{-1}}$ when there is room. The brake is late by $\tau = \qty{1.5}{yr}$. (The numbers are made up.) Then
$$ r \tau = \qty{0.7}{yr^{-1}} \times \qty{1.5}{yr} = 1.05. $$
This is below 1.57, so the herd goes over $K$ and comes to rest. With a brake that is $\qty{2.5}{yr}$ late the product is $0.7 \times 2.5 = 1.75$, and the herd swings for good, in turns of a little over $4 \times 2.5 = 10$ years.
:::

Test the statement at the edges. With no delay the product is zero, and no $r$ however large gives a swing. With slow growth the same delay does no harm, because little happens within one delay. The recipe for trouble is to grow a great deal before the brake is felt.

Above the border the small gap does not grow for ever. The term that we dropped comes back, and the brake can never take away more animals than there are. So the swing reaches a fixed size. @sec:a-loop-that-draws-itself gives such a swing its name.

::: check chk:f5-08-island-period
A population of voles has $r\tau$ a little above 1.57, and its number has a peak every 3 years. About how long is the delay? Which other cause of a swing every 3 years would you want to rule out?
:::

::: check chk:f5-08-same-balance
Two islands have the same $K$ and the same $r$. On one the brake is late. In which of these do the two islands differ for certain: the resting number, the speed of the first growth from a few animals, or the way they come to $K$?
:::
