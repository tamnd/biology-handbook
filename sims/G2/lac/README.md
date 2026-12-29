# lac

The simulation of G2, Chapter 10. A cell has these *lac* genes and lives on that sugar. Does it make LacZ?

## The model

The program follows rules and has no chance in it. Its parts are the repressor, the operator, the promoter, CAP and the inducer.

1. *Is there an inducer in the cell?* IPTG gets in by itself. Lactose needs a working LacY to come in and a working LacZ to become the inducer. Glucose stops LacY, so lactose stays out (`inada1996`).
2. *Is there a repressor that holds?* A healthy one lets go when there is an inducer. The kind Is never lets go. A repressor is a protein, so it reaches both pieces of DNA in the cell, wherever it was made.
3. *Does CAP help?* It does when its gene is healthy and there is no glucose.
4. *What is read on each DNA?* Only its own promoter and operator count. A healthy operator is closed when a repressor holds. An operator Oc is never closed.

The level of a gene is `off` when a repressor holds the operator or when a part is broken, `low` when nothing is in the way and CAP does not help, and `high` when CAP helps. LacZ comes from the best DNA with a working *lacZ*. A partial diploid is a cell with two pieces of DNA that have *lac* genes.

A genotype is written as in `I- O+ Z+ / I+ O+ Z-`. The slash parts the two pieces of DNA.

| Letter | What it is | Signs |
| --- | --- | --- |
| I | the gene of the repressor | `+`, `-` broken, `s` cannot feel the inducer |
| P | the promoter | `+`, `-` broken |
| O | the operator | `+`, `c` cannot be held by a repressor |
| Z | the gene of LacZ | `+`, `-` broken |
| Y | the gene of LacY | `+`, `-` broken |
| C | the gene of CAP | `+`, `-` broken |

What is not named on the first DNA is healthy. On the second DNA a gene that is not named is missing, and a promoter or operator that is not named is healthy.

## Run

```sh
cd sims
go run ./G2/lac -out G2/lac/out
go run ./G2/lac -genes "I- O+ Z+ / I+ O+ Z-"
```

Flags: `-genes` (one genotype, with the reason for each answer; without it the program prints its table), `-glucose` (`both`; `door` for glucose that only keeps lactose out, `cap` for glucose that only takes away the help of CAP), `-show` (`lacZ`, `lacY` or `message`) and `-out`.

## Output

- `result.txt`: what the program prints.
- `table.csv`: the same table for a spreadsheet. With `-genes`, it has a row for each flask, with the inducer, the repressor, CAP and each DNA.
- `summary.json`: the choices of the run and the counts.

The default table has 14 genotypes and 6 flasks. Its first eight rows are the eight lines of the table in the chapter. A healthy cell makes LacZ on lactose and on IPTG, and none on glucose with lactose. A cell with one broken and one healthy repressor gene does the same as a healthy one (line 5). A cell with Oc beside its working *lacZ* makes LacZ in each flask (line 6). If Oc lies on the other DNA, beside a broken *lacZ*, the cell is like a healthy one (line 7).

## Tests

There is no chance in the tests.

- The table of the chapter and the exercise on the repressor Is, with answers written by hand.
- In all 512 partial diploids with one broken and one healthy repressor gene, the cell does the same in each flask as with two healthy ones.
- In all 540 partial diploids with Oc on the same DNA as a working promoter and a working *lacZ*, LacZ is high in each flask without glucose.
- In all 2,304 partial diploids nothing changes when the two repressor genes change places, or when the two pieces of DNA do. When the two operators change places, some cells do change.
- When glucose only keeps lactose out, it has no hold on a cell without repressor or with IPTG, as `inada1996` found.
- Cells without LacY, without promoter or without CAP give the answers written by hand.

## Things to change

- Run `-genes "I+ Oc Z- / I+ O+ Z+"`. The first DNA is always read. Say why this cell still makes no LacZ without an inducer.
- Run `-glucose door`, and then `-glucose cap`. Compare lines 1 and 2 on glucose with lactose. Which run agrees with the experiment of the chapter?
- Run `-genes "Z-" -show message`. On lactose there is no message, and on IPTG there is much of it.

## What the model leaves out

The three levels are words and no amounts. A real gene that is off still makes a few copies of LacY and LacZ, and the program needs them: without them no lactose could ever start the genes. The genes also work back on themselves, since more LacY lets in more lactose. So with a little inducer some real cells are on and others off at the same time. The program knows no time and no pause between two sugars. The level `low` on glucose is a rule of textbooks: in the cells of `inada1996`, glucose lost its hold on the genes when the repressor was gone. A changed operator in a real cell is held a little by the repressor, and it is a little less on without an inducer than with one. The three operators of the real DNA are one here.
