---
title: The test before the code
---

A maize seed lies in cold soil and waits. Below about \qty{10}{°C} the plant hardly grows. Above it, a warm day brings the leaves on faster than a mild one. So growers do not count days. They count warmth: each day gives as many *degree-days* as its mean temperature lies above the base of \qty{10}{°C}, and the days are added up.

A night of \qty{12}{°C} and a day of \qty{24}{°C} have the mean 18, which is 8 above the base. That day gives 8 degree-days. The program seems clear: take the mean of the lowest and the highest temperature, and subtract 10.

Do not write it yet. Write the test first. For a test you need an answer worked by hand. Spring has cold nights, so take a night of \qty{4}{°C} and a day of \qty{20}{°C}. What is the answer?

- The mean of 4 and 20 is 12, which is 2 above the base. So the answer is 2.
- But a plant that stands still at \qty{10}{°C} stands still at \qty{4}{°C} too. It does not shrink in a cold night. So the night counts as 10. The mean of 10 and 20 is 15, which is 5 above the base. So the answer is 5.

@fig:f6-06-degree-days shows the two readings side by side. This is no trick. In 1997 Gregory McMaster and Wallace Wilhelm described how researchers had used both readings under one name. For wheat and maize the results could lie far apart: up to 83 percent for wheat, and more for maize. They asked all authors to say which one they use [@mcmaster1997].

::: figure fig:f6-06-degree-days {fig=f6-06-degree-days width=1 alt="Two graphs of the temperature over the same 24 hours, with a dashed line at the base of 10 degrees. The temperature falls to 4 at night and rises to 20 in the day. In graph a, the cold counts against the warmth: the area below the base is shaded and marked with a minus, the area above it with a plus, and the result is 2 degree-days. In graph b, the cold counts as base: only the area above the base is shaded, and the result is 5 degree-days."}
One day of maize weather, read in two ways. The curve is a sketch. The numbers under it come from the lowest and the highest temperature, as growers work them out.
:::

You have not written a line of the function, and you have already found the question that decides about its results. That is the gain of writing the test first.

We decide for the second reading, because it says what the plant does. Now it goes into `main_test.go`:

```go file=examples/F6/c06warmth/main_test.go region=test
// Maize, base 10 °C. The plant stands still in the cold night and
// grows in the day, so the cold may not take warmth away.
func TestDegreeDaysColdNight(t *testing.T) {
    got := degreeDays(4, 20, 10)
    if got != 5 {
        t.Errorf("degreeDays(4, 20, 10) = %g; want 5", got)
    }
}
```

There is no function yet, so the test cannot pass. Run it all the same:

```text file=examples/F6/c06warmth/session.txt region=missing
$ go test
# warmth [warmth.test]
./main_test.go:6:9: undefined: degreeDays
FAIL    warmth [build failed]
```

This is the first step of three: the machine agrees that something is missing. Now write the first function that comes to mind, with one line inside: `return (night+day)/2 - base`. The test runs, fails, and says `degreeDays(4, 20, 10) = 2; want 5`.

There is the 2 of the first reading. On the screen it would have looked fine. The repair puts a floor under both temperatures:

```go file=examples/F6/c06warmth/main.go region=floor
// degreeDays gives the warmth of one day above base, in °C
// times days. The plant stands still below base, so a night or
// a day that is colder counts as base.
func degreeDays(night, day, base float64) float64 {
    if night < base {
        night = base
    }
    if day < base {
        day = base
    }
    return (night+day)/2 - base
}
```

Now `go test` prints PASS. The changes to `night` and `day` stay inside the function, because it works on copies (Chapter 4, Functions). The comment above the function now tells a stranger which of the two readings your numbers mean.

::: algorithm alg:f6-06-test-first (Test, then code)
1. Choose one small input, and work out the answer by hand. If you cannot, the question is not clear yet, and no program can make it clear.
2. Write the test, run it, and see it fail.
3. Write as little code as makes it pass, and run it again.
4. Tidy the code while the test watches. Then take the next case.
:::

**One line to change.** Turn `if night < base` into `if night > base`, and predict what the test says for the night of 4 and the day of 20.

::: check chk:f6-06-which-days
For which days do the two readings give the same answer?
:::
