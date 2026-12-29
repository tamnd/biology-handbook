---
title: Exercises
---

One star means a short problem, and three stars mean a small project.

::: exercise exr:l1-07-which-depend {level=1 kind=context}
Does the birth rate or the death rate depend on density? Say also when you cannot tell.

1. A late frost kills 40 percent of the bees in a small colony and 40 percent in a large one.
2. On a cliff with few birds each pair has a ledge. On a full cliff one pair in three has none and does not breed.
3. In a wet year there are many frogs and each female lays many eggs. In a dry year there are few frogs and each female lays few.
4. A gut worm is found in 10 percent of the lambs in years with few sheep and in 60 percent in years with many.
:::

::: exercise exr:l1-07-frog-table {level=1 kind=computation}
In an example with made-up numbers, each frog of a pond has 0.8 young per year that live to be grown. In an almost empty pond the death rate is 0.2 per frog and year, and each frog adds 0.002.

1. Make a table with the births per frog, the deaths per frog and the growth of the pond for 50, 100, 150, 200 and 300 frogs.
2. At which number are births and deaths equal?
3. At which number of the table does the pond gain most, and how many frogs per year are that?
:::

::: exercise exr:l1-07-read-three-views {level=1 kind=data}
Read these answers from @fig:l1-07-logistic. Do not calculate.

1. How many births and how many deaths per snail and year are there at 60 snails?
2. How many snails does the pond gain per year at 20 snails, and at which other number does it gain the same?
3. When does the number pass 50? What is special about the curve in (c) at this moment?
:::

::: exercise exr:l1-07-moth-by-hand {level=1 kind=computation}
Take the rule with a delay of one year from @sec:a-moth-every-nine-years: factor 2 when last year's number is below 50, factor 1 from 50 to 100, and factor one half above 100. Start with 30, after a year with 30.

1. Write the numbers for the next nine years.
2. How many years are there from one peak to the next?
3. What does the same rule give without the delay?
:::

::: exercise exr:l1-07-lower-lalaja {level=2 kind=data}
In Lower Lalaja the three thirds of the months had these means [@travis2023].

| Fish per m² | Marked young per female and month | Share of females alive a month later |
| --- | --- | --- |
| 1.14 | 0.447 | 0.891 |
| 2.00 | 0.281 | 0.873 |
| 2.89 | 0.185 | 0.892 |

1. By how many females is one female replaced in a month? Take half of the young as females.
2. Join the second and the third point with a straight line. At which density is the replacement exactly 1?
3. Name two reasons why the number of fish does not stay there.
:::

::: exercise exr:l1-07-seal-forecast {level=2 kind=computation}
Use the fit of @sec:the-seals-come-back: 840 seals in 1978, $K = 5{,}300$ and $r = 0.18$ per year.

1. How many seals ashore does the model give for 1993 and for 2009?
2. The curve without a limit starts from 1,203 seals in 1978 and grows with the rate 0.074 per year. What does it give for the same two years?
3. In 1993 there were 4,524 seals ashore [@huber2002]. Which curve is nearer, and is this one count enough to choose?
4. Which of the two years is the better test, and why?
:::

::: exercise exr:l1-07-sheep-forecast {level=2 kind=data}
The falling line in @fig:l1-07-sheep says that $N$ sheep become, one year later, $N$ times $e^{1.223 - 0.000691N}$.

1. What does the line give for the August after a count of 1,300 sheep? What does it give after 2,208 sheep?
2. After 2,208 sheep the next count was 2,058. By how many sheep was the line wrong?
3. In August 2023 there were 1,854 sheep [@soayreports2023]. Give the forecast for August 2024, and a range that you would bet on.
4. Name two things that you would measure beside the number of sheep to make a better forecast.
:::

::: exercise exr:l1-07-snails-for-sale {level=2 kind=derivation}
People take a fixed number $H$ of snails each year from the pond of @sec:a-first-model-of-a-limit, with $r = 1$ per year and $K = 100$. The growth of the pond is then $N(1 - N/100) - H$.

1. Take $H = 30$. Show with @prop:l1-07-fastest-at-half that the number falls, whatever it is.
2. Take $H = 20$. Find the two numbers of snails at which the growth is 0.
3. The pond has 100 snails when people begin to take 20 a year. Where does the number go? What happens if a hard winter first leaves only 25 snails?
4. The largest catch that can last is called the [[maximum-sustainable-yield>]]. How large is it here? Why would you not advise anybody to take so many?
:::

::: exercise exr:l1-07-both-lines {level=2 kind=derivation}
In a pond the births per head are $b - \beta N$ and the deaths per head are $d + \delta N$. All four numbers are above 0, and $b$ is larger than $d$.

