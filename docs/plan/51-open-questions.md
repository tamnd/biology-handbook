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
| Q13 | Volumes whose plan is not written yet: shelves G (genes and genomes), T (systems and synthetic biology) and X (frontiers) as a whole, H9, H11, H16, H17 and H18 in shelf H, N14 to N20 in shelf N, B10 to B16 in shelf B, M10 to M16 in shelf M, and P8 to P14 in shelf P | The author writes all of them; the author writes the sensitive ones and gives the others to other writers; they stay as catalogue entries for now | These subjects need more thought about safety, so nobody starts one of these plans until the author decides. The catalogue keeps the titles. G1 Genetics is the second pilot, so v0.6.0 waits for this answer | v0.6.0 (G1); the plans of these volumes; phases 6 to 8 |
| Q14 | Two more graduate volumes: Fungal Biology (between P4 and P13) and Marine Ecology (between L4 and the research volumes L14 and L17) | Add both; add one; add chapters to the neighbours | Add both when phase 7 is planned in detail. The two subjects have an undergraduate volume and a research volume with nothing between them. The map has 260 volumes until then | Phase 7 |
| Q15 | Chemistry 3.0. A plan for it now exists beside this one, and K19 says that F2, F3 and F8 teach the chemistry | F2, F3 and F8 stay, and link to Chemistry 3.0 when its volumes are out; the three become short bridges; the shelf of biochemistry there and shelf M here are divided | The three stay as they are, because C1 and M1 cannot wait. The two plans agree on one home for each result of biochemistry before M1 starts: mechanism and energy there, the molecule in the living cell here | Phase 2 (F2, F3), M1 |

## Answered

| # | Question | Date | Answer |
| --- | --- | --- | --- |
| Q1 | The domain of the website | 2026-12-22 | biology.tamnd.com |
| Q2 | Approval of the Cloudflare setup | 2026-12-22 | Approved: a Worker `biology` with static assets and the custom domain, deployed from the Mac |
