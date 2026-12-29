---
title: Once or many times
---

In a clear stream far from the sea hold two sockeye salmon (*Oncorhynchus nerka*), red, thin and torn at the fins. The female digs a hollow in the gravel with its tail, lays, and covers the eggs. Within days both are dead, and their bodies lie on the stones. The females of all five species of Pacific salmon of North America breed once in their lives [@fisher2026].

In a river of Europe part of the Atlantic salmon go back to the sea after spawning, feed, and come again. Why does one of two related fish put everything into one season?

Biologists call an organism that breeds once and dies *semelparous*, and one that can breed many times *iteroparous*. Most named animals breed many times. A review of 2026 counts about 5,000 species of animals that are known to breed once, out of about one million named species, or half a percent [@fisher2026].

## A riddle from 1954

You might think that breeding many times must be far better. In 1954 Lamont Cole showed with a small sum that the gain can be tiny [@cole1954; @hughes2017]. Take two made-up kinds of organism in which there are no accidents and each young is mature after one year. The first kind has 3 young and dies. The second has 2 young each year and lives on.

| Year | Breeds once, 3 young | Breeds each year, 2 young |
| --- | --- | --- |
| 0 | 1 | 1 |
| 1 | 3 | 2 + 1 = 3 |
| 2 | 9 | 6 + 3 = 9 |
| 3 | 27 | 18 + 9 = 27 |

The two columns are the same. The parent that lives on counts for one individual in the next year, and so does one more young. So a life of any length is worth as much as *one* extra young in the single brood. A fish with thousands of eggs should easily find the food for one more. Then why does not every organism breed once and die?

## Put death back in

The sum left out death. Eric Charnov and William Schaffer put it back in 1973 [@charnov1973; @hughes2017]. Let $s_j$ be the chance that a young lives through its first year, and $s_a$ the chance that an adult lives to the next breeding season. The first kind has $B$ young once. The second has $m$ young each year.

After one year a parent of the first kind has left $s_j B$ mature offspring. A parent of the second kind has left $s_j m$ mature offspring, and with the chance $s_a$ it is still there itself. The two do equally well when

$$ s_j B = s_j m + s_a. $$

Divide both sides by $s_j$ and move $m$ to the left:

$$ B - m = \frac{s_a}{s_j}. $$

The number of extra young that pays for dying is the survival of an adult divided by the survival of a young one. Cole's case has $s_a = s_j = 1$, and the answer is 1, as in the table.

::: example ex:l1-05-break-even (How many extra young?)
@fig:l1-05-once-or-many shows three cases with made-up numbers. Case A is the one of Cole: $1/1 = 1$ extra young.

Case B is an adult in a safe place with young in danger: $s_a = 0.8$ and $s_j = 0.1$. It needs $0.8/0.1 = 8$ extra young. With $m = 5$ the single brood must hold 13. Check it: $0.1 \times 13 = 1.3$ on one side, and $0.1 \times 5 + 0.8 = 1.3$ on the other.

Case C is an adult in danger with young in fair safety: $s_a = 0.2$ and $s_j = 0.4$. It needs $0.2/0.4 = 0.5$ extra young. A parent that gains one young by giving up its later life does better if it breeds once.
:::

::: figure fig:l1-05-once-or-many {fig=l1-05-once-or-many width=1 alt="Two panels. Panel a, two lives as lines of time: the upper fish has one large heap of eggs and lies dead beside it; the lower fish has three small heaps and lives on after the first two. Panel b: a line rises from the origin. The axis below is the chance of an adult to live a year divided by that of a young one, the axis at the left the number of extra young. Above the line breeding once leaves more, below it breeding many times. Dots on the line: C at 0.5, A at 1 and B at 8."}
Once or many times. (a) Two lives as a drawing: one large brood and death, or several smaller broods. (b) The line of the model. A parent that gains more extra young than the line says leaves more offspring when it breeds once. The dots are the three made-up cases of the text.
:::

In words: when adults die often whatever they do, one great effort does well. When adults are safe and young are in danger, a parent that stays and tries again does well.

## Fish, giant herbs and a bamboo

What does this say about the salmon? Look at the way home. Salmon species that breed once use more than 70 percent of their store of energy for the way and for breeding. In those that breed again it is less than 60 percent. Populations with a long way to the gravel breed once, and repeated breeders have a short way [@fisher2026]. A long, hard climb lowers $s_a$: few fish would come back a second time even if they kept a reserve. This fits the rule, but it is a comparison of species that differ in many things.

The line between the two kinds is not sharp. A few Chinook salmon, which mostly breed once, have bred in two or three more seasons [@hughes2017]. In small marsupials of the genus *Antechinus* all males die after a few weeks of mating, and the females can live on [@fisher2026].

Plants give a second natural experiment. On Mount Kenya the giant *Lobelia telekii* flowers once and dies, and its relative *Lobelia deckenii* flowers many times. Truman Young counted deaths there. As a later review reports, both the adults and the young of the plant that flowers once died more often [@hughes2017]. The higher risk of adults is what the model expects. The higher risk of the young works in the other direction, so the ratio must be known, and two species are one comparison.

The bamboo of @fig:l1-05-life-lines is a harder case. A form of black bamboo, *Phyllostachys nigra* var. *henonis*, flowers in Japan about every 120 years, and in 2020 it began again. In one stand more than 80 percent of the stems flowered, no seeds were found, and after three years all the stems were dead [@yamada2023]. No model on this page explains 120 years.

::: check chk:l1-05-safe-adults
A dam falls, and the way to the gravel becomes short and safe. Which of the two chances changes, and which kind of fish does the model now favour?
:::
