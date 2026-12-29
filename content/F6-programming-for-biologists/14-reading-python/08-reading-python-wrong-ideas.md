---
title: Reading Python, wrong ideas
---

Each idea has a good reason behind it. Say what is wrong before you read on.

::: misconception mis:f6-14-page-is-the-program (What stands on the page is what ran)
A printed page of a book does not change behind your back. The page of a notebook holds texts and outputs of different moments. A cell may be edited after its run, may have run twice, or may be gone (@sec:cells-run-out-of-order). Restart and run all cells: then the page and the memory agree.
:::

::: misconception mis:f6-14-numbers-in-order (Run numbers in order prove that the page is right)
A gap in the numbers is a warning, so an order without a gap feels like a clean bill of health. The page with the bag of 250 g had the numbers 1, 2, 3 and a mean that did not belong to its text (@sec:cells-run-out-of-order). Good numbers in the margin are necessary for a good page, and they are not enough.
:::

::: misconception mis:f6-14-spaces-for-the-eye (The spaces at the left are for beauty)
In Go they are, and `gofmt` puts them there. In Python they say which lines belong together. One `return`, moved to the right by four spaces, turned 0.67 into 0.0 without an error (@sec:python-beside-go).
:::

::: misconception mis:f6-14-library-knows (A well-known library makes the right choice for me)
Many people test the large libraries, and their arithmetic is seldom the problem. But a library follows rules, and it cannot see your birds. `read_csv` took the country Namibia for a hole, and two libraries gave two standard deviations for the same three penguins (@sec:the-penguin-table-in-pandas, @sec:a-whole-column-at-once). Look up the rule, and count the rows.
:::

::: misconception mis:f6-14-runs-so-right (It ran again and gave the same number, so it is right)
This shows that the program on the page makes the number on the page. A program that turns each hole into a zero does this too, each time, with the same wrong mean (@sec:trust-a-notebook-after-a-test). Whether the program is right, only a case with a known answer can tell you.
:::
