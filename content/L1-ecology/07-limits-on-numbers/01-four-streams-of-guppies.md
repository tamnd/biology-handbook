---
title: Four streams of guppies
---

A guppy, *Poecilia reticulata*, is a fish shorter than your finger. In Trinidad it lives in clear streams under the trees. In 2008 and 2009 biologists started new populations of guppies in four small streams. Then they came back each month for more than seven years. They marked the fish, let them go, and caught them again [@travis2023].

The streams filled. What changes for a fish when there are more fish around it?

## Sort the months by crowding

The numbers are public, 380 months in all [@travis2023]. For each stream, put the months in order from the emptiest to the most crowded, and cut the list into three parts. Then compare the first part with the last.

| Stream | Fish per m², emptiest third | Fish per m², fullest third | Young per female and month, emptiest | Young per female and month, fullest |
| --- | --- | --- | --- | --- |
| Caigual | 1.1 | 2.7 | 0.48 | 0.29 |
| Lower Lalaja | 1.1 | 2.9 | 0.45 | 0.19 |
| Taylor | 1.8 | 8.5 | 0.92 | 0.30 |
| Upper Lalaja | 1.0 | 4.3 | 0.67 | 0.21 |

"Young" here means young fish that were big enough to be marked for the first time. So the last two columns mix two things: how many young are born, and how many of them live until they are marked. In each of the four streams this number is lower in the crowded months, by a factor between 1.7 and 3.2.

Now the grown females. Out of 100 females of one month, how many are still alive in the next? In Upper Lalaja it was 87 in the emptiest third of the months and 88 in the fullest third. In the other streams there is no fall either (@fig:l1-07-guppy-crowding).

::: figure fig:l1-07-guppy-crowding {fig=l1-07-guppy-crowding width=1 alt="Two graphs with the number of fish per square metre from 0 to 9 along the bottom. Each has four lines of three dots, one line for each stream. Panel a, young for each female in a month: all four lines fall, for example in Taylor from 0.92 at 1.8 fish per square metre to 0.30 at 8.5. Panel b, share of the females alive a month later: all four lines run almost level between 0.77 and 0.89."}
Crowding in four streams. Each dot is the mean of about 30 months: the emptiest third, the middle third and the fullest third of the months of one stream. The lines only join the dots. (a) Each female has fewer young that live to be marked. (b) The survival of grown females does not fall. Calculated from the open data of @travis2023.
:::

So the answer to the first question of your prediction is: the young, and not the grown females. When the birth rate, the death rate or the growth of a body changes with the number of individuals on a given area, ecologists speak of **density dependence**. The density is the number of individuals per area, or per volume of water.

What does this do to the numbers? Count one month ahead.

::: example ex:l1-07-guppy-month (One month in Upper Lalaja)
*Step 1.* In the emptiest third of the months 0.867 of the females live to the next month, and each female has 0.668 marked young. About half of the young are females, so a female is replaced by $0.867 + 0.668/2 = 1.20$ females.

*Step 2.* In the fullest third the numbers are 0.879 and 0.212. This gives $0.879 + 0.212/2 = 0.985$ females.

*Conclusion.* With few fish the population grows by about 20 percent in a month. With many fish it shrinks by about 1.5 percent. The other three streams give the same picture: 1.10, 1.12 and 1.23 when empty, and 0.99, 0.98 and 0.98 when full.
:::

So a stream that is almost empty fills up, and a stream that is overfull loses fish. Somewhere between lies a density at which the population stays about level. Nothing in the stream aims at this density. Each young fish finds food or starves, and the level comes out of the sum.

## Is it crowding, or something else?

The months were not chosen by lot. In these streams the dry season brings more young and better survival [@travis2023]. If the dry season were also the season with few fish, the season could make our table look like crowding. The authors used models that allow for the season, and they still found the fall in all four streams.

The strongest test is to change the density by hand, so that the season falls on all places alike. An earlier experiment did this with wild guppies. In streams with few predators the numbers are held tightly within bounds, and crowding hits fish of some sizes much harder than others [@bassar2013].

::: evidence ev:l1-07-guppies (Does crowding cut the young, or the grown fish?)
*Question.* Fish numbers in a stream do not rise without end. Which part of the life of a guppy changes when the stream fills?

*Method.* Four populations were started in natural streams of Trinidad. For 7 to 8 years the fish were marked and caught again each month, and the density, the survival and the number of new young were estimated from the catches [@travis2023].

*Control.* Each stream is compared with itself in emptier and fuller months. There is no stream in which the density was held level.

*Result.* The number of young per female falls with density in all four streams. The survival of grown fish does not fall.

*Rules out.* Grown fish do not starve in crowded months in numbers that a monthly catch would show.

*Open.* The count of young mixes births with early deaths. Do crowded females have fewer young, or do more of the young die?
:::

## What do the fish compete for?

Nobody has to fight. One fish picks a small larva from a stone, and the next fish finds a bare stone. When individuals of one species use the same limited thing, and the use by one leaves less for the others, this is **competition within a species**. The limited thing is a limiting resource, as in Chapter 3, Limits. It can be food, light, water, a hole to nest in, or a place on a rock.

Competition within a species is one road to density dependence. It is not the only one. In a crowd a germ passes more easily from one body to the next, a hunter may turn to the prey that is common, and animals may move away. So "the birth rate falls with density" is what you measure, and "they compete for food" is one explanation of it.

Birds in nest boxes show how hard the second part can be. The great tit, *Parus major*, breeds in boxes in the woods of Europe. Christiaan Both hung boxes at two densities in one area. The pairs of the dense part had smaller clutches and lighter nestlings [@both1998]. This looks like proof. Later a team did a like test in eight plots, and the plots did not differ. Yet over the same 11 years the population became denser, and the mean clutch fell from 10.0 to 8.5 eggs [@nicolaus2009]. So a fall with density over the years is a pattern, and it does not name the cause.

::: check chk:l1-07-survival-or-young
In a lake the share of grown trout that live through a year is 0.6 with few trout and 0.6 with many. The number of yearlings per female falls from 3 to 1. Is this population density dependent? In which part of the life?
:::