1. Show that the growth per head is $r(1 - N/K)$ with $r = b - d$ and $K = (b - d)/(\beta + \delta)$.
2. Calculate $r$ and $K$ for $b = 1.5$, $d = 0.5$, $\beta = 0.004$ and $\delta = 0.006$ per year.
3. The count of the snails follows the logistic curve closely. Can you tell from it whether births fall or deaths rise?
:::

::: exercise exr:l1-07-moth-calendar {level=2 kind=estimation}
Esper and co-workers found 123 outbreaks of the larch budmoth between the years 832 and 1981 [@esper2007].

1. Estimate the mean gap from the first and the last year, and compare it with 9.3 years.
2. The next brown summers after 1981 came in 2017 [@buntgen2020]. About how many outbreaks are missing?
3. In the whole record the longest gap was 20 years. Is a gap of 36 years a good reason to think that something changed? What would you still ask about the record?
:::

::: exercise exr:l1-07-judge-deer {level=2 kind=context}
A newspaper writes about an example with made-up numbers: "Deer in free fall! Only 3,100 of the 5,000 deer in the park are left after last winter. Without feeding, they will be gone in two years." In the first five of the ten years before, the counts were 3,400, 4,600, 3,900, 4,800 and 3,300. Then came 4,500, 4,900, 3,500, 4,400 and 5,000.

1. What did the number do after each of the three lowest counts in the list?
2. Which cause does the paper leave out? Write a better headline.
3. What would you want to see before you accept that this time is different?
:::

::: exercise exr:l1-07-caddis-streams {level=3 kind=data}
Larvae of the caddisfly *Zelandopsyche ingens* live in small streams in New Zealand and eat dead leaves. In three streams people added larvae, in three they took larvae out, and in three they changed nothing. The numbers are larvae in 200 m of stream before the change, after it, and in the next generation [@mcintosh2022].

| Stream | Change | Before | After | Next generation |
| --- | --- | --- | --- | --- |
| Affluent | added | 898 | 1,728 | 3,266 |
| Last | added | 240 | 432 | 139 |
| Sugarloaf | added | 191 | 573 | 185 |
| Moss | taken out | 651 | 459 | 239 |
| Poverty | taken out | 1,368 | 538 | 2,915 |
| Reservoir | taken out | 805 | 423 | 1,148 |
| Bill | none | 292 | 292 | 700 |
| Bob | none | 128 | 128 | 214 |
| Middle Bush | none | 758 | 758 | 6,348 |

1. For each stream divide the next generation by the number after the change. Compare the three groups.
2. Suppose that nothing depended on density. What would you expect in part 1? What do you see?
3. Grown caddisflies fly, and they can lay eggs in another stream. How could this make the change disappear with no density dependence at all? How would you test it?
4. Look at the three streams without change. What do they say about the size of the experiment?
:::

::: exercise exr:l1-07-cress-boxes {level=3 kind=context}
Plan an experiment on a window sill that shows whether crowded cress seedlings die more often, or grow less, or both. You have twelve equal boxes, one bag of soil, a bag of seed and a kitchen scale that reads to 0.1 g.

1. Choose the densities, the number of boxes for each, and their places on the sill.
2. What do you count, and on which days? What do you weigh at the end?
3. Draw the graph that you expect if the total mass levels off.
4. A friend finds few plants alive in the crowded boxes and says that the seeds were bad. Which count of yours answers this?
:::

::: exercise exr:l1-07-false-pull {level=3 kind=estimation}
In a wood there are always exactly 1,000 beetles. A student does not know this and counts them once a year for 12 years. Each count is wrong by chance: throw a coin twice. Two heads give 1,200, two tails give 800, and one of each gives 1,000.

1. Make the 12 counts with coins. After a count of 1,200, how often did the next count fall? After 800, how often did it rise? Which shares do you expect in the long run?
2. The student concludes that the beetles have a strong density dependence. What is the mistake?
3. What does this mean for the 19 of 21 sheep years in @sec:sheep-and-winters?
:::

::: exercise exr:l1-07-two-advisers {level=3 kind=context}
A village has planthoppers in the rice for the second year. Adviser A says: "The insects come back because the spiders are dead. Do not spray in the first weeks." Adviser B says: "The poison makes the insects lay more eggs. Change to another one."

1. Which findings in @sec:a-rice-field-without-spiders support A, and which support B?
2. For each adviser, name one weak point in that evidence.
3. The village can set aside eight fields for a year. Write a plan of at most six sentences that would help it to choose.
:::
