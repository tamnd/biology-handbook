---
title: Many things, wrong ideas
---

Read each idea, stop, and say what is wrong with it.

::: misconception mis:f6-05-assignment-copies (After `clean := raw` I have a copy)
For a number, a text and a struct with such fields this is true. For a slice you have a second name for the same row, and a repair through one name shows through the other (@sec:two-slices-one-row-of-boxes). A map behaves in the same way. If the raw values must stay, use `make` and `copy`.
:::

::: misconception mis:f6-05-zero-means-none (The count is 0, so there are none)
A map gives 0 for each name that has no row. The zero may mean "we looked and found none", or "nobody wrote anything down", or "the name was typed in another way" (@sec:a-map-from-name-to-count). Ask with `ok`, and look at the list of names.
:::

::: misconception mis:f6-05-good-fit-good-forecast (The line fits well, so I can read it anywhere)
The line through the squares came close to 19 points and missed the whole tract by a factor of more than ten (@sec:species-and-area-by-program). A good fit speaks about the range that was measured. Print the range beside the slope.
:::
