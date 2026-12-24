---
title: What doubling means
---

Doubling has a clean arithmetic, and the whole chapter rests on it. Start with one cell and let it double in each step of time. After one step there are 2 cells, after two steps 4, after three steps 8. After $n$ steps the count is 2 multiplied by itself $n$ times, which is written $2^n$. So the rule is as short as a rule can be: after $n$ doublings, a starting number $N_0$ becomes

$$ N = N_0 \, 2^n. $$

Growth of this kind, where a quantity is multiplied by the same factor in each equal step of time, is [[exponential-growth>]]. The factor here is 2 and the step is one doubling, but the shape is the same whether the factor is 2 for a bacterium, 1.02 for money at interest, or a tenth for something that shrinks. The mark of it is that the rise feeds on itself: the bigger the number, the faster it grows, because each step multiplies whatever is already there.

The time one doubling takes has a name. The **doubling time**, written $t_d$, is the time a growing quantity needs to double. For *E. coli* in rich food it is about 20 minutes. For a culture of human cells in a dish it is about a day. For the number of people on Earth, through the fastest years of the last century, it was about 40 years. The doubling time is a property of the thing and its conditions, and like every number in this book it means little without the condition attached: 20 minutes, yes, but only in rich food at body heat.

Once you have the doubling time, counting the doublings is simple. In a time $t$, the number of doublings is the time divided by the doubling time, $n = t / t_d$. For *E. coli* at $t_d = \qty{20}{min}$, one hour holds $n = \qty{60}{min} / \qty{20}{min} = 3$ doublings, and one day holds $n = \qty{1440}{min} / \qty{20}{min} = 72$ doublings.

::: estimate est:f1-12-doublings-a-day (How many doublings in a day?)
A day is $\qty{24}{h} = \qty{1440}{min}$. At a doubling time of $t_d = \qty{20}{min}$ the number of doublings in a day is

$$ n = \frac{t}{t_d} = \frac{\qty{1440}{min}}{\qty{20}{min}} = 72. $$

So a single cell becomes $2^{72}$ cells in a day, if nothing slows it. That is about $5 \times 10^{21}$ cells, a few thousand times the number of stars thought to lie in the observable universe. In one day. From one cell.
:::

The step from $2^{72}$ to a feel for the number uses one fact worth holding by heart: $2^{10} = 1024$, which is close to a thousand, $10^3$. So ten doublings multiply a number by about a thousand, and every further ten doublings by a thousand again. Twenty doublings give about a million, thirty about a billion, and so on: each block of ten doublings adds three zeros. This is the bridge between counting in doublings, which life does, and counting in powers of ten, which the page does, and @sec:the-132-doublings walks across it to reach the Earth.

@fig:f1-12-exponential shows why the rise fools the eye. On an ordinary straight axis, where equal steps mean equal amounts, the curve of $2^n$ lies flat and dull along the bottom for most of its length and then, near the end, leaps almost straight up. Nothing seems to happen, and then everything happens at once. On a logarithmic axis, where equal steps mean equal factors, the same growth is a straight line that climbs at a steady angle, because each doubling adds the same height. The two pictures are of the same numbers. The straight axis hides the early growth and shocks you at the end; the logarithmic axis shows the growth as the steady, relentless thing it is from the start.

::: figure fig:f1-12-exponential {fig=f1-12-exponential width=0.95 alt="Two panels side by side, each showing the number of cells against the number of doublings from zero to twenty. In the left panel the vertical axis is an ordinary straight scale of cell number. The curve hugs the bottom, almost flat, until about the fifteenth doubling, then shoots almost vertically to the top right corner. In the right panel the vertical axis is logarithmic, marked at one, a thousand and a million. The same growth is now a straight line climbing steadily from bottom left to top right at a constant angle. A caption notes that both panels show the same numbers. The picture shows that a straight axis hides exponential growth until it suddenly leaps, while a logarithmic axis reveals it as a steady straight climb."}
The same doubling growth on two axes. Left, an ordinary straight scale: the curve lies flat, then leaps near the end, which is how exponential growth fools the eye. Right, a logarithmic scale: the same numbers form a straight line, one step up for each doubling, which shows the growth as steady from the start. Read every growth curve on a logarithmic axis before you trust your eye.
:::

::: check chk:f1-12-two-to-the-n
After $n$ doublings, by what factor is a starting number multiplied? Use the rule to find how many cells one cell becomes after 10 doublings and after 20, and say which round power of ten each is near.
:::

::: check chk:f1-12-doubling-time
What is a doubling time? Give the doubling time of *E. coli* in rich food, and use it to work out the number of doublings in six hours.
:::
