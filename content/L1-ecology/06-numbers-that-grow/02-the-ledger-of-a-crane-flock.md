---
title: The ledger of a crane flock
---

A whooping crane, *Grus americana*, stands up to 1.5 m tall: a white bird with a red crown and long black legs. In winter one flock feeds on crabs and clams in the coastal marshes of Texas. In spring it flies north to breed in Canada, and in autumn it returns with its young [@cwsusfws2005]. The counts go back to the winter of 1938, and people could do one thing more than count. A crane in its first winter still has rusty brown feathers, so they counted the young apart from the older birds.

That second number turns a list of totals into a ledger. A ledger is a book in which a shop writes what came in and what went out. In the winter of 1940 the flock had 26 birds. A year later it had 15, and 2 of them were young. How many birds had the flock lost in between?

The older birds of 1941 are survivors of 1940. There were 13 of them. So of the 26 birds of the year before, 13 were gone. Nobody counted 13 dead cranes. The number of lost birds is worked out from two counts, and you should always know which entries of a ledger are of this kind. Fill in the empty places of the next table before you look at @fig:l1-06-crane-ledger.

| Winter that begins in | Birds the winter before | Lost since then | Young | Total now |
| --- | --- | --- | --- | --- |
| 1939 | 18 | 3 | 7 | 22 |
| 1940 | 22 | 1 | 5 | 26 |
| 1941 | 26 | 13 | 2 | 15 |
| 1942 | 15 | ? | 4 | 19 |
| 1943 | 19 | ? | 5 | 21 |
| 1944 | 21 | ? | 3 | 18 |

::: figure fig:l1-06-crane-ledger {fig=l1-06-crane-ledger width=1 alt="A bar for each winter from 1938 to 1944. Each bar has a grey part for birds in adult plumage and an orange part for young birds on top: 14 and 4, 15 and 7, 21 and 5, 13 and 2, 15 and 4, 16 and 5, 15 and 3. Left of each bar from 1939 on, a dashed box shows the birds lost since the winter before: 3, 1, 13, 0, 3 and 6. The box of 1941 is by far the tallest."}
The first seven winters of the crane counts. Each bar is one count of the flock, with the older birds below and the young on top. The dashed boxes are the losses, worked out from two counts in a row. Data from [@prrip2007].
:::

The figure holds the answers: 0, 3 and 6. Look at the winter of 1941. The young were few, but the great change is in the dashed box. A total tells you that the flock got smaller. The ledger tells you that it did so by losing old birds. We come back to that winter in @sec:fifteen-cranes-and-after.

## Four doors

A population is like a room with four doors. Individuals come in by birth or by arrival, and they go out by death or by leaving. Ecologists call the arrivals **immigration** and the leaving **emigration**. One line of bookkeeping goes with this room:

$$ \text{next count} = \text{this count} + \text{births} - \text{deaths} + \text{arrivals} - \text{leavers} $$ {#eq:l1-06-ledger}

A population in which nobody arrives and nobody leaves is a **closed population**. The crane flock is close to one. It was the last wild flock after 1950, so no birds could join it from another one, and nearly all its members winter on the same coast. But a crane that spends one winter elsewhere looks like a death in this year and like a gift in the next.

The ledger shows this too. In 1945 the count was 17 birds. In 1946 there were 22 birds in adult plumage. That is a loss of minus 5, and no flock can lose minus 5 birds. Some cranes were missed in 1945, and the recovery plan says so [@cwsusfws2005]. An impossible entry is useful, because it shows how large the errors of the count can be.

## Births and deaths per head

Now divide by the number of birds, as we did for the fronds. The births per head $b$ are the young of a year divided by the birds of the winter before. The deaths per head $d$ are the lost birds divided by the same number. In a closed population the rest is one subtraction.

::: model mod:l1-06-closed-ledger (Growth of a closed population) {lean="none: bookkeeping, true by the meaning of births and deaths per head"}
Count the births per head $b$ and the deaths per head $d$ over the same time and against the same number of individuals. In a closed population the growth rate per head is their difference:
$$ r = b - d. $$ {#eq:l1-06-r-b-d}
The model leaves out arrivals, leavers, and every difference between individuals, such as age.
:::

::: example ex:l1-06-one-crane-year (The winter of 1943)
In the winter of 1942 there were 19 birds. A year later 3 of them were gone and 5 young had come. So $b = \frac{5}{19 \times \qty{1}{a}} = \qty{0.26}{a^{-1}}$, $d = \frac{3}{19 \times \qty{1}{a}} = \qty{0.16}{a^{-1}}$, and the difference is 0.10 per year.

A limit to check: if $b$ equals $d$, then $r$ is 0 and the number stays the same, although birds are born and die each year. A steady population is not one in which nothing happens.
:::

One year is noisy, so take many. The table below adds up all the ledgers from the winter of 1947 to that of 2005. In these 59 winters 614 young came and 419 birds were lost.

| Winters | Births per head and year | Deaths per head and year | Growth per head and year |
| --- | --- | --- | --- |
| 1947 to 1969 | 0.155 | 0.114 | 0.041 |
| 1970 to 2005 | 0.119 | 0.079 | 0.040 |

We worked these out from the printed counts [@prrip2007]. "Births" here means young that lived long enough to reach Texas. A chick that dies on the nesting ground or on the way is in neither column.

The growth stayed at 4 birds for each 100 in both periods. Yet the young became fewer for each head, and so did the losses. Suppose that the losses had stayed at 0.114 while the births fell to 0.119. Then $r$ would have been 0.005, and the recovery would almost have stopped. The recovery team drew the same conclusion from its own division of the years: the growth came mainly from fewer deaths, not from more young [@cwsusfws2005].

## When the other doors are open

For most populations the side doors matter. In the monitoring year 2000 to 2001 one wolf pack lived in the wild in Germany, in the east of the country [@dbbw2025]. Twenty-four years later there were 223 packs. Did one pack fill the country?

A total cannot say. But genes can, because an animal carries the marks of its parents. A team compared the DNA of 1,341 samples. It found the marks of a few founders, which Volume E1 calls a [[founder-effect]]. It also found several later arrivals from outside [@jarausch2021]. So the side door stayed open. How much each door gave in each year is a harder question than the total of 223 suggests.

Chapter 14, Patches on a map, asks how landscapes open and close such doors.

::: check chk:l1-06-which-door
Name the door for each event in a colony of swallows. (a) A chick hatches. (b) A hawk takes a swallow. (c) A young bird moves to the next village. (d) Three swallows from the next village build nests here.
:::

::: check chk:l1-06-counted-or-worked-out
In the ledger of the cranes, which of these numbers were counted and which were worked out: the total, the young, the lost birds? Why can a worked-out number be negative by mistake?
:::
