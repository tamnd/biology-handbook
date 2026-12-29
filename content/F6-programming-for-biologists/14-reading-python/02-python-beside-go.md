---
title: Python beside Go
---

Take a short piece of DNA, ATGCGC. In Chapter 4, Functions, you wrote a Go function that says which share of the letters is G or C. Two of the six letters are G and two are C, so the share is 4/6, about 0.67. Here is the same function in Python, as a colleague may send it to you:

```python file=examples/F6/c14bases/bases.py.txt region=gc
def gc_fraction(sequence):
    """Share of the letters G and C in a sequence."""
    count = 0
    for letter in sequence:
        if letter == "G" or letter == "C":
            count = count + 1
    return count / len(sequence)


print(gc_fraction("ATGCGC"))
```

```text file=examples/F6/c14bases/session.txt region=gc
$ python3 bases.py
0.6666666666666666
```

You can read almost all of it. Three things look strange: there are no braces, there are no kinds of values, and a text in three quotation marks stands inside the function. Read it line by line.

| Line | What the machine does | In Go |
| --- | --- | --- |
| `def gc_fraction(sequence):` | keeps a function under this name; the colon opens its body | `func gcFraction(sequence string) (float64, error) {` |
| `"""Share of ..."""` | nothing; this text tells the reader what the function does | the comment above `func` |
| `for letter in sequence:` | takes one letter after another | `for _, letter := range sequence {` |
| `if ... or ...:` | asks two questions, and goes in when one answer is yes | `if ... \|\| ... {` |
| `return count / len(sequence)` | gives the share back and leaves the function | `return float64(count) / float64(len(sequence)), nil` |

The two whole numbers in the last line need no conversion, because in Python the sign `/` always gives a number with a decimal point [@pythontutorial2026]. In Go, `7 / 2` is 3. In Python, `7 / 2` is 3.5, and the sign `//` divides whole numbers: `7 // 2` is 3.

## The space at the left does the work

Where are the braces? In Go the braces say which lines belong to the loop, and `gofmt` moves the lines to the right for the eye. In Python the move to the right is itself the sign. All lines that stand equally far to the right under a colon belong together [@pythontutorial2026].

So a space can change a result. A colleague moves one line, and the function looks almost the same:

```python file=examples/F6/c14bases/early.py.txt region=early
for letter in sequence:
    if letter == "G" or letter == "C":
        count = count + 1
    return count / len(sequence)
```

The word `return` now stands inside the loop. @fig:f6-14-indent follows both versions along the DNA.

::: figure fig:f6-14-indent {fig=f6-14-indent width=1 alt="Two strips with the letters A, T, G, C, G, C. In strip a the count under the letters goes 0, 0, 1, 2, 3, 4, and the result is 4/6, or 0.67. In strip b only the first letter is dark, with the count 0, and the result is 0/6, or 0.0."}
One line, two places. In (a) the function counts all six letters and then returns. In (b) it returns in the first turn of the loop, after the letter A, and never sees the other five.
:::

The program gives 0.0 and no error message. For the DNA GTGCGC it gives 1/6, because the first letter is a G. A share of G and C of zero is possible for a short piece, so the number does not look wrong. Only a case that you did by hand shows the fault. This is why Chapter 6, Tests, came before this one.

::: check chk:f6-14-empty-loop
What does the faulty function give for an empty text? Follow the lines. How often does the body of the loop run, and which line comes after it?
:::

## Read the error from the bottom

Now the right function gets an empty text, `gc_fraction("")`. In Go you wrote an `if` for this case and returned an error. The Python function has no such line:

```text file=examples/F6/c14bases/session.txt region=empty
$ python3 empty.py
Traceback (most recent call last):
  File "/home/reader/bases/empty.py", line 10, in <module>
    print(gc_fraction(""))
          ~~~~~~~~~~~^^^^
  File "/home/reader/bases/empty.py", line 7, in gc_fraction
    return count / len(sequence)
           ~~~~~~^~~~~~~~~~~~~~~
ZeroDivisionError: division by zero
```

Python functions seldom give back an error beside their value. When something cannot go on, the program stops where it stands and prints this long letter, a *traceback*. Begin at the last line. It says what happened: a division by zero. The lines above it say where, and the nearest place stands lowest [@pythontutorial2026].

1. Last line: `ZeroDivisionError`. Something was divided by zero.
2. Above it: in line 7, in the function `gc_fraction`, the marks under the text point to `count / len(sequence)`. So the length was 0.
3. Above that: line 10 made the call, with `""`.

Three facts, from bottom to top: what, where, and who asked. A traceback from a large library may have forty lines. The way to read it is the same. Look at the last line first, and then go up to the lowest line that belongs to your own file.

## Four small things to know

**Lists.** `masses.append(3250.0)` puts one more value at the end of the list `masses`. The first place has the number 0, and `masses[0:2]` gives the places 0 and 1, both as in Go.

**Dictionaries.** What Go calls a map is a dictionary here, and it stands in braces: `birds = {"Adelie": 151}`. Ask for a name that is not there. Go gives you 0. Python stops with a `KeyError`. When you want a zero for this case, you say so: `birds.get("Gentoo", 0)`.

**No value.** `None` is the value for "nothing", and it plays the part of `nil`. A function that ends without `return` gives back `None`.

**Two names, one list.** After `same = masses` there is still one list, and it has two names now [@pythontutorial2026]. If you append a value through `same`, you see it through `masses` too. You met a trap like this in Go, when two slices had one row of boxes.

::: check chk:f6-14-two-names
A program says `masses = [3750.0, 3800.0]`, then `heavy = masses`, then `heavy.append(5000.0)`. What does `len(masses)` give?
:::

One big difference does not show on the page. The Go compiler reads the whole program before the first line runs, and refuses a sum of a text and a number. Python finds such a fault only when it comes to that line. A wrong line inside an `if` can sleep for months. So a Python program that ran without a complaint has said something only about the lines that it ran.
