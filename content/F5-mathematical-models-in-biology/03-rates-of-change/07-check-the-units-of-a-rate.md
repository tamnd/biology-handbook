---
title: Check the units of a rate
---

A student writes in a notebook that caffeine leaves the blood by the rule $dc/dt = -g$, with $g = 0.12$. The next student looks at it for five seconds and says: "That cannot be right." They know nothing about caffeine. What did they see?

They saw the units. On the left stands a concentration per time, milligrams per litre in each hour. On the right stands a number per hour. The two can never be equal, as three kilometres can never equal two days. A letter is missing, the $c$.

## Each term has the same units

In a rate equation every term is a flow into or out of the same box. So every term must have the units of the box, divided by time. Test the equation of the egrets:

| Term | What it is made of | Its units |
|---|---|---|
| $dx/dt$ | birds over hours | birds per hour |
| $k$ | birds that arrive in each hour | birds per hour |
| $g\,x$ | per hour, times birds | birds per hour |

All three agree. (In the international system a count has no unit of its own [@bipm2019]. For the check, treat "birds" as a unit all the same. It catches more mistakes.)

::: definition def:f5-03-dimensional-check (Dimensional check) {lean="none: a rule about units, which the types of numbers in the proofs do not carry"}
A **dimensional check** of an equation asks three things. Do all terms that are added or set equal have the same units? Is everything that stands in an exponent or a logarithm a pure number? And does each parameter have the unit that its sentence in words gives it? An equation that fails one of these is wrong. An equation that passes may still be wrong.
:::

The second question finds a common mistake. In $e^{-g t}$ the exponent is a rate per hour times hours, a pure number. If you write $e^{-g}$, the exponent has the unit "per hour", and the answer would change when somebody measures time in minutes. For the same reason we took the logarithm of $c/c_0$ and not of $c$. The unit must also go with the number: 0.12 per hour is 0.002 per minute.

## What the units can tell before you compute

How long do the egrets need to come near their level when the field is empty at the start? The answer can only depend on the two parameters: $k$ in birds per hour and $g$ in "per hour". Try to build a time from them. The unit "birds" is only in $k$, and nothing is there to cancel it. So $k$ cannot be in the answer, and what remains is $1/g$. Every time that belongs to this process is a pure number times $1/g$: the half-time is 0.693 times $1/g$, and the time to 95 percent of the level is 3.0 times $1/g$.

But look at the condition. If you ask when the hundredth bird arrives, the number 100 brings birds into the question, and the answer does depend on $k$. The argument is as good as your list of everything that matters.

## What the check cannot find

::: pitfall pit:f5-03-units-are-not-enough (Right units, wrong equation)
The check does not see a pure number, a sign or a wrong story. $dx/dt = k + g\,x$ passes it, though the sign is wrong. $t_{1/2} = 1/g$ passes it, though the factor $\ln 2$ is missing. And $dc/dt = -m$ passes it for caffeine when $m$ is in milligrams per litre per hour, though caffeine is lost by equal shares. The first two you find with a number. The third you find only with data.
:::

::: check chk:f5-03-find-the-fault
Which of these can be right by their units? The letter $x$ counts birds, $k$ is birds per hour, $g$ is per hour and $t$ is a time. (a) $dx/dt = k - g$. (b) $x = (k/g)\,e^{-g t}$. (c) $x = k\,e^{-t}$.
:::
