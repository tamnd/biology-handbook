---
title: Exercises
---

One star means a short problem, two stars mean one with several steps, and three stars mean a small project.

::: exercise exr:f9-06-which-view {level=1 kind=context}
Say for each sentence whether it fits the belief in spontaneous generation, the belief in germs, or both. Give the reason.

1. "Broth that stands open in a warm room fills with small life in a few days."
2. "Broth that is boiled long and sealed while hot stays clear."
3. "The power to make life sits in the hay, and too much heat destroys it."
:::

::: exercise exr:f9-06-three-jars {level=2 kind=derivation}
Three people explain the worms in Redi's meat. A says: rot makes worms. B says: rot makes worms, but only in fresh air. C says: flies bring them.

1. Write down what each of them must expect in the open jar, in the closed jar and in the jar with the net.
2. Which jar separates A from the other two? Which one separates B from C?
3. Why could Redi not decide with two jars?
:::

::: exercise exr:f9-06-printers-slip {level=1 kind=computation}
In his first table Semmelweis adds up six years. The first division had 20,042 births and 1,989 deaths, and the second had 17,791 births and 691 deaths. He prints the shares 9.92 and 3.38 for each 100 births [@semmelweis1861, page 3].

1. Compute both shares.
2. Which printed number is wrong, and what kind of slip does it look like?
3. Does the slip help his argument or hurt it?
:::

::: exercise exr:f9-06-mountain-shares {level=1 kind=computation}
Use @tbl:f9-06-flasks.

1. Find the share of changed flasks for each of the four rows.
2. Pasteur opened 60 flasks in the first three rows together. How many changed?
3. A friend says: "The mountain air killed the germs." Which row speaks against this, and how?
:::

::: exercise exr:f9-06-glacier-chance {level=2 kind=computation}
Perhaps the air at the glacier was no cleaner than the air near Arbois, and Pasteur had good luck. Suppose that each flask by the glacier had a chance of 0.40 to change, as near Arbois.

1. Find the chance that no flask of 20 changes.
2. Find the chance that exactly one changes, and then the chance that at most one changes.
3. Do part 2 again with a chance of 0.25, as on Mont Poupet.
4. What do the results say about Pasteur's claim?
:::

::: exercise exr:f9-06-four-glasses {level=2 kind=data}
Pouchet put four glasses under one bell jar for three days. Each held the same amount of water and of hay [@pouchet1859, pages 148 to 157].

| Glass | Water | Hay | Order by amount of life |
| --- | --- | --- | --- |
| 1 | boiled | boiled | fourth (least) |
| 2 | boiled | not boiled | second |
| 3 | not boiled | boiled | third |
| 4 | not boiled | not boiled | first (most) |

: Life in four glasses after three days, in Pouchet's words turned into an order. {#tbl:f9-06-four-glasses}

1. Which had the larger effect, boiling the hay or boiling the water? Compare two pairs of glasses.
2. Pouchet concluded that the hay does not carry the germs, because life also came where the hay had been boiled. Explain the same table with germs on the hay, in the water and in the air.
3. Which fifth glass would you add to tell the two explanations apart?
:::

::: exercise exr:f9-06-remak-beside-virchow {level=2 kind=context}
Put Remak's sentence of 1852 beside Virchow's four words of 1855. Both stand in @sec:what-remak-saw-first.

1. What does Remak's sentence claim? Which word limits it?
2. What does Virchow's motto claim that Remak's sentence does not?
3. Somebody writes: "The two sentences show that Virchow took the idea from Remak without saying so." What do they show, and what do they not show?
:::

::: exercise exr:f9-06-month-without-death {level=2 kind=estimation}
From June to December 1847, with washing, the first division had 1,841 births and 56 deaths. In March 1848 it had 276 births and no death.

1. Find the share of deaths from June to December 1847.
2. How many deaths would you expect in 276 births at this share?
3. Estimate the chance of no death at all at this share. You may use $(1-p)^n$ or $e^{-np}$.
4. What do you conclude about March 1848? Which other explanation should you check in the notes to his table?
:::

::: exercise exr:f9-06-moved-mothers {level=1 kind=context}
Semmelweis says that in bad months sick mothers of the first division were moved to the general hospital, and that those who died there are missing in his table [@semmelweis1861, page 3].

1. Is the true share of deaths in the first division larger or smaller than the printed one?
2. Suppose that 50 such mothers are missing in 1846. What would the share be, with 4,010 births and 459 printed deaths?
3. An opponent says: "Your table has mistakes, so I do not believe the difference between the divisions." Answer him in two sentences.
:::

::: exercise exr:f9-06-who-was-first {level=2 kind=context}
Use the story of the two finders in @sec:hong-kong-1894.

1. Give the best argument for each of the two men as the finder of the germ.
2. Say which rule each argument uses for "finding".
3. The germ bears one of the names today. Does a name in biology decide who was first? (Chapter 4.)
:::

::: exercise exr:f9-06-lowsons-groups {level=2 kind=data}
James Lowson counted plague patients by group. Chinese patients: 2,447 deaths in 2,619 cases, and many of these cases were counted only because a dead body was found. Europeans: 2 deaths in 11 cases. Indians: 10 in 13. Japanese: 6 in 10 [@lowson1895].

1. Compute the share of patients who died in each of the four groups.
2. How would the share for Europeans change if one more of the 11 had died? How would the share for the Chinese change with one more death in 2,619?
3. Lowson put a part of the difference down to "European blood", a common claim of his time. What would a fair test have needed?
:::

::: exercise exr:f9-06-the-city-that-left {level=1 kind=estimation}
Robinson counts about 210,000 Chinese residents and thinks that about 80,000 left. The plague had killed 2,560 people by 29 August [@hongkong1894].

1. What share of the residents left?
2. What share died, if you count from all residents? And if you count only from those who stayed?
3. In which direction is the count of deaths likely to be wrong?
:::

::: exercise exr:f9-06-the-deputation {level=2 kind=context}
You sit beside the governor on the day when the group of residents comes with its two requests: stop the house visits, and let families take their sick away. You do not know how the plague travels. Write your advice in about ten sentences. Say what you would grant, what you would refuse and why, and how you would find out whether your measure works.
:::

::: exercise exr:f9-06-a-fair-trial {level=3 kind=context}
It is January 1864. The Academy asks you to plan the contest between Pasteur and Pouchet, so that both sides will accept the result before they know it. Use only what was known then.

1. Choose the liquids, the places and the number of flasks for each combination. Say who fills them, who opens them and who judges.
2. Which flasks stay closed, and why?
3. Write down before the start which result would speak for whom.
4. With what we know today, which result do you expect from your plan?
:::

::: exercise exr:f9-06-the-trail-of-a-story {level=3 kind=context}
Choose one story of this chapter or of your school, such as the kitchen of Fanny Hesse. Follow it back for one hour in a library or in free archives on the net.

1. Make a list of the sources in the order in which they were printed. For each one write the year, the writer, and the source that it names.
2. Mark the first source that has the story at all, and the number of years between it and the event.
3. Write five sentences: what you now believe, how strongly, and what would change your mind.
:::
