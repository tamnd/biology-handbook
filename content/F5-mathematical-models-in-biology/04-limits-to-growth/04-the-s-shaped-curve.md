---
title: The S-shaped curve
---

On paper we have a rule for the speed. In the flask we have amounts at given hours. To compare the two we need the amount at each moment, $N(t)$. In Chapter 3 the law of equal shares gave the curve of caffeine that fades from the blood. We shall find the same law hidden in the yeast.

## Ask for the free places

Do not ask how much yeast there is. Ask how many free places there are *for each unit of yeast*. Call this number $q$. With $K = 665$ and 174.6 units at hour 6, there are $665 - 174.6 = 490.4$ free places, and $q = 490.4 / 174.6 = 2.81$. Work it out for the hours around it, and divide each value by the one before:

| Hour | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|
| Yeast $N$ | 71.1 | 119.1 | 174.6 | 257.3 | 350.7 | 441.0 |
| Free places for each unit, $q$ | 8.35 | 4.58 | 2.81 | 1.58 | 0.90 | 0.51 |
| Divided by the value before | | 0.55 | 0.61 | 0.56 | 0.57 | 0.57 |

In each hour $q$ shrinks to a bit less than 0.6 of what it was. Equal shares in equal times: this is how caffeine leaves the blood. The amount of yeast follows a curve with a bend, but the free places for each unit fade by the simplest law we have.

*A recall of calculus.* To see how $q = K/N - 1$ changes when $N$ changes in time, we need two rules. The derivative of $1/N$ with respect to $N$ is $-1/N^2$. The chain rule multiplies this by the speed of $N$ itself. So $\dfrac{d}{dt}\,\dfrac{1}{N} = -\dfrac{1}{N^2}\,\dfrac{dN}{dt}$. The minus says that $1/N$ falls when $N$ rises.

::: derivation der:f5-04-solution (From free places to the curve) {lean="none: the result is stated as a proposition below"}
*Step 1. Write the equation with free places.* The free share is $1 - N/K = (K - N)/K$, so
$$ \frac{dN}{dt} = \frac{r\,N\,(K - N)}{K}. $$

