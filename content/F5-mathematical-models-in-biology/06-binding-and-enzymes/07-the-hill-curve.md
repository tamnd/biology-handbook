---
title: The Hill curve
---

*Escherichia coli* swims with thin screws, and at the foot of each a motor turns. When the motors turn one way, the cell swims in a line. When one turns the other way, the cell tumbles. A small protein, called CheY-P in its active form, binds to a ring at the foot of the motor and tells it which way to turn. If the ring were one cup, it would be 10 percent full when $L/(K_\mathrm{d} + L) = 0.1$, which is at $L = K_\mathrm{d}/9$. It would be 90 percent full at $L = 9 K_\mathrm{d}$. From one to the other the signal would have to rise $9 \times 9 = 81$ times.

Philippe Cluzel and co-workers measured the signal and the motor in the same cell. The motor went from nearly always one way to nearly always the other when the signal rose by about a half [@cluzel2000]. What kind of curve does that?

## A curve with a second number

Take the input $x$ of the curve of binding and raise it to a power $n$ before you use it.

::: definition def:f5-06-hill-function (Hill function) {lean="none: the name of a formula; its proposition is the part to prove"}
Let $n$ and $K_\mathrm{half}$ be above zero. The **Hill function** with the exponent $n$ and the half point $K_\mathrm{half}$ is
$$ h(x) = \frac{x^n}{K_\mathrm{half}^n + x^n}, \qquad x \ge 0. $$ {#eq:f5-06-hill}
:::

A small table of $h$ comes first, and @fig:f5-06-hill-curves draws it.

| $x/K_\mathrm{half}$ | $n = 1$ | $n = 2$ | $n = 4$ |
| ---: | ---: | ---: | ---: |
| 0.5 | $0.5/1.5 = 0.33$ | $0.25/1.25 = 0.20$ | $0.0625/1.0625 = 0.06$ |
| 1 | 0.50 | 0.50 | 0.50 |
| 2 | $2/3 = 0.67$ | $4/5 = 0.80$ | $16/17 = 0.94$ |

At the half point the value is one half, whatever $n$ is. Below it, a higher power makes the value smaller; above it, larger. With $n = 1$ it is the curve of binding and of Michaelis and Menten. With a large $n$ it is close to a step.

::: figure fig:f5-06-hill-curves {fig=f5-06-hill-curves width=1 alt="Curves for n equal to 1, 2, 4 and 10, all through 0.5 at the half point. a: input 0 to 4 on a plain axis; the curve for 10 is close to a step. b: input 0.01 to 100 on a logarithmic axis, with dots at 0.1 and 0.9 and, above, bars of that width with 81, 9, 3 and 1.55 times."}
Hill functions. (a) On a plain axis. (b) On a logarithmic axis. Dots mark 10 and 90 percent; the bars above say how many times the input must rise from one to the other.
:::

## How steep is steep?

Ask by what factor the input must rise to take the output from 10 to 90 percent.

::: proposition prop:f5-06-hill-81 (The factor from ten to ninety percent)
Let $n > 0$ and $K_\mathrm{half} > 0$, and let $h$ be the Hill function of @eq:f5-06-hill. Then there is exactly one input $x_{10}$ with $h(x_{10}) = 0.1$ and exactly one input $x_{90}$ with $h(x_{90}) = 0.9$, and
$$ \frac{x_{90}}{x_{10}} = 81^{1/n}. $$
:::

::: proof
Write $z = (x/K_\mathrm{half})^n$. Divide top and bottom of $h$ by $K_\mathrm{half}^n$, and you get $h = z/(1 + z)$. Then $1 - h = 1/(1 + z)$. Divide the first by the second:
$$ \frac{h}{1 - h} = z = \Big(\frac{x}{K_\mathrm{half}}\Big)^n. $$ {#eq:f5-06-odds}
For $h = 0.9$ the left side is $0.9/0.1 = 9$. For $h = 0.1$ it is $0.1/0.9 = 1/9$. The power $n$ of a positive number has exactly one positive root, so
$$ x_{90} = K_\mathrm{half}\,9^{1/n}, \qquad x_{10} = K_\mathrm{half}\,9^{-1/n}. $$
Divide one by the other. The half point cancels, and $9^{1/n} \times 9^{1/n} = 81^{1/n}$.
:::

Test it. For $n = 1$ the factor is 81, as we found for one cup. For $n = 2$ it is 9, and for $n = 4$ it is 3. For larger and larger $n$ it goes to 1, and the curve becomes a step.

::: example ex:f5-06-motor-factor (The factor of the motor)
The curve of the motors in single cells had $n = 10.3$ [@yuan2013]. The factor is $81^{1/10.3} = 1.53$. That answers the second question of the chapter opening: the signal must rise by about a half.
:::

## Where can such a power come from?

Suppose that $n$ ligands jump on a receptor and leave it all at once. Then the flow in is $k_\mathrm{on} L^n (R_\mathrm{T} - C)$, and the steps of @der:f5-06-level give @eq:f5-06-hill with $K_\mathrm{half}^n = k_\mathrm{off}/k_\mathrm{on}$.

But four molecules do not meet at one point in one moment. In truth ligands bind one after the other, and a bound one makes it easier for the next. This is [[cooperative-binding>]], and Volume M1 shows it on [[haemoglobin>]]. That protein binds four oxygens, and its curve is less steep than $n = 4$.

Archibald Hill made up the formula in 1910 for this curve of the blood. The aim was to see if such an equation fits the data, and not "to base any direct physical meaning on *n* and *K*" [@hill1910]. The Hill function is a good ruler for steepness. It is not a picture of a mechanism. Albert Goldbeter and Daniel Koshland showed in 1981 that two enzymes that work against each other can also give a steep curve, with no cooperative binding at all [@goldbeter1981].

## An average is flatter than its parts

Is 10.3 the exponent of one motor? Junhua Yuan and Howard Berg looked again.

::: evidence ev:f5-06-motor (How steep is one motor?)
*Question.* Do all motors have the curve with the exponent 10, or is it the average of steeper ones?

*Method.* The ring of a motor slowly gains and loses parts, and this moves its half point. Yuan and Berg used cells that cannot adjust their signal. They changed the signal in steps with a substance that the cells sense, and read each motor before its ring had time to change [@yuan2013].

*Control.* They kept apart motors with less and with more of the ring protein.

*Result.* The exponents of the two groups were $16.5 \pm 1.8$ and $20.7 \pm 1.6$, with half points of 3.28 and \qty{3.12}{µmol/L}.

*Rules out.* That 10 is the steepness of one motor with a fixed ring. The older cells had rings of different sizes, so the older curve mixed motors with different half points.

*Open.* How the parts of the ring pass on what one of them feels is still under study.
:::

::: example ex:f5-06-five-motors (Five steep curves, one flat average)
In an example with made-up numbers, five motors all have the exponent 20. Their half points are 2.5, 2.8, 3.1, 3.4 and \qty{3.7}{µmol/L}. Add the five Hill functions and divide by five. The average passes 10 percent at 2.46 and 90 percent at 3.79. The factor is $3.79/2.46 = 1.54$. Solve $81^{1/n} = 1.54$ with logarithms: $n = \ln 81/\ln 1.54 = 4.394/0.432 = 10.2$. Five curves with the exponent 20 look like one with the exponent 10.
:::

So if you measure many cells in one tube and get a gentle curve, single cells may still be sharp switches. In Chapter 7, Switches, the Hill function comes back inside a loop. There a gentle curve and a steep one lead to different fates.

::: check chk:f5-06-hill-half
A Hill function has the exponent 3 and the half point 10. What is its value at 10, and what is it at 20?
:::

::: check chk:f5-06-hill-factor-three
By which factor must the input rise from 10 to 90 percent when $n = 3$? What is the exponent when the factor is 5?
:::
