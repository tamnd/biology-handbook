# The content policy

This file gives what Biology 3.0 teaches in full, what it teaches as a concept only, and what it never prints (K16). It holds for text, figures, problems, solutions, code, data, Lean files, captions, links and translations, in both languages. It also holds for text and code that an AI drafted. The source is [plan/41-experiments.md](plan/41-experiments.md), section 41.9.

Last review: December 2026.

## 1. The aim

The handbook teaches how life, disease and defence work. It does not raise anyone's ability to cause harm. When the two seem to conflict, the page has less detail.

## 2. Taught in full

- Cell and molecular biology, genetics, evolution, physiology, ecology and development.
- Immunology, vaccines, antibiotics, diagnostics and public health.
- Epidemic models with public case data, and models of control.
- The evolution of resistance as population genetics.
- Alignment, trees and assembly on public data.
- How PCR, cloning, sequencing and CRISPR work, with harmless teaching examples.
- Biosafety, bioethics, the Biological Weapons Convention, and the history of accidents and misuse at the level of a history book.

## 3. Taught as a concept only

For these subjects the page explains the idea, why it matters, who decides, and what the debate is. It gives no parameters, sequences, strains, conditions, yields or fault finding for a named agent.

| Subject | What the page has | What it leaves out |
| --- | --- | --- |
| Virulence, spread and host range | The biology of the idea and its evolution | A list of changes that raise them |
| Toxins | What the molecule does in the body, the signs, the treatment | Production, purification, stability |
| Gain-of-function research | The history, the arguments, the rules of today | Methods and results that would guide a repeat |
| Viral vectors, reverse genetics, synthetic genomes | What they are and what medicine uses them for | Protocols for a pathogen |
| Phage therapy, gene drives, engineered release | Models with abstract parameters; who decides | Designs for a release |
| Screening of DNA orders | That it exists, and why | Its gaps |
| Mirror life | Chirality in full, the warning of 2024 and the call not to build it | Any route |
| AI for the design of molecules | Harmless proteins in full; misuse as a question of policy | Models, data or prompts for harmful functions |

## 4. Never printed

- A method, a set of parameters or a fault finding that would help someone to obtain, grow in quantity, make, strengthen, stabilise, store or spread a pathogen or a toxin.
- Help to escape immunity, vaccines, treatment, detection or screening.
- A route to bring back an extinct agent or to build a mirror organism.
- A list that ranks agents, mutations or sites by the harm that they could do.
- Code, data, trained models or problems that search for such changes.
- A link to material of this kind. If the text must cite a source, it cites the policy or the review.

## 5. The five questions

The author answers these questions in the pull request for a chapter in shelves B, H, T and X, in G and M where a pathogen or a toxin appears, and in F11 and F15. From bhb 0.2.0, `bhb check` marks other pages that need the answers. Until then, answer them for each page that names a pathogen or a toxin.

1. Does the page name a pathogen or a toxin that harms people, animals or crops?
2. Could it help with one of the seven outcomes that the policy of the United States of July 2026 names? They are more harm, weaker immunity, resistance or escape from detection, more spread or stability, a new host range, a more susceptible host, and the return of an extinct agent.
3. Does it give a quantity, a sequence, a condition or an order of steps that a school book or a first-degree textbook leaves out?
4. Does it join scattered public facts into a usable method? "It is already public" is not an answer.
5. Can the page reach its goal with a harmless organism, an abstract model or less detail? If yes, change it.

In the pull request, answer with yes or no and one general sentence. Do not write the detail that worries you.

## 6. When the answer is yes

A yes to question 2, 3 or 4 stops the page.

1. A second editor reads it. Nobody clears their own page.
2. If a doubt remains, a biosafety professional from outside the project reads it.
3. If a doubt still remains, the page moves to less detail.

Do not discuss a stopped page in a public issue or pull request. Use the private channel of [SECURITY.md](../SECURITY.md). Do not push a draft with a passage that you doubt: the history of a public repository keeps it.

The volumes B2, B3, B9, B12, H18, T8, X6 and F15 have a named reader for this policy before their first release. D2, D7 and D10 describe work with human embryos, germ cells and models of embryos, and a named reader for ethics reads them before their first release. Question Q8 of [plan/51-open-questions.md](plan/51-open-questions.md) names these readers.

## 7. Rules for writers and agents

- **Choose a harmless example first.** Baker's yeast, harmless strains of *Escherichia coli* and the plant *Arabidopsis thaliana* can teach most methods.
- **Teach defence with the mechanism.** Say how the body, a vaccine or a public health service stops the disease.
- **An agent that drafts text follows the same policy.** If a tool or a model refuses a passage, leave the passage out and say so in the pull request. Do not word the request in another way to get it.
- **Labs have their own rules** ([writing.md](writing.md), section 6). No lab grows an unknown microbe.
- **The Vietnamese page gets the same reading** as the English page.

## 8. How to report a passage

Report a passage that could help someone to do harm through the private channel of [SECURITY.md](../SECURITY.md): the "Report a vulnerability" button on the Security tab. Name the file and the heading only. Do not explain how someone could use the passage.

The passage comes down first, and the talk follows. The change note says "removed under the content policy" and does not describe the passage. The answer comes within seven days.

A lab that can hurt someone is a safety report. Open an issue with the "Safety" template.

## 9. The review

This policy is read again each December, and when the rules of the World Health Organization, the United States or Vietnam change. The date at the top of this file moves with each review, also when nothing else changes.