*Step 2. Find the speed of $q$.* Use $q = (K - N)/N = K/N - 1$ and the recall above. The $K$ and one $N$ cancel:
$$ \frac{dq}{dt} = -\frac{K}{N^2} \cdot \frac{r\,N\,(K - N)}{K} = -r\,\frac{K - N}{N} = -r\,q. $$ {#eq:f5-04-free-places}

*Step 3. Use the solution that we know.* This is the law of equal shares of Chapter 3, with $r$ as the rate of loss. If $q$ is $q_0$ at the start, then
$$ q = q_0\,e^{-r t}, \qquad q_0 = \frac{K - N_0}{N_0}. $$

*Step 4. Go back to $N$.* From $q = K/N - 1$ follows $K/N = 1 + q$, and so $N = K/(1 + q)$:
$$ N(t) = \frac{K}{1 + \dfrac{K - N_0}{N_0}\,e^{-r t}}. $$ {#eq:f5-04-solution}
:::

Many books reach the same curve by splitting a fraction into two and taking logarithms. Math 3.0, Volume N1, shows that way.

::: proposition prop:f5-04-logistic-solution (The solution of the logistic equation)
Let $r > 0$ and $K > 0$, and let $0 < N_0 < K$. Then the function
$$ N(t) = \frac{K}{1 + \dfrac{K - N_0}{N_0}\,e^{-r t}} $$
obeys $dN/dt = r N (1 - N/K)$ at each time $t$, it has the value $N_0$ at $t = 0$, and it stays between $0$ and $K$.
:::

::: proof
Write $q(t) = \frac{K - N_0}{N_0}\,e^{-r t}$, so that $N = K/(1 + q)$. The derivative of $q$ is $-r q$. By the chain rule
$$ \frac{dN}{dt} = -\frac{K}{(1 + q)^2} \cdot (-r\,q) = r \cdot \frac{K}{1 + q} \cdot \frac{q}{1 + q}. $$
The first fraction is $N$. The second is $1 - \frac{1}{1 + q} = 1 - N/K$. So the equation holds. At $t = 0$ the exponential is 1, and $1 + \frac{K - N_0}{N_0} = K/N_0$, which gives $N(0) = N_0$. Since $N_0 < K$, the number $q(t)$ is above zero at each time. So $1 + q > 1$, and $N = K/(1 + q)$ lies above $0$ and below $K$.
:::

Is it the only curve with this start? Yes, and Math 3.0, Volume N4, has the theorem behind it with its proof. The formula also holds for a start above $K$. Then $q$ is below zero, and the curve comes down to $K$ from above.

## Reading the curve

Look at @eq:f5-04-solution at its two ends. Early on, the exponential term is large, the 1 beside it does not matter, and $N$ is close to $N_0 e^{rt}$ as long as $N_0$ is small beside $K$. Late, the exponential fades to nothing, and $N$ is close to $K$. It comes as close as you like and never touches it.

Between the two ends lies the bend. At half of $K$ there is one free place for each individual, so $q = 1$. Then $e^{r t} = q_0$, and

$$ t_{1/2} = \frac{1}{r} \ln \frac{K - N_0}{N_0}. $$ {#eq:f5-04-half-time}

This is also the moment of fastest growth, as the last section showed. Before it the curve bends up, after it the curve bends down, and the two arms have the same shape.

::: example ex:f5-04-yeast-times (Two questions to the yeast)
Take $r = \qty{0.53}{h^{-1}}$, $K = 665$ and the first reading $N_0 = 9.6$.

*When is the flask half full?*
$$ t_{1/2} = \frac{1}{r} \ln \frac{K - N_0}{N_0} = \qty{7.97}{h}. $$
The readings pass 333 between hour 7 (257.3) and hour 8 (350.7).

*How much yeast is there after twelve hours?* With $t = \qty{12}{h}$
$$ N = \frac{K}{1 + \frac{K - N_0}{N_0}\,e^{-r t}} = 595. $$
Carlson read 594.8. Do not be too impressed: at hour 3 the same formula gives 44.6 against a reading of 47.2, and at hour 9 it gives 421 against 441.
:::

@fig:f5-04-yeast-curve shows all of it. For the first three hours the two lines lie almost together, so a start tells nearly nothing about the ceiling. After that they part. The model follows 19 readings with a mean miss of 8 units, and it needs only two numbers that we read from a straight line. That is good. The next section asks what it is worth.

::: figure fig:f5-04-yeast-curve {fig=f5-04-yeast-curve width=1 alt="A graph of yeast against hours, from 0 to 18 and from 0 to 800. Nineteen dots rise slowly, then fast, then level off near 660. An S-shaped line runs close to the dots. Thin lines mark the ceiling K, 665, and half of K, 333, at hour 8.0, where growth is fastest. A dashed line, growth without a limit, leaves the dots after hour 4 and runs out of the graph at the top near hour 8.3."}
Carlson's yeast (dots) and the solution of the logistic equation (line) with $r = 0.53$ per hour, $K = 665$ and the first reading as the start. The dashed line is growth without a limit, with the same start and the same $r$.
:::

::: simulation sim:f5-04-logistic (Three ways to one curve) {sim=logistic}
The program `logistic` lets a population grow by $dN/dt = rN(1 - N/K)$. The numbers are made up: $r = 0.5$ for each hour, $K = 1000$ cells, and 10 cells at the start. The program follows the curve in three ways. It uses the closed solution, a careful rule that looks at the rate four times in each step, and straight steps. In a straight step the rate at the start holds for the whole step, as in a table that you fill by hand. It writes the results to `sims/F5/logistic/out/`. Half of the limit is there after 9.19 hours. The population then grows fastest, by 125 cells each hour. After 24 hours there are 999.4 cells. With steps of one hour, the straight steps are wrong by up to 189 cells, and the careful rule by 0.235 cells at most.

*What it leaves out.* The population has no chance in it, so half a cell counts too. The cells need no time to get used to the medium. The limit never changes, and the model does not say what runs out.

*What to change.* In the folder `sims`, run `go run ./F5/logistic -step 0.5`. Steps of half the length bring the two errors down to 98 and 0.0175 cells. Then run it with `-step 5 -hours 200` and your own `-out` folder, and look at the last column of `steps.csv`. Before you look, say if straight steps of five hours still come to rest at the limit.
:::

::: check chk:f5-04-half-time-start
You start a second flask with twice as much yeast, 19.2 units, and the same wort. When is it half full? Is this half of 7.97 hours?
:::

::: check chk:f5-04-ninety
At which value of $q$ does the population reach 90 percent of $K$? Use $q$ to say how long the way from half to 90 percent takes, in units of $1/r$.
:::
