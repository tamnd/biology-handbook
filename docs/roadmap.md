# The roadmap file

`roadmap.yaml` at the root of the handbook is the catalogue of all volumes of Biology 3.0: their codes, titles, levels, budgets, prerequisites in Biology 3.0, Math 3.0 and Physics 3.0, and subject areas. The toolchain reads it to check the prerequisites and the budget of each `volume.yaml`. The website reads it to show the map of the shelves.

## Where it comes from

The roadmap has two sources in `docs/plan/roadmap/`, and they must agree:

- **The master catalogue:** `tools/catalogue.txt`, with one line for each volume (code, title, level, year or grades, pages, prerequisites, Math 3.0 volumes, Physics 3.0 volumes).
- **The shelf files** (`S-school.md`, `C-cells.md` and so on to `X-frontiers.md`). Each volume in a shelf file is a level-3 heading with the code and the title, then one YAML block, then the plan of the volume in prose. The block adds the slug, the subject areas, the status and the state.

A volume that has no block yet is not planned in detail. The export takes its data from the catalogue, leaves its `fields` empty, and prints its code. `tools/held.txt` lists these volumes. Take a code out of that list when its block and its prose are in the shelf file.

`tools/roadmap_export.py` reads the shelf files, checks them against the catalogue, and writes `roadmap.yaml`. It also writes the `volumes` and `slugs` of `content/series.yaml`, and keeps the title, the author and the licence of that file. Do not edit these by hand. Change the catalogue and the shelf file, then export again:

```sh
uv run --with pyyaml python tools/roadmap_export.py export
```

Then check that the file is current and the graph is sound:

```sh
uv run --with pyyaml python tools/roadmap_export.py check
```

`check` fails on these faults:

- a block with a missing field, an unknown level, status or subject area, or a bad slug, state or sibling code;
- a code given twice, a block in the wrong shelf file, or a code, shelf or title that differs from its heading;
- a block that differs from the catalogue;
- a prerequisite that does not exist or that has a higher level (or, inside the undergraduate level, a later year);
- a cycle;
- a graduate or research volume past `planned` without `state: YYYY-MM`;
- a `roadmap.yaml` or a `content/series.yaml` that differs from the export.

The other checks of the plan run from `docs/plan/roadmap/`:

```sh
python3 tools/catalogue.py check      # codes, levels, cycles, redundant prerequisites, sibling codes
python3 tools/catalogue.py blocks     # each volume has its block and its prose, except the codes of held.txt
python3 tools/catalogue.py coverage   # each subject area has a graduate and a research volume; each branch of the tree of life has a home
python3 tools/regen.py --check        # the generated tables of the plan are current
```

`catalogue.py check` compares the sibling codes with the `roadmap.yaml` of math3-handbook and of physics3-handbook. The variables `MATH3_ROADMAP` and `PHYSICS3_ROADMAP` name the two files. `scripts/ci.sh` fetches them at the commits that `EDITION` pins (`math3_commit` and `physics3_commit`). `bhb roadmap check` runs the checks of the plan in one command.

A change to the map is one pull request that changes the catalogue, the shelf file, the generated tables and `roadmap.yaml` together.

## The fields

The file has three keys: `shelves` (the letter and the name of each shelf, in shelf order), `levels` (the six levels, in order) and `volumes` (one entry for each volume, in shelf order and then by number).

| Field | Meaning |
| --- | --- |
| `code` | The letter of the shelf and a number, as `C1`. A code never changes after the first release of its volume |
| `title` | The plain name of the subject, as "Cell Biology" |
| `slug` | The name of the volume folder after the code: `content/C1-cell-biology/` |
| `shelf` | The letter of the shelf: S, F, M, C, G, D, B, P, A, N, H, E, L, T or X |
| `level` | One of `elementary`, `middle`, `high`, `undergraduate`, `graduate`, `research` |
| `year` | Undergraduate volumes only: the usual year of study, 1 to 4 |
| `grades` | School volumes only: the school years that the volume covers, 1 to 12 |
| `budget` | The page budget of the volume. `bhb check` warns at 10 percent over and fails at 25 percent over |
| `prerequisites` | The codes of the direct biology prerequisites. The volume assumes these and the volumes that they need |
| `math3` | The codes of the Math 3.0 volumes that the volume needs, as `S21` for G1 |
| `physics3` | The codes of the Physics 3.0 volumes that the volume needs |
| `fields` | The subject areas that the volume covers ([plan/roadmap/coverage.md](plan/roadmap/coverage.md)) |
| `status` | One of `planned`, `writing`, `review`, `released`, `redirect`, `withdrawn` |
| `state` | Graduate and research volumes: the month (`YYYY-MM`) when the survey of the literature was closed (K25) |

The field names follow `volume.yaml` ([content-format.md](content-format.md), section 2). The shelf files say `pages` and `prereqs`, and the export writes `budget` and `prerequisites`.

The three projects share some letters. In text that mixes them, write `biology:C1`, `math3:C1` or `physics3:C1`.

## The numbers

The roadmap has 260 volumes and 97,800 pages of budget.

| Level | Volumes | Pages |
| --- | --- | --- |
| elementary | 8 | 1,160 |
| middle | 7 | 1,640 |
| high | 12 | 3,880 |
| undergraduate | 57 | 23,810 |
| graduate | 64 | 26,200 |
| research | 112 | 41,110 |
| total | 260 | 97,800 |

The order of the levels is a rule: a prerequisite of a volume has a level at most the level of the volume. The plan of the map, its rules for growth and its reading paths are in [plan/roadmap/README.md](plan/roadmap/README.md).
