# Concepts

This folder holds the concept registry: one file for each shelf, as `concepts/C.yaml` for shelf C. A volume adds its concepts in a pull request before its chapters start, or with the chapter that is their home. The files of the shelves G, T and X are empty until their volumes have a plan.

Each concept has one home: the section that defines it, with the term in bold. A later volume recalls the concept with a reference to its home, as `[[osmosis]]`, and does not define it again. `bhb check` compares the registry with the bold terms in the text, with the `concepts` list of each `chapter.yaml`, and with the reading paths.

An entry looks like this:

```yaml
- id: osmosis
  term:
    en: osmosis
    vi: thẩm thấu
  home: C1/06-in-and-out
  prerequisites: [diffusion]
```

| Field | Meaning |
| --- | --- |
| `id` | small letters, digits and hyphens; unique in all shelves |
| `term` | the term in each language; `en` is required, and `vi` is the term of `i18n/vi/glossary.yaml` |
| `reading` | the reading of the term, for a language that needs one |
| `forms` | the other forms of the term in the text, as plurals: `forms: {en: [mitochondria]}` |
| `home` | `CODE/NN-chapter/NN-section`; a home with only the chapter folder is the opening of the chapter |
| `prerequisites` | the ids of the concepts that the definition uses; the graph has no cycle |
| `lean` | the Lean name of the definition in biology-lean |
| `mathlib` | the Mathlib name, for a mathematical concept |
| `first_met` | the school volume where the reader meets the idea first, when the home is in a university volume |

No other field is allowed. A concept with no home is a promise: the text names it only with a forward reference, as `[[meiosis>]]`, until a volume gives the home. A concept with no sure Vietnamese term has no `vi` until the glossary fixes one ([docs/languages.md](../docs/languages.md), section 4).

A school volume and a university volume can define one term, each at its own level. Then the registry has two entries, and the entry of the school volume ends in its code: `osmosis-s9` has its home in S9, `osmosis-s17` in S17 and `osmosis` in C1.

The first entries come from the "Concept homes" tables of the plan (docs/plan/roadmap/), so most homes are chapters and not sections. The folder of a chapter comes from the title of the chapter in the plan. When a writer picks another folder name or moves a concept to a section, the same pull request changes the home here.

A mathematical concept (vector, derivative, variance) has its home in Math 3.0, and a physical concept (pressure, voltage) in Physics 3.0. They are not registered here. The text names them with the volume code, as `math3:S22` or `physics3:F1`.

The full rules are in [docs/content-format.md](../docs/content-format.md) (section 8) and [docs/languages.md](../docs/languages.md) (section 4).
