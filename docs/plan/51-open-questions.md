# 51. Open questions

This file lists the decisions that the author must still make, with a recommendation for each. A decision, once made, moves into 00-README.md as a decision K or into the file it belongs to, and the question moves to "Answered" with the date.

| # | Question | Options | Recommendation | Blocks |
| --- | --- | --- | --- | --- |
| Q3 | The names of the repositories | `biology-*`, as the author wrote it; `biology3-*`, as the two siblings are named | `biology-*`. GitHub redirects old links after a rename, so a later change costs little | Nothing; the work goes on with `biology-*` |
| Q4 | Who reads second in phase 1 | A biologist and a biology teacher; reviewer agents then the author | A biologist for C1 and G1 and one school teacher for the first S volume, because the pilot sets the bar | v1.0.0 |
| Q5 | Home labs: who does them, and what does a book show when no one has done one yet | Do each lab once with the kit; show open data or a simulated result with a clear label | Do the labs of C1 and G1 once with Kits 1 to 3 (41-experiments.md, 41.2), about $60. Until then a labelled open or simulated result, as in Physics 3.0 M1 | v0.5.0 |
| Q6 | Dissections | None; none by the reader, with photographs from open sources; flowers, fruit and food only | Flowers, fruit, mushrooms from a shop and food from a shop (an egg, a chicken wing, a squid). Everything else as pictures with a note | A1, A2 |
| Q7 | Anatomy of sex and reproduction in school volumes | At the grade of most national programmes; later | At the grade of the national programmes in levels.md, with a page for parents and teachers | S11, S13 |
| Q8 | A biosecurity reader and a reader for ethics | An outside person; a reviewer agent and the author | An outside person with the training for shelf B, H18, T8 and X6 before their first release. The same question for ethics: a named reader for D2, D7 and D10, which describe work with human embryos and gametes | Phase 7 |
| Q9 | Where large images live | In the repository; a second repository; a store of large files | In the repository until 1 GB, then a second repository `biology-images` | About phase 4 |
| Q10 | Vietnamese names of chemicals and genes | The forms of the 2018 programme; the older forms | The 2018 programme, with the older form in the glossary (47-languages.md) | v0.1.0 glossary |
| Q11 | A reader who teaches biology in Vietnamese | Find one before v0.5.0; go on without one and say so | Go on and say so in the release notes, and look for one | Nothing |
| Q12 | The pace target | Set now; set from the pilot | Set from the pilot | Phase 2 |
| Q14 | Two more graduate volumes: Fungal Biology (between P4 and P13) and Marine Ecology (between L4 and the research volumes L14 and L17) | Add both; add one; add chapters to the neighbours | Add both when phase 7 is planned in detail. The two subjects have an undergraduate volume and a research volume with nothing between them. The map has 260 volumes until then | Phase 7 |
| Q15 | Chemistry 3.0. A plan for it now exists beside this one, and K19 says that F2, F3 and F8 teach the chemistry | F2, F3 and F8 stay, and link to Chemistry 3.0 when its volumes are out; the three become short bridges; the shelf of biochemistry there and shelf M here are divided | The three stay as they are, because C1 and M1 cannot wait. The two plans agree on one home for each result of biochemistry before M1 starts: mechanism and energy there, the molecule in the living cell here | Phase 2 (F2, F3), M1 |

## Answered

| # | Question | Date | Answer |
| --- | --- | --- | --- |
| Q1 | The domain of the website | 2026-12-22 | biology.tamnd.com |
| Q2 | Approval of the Cloudflare setup | 2026-12-22 | Approved: a Worker `biology` with static assets and the custom domain, deployed from the Mac |
| Q13 | Volumes in shelves G, T, X, H, N, B, M and P whose plan needed more thought about safety | 2026-12-22 | The author gave them to other writers. 72 plans are written, with the limits of [the content policy](../content-policy.md). N14, M10 and M11 have no plan yet, and nobody starts them until the author decides |
