---
title: Less fishing, more sharks
---

Go back to the harbour. A net does not ask who eats whom. It brings up sardines and sharks together. When the war kept the boats in port, both had peace. The model must now say who gains by that.

## The averages do not depend on the loop

The numbers go up and down, so ask for the mean over one whole turn. A short trick gives it.

::: derivation der:f5-09-averages (The mean over one turn)
Divide @eq:f5-09-prey by $x$ and use @eq:f5-09-log. The growth per head is
$$ \frac{d}{dt} \ln x = a - b y. $$
Add this up over one turn of length $T$. On the left you get $\ln x$ at the end less $\ln x$ at the start. The run is back where it began, so this is zero. On the right you get $aT$ less $b$ times the sum of $y$ over the turn. Hence
$$ 0 = aT - b \int_0^T y \, dt, \qquad \text{so the mean of } y = \frac{1}{T} \int_0^T y \, dt = \frac{a}{b}. $$ {#eq:f5-09-mean}
The same steps with @eq:f5-09-hunter give the mean of $x$ as $c/d$.
:::

So the averages are the resting numbers, on a small loop as on a large one. Our run from 100 hares has the means 50.0 and 20.0. The run from 150 hares has them too.

## Now put the net in

Let boats take a share $f$ of the prey and the same share $f$ of the hunters per year. Then each kind has one more loss per head:

$$ \frac{dx}{dt} = (a - f) x - b x y, \qquad \frac{dy}{dt} = d x y - (c + f) y. $$ {#eq:f5-09-fishing}

These are the old equations with other numbers: $a$ has become $a - f$, and $c$ has become $c + f$. So all we know still holds, as long as $f$ is below $a$. The means are now

$$ \bar{x} = \frac{c + f}{d}, \qquad \bar{y} = \frac{a - f}{b}. $$ {#eq:f5-09-fished-means}

Read the signs. Fishing raises the mean of the prey and lowers the mean of the hunters. Peace does the reverse: fewer prey and more hunters. Volterra found this and called it a law [@volterra1926].

::: example ex:f5-09-war (A made-up sea)
Take $a$ as 1.0 and $c$ as 0.5 per year, $b$ as 0.2 and $d$ as 0.05, with fish in tonnes per square kilometre. With $f$ at 0.3 per year the means are $0.8/0.05 = 16$ of prey and $0.7/0.2 = 3.5$ of hunters. The hunters are $3.5/19.5 = 0.18$ of all fish.

In the war $f$ falls to 0.1. The means become $0.6/0.05 = 12$ and $0.9/0.2 = 4.5$. The hunters are now $4.5/16.5 = 0.27$ of all fish. If boats take the same share of both kinds, the market shows this too: 18 percent before and 27 percent after.
:::

::: simulation sim:f5-09-predprey (Hunters behind their prey) {sim=predprey}
The program `predprey` solves the equations of Lotka and Volterra for prey and hunters. All its numbers are made up. At rest there are 500 prey and 50 hunters, and the start is 1,000 prey and 50 hunters. The program writes both numbers in time to `sims/F5/predprey/out/`. One round takes 9.23 years. The prey go from 203 to 1,000, the hunters go from 27 to 83, and their peak comes 1.69 years after the peak of the prey. The means over one round are 500 prey and 50 hunters, the level at rest. One quantity, $V$ in the program, must stay the same along a round. In 40 years it changes by less than one part in a billion, and this shows that the program solves the equations well.

*What it leaves out.* The prey have no limit of their own, and hunters never get full. Any push moves both species to a new round, and nothing brings them back. Real numbers are whole, so a few hunters can die out by bad luck.

*What to change.* In the folder `sims`, run `go run ./F5/predprey -prey 3000`. The round takes 12.67 years, the prey fall to 7.5 and the hunters to 4.0, but both means stay the same. Then run it with `-fishing 0.2`, which takes the same share of both species. Before you look, say which of the two has a higher mean than before.
:::

Why is it so? In the model each kind is held by the other. To have a birth for each death, the hunters need a fixed amount of prey. When the net kills hunters as well, those left must eat better, so there must be more prey. The gain of the prey from fewer hunters is larger than what the net takes. @fig:f5-09-fishing sets the markets beside the model.

::: figure fig:f5-09-fishing {fig=f5-09-fishing width=1 alt="Panel a: the share of sharks and rays from 1910 to 1923, filled dots for Trieste and open squares for Fiume, with 1914 to 1918 shaded. Fiume rises from 12 to 36 percent in 1918 and falls to 11, Trieste goes from 6 up to 20 in 1919 and back to 10. Panel b: a loop round 16 of prey and 3.5 of hunters for much fishing, and one round 12 and 4.5 for little."}
(a) The share of selachians in two harbours, with the war shaded. Data from [@volterra1931]. (b) The model: with less fishing the middle of the loop moves to fewer prey and more hunters. Made-up numbers.
:::

## Does the market prove it?

In Fiume the mean share for 1915 to 1918 was 25 percent, and for 1920 to 1923 it was 14. In Trieste it was 10 percent in the four years before the war and 13 in 1915 to 1917. The direction is right. That is something, because the guess of common sense was "no change".

But look again, as critics soon did.

- **A share is not a number.** The table does not say that there were more sharks in the sea.
- **The boats changed.** In a war other boats go out, to other places, with other nets.
- **There are few numbers from before.** Fiume has none, and the Venice of 1905 stands without neighbours.
- **The loop itself does not show.** The means are for a whole turn, and nobody knows the length of a turn in that sea.

D'Ancona himself came to doubt the reading of the statistics, and Volterra looked for better tests in the years after 1936 [@ginoux2018]. So the fish gave birth to the model, and they do not prove it.

::: check chk:f5-09-more-boats
In the made-up sea, fishing rises to $f = 0.5$ per year. Find both means. What happens to the hunters if $f$ reaches 1.0?
:::
