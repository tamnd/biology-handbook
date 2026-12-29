---
title: Reading R, wrong ideas
---

Each idea has a good reason behind it. Say what is wrong before you read on.

::: misconception mis:f6-15-tilde-is-equals (The tilde is an equals sign)
In a mathematics book it would be one, or a sign for "about equal". In R it gives two roles: the left side is modelled by the right side (@sec:what-the-tilde-means). If you swap the sides, you get another line, with 65.5 g for 1 mm in place of 49.7.
:::

::: misconception mis:f6-15-star-multiplies (The star multiplies the two columns)
Outside a formula it does. Inside a formula `flipper * species` asks for both columns and for a slope of its own in each species (@sec:one-slope-or-three). The signs `+`, `-`, `*` and `^` all have another meaning there. To calculate inside a formula, wrap the calculation in `I(...)` [@rformula2026].
:::

::: misconception mis:f6-15-row-is-slope (The row of a species holds the slope of that species)
The table prints a name beside a number, so the eye joins them. But the row `flipper:speciesGentoo` holds 21.8, the difference from the Adélie, and the slope is 54.6 (@sec:one-slope-or-three). First find out which group is the base. It is the one that has no row.
:::

::: misconception mis:f6-15-no-message-no-loss (When R prints no message, no row was lost)
`filter` drops rows in silence, and `lm` leaves out each row with a hole too, without being asked. Given all 344 rows, it fits its line to 342. Compare the number of rows before and after each step (@sec:a-data-frame-and-a-pipe).
:::

::: misconception mis:f6-15-same-number-right-question (Three programs agree, so the result is right)
The programs are right. The table and the question may still be wrong, and all three share them (@sec:one-analysis-three-languages).
:::
