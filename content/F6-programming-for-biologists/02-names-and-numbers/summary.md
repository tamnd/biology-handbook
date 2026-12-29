---
title: Summary
---

- A variable of a program is a box in the memory with a name and a value. `:=` makes it, and `=` puts a new value in: the right side is worked out first, and the old value is gone.
- Each box has a data type. Counts go into `int` and measured numbers into `float64`. Between two whole numbers `/` drops the rest, so 17 of 20 beans give a share of 0 until you convert.
- Text stands in quotation marks and has the type `string`. `+` glues, `len` counts bytes and not letters, and `%q` shows a space that the eye misses. `Printf` puts values into the places of a form.
- Each quantity carries its unit in its name. Then you can read a formula aloud and hear whether the units cancel. For each output ask what its unit is and whether it can be true.
- A floating-point number is built from halves, so 0.1 is only the nearest one, and `0.1 + 0.2` in boxes is not equal to 0.3. Compare measured numbers with a tolerance that comes from the instrument.
- A box has a largest value. Beyond it a `byte` starts again at 0, and an `int` goes on below zero, with no message.
- A `float64` holds the mass of a whale and of a bacterium, but not their sum, because it keeps 15 or 16 digits.

@fig:f6-02-summary puts the chapter on one page.

::: figure fig:f6-02-summary {fig=f6-02-summary width=1 alt="A box flipperMillimetres with the value 186 and notes on its name, value, type and rim. Below, three traps: 17 / 20 gives 0, 0.1 + 0.2 gives 0.30000000000000004, 200 + 100 gives 44."}
A box, its name, its value, and three traps. Cover the notes and say what each part is for, and why each of the three small lines comes out as it does.
:::

You can now store what you read from a field notebook under names that say what it is, calculate with it, and print it with its unit.

## New terms

| New term | Section |
| --- | --- |
| variable of a program | @sec:a-mass-in-a-named-box |
| data type | @sec:whole-numbers-and-measured-numbers |
| floating-point number | @sec:whole-numbers-and-measured-numbers |

## New words of the language

| In Go | What it does |
| --- | --- |
| `:=`, `var`, `const` | make a box, make a box with a type in words, name a value that never changes |
| `=` | puts a new value into a box |
| `+ - * /` and `%` | calculate, and `%` gives the rest of a division |
| `==`, `<` | ask a question, and the answer is a `bool` |
| `float64(x)`, `int(x)` | give the same value in another type, and `int` cuts off the decimals |
| `len(s)` | the length of a text in bytes |
| `fmt.Printf` | prints a form with places |
| `math.Abs`, `math.Sqrt`, `math.Pi` | size without a sign, square root, pi |

## Recall

Close the book and answer on paper. The questions go back to Chapter 1 and to Volume F4.

::: check chk:f6-02-recall
1. What does the compiler do, and what can it not find in a program that runs? (Chapter 1.)
2. What is the work of the lines of the first program that do not print anything? (Chapter 1.)
3. A penguin was weighed five times on one day. What does the standard deviation of the five values tell you? (Volume F4.)
4. You have one mean from 10 leaves and one from 100 leaves of the same tree. Which has the smaller [[standard-error]], and why? (Volume F4.)
5. Why do you keep raw data as they are, with their faults, and correct a copy? (Volume F4.)
:::
