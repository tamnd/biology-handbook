# Changelog

All notable changes to the handbook are recorded in this file. The versions follow the releases of the handbook: a patch release `v0.x.y` after some pull requests, a minor release `v0.x.0` at the end of a milestone. A change to a released label, a concept home, a quantity symbol or a volume code is listed here with the old and the new name.

## Unreleased

### Added

- Four simulations of Volume E1 Evolution, each with tests, a README and the output that the figures read. `drift-beads` draws each generation from the last one, and a neutral variant that starts at a share of 0.2 becomes fixed in 20 percent of the runs. `selection-ratio` follows two clones, and the ratio is multiplied by exactly w in each generation. `luria-delbruck` compares random mutations during growth with mutations that the phage causes. `breeder` keeps the top animals as parents, and the mean response is h2 times the selection differential.
- The folders `data/E1/daphne-finches/` and `data/E1/peppered-moths/` have the licence (CC0), the citation and a script that checks the files of Dryad. The data are not in them yet, because Dryad now gives these files only to a person who is logged in.
- Chapter 1 of Volume E1 Evolution, in English and Vietnamese, with its figures. Chapter 1, "What changes", teaches that a population changes over generations while no animal evolves during its life. Black ladybirds in the Netherlands fell from 56 to 24 in each 100 at one place in 24 years. The chapter counts alleles in a moth, gives a test of three questions, and shows with mustard seeds of 1997 and 2004 how to find out if a change is inherited. It has a lab with leaves of one plant and of many, and a lab with paper moths on bark.
- Two E1 concepts now have their home in a section of Volume E1: allele frequency and evolution.
- Chapter 2 of Volume E1 Evolution, in English and Vietnamese, with its figures. Chapter 2, "The idea of Darwin and Wallace", teaches natural selection as an argument with three premises: the members differ, the difference is inherited, and it changes the number of young. It starts with what Buffon, Erasmus Darwin and Lamarck taught, takes the maize of Illinois as the model of selection by a breeder, and counts the reindeer of St Matthew Island to show why growth by multiplying meets a limit. A lab with paper slips takes away one premise at a time. The last section shows with numbers how blending inheritance would halve the variance in each generation, and how Mendel's units closed that gap.
- Four E1 concepts now have their home in a section of Volume E1 Chapter 2: inheritance-of-acquired-characters in Section 1, geometric-increase and struggle-for-existence in Section 3, and natural-selection in Section 4. The Vietnamese edition renders them as "di truyền tính trạng tập nhiễm", "tăng theo cấp số nhân", "đấu tranh sinh tồn" and "chọn lọc tự nhiên".
- Chapter 3 of Volume E1 Evolution, in English and Vietnamese, with its figures. Chapter 3, "Evidence for common descent", teaches how we can know about ancestors that nobody saw, by asking six independent witnesses: groups inside groups, the matched bones of the limbs of a human, a bat, a pilot whale and a mole, *Tiktaalik* found in rocks of the age and kind chosen beforehand, frogs and bats on oceanic islands, human chromosome 2 beside chimpanzee 2A and 2B, and the gene *GULO* broken at one letter in apes and macaques and elsewhere in the guinea pig. For each it says what common descent, separate creation and chance expect, and which finding would count against common descent.
- Six E1 concepts now have their home in a section of Volume E1 Chapter 3: nested-groups and common-descent in Section 1, transitional-fossil in Section 3, oceanic-island in Section 4, and vestigial-organ and pseudogene in Section 6. The Vietnamese edition renders them as "nhóm lồng nhau", "nguồn gốc chung", "hoá thạch chuyển tiếp", "đảo đại dương", "cơ quan thoái hoá" and "gene giả".
- Chapter 4 of Volume E1 Evolution, in English and Vietnamese, with its figures. Chapter 4, "Where variation comes from", teaches that need does not cause the right mutation. It reads the fluctuation experiment of Luria and Delbrück (1943) slowly: two accounts, what each predicts for the spread between cultures, the real counts, and the mutation rate that the cultures with no mutant give. It then follows the velvet prints of the Lederbergs, says what "random" means and does not mean, and shows recombination in tomatoes and gene flow in wolves as sources of new variants. One figure is drawn from the output of the simulation `luria-delbruck`.
- Five E1 concepts now have their home in a section of Volume E1 Chapter 4: variance-to-mean-ratio and jackpot-culture in Section 2, replica-plating in Section 5, mutation-bias in Section 6 and transgressive-segregation in Section 7. The Vietnamese edition renders them as "tỉ số phương sai trên trung bình", "mẻ cấy trúng lớn", "kỹ thuật in dấu khuẩn lạc", "thiên lệch đột biến" and "phân li tăng tiến".
- Chapter 5 of Volume E1 Evolution, in English and Vietnamese, with its figures. Chapter 5, "Selection in the wild", teaches that selection can be measured in the field when you follow marked animals, their parents and their young. It reads the drought of 1977 on Daphne Major, where the mean beak of the medium ground finch grew thicker because many thin-beaked birds died, and the next generation kept most of that change. It defines fitness as a mean number of young, shows how a constant relative fitness multiplies the ratio of two clones in every generation, and ends with the peppered moth and the test of Michael Majerus.
- Three E1 concepts now have their home in a section of Volume E1 Chapter 5: fitness and relative-fitness in Section 4, and industrial-melanism in Section 6. The Vietnamese edition renders them as "giá trị thích nghi", "giá trị thích nghi tương đối" and "hiện tượng hoá đen công nghiệp". The symbol of relative fitness enters the notation registry.
- Chapter 6 of Volume E1, in English and Vietnamese, with its figures. Chapter 6, "How selection moves a trait", teaches that selection on one gene is a count of copies that anyone can do in a table, that a heterozygote with the highest fitness holds two alleles in balance, that selection on a trait can have three shapes, and that the breeder's equation and Price's equation say how far a mean moves in one generation.
- Eight E1 concepts now have their home in Chapter 6: mean fitness, heterozygote advantage, directional, stabilising and disruptive selection, selection differential, response to selection and the breeder's equation.
- Chapter 7 of Volume E1 Evolution, in English and Vietnamese, with its figures. Chapter 7, "Chance", teaches that the shares of variants change from one generation to the next even when no variant is better. It reads Peter Buri's 107 bottles of flies, seven islands with one pair of lizards each, a rare allele on the island of Pingelap, and the genomes of the northern elephant seal before and after the hunt. It defines the neutral variant, fixation, the founder effect and the population bottleneck, shows how fast a population of a given size loses variety, with a cup of beads and the simulation `drift-beads`, and ends with the case in which chance beats a small advantage.
- Four E1 concepts now have their home in a section of Volume E1 Chapter 7: neutral-variant in Section 1, fixation in Section 4, founder-effect in Section 5, and population-bottleneck in Section 6. The Vietnamese edition renders them as "biến thể trung tính", "sự cố định", "hiệu ứng kẻ sáng lập", "hiệu ứng thắt cổ chai". The symbols N, H, p, t, s enter the notation registry.
- Chapter 8 of Volume E1 Evolution, in English and Vietnamese, with its figures. Chapter 8, "Adaptation and how to test it", teaches that the sentence "this trait is an adaptation" is a claim about the past, that it has rivals, and that it can be tested. It begins with the gull that carries away the empty eggshell, reads the long nerve of the voice box as history and the first feathers as older than flight, and uses three tools: change the trait, compare species by their separate origins, and state a prediction in numbers first. It ends with the stripes of the zebra, where the claim about cooling did not pass its test, and with a lab on the raw counts of the new data set `zebra-coats`.
- Five E1 concepts now have their home in a section of Volume E1 Chapter 8: adaptation in Section 1, evolutionary-by-product in Section 2, exaptation in Section 3, comparative-method in Section 5, and evolutionary-trade-off in Section 6. The Vietnamese edition renders them as "thích nghi", "sản phẩm phụ của tiến hoá", "ngoại thích nghi", "phương pháp so sánh" and "đánh đổi tiến hoá".
- Chapter 9 of Volume E1 Evolution, in English and Vietnamese, with its figures. Chapter 9, "Sexual selection", teaches that a trait can spread although it makes life harder, when it brings more mates. It begins with the widowbirds whose tails were cut, lengthened, or cut and glued back, tells fairly what Bateman's flies of 1948 did and did not show, and gives four explanations of a preference, each with a test and an open question. It ends with the costs that stop an ornament, with jacanas, pipefish and seahorses, and with selection after mating in flies and flowers. A lab with nine coins tests the widowbird result against chance.
- Eight E1 concepts now have their home in a section of Volume E1 Chapter 9: sexual-selection and sexual-dimorphism in Section 2, parental-investment and operational-sex-ratio in Section 3, costly-signal in Section 4, fisher-process and sensory-bias in Section 5, and sperm-competition in Section 8. The Vietnamese edition renders them as "chọn lọc giới tính", "dị hình giới tính", "đầu tư của cha mẹ", "tỉ lệ giới tính hữu dụng", "tín hiệu tốn kém", "quá trình Fisher", "thiên lệch giác quan" and "cạnh tranh tinh trùng".
- Chapter 10 of Volume E1 Evolution, in English and Vietnamese, with its figures. Chapter 10, "Why most animals and plants have sex", teaches the cost of males as a count that the reader can follow: a clone doubles its ratio to the sexual females in each generation, under four named assumptions, and outdoor tanks with mud snails gave a cost of 2.14. It then shows what mixing does to the genes, with yeast that evolved with and without sex, and plays Muller's ratchet with dice. The New Zealand mud snail and its sterilising parasite are the main field evidence, with the published numbers and their limits, and the last part asks why most lines without sex are young and what is still open.
- Four E1 concepts now have their home in a section of Volume E1 Chapter 10: parthenogenesis in Section 1, cost-of-sex in Section 2, mullers-ratchet in Section 4 and red-queen-hypothesis in Section 6. The Vietnamese edition renders them as "trinh sản", "cái giá của sinh sản hữu tính", "bánh cóc Muller" and "giả thuyết Nữ hoàng Đỏ".
- Chapter 11 of Volume E1 Evolution, in English and Vietnamese, with its figures. Chapter 11, "Cooperation and conflict", asks how a habit that helps others can spread when the helper pays for it. It starts from the alarm calls of Belding's ground squirrels and the teams of male wild turkeys, counts relatedness with a coin and a family tree, and puts the count into the rule rb > c with measured numbers. It then tests the rule in a beehive, shows what stops cheats between partners that are not kin, follows conflict inside a genome, a body and a family, tells fairly what biologists agree on and argue about in selection between groups, and says why animals are no teachers of morals.
- Two E1 concepts now have their home in Chapter 11: altruism in Section 1 and relatedness in Section 2. The Vietnamese edition renders them as "hành vi vị tha" and "hệ số họ hàng".
- Chapter 12 of Volume E1 Evolution, in English and Vietnamese, with its figures. Chapter 12, "How one species becomes two", teaches that a species splits when barriers stop most of the mixing between two of its groups. It multiplies the shares that get through the barriers between two monkeyflowers, reads the snapping shrimps on the two sides of Panama and the fly cages of Diane Dodd, and shows with two genes how harmless changes can make an ill hybrid. It then follows the chromosomes of a goatsbeard that arose in the twentieth century, and ends with hybrid belts, reinforcement and the times that the known cases took.
- Six E1 concepts now have their home in a section of Volume E1 Chapter 12: biological-species in Section 1, prezygotic-barrier and postzygotic-barrier in Section 2, allopatric-speciation in Section 3, isolation-index in Section 4 and sympatric-speciation in Section 6. The Vietnamese edition renders them as "loài sinh học", "cách li trước hợp tử", "cách li sau hợp tử", "hình thành loài khác khu vực địa lí", "chỉ số cách li" and "hình thành loài cùng khu vực địa lí". The symbols for the share that the first barrier stops, the share that is left, the matings between unlike partners and the isolation index enter the notation registry.
- Chapter 13 of Volume E1 Evolution, in English and Vietnamese, with its figures. Chapter 13, "Trees of relationship", teaches how to read a tree and how to find one, starting from the hippopotamus, whose nearest living relatives are the whales: tips, branches, nodes and root, one tree drawn three times with turned nodes, clades cut free with one cut, and "fish" and "reptiles" that leave out descendants. The student then counts the fewest changes on seven traits of six animals, counts votes in two real genes from an open database (39 for hippopotamus and whale against 16 and 10 in 3,184 places), and learns what the support of a branch says and why the tree of one gene can differ from the tree of the species. Trees at work are a hepatitis C case in court, meat in a restaurant and the saola, and the ladder and the march of progress give way to a tree.
- Four E1 concepts now have their home in a section of Volume E1 Chapter 13: clade and sister-group in Section 3, and the new concepts shared-new-trait and outgroup in Section 4. The Vietnamese edition renders them as "nhánh tiến hoá", "nhóm chị em", "đặc điểm mới chung" and "nhóm ngoài". A new data set, `hippo-whale-genes`, holds the aligned letters of kappa-casein and of a part of *BRCA1*.
- Chapter 14 of Volume E1 Evolution, in English and Vietnamese, with its figures. Chapter 14, "New genes and new forms", teaches that evolution starts from what is already there, and gives three answers with their experiments: copied genes (the red and green pigments, mice with a second pigment, the antifreeze of the eelpout), changed switches (the spines of the stickleback, milk for adults, citrate in Lenski's flasks), and old parts with new effects (jaw bones that became ear bones, enzymes in the lens). It reads the 1994 estimate of the time for an eye together with its assumptions, has a home lab with a shoe box, and says what is open about genes that arise from DNA that coded for nothing.
- Three E1 concepts now have their home in a section of Volume E1 Chapter 14: unequal-crossing-over and gene-family in Section 1, and neofunctionalization in Section 2. The Vietnamese edition renders them as "trao đổi chéo không cân", "họ gene", "chức năng hoá mới". Two organisms, five molecules with their UniProt pins, and the sources of the chapter enter the registries.
- Chapter 15 of Volume E1 Evolution, in English and Vietnamese, with its figures. Chapter 15, "Species that shape each other", teaches what happens when the surroundings of a species are another species that also evolves, and what you must show before you say that two species shaped each other. It begins with the poisonous newt and the garter snake that eats it, asks for change in both and an arrow each way, and then takes this test to rabbits and a virus, cuckoos and their hosts, figs and fig wasps, long spurs and long tongues, plant poisons, and two trees face to face. It ends with water fleas and their parasites from old pond mud, where both sides changed while the score stayed the same, and it has a lab on the new data set `newt-snake-map`.
- Four E1 concepts now have their home in a section of Volume E1 Chapter 15: reciprocal-selection in Section 1, brood-parasitism in Section 3, host-sanctions in Section 4, and cospeciation in Section 6. The Vietnamese edition renders them as "chọn lọc qua lại", "đẻ nhờ", "trừng phạt của vật chủ" and "đồng hình thành loài".
- Chapter 16 of Volume E1 Evolution, in English and Vietnamese, with its figures. Chapter 16, "Evolution today", teaches where evolution changes things that matter to people now, and how people use what they know of it. It begins with a field of cotton that has ordinary cotton planted beside it to feed the pest, and then follows the same idea through drugs that stop working (published counts only), several drugs at once, crops and their wild relatives, fish that grow up smaller, plants between paving stones, and panthers that got new mates. It has a short section on what science can test and what it cannot, and ends with a look back over the sixteen chapters.
- Five E1 concepts now have their home in a section of Volume E1 Chapter 16: refuge-strategy in Section 3, domestication in Section 4, harvest-induced-evolution in Section 5, common-garden-experiment in Section 6, and genetic-rescue in Section 7. The Vietnamese edition renders them as "chiến lược vùng trú ẩn", "thuần hoá", "tiến hoá do khai thác", "thí nghiệm vườn chung" and "giải cứu di truyền".
- The simulation `sims/A1/coil`: coiled shells from three numbers after the model of Raup, the expansion W, the distance D from the axis and the translation T along it. Eight shapes run from a flat coil to a clam, and none is a measured shell. The tests check that each full turn multiplies the distance from the axis by W at each angle.
- The simulation `sims/A1/keytree`: identification keys for the ten animals of a card game, by the halving rule, in all 40,320 orders of the traits and by chance. The tests make every key for up to 8 species, and none has a longest path below the logarithm of the number of species in base 2, rounded up.
- The data set `A1/province-records`: numbers of animal records and of species in Lâm Đồng, Viet Nam, by phylum, by class of the chordates and by year, from the open search of GBIF on 28 December 2026. Birds have 94 percent of the 148,919 records.
- Chapter 1 of Volume A1 Animal Diversity, in English and Vietnamese, with its figures. Chapter 1, "What counts as an animal", teaches that four signs (many cells that hold together, food made by others, a ball of cells, bare cells that move) are evidence and not a rule, that animals are one branch of the tree of life, and that choanoflagellates are its sister group.
- Two A1 concepts now have their home in a section of Volume A1: animal in Chapter 1 Section 5 and choanoflagellate in Chapter 1 Section 6. The Vietnamese edition renders them as "động vật" and "trùng roi cổ áo".
- Chapter 2 of Volume A1 Animal Diversity, in English and Vietnamese, with its figures. Chapter 2, "How to read a body", teaches that you read a strange animal from its mirrors, its front end, the layers of its embryo, its cavity, its rings, its openings and its hard parts, that these features sort a body but do not make a tree, because rings arose more than once and were lost again, and that a key of yes or no questions gives a name and not relatives. It proves that the longest path of a key for a number of species is at least the logarithm of that number in base 2, rounded up, and gives a card game with ten animals.
- Five A1 concepts now have their home in a section of Volume A1 Chapter 2: body-plan and body-symmetry in Section 1, bilaterian and cephalization in Section 2, and body-cavity in Section 4. The Vietnamese edition renders them as "sơ đồ cơ thể", "tính đối xứng cơ thể", "động vật đối xứng hai bên", "sự hình thành đầu" and "khoang cơ thể".
- Chapter 3 of Volume A1 Animal Diversity, in English and Vietnamese, with its figures. Chapter 3, "Trees, not ladders", teaches that all living animals have the same length of history behind them, that the order of the tips of a tree says nothing, that an old split, an old trait and an old species are three different things, and that a loss is a change too. It draws the outline tree of the living animals with its open places, and proves the rule for the number of rooted trees.
- Chapter 3 of Volume A1 is the home of no concept. It recalls the clade and the sister group from Volume E1, Chapter 13.
- Chapter 4 of Volume A1 Animal Diversity, in English and Vietnamese, with its figures. Chapter 4, "Sponges, comb jellies and placozoans", teaches how a sponge pumps water with collar cells, how a comb jelly swims with eight rows of plates and what it did in the Black Sea, and how a flat animal without organs digests its food under its body. It then asks which branch of the animals left first, and shows why long lines can deceive a tree of gene letters, why groups of genes that have mixed on a chromosome do not come apart again, and why the question is still open: it draws a fork and no winner. The home experiment plays the chromosome argument with 20 cards.
- Four A1 concepts now have their home in a section of Volume A1 Chapter 4: sponge and collar-cell in Section 1, ctenophore in Section 3, and placozoan in Section 5. The Vietnamese edition renders them as "bọt biển", "tế bào cổ áo", "sứa lược" and "động vật hình tấm".
- Chapter 5 of Volume A1 Animal Diversity, in English and Vietnamese, with its figures. Chapter 5, "Jellyfish, corals and anemones", teaches how an animal without a brain hunts: one body plan of two layers in two forms, a stinging capsule that fires in less than a millionth of a second with a calculation that checks the measurement, and a net of nerves that Romanes tested with cuts in the bells of living jellyfish. It then sorts the group on a tree, shows how a coral polyp makes stone, and asks what eight years of watching can say about the life of a hydra. The home experiment drops one paper case in two forms, as a tube and as a bell, and times both.
- Five A1 concepts now have their home in a section of Volume A1 Chapter 5: cnidarian in Section 1, polyp and medusa in Section 2, stinging-cell in Section 3, and nerve-net in Section 4. The Vietnamese edition renders them as "ruột khoang", "polip", "dạng sứa", "tế bào gai" and "mạng lưới thần kinh".
- Chapter 6 of Volume A1 Animal Diversity, in English and Vietnamese, with its figures. Chapter 6, "Flatworms and other small lives", teaches why an animal with no blood and no gills is thin, works out the greatest thickness of a sheet that oxygen can feed from both sides, and tests it on the measured sizes of real planarians. It shows how one cell can bring back a whole worm, what changes in a flatworm that lives inside another animal, how a ribbon worm shoots out its proboscis, and how a rotifer and a gastrotrich have organs in a body smaller than a full stop. It then draws the two addresses of *Xenoturbella* on the animal tree as a fork, and names no winner. The home experiment follows a colour into two jelly sheets, 4 and 8 mm thick.
- Four A1 concepts now have their home in a section of Volume A1 Chapter 6: flatworm in Section 1, ribbon-worm in Section 5, and rotifer and gastrotrich in Section 6. The Vietnamese edition renders them as "giun dẹp", "giun vòi", "trùng bánh xe" and "giun bụng lông".
- Chapter 7 of Volume A1 Animal Diversity, in English and Vietnamese, with its figures. Chapter 7, "Snails, clams and squid", teaches that one plan of foot, mantle, shell and radula, changed in size and use, gives a chiton, a snail, a clam and a squid, that the body of a snail twists in the larva and the use of this is debated, that a mussel clears its water with its gill, that a shell grows at its edge and keeps its shape, and that the eye with a lens arose twice. It proves that one more full turn of a coil with constant expansion multiplies the distance from the axis by this expansion, and gives a home lab in which the reader measures the expansion on a picture of a shell.
- Four A1 concepts now have their home in a section of Volume A1 Chapter 7: mollusc and mantle in Section 1, torsion (new) in Section 2, and radula in Section 5. The Vietnamese edition renders them as "thân mềm", "vạt áo", "xoắn vặn" and "lưỡi gai", and the Vietnamese glossary gains "xoang áo" (mantle cavity) and "xà cừ" (nacre).
- Chapter 8 of Volume A1 Animal Diversity, in English and Vietnamese, with its figures. Chapter 8, "Segmented worms and lamp shells", teaches that a body segment is known by its repeated inner parts and not by folds of the skin, that a growing worm adds its rings in front of the end piece, so that the youngest ring is the last, that a crawling earthworm gains one stride with each wave of thick and thin rings, that earthworms and leeches lie inside the bristle worms on the tree, and that a mirror tells a lamp shell from a clam. It sets the evidence for and against one branch of the animals with a lophophore side by side, and gives a home lab in which one earthworm is filmed for ten minutes and put back.
- Three A1 concepts now have their home in a section of Volume A1 Chapter 8: annelid and body-segment in Section 1, and lophophore in Section 7. The Vietnamese edition renders them as "giun đốt", "đốt thân" and "lophophore".
- Chapter 9 of Volume A1 Animal Diversity, in English and Vietnamese, with its figures. Chapter 9, "Roundworms and water bears", teaches that the animals which shed a cuticle stand on one branch in the trees from genes, that a roundworm has only lengthwise muscles and bends because pressure and a coat of crossed fibres stretch them again, that each cell of one small worm has a known origin, and that a water bear is tough when it is dry and tender when it is wet. It gives a lab with moss, one night in rain water and a dish without moss as the control, and it sorts what is firm and what is inferred in the reports on animals that woke after a long time.
- Four A1 concepts now have their home in a section of Volume A1 Chapter 9: ecdysozoan, which is new, in Section 2, nematode in Section 3, and tardigrade and cryptobiosis in Section 5. The Vietnamese edition renders them as "động vật lột xác", "giun tròn", "gấu nước" and "tiềm sinh". The surface tension has an entry in the list of quantities.
- Chapter 10 of Volume A1 Animal Diversity, in English and Vietnamese, with its figures. Chapter 10, "Joint-legged animals", teaches that a skeleton outside, limbs with joints and a moult belong together, and that this one branch holds about 81 of every 100 named animals. It takes a woodlouse apart, follows one moult step by step, reads a measured growth chart, sorts the four living groups by feelers and legs, and puts the insects inside the crustaceans. It weighs the answers to "why so many?" as measured, tested or guessed, and gives a safe home lab with a white tray.
- One A1 concept now has its home in a section of Volume A1 Chapter 10: arthropod. The Vietnamese edition renders it as "chân khớp".
- Chapter 11 of Volume A1 Animal Diversity, in English and Vietnamese, with its figures. Chapter 11, "Insects at a glance", teaches that about a million named species share a body in three parts, six legs and one pair of feelers, that air reaches their cells through tubes, that the origin of their wings is still open, and that they grow up with or without a pupa. It retells the thread experiment of Kopeć, tests one answer to the question why there are so many insects with thirteen pairs of sister groups, and has a lab with a phone and a patch of flowers.
- One A1 concept now has its home in a section of Chapter 11: `insect`. The Vietnamese edition renders it as "côn trùng".
- Chapter 12 of Volume A1 Animal Diversity, in English and Vietnamese, with its figures. Chapter 12, "Starfish and acorn worms", teaches how a starfish works its tube feet with water and holds with glue and not with suction, how a star with five sides grows on the left side of a larva with two, and how the five living groups of echinoderms are one plan in five shapes. It tells in full how one cell of a two-cell sea urchin embryo made a whole small larva, shows the gill slits of the acorn worms, and asks how firm the branch of the deuterostomes is: the old signs in the embryo do not sort well, and the join with the chordates is drawn with a question mark. The home experiment hangs a rubber sucker and a piece of putty over a hole.
- Three A1 concepts now have their home in a section of Volume A1 Chapter 12: echinoderm in Section 1, water-vascular-system in Section 2 and deuterostome in Section 7. The Vietnamese edition renders them as "da gai", "hệ ống nước" and "động vật miệng thứ sinh".
- Chapter 13 of Volume A1 Animal Diversity, in English and Vietnamese, with its figures. Chapter 13, "Animals with a rod in the back", teaches that chordates are a branch whose members mostly have a stiff rod, a hollow nerve cord, slits or pouches in the throat and a tail at one time of life, that a rod turns the pull of a muscle into a bend, that a lancelet keeps the four parts and sieves food with its slits, that a sea squirt larva takes in its tail and rod and becomes a bag, and that in most studies the tunicates, and not the lancelets, are the nearest living relatives of the vertebrates. It sets the evidence for one rod, for the two trees and for the place of the hagfish side by side with what is open, and gives a home lab in which a stuffed sleeve is pulled with and without a stick.
- Four A1 concepts now have their home in a section of Volume A1 Chapter 13: chordate in Section 1, notochord in Section 2, gill-slit in Section 3 and tunicate in Section 4. The Vietnamese edition renders them as "động vật có dây sống", "dây sống", "khe mang" and "sống đuôi".
- Chapter 14 of Volume A1 Animal Diversity, in English and Vietnamese, with its figures. Chapter 14, "Fishes to mammals", asks what a backbone allows. It starts with a mudskipper of the Mekong Delta that walks on two fins, works out how much more a fish must carry on land than in water, and shows a row of bones that bends sideways in a fish and up and down in a running mammal. It shows why the word "fish" names no branch, finds one bone, two bones and many in a fin and a leg, judges an experiment with bichirs raised on land, and follows the wet skin, the egg with a pond, feathers, hair, milk and heat made inside, with what is seen kept apart from what is inferred. The home experiment loads the same paper as a tube and as a rod.
- One A1 concept now has its home in a section of Volume A1 Chapter 14: tetrapod in Section 4. The Vietnamese edition renders it as "động vật bốn chân".
- Chapter 15 of Volume A1 Animal Diversity, in English and Vietnamese, with its figures. Chapter 15, "Ways to live", teaches that the branch of an animal and its way of life are two different things, with four ways of life that each turn up on several branches: partners inside, parasites, colonies, and two lives with a swimming larva. It tells in full how young green worms die without their algae, how killifish that got their flukes in the laboratory move more, and why two colonies of the star sea squirt join or reject each other, and it explains how biologists count at least 223 origins of parasites on the tree. The home experiment is a board game in which crawlers and drifters live on two islands under storms.
- One A1 concept now has its home in a section of Volume A1 Chapter 15: colonial-animal in Section 4. The Vietnamese edition renders it as "động vật tập đoàn".
- Chapter 16 of Volume A1 Animal Diversity, in English and Vietnamese, with its figures. Chapter 16, "How many kinds are there", closes the volume with the question why nobody knows how many kinds of animals live on the Earth. It starts with a small moth from a London park that had no name, and teaches what a name needs, how one mussel can carry many names and one name can hide many species, how the 1.49 million named animals share out over the groups, how ten estimates rest on their assumptions, and how the kinds seen only once give a lower limit for the kinds not seen. The data lab reads the open records of Lâm Đồng, and ten unknown animals bring back the tree of the whole volume.
- One A1 concept now has its home in a section of Volume A1 Chapter 16: described-species in Section 1. The Vietnamese edition renders it as "loài đã được mô tả".
- The simulation `sims/L5/beads`: mark and recapture with a jar of beads. The mean of the Chapman estimate is exactly N when both handfuls together are at least N, and it falls below N when they are smaller.
- The simulation `sims/L5/effort`: the kinds found against the number of sightings, at a place where all kinds are equally common and at one where a few are common and many are rare.
- The simulation `sims/L5/songpicture`: a short Fourier transform in Go that turns a pure tone, a rising whistle and a trill, all made up, into pictures with time and pitch.
- Chapter 1 of Volume L5 Field Biology, in English and Vietnamese, with its figures. Chapter 1, "Going out", teaches that one street tree carries many kinds from its roots to its crown, that amateurs who count in the same way for years give science what no laboratory can, that a day outside has six steps, and that you prepare for the likeliest dangers and take numbers and pictures while everything else stays in its place.
- Two L5 concepts now have their home in a section of Volume L5: epiphyte in Chapter 1, Section 1 and field biology in Chapter 1, Section 2. The Vietnamese edition renders them as "thực vật bì sinh" and "sinh học thực địa".
- Chapter 2 of Volume L5 Field Biology, in English and Vietnamese, with its figures. Chapter 2, "The notebook", teaches that a page is written for a stranger, that six lines (when, where, sky, who, how, for) stand at its head before you look, that what was seen stays apart from what was guessed, that a zero ("looked, found none") differs from a slash ("did not look"), what to write first in rain or in a hurry, how a page becomes rows of a table with two copies, and how field notes from Grinnell's time and Thoreau's tables answered questions a century later. Its lab counts three kinds from one window on thirty mornings.
- One L5 concept now has its home in a section of Volume L5: field notebook in Chapter 2, Section 1. The Vietnamese edition renders it as "sổ ghi chép thực địa".
- Chapter 3 of Volume L5 Field Biology, in English and Vietnamese, with its figures. Chapter 3, "Drawing and photographs", asks which picture lets another person name a living thing: draw to look, draw a leaf or an insect in five steps with proportions measured by a pencil, put a scale bar in the picture because a written "×3" fails on a copy, take the seven views of a plant and the four of an insect, repair focus, light and background, say what a picture loses and what a drawing adds, and keep the first file with a note of each change. It reports published tests on drawing and memory, on five views of 101 plant species, and on 1,418 bumblebees named from photographs. Its lab, "Find my leaf", tests whether another person can find one leaf among twenty by a drawing or by words.
- Volume L5 Chapter 3 gives no concept its home. The Vietnamese edition renders "scale bar" as "thanh tỉ lệ".
- Chapter 4 of Volume L5 Field Biology, in English and Vietnamese, with its figures. Chapter 4, "Time and place", teaches how to say when and where in a way that a stranger can use: look at four times of the day and mark what was not looked for, date a yearly event by one plant, one rule and two looks, read a tide table and leave the shore in time, write a date and a time with the offset of the clock, and give a place in words and in decimal degrees. It shows how long a degree is at several latitudes, how far a phone missed surveyed points in a published test, how to write a radius in metres beside each point, and why digits that nobody measured mislead. Its lab, "Where am I?", reads one point ten times with a phone and has three forms: a market gate, a rice field and a temperate park.
- One L5 concept now has its home in a section of Volume L5 Chapter 4: coordinate-uncertainty in Section 6. The Vietnamese edition renders it as "độ không chắc chắn của toạ độ".
- Chapter 5 of Volume L5 Field Biology, in English and Vietnamese, with its figures. Chapter 5, "How to name a thing", teaches that a list of marks comes before any book or app, that wings, feelers and eyes separate a bee, a wasp and a hoverfly while the bands do not, that a key with $k$ two-way steps on each path separates at most $2^k$ species, what to do when a step does not fit, how place and season change what to expect, why an app always has a name, how to give each rank a step from 0 to 3, and how often beginners and experts err. Its lab asks two people to name the same ten pictures apart.
- Two L5 concepts now have their home in a section of Volume L5 Chapter 5: identification-key in Section 2 and identification-confidence in Section 5. The Vietnamese edition renders them as "khoá phân loại" and "độ chắc chắn của việc định danh".
- Chapter 6 of Volume L5 Field Biology, in English and Vietnamese, with its figures. Chapter 6, "Trees and other plants", teaches how to name a tree without flowers: habit and outline from across the street, five questions for a twig, the bud that tells a leaf from a leaflet, six street trees of Vietnam by leaf, crown and fallen fruit, buds and leaf scars in winter, how often apps, volunteers and botanists are right, and the label of a pressed specimen. Its lab names twenty trees of one street twice.
- One L5 concept now has its home in a section of Volume L5: growth-habit in Chapter 6 Section 1. The Vietnamese edition renders it as "dạng sống".
- Chapter 7 of Volume L5 Field Biology, in English and Vietnamese, with its figures. Chapter 7, "Birds", teaches how to name a bird that you only hear: compare its size with three birds that you know, go through build, bill, tail, legs and movement, trust marks that hold when light, age, sex and season change the colours, put a sound into words with six questions, and read a sound picture. It shows how often people and apps gave wrong names in published tests, how to test the name of an app, how to count birds for ten minutes, and why a count at noon is lower than a count at dawn. Its lab, "One hour of birds", has three forms: a market street, a rice field and a temperate garden in January.
- Two L5 concepts now have their home in a section of Volume L5 Chapter 7: field-mark in Section 2 and sound-picture in Section 4. The Vietnamese edition renders them as "dấu hiệu nhận dạng" and "ảnh phổ âm thanh".
- Chapter 8 of Volume L5 Field Biology, in English and Vietnamese, with its figures. Chapter 8, "Insects and other small animals", teaches how to tilt a flower pot, look and put it back, that movement sorts small animals before legs and wings confirm it, one mark for each of the orders that a beginner meets most, how to tell a hoverfly from a wasp, a bug from a beetle and a termite from an ant, why many flies and small beetles stop at the family, what a slow walk, a beaten branch, a sweep net and a cup in the soil each find and miss, why a dry covered cup counts activity and not number, and which signs after a sting need help at once. No animal is killed in any of its tasks. Its lab counts what comes to a white sheet and a lamp.
- One L5 concept now has its home in a section of Volume L5 Chapter 8: pitfall-trap in Section 5. The Vietnamese edition renders it as "bẫy hố".
- Chapter 9 of Volume L5 Field Biology, in English and Vietnamese, with its figures. Chapter 9, "Signs of the unseen", teaches that a track, a dropping, a chewed shell, a leaf mine, a gall, a camera picture and DNA in water are evidence with a chance of error, that expert names were right for 75 of 144 droppings, and that "the sign is present", "the animal is present" and "how many animals" are three questions; its lab is a tray of smooth sand read for ten mornings without bait.
- Four L5 concepts now have their home in a section of Volume L5 Chapter 9: animal sign, leaf mine, plant gall and camera trap. The Vietnamese edition renders them as "dấu vết động vật", "đường đục lá", "u bướu thực vật" and "bẫy ảnh".
- Chapter 10 of Volume L5 Field Biology, in English and Vietnamese, with its figures. Chapter 10, "Fungi, lichens and mosses", teaches how a lens and a drop of water separate a green film, a moss, a lichen and a fungus on one wall, that a dry moss breathes again within a minute of water, how a lichen lives as a fungus with a partner that catches light, how crusts, leaves and shrubs hold on, what lichens tell about sulfur dioxide and what they do not, how far a crust on a gravestone moves its edge in ten years, how to look at and photograph a mushroom without picking it, why no book, app, photograph or test at home makes a wild mushroom safe, and what to do when somebody has eaten one. Its lab asks who grows on one wall, on the sunny and on the shady side.
- Three L5 concepts now have their home in a section of Volume L5 Chapter 10: lichen-growth-form in Section 3, bioindicator in Section 4 and spore-print in Section 5. The Vietnamese edition renders them as "dạng mọc của địa y", "sinh vật chỉ thị" and "dấu in bào tử".
- Chapter 11 of Volume L5 Field Biology, in English and Vietnamese, with its figures. Chapter 11, "Water life", teaches how to find out who lives in a pond with a net, a white tray, a wet spoon and five minutes of patience, and how to give every animal back at the same place within ten minutes. It goes through the surface, the open water, the plants and the mud, uses the way an animal breathes (tube, bubble, gills) as a first mark for its name, and leads through a key of nine steps to ten groups. It shows what a pond score such as the BMWP counts, how far two people agreed about it in a published test, and why it says nothing about germs. Tadpoles are looked at in the water. The rules against drowning, leptospirosis, schistosomiasis and dengue mosquitoes, and the rule check, clean, dry against carried species and the chytrid fungus, are part of the text. Its lab, "White tray, pond", has three forms: a rice field, a city pond and a temperate garden pond.
- No L5 concept has its home in Volume L5 Chapter 11. It uses the identification key of Chapter 5 and points to concepts of other volumes, such as sampling effort and the standard error.
- Chapter 12 of Volume L5 Field Biology, in English and Vietnamese, with its figures. Chapter 12, "A fair sample", teaches why a square thrown by hand is not placed at random and how two tapes and two numbers from a die place it, how to choose the size of the square and between count, cover and presence, the edge rule of two sides in and two sides out, a line across a change and what it cannot show, how plants in clumps spread the counts, and why a list without its effort cannot be compared. It works out in words how many species a list has when all species are equally common, and compares this with the trees of the 50 hectare plot on Barro Colorado Island. Its lab, "Coins on a grid", needs only a kitchen.
- Two L5 concepts now have their home in a section of Volume L5 Chapter 12: transect in Section 3 and sampling-effort in Section 5. The Vietnamese edition renders them as "tuyến lấy mẫu" and "nỗ lực lấy mẫu".
- Chapter 13 of Volume L5 Field Biology, in English and Vietnamese, with its figures. Chapter 13, "Counting what hides", teaches how to estimate a number that cannot be counted from two handfuls and a mark, why one is added to each count in the formula of Chapman and when the estimate is then right on average, how to state an honest range, which way each broken assumption pushes the number, how the method did against a known count, and how animals are counted without being caught, by the marks nature gave them, by repeat visits, by distances from a line and by ear. Its lab counts the beads in a jar.
- One L5 concept now has its home in a section of Volume L5 Chapter 13: mark-and-recapture in Section 1. The Vietnamese edition renders it as "đánh dấu và bắt lại".
- Chapter 14 of Volume L5 Field Biology, in English and Vietnamese, with its figures. Chapter 14, "Asking a question", teaches that a hunch becomes a question when a count can say no to it, and follows one small study, hedge against fence, from the first question to one page for a stranger: what else differs and how a pair removes it, what counts as one unit and how many pairs are needed, the plan and the trial day before the first count, the zero and the missed visit in the table, the graph of the pairs before the mean, a bar graph with a cut axis, and a test by hand that swaps the labels in all 256 ways. The data of the study are made up and are called so; four published studies stand beside it. Its lab, "Hedge or fence", needs a string, a watch and a coin.
- Chapter 14 is home to no concept. It recalls the terms of Volume F4: experimental unit, pseudoreplication, blocking, permutation test, p-value and p-hacking.
- Chapter 15 of Volume L5 Field Biology, in English and Vietnamese, with its figures. Chapter 15, "Records that last", teaches the four parts of a record and the evidence that lets a stranger correct it, the way of one record from a notebook through a second pair of eyes to an open archive and into a study of the wings of dragonflies, what the labels of museum birds told about a hundred years of soot, which errors travel with a record (a wrong name, a point in the middle of a country, a 31 December that stands for a whole year), how to blur the place of a rare species and say so, what the common licences allow, and how to keep copies on paper, in plain files and in another house. Its lab, "Records near home", compares what the open records of two city squares carry with them, from a data set in the repository.
- Two L5 concepts now have their home in a section of Volume L5 Chapter 15: biological-record in Section 1 and voucher-specimen in Section 3. The Vietnamese edition renders them as "bản ghi sinh học" and "mẫu vật lưu giữ".
- Chapter 16 of Volume L5 Field Biology, in English and Vietnamese, with its figures. Chapter 16, "Care", teaches when you should not look closer: at which distance birds leave a person who walks up to them, the first signs of alarm, the heart of a penguin that sits still while it pays for a visit, walkers near nests, what 25 to 700 walks do to three kinds of plants, how to put a stone back into its own print, when a catch is worth it and who needs a permit, seeds and a fungus that travel on boots and nets and what cleaning does, and how to ask, name, pay and share. It ends with a decision of one minute, go closer, stay or leave, and with one field day that uses the whole volume. Its lab, "How near do your pigeons let you come?", stops at the first raised head and has a control.
- One L5 concept now has its home in a section of Volume L5 Chapter 16: flight-distance in Section 1. The Vietnamese edition renders it as "khoảng cách bỏ chạy".
- The simulation `sims/F12/dough`: yeast cells that double every 2 hours, 16 times as many after 8 hours, and the same cells with a limited amount of sugar.
- The simulation `sims/F12/hundred`: one hundred people with and without a medicine. From 4 to 3 ill people is one quarter less and also 1 person in 100.
- The simulation `sims/F12/luck`: ten thousand charms that do nothing. About one in twenty looks useful in one test, and a second test finds most of the accidents.
- The simulation `sims/F12/bucket`: young mosquitoes in a bucket that is emptied each week, with the days from hatching to wings from a measured table (`couret2014`). None leaves when all young need more than 7 days.
- Chapter 1 of Volume F12 Everyday Biology, in English and Vietnamese, with its nine figures. Chapter 1, "Bread, yoghurt and pickles", asks who works in the dough. It tells how yeast turns sugar into gas and a little alcohol, how a net of gluten holds the gas until the oven sets the loaf, how yeasts and bacteria share a sourdough starter, how the acid of bacteria sets milk, what salt, acid and no air do in a jar of pickles and in fish sauce, and how people found out, from crumbs 14,400 years old to Pasteur and Buchner. The home lab puts balloons on three bottles; the text prints no recipe and sends the reader to tested recipes of a food safety service.
- One concept now has its home in a section of Volume F12: sourdough-starter in Chapter 1 Section 3. The term is English only for now; the Vietnamese edition renders it as "men cái bột chua".
- Chapter 2 of Volume F12 Everyday Biology, in English and Vietnamese, with its figures. Chapter 2, "The brown apple", teaches that a cut breaks walls between things that were kept apart, and that enzymes and air do the rest; that lemon, salt water, cold and boiling slow the browning for four different reasons; that a ripe fruit ripens its neighbours; that fat grows old with air and light, without life; and that a brown colour is not a sign of danger.
- One F12 concept now has its home in a section of Volume F12: `enzymatic-browning`. The Vietnamese edition renders it as "hoá nâu do enzyme".
- Chapter 3 of Volume F12 Everyday Biology, in English and Vietnamese, with its nine figures. Chapter 3, "Safe to eat?", begins with a pot of rice that has stood on the stove since noon. It counts doublings in a warm kitchen, a cool one and a refrigerator, tells why the microbes that smell are mostly not the ones that make people ill, what cold and heat do to microbes and what they cannot do, how hands and boards carry bacteria from a raw chicken to a salad, and what soap changed in trials in London and Karachi. It ends with the five keys of the World Health Organization, who must take more care, and the signs that need help at once. The home lab washes a brown paste of cocoa and oil off the hands; no microbe is grown.
- Two concepts now have their home in sections of Volume F12: foodborne-illness in Chapter 3 Section 2 and cross-contamination in Chapter 3 Section 5. The terms are English only for now; the Vietnamese edition renders them as "bệnh lây truyền qua thực phẩm" and "nhiễm chéo".
- Chapter 4 of Volume F12 Everyday Biology, in English and Vietnamese, with its nine figures. Chapter 4, "What food becomes", asks where the rice of dinner goes. It teaches what two plates of real food are made of and why no food on them wears a crown, what the tongue tells and what the nose tells, why the body cuts strings of starch and protein into beads, the way of a mouthful with the times of a capsule and of blue muffins, how most of what is burned leaves with the breath, and what the microbes make of fibre. It tells the tests on Alexis St. Martin from his side too, and it gives no diet advice. The home lab lets a taster name five soft foods with the nose closed and open.
- Chapter 4 of Volume F12 gives one concept a home, dietary fibre, and adds it to the register. It promises five others to the chapters that will hold them: essential nutrient, health claim, amino acid, enzyme and cellular respiration.
- Chapter 5 of Volume F12 Everyday Biology, in English and Vietnamese, with its eight figures. Chapter 5, "A pot on the window", asks what a plant wants. It teaches that a plant builds itself from air, water and light and takes only a little from the soil, as the willow of van Helmont began to show; that a bright room is dim beside the street; that the tip of a shoot feels the light, as the caps of the Darwins showed; that water goes up and out while roots need air, so a pot with no hole drowns its plant; that a yellow leaf has many causes and a few checks; and that a few pots do not clean the air of a home. The home lab sprouts seeds in wet and in flooded cotton.
- Chapter 5 of Volume F12 gives no concept a new home. It promises six to later volumes: photosynthesis, germination, transpiration, xylem, stoma and mineral-nutrient. Two organisms enter the registry: Dieffenbachia seguine and Phalaris canariensis.
- Chapter 6 of Volume F12 Everyday Biology, in English and Vietnamese, with its nine figures. Chapter 6, "Under the garden", asks who eats the leaves. It teaches that fungi and bacteria soften a fallen leaf, that woodlice, millipedes and worms bite it to pieces, and that most of it goes back into the air, how Darwin's chalk line showed the work of worms, what a mushroom is and why no app may choose a dinner, why a compost heap gets warm, and why worms do harm in some northern forests. In its lab the reader buries tea bags.
- Chapter 6 of Volume F12 gives the concept compost its home. It promises three concepts that have no home yet: decomposition, hypha, bacterium. No organism enters the registry.
- Chapter 7 of Volume F12 Everyday Biology, in English and Vietnamese, with its eight figures. Chapter 7, "Visitors", asks whether the insect at the window is a friend. It tells nine visitors of one window apart by one mark each; says why insects circle a lamp, why wasps come to sweet drinks in late summer, and why most bees have no hive; follows a dengue mosquito through nine days in a bucket and says why only the females bite; weighs what has been tested against mosquitoes and dengue, among it the trial with Wolbachia in Yogyakarta and the work of whole neighbourhoods in Nicaragua and Mexico; and ends with the answer that friend and enemy are words about us. The home lab counts the water places of a home on three days. What to do after a sting comes from pages of the National Health Service of England.
- One F12 concept now has its home in a section of Volume F12: `source-reduction` in Chapter 7 Section 5. The Vietnamese edition renders it as "giảm nguồn sinh sản". Four organisms enter the registry: Hemidactylus frenatus, Musca domestica, Vespula vulgaris and Wolbachia pipientis.
- Chapter 8 of Volume F12 Everyday Biology, in English and Vietnamese, with its figures. Chapter 8, "Weeds, lawns and street trees", teaches that a weed is a plant that stands where somebody does not want it; that living seeds wait in the soil, and that 20 of 50 seeds in a bottle of 1879 still sprouted in 2021; that grass survives the mower because its growing point stays close to the soil; that the plants in the streets of Montpellier came to make more heavy seeds over about 5 to 12 generations, with no plan; and that the shade of a street tree cools the ground by ten degrees or more, and the air hardly at all.
- One F12 concept now has its home in a section of Volume F12: `soil-seed-bank`. The Vietnamese edition renders it as "ngân hàng hạt trong đất".
- Chapter 9 of Volume F12 Everyday Biology, in English and Vietnamese, with its figures. Chapter 9, "The dog that was a wolf", teaches that people change an animal by choosing its parents again and again, what is sure and what is open about the first dogs, what the foxes of Novosibirsk show and do not show, how little a breed tells about behaviour, and what a short nose can cost.
- One F12 concept now has its home in Chapter 9: breed. The Vietnamese edition renders it as "giống".
- Chapter 10 of Volume F12 Everyday Biology, in English and Vietnamese, with its eight figures. Chapter 10, "What does the cat see?", asks which senses other animals have that are not ours. It tells why the eyes of a cat shine and what a cat sees better and worse than a person, which colours a dog tells apart and how it reads a direction from five footsteps, who hears above our limit, how von Frisch asked bees about a blue card, how a shark finds a buried fish by its electricity, and what no test can say about how a sense feels. The last section brings this home: play at dusk, loud high sounds, cats and birds, and the rule to wash a bite and get medical help at once. The home lab lets a willing dog or cat choose between two cups.
- No concept has its home in Chapter 10 of Volume F12. The chapter links forward to retina, conditioning, blinding and natural-selection.
- Chapter 11 of Volume F12 Everyday Biology, in English and Vietnamese, with its figures. Chapter 11, "Sleep", teaches that a night is a line of rounds with slow-wave sleep early and REM sleep late, that two things make you sleepy, the time awake and a clock in the body, that people in a cave and in a bunker without daylight kept a day of their own of a little more than 24 hours and that light sets it right, how much of an afternoon coffee is left at bedtime, how sleep changes from baby to old age and why teenagers are late, where the numbers behind "eight hours" come from, which uses of sleep are well supported and which are open, and what trials show about long-lasting poor sleep and which signs need a doctor. The lab is a week with the reader's own normal sleep.
- Chapter 11 of Volume F12 homes no concept: `sleep`, `circadian-rhythm` and `two-process-model` are promises to Volumes N12 and A13.
- Chapter 12 of Volume F12 Everyday Biology, in English and Vietnamese, with its figures. Chapter 12, "Move, breathe, sweat", teaches what changes on three floors of stairs: that a working muscle asks for oxygen and sugar and gives off carbon dioxide and heat, that the heart pumps more and the vessels send the blood to the muscles and the skin, that carbon dioxide more than oxygen sets the breath, that a drop of sweat cools only when it dries, what the pulse at rest is and how weeks in bed or weeks of training change it, and what the drivers and conductors of London buses, their uniforms and later trials can and cannot show about moving and health. The lab is the reader's own pulse before and after a stair, with the health question and the stop rule first.
- Chapter 12 of Volume F12 homes the concept `resting-heart-rate`; `muscle-contraction`, `cellular-respiration`, `homeostasis-s21`, `heart`, `lung` and `confounder` are promises to Volumes S21, S17, S2 and F20.
- Chapter 13 of Volume F12 Everyday Biology, in English and Vietnamese, with its figures. Chapter 13, "A cold, a fever", teaches that a cold goes from the throat to the nose to the cough and how long it lasts in adults and children, that most of what you feel is the answer of your own body, how a virus and a bacterium differ in size and make, why an antibiotic does nothing against a cold and what 100 people with it and 100 without it had in a trial, that a fever is the thermostat of the body turned up and why you shiver while hot, what is open about whether a fever helps, what volunteers in wet socks and ships to far islands showed about cold weather, why colds come again while measles comes once, what trials found on washing hands, fresh air and masks, and which signs need help at once in adults, children and babies. The lab is a sneeze from a spray bottle with tea, with and without a cloth in front.
- Chapter 13 of Volume F12 homes one concept: `fever`, in the section on the thermostat; `bacterium` and `virus` are promises to Volume S22, `antibiotic` to S7, `antibiotic-resistance` to B7, and `antibody` and `immunological-memory` to H1.
- Chapter 14 of Volume F12 Everyday Biology, in English and Vietnamese, with its nine figures. Chapter 14, "Vaccines and medicines", teaches that a vaccine shows the body a harmless likeness so that some cells remember it, that a tablet goes everywhere in the blood and so also acts where nobody wanted it, how the polio trial of 1954 drew lots and kept a secret, what an empty inhaler changes and what it does not, how "one quarter less" becomes a count of one hundred people, how a rare harm of the first rotavirus vaccine was found from fifteen reports, and how many protected people protect a baby from measles, with the counts of Samoa. In the lab readers work out the table of a real trial from Bangladesh and Viet Nam. The program `hundred` plays trials of three sizes.
- Chapter 14 of Volume F12 is the home of the concepts `placebo` and `absolute-risk-reduction`. The dataset `rotavirus-trial` is new.
- Chapter 15 of Volume F12 Everyday Biology, in English and Vietnamese, with its figures. Chapter 15, "It runs in the family", teaches that each parent hands on one of two cards by lot, so a trait can hide for a generation and "about 1 of 4" holds for many families and not for one, that height hangs on thousands of cards and on childhood, as a chart of a century shows for South Korea and Viet Nam, that eye colour, tongue rolling and ear lobes are not the simple cases of the school book and never show who belongs to whom, that families also hand on salt, smoke and laughter, what twins and adopted children can and cannot tell, how the same cards are used differently at five, fifteen, fifty and eighty, what a raised risk means in numbers of people with coeliac disease as the example, and what a genetic test by post reads, misses and tells about relatives, and whom to ask. The lab is a family of paper fish drawn with cards and coins.
- Chapter 15 of Volume F12 homes no concept: gene, allele, chromosome, polygenic inheritance, heritability and DNA are promises to other volumes.
- Chapter 16 of Volume F12 Everyday Biology, in English and Vietnamese, with its figures. Chapter 16, "Is it true?", teaches seven questions for any headline about health: who or what was studied, how many, compared with what, how big the effect is, who paid, who repeated it, and what now. It shows that mice are often lost on the way to the headline, that of 10,000 charms that do nothing 454 look useful once, that a health programme looked good only until chance drew the groups, how "18 percent more risk" becomes 10 people of 1,000, and how a magnesium drip that looked good in seven small trials did nothing for 58,050 people. It walks from a news story to the paper with free tools, tests cocoa capsules, ginkgo tablets and copper bracelets, tells how one nose found the smell of Parkinson's disease, and says when to ask a doctor or a pharmacist. The lab sets the avocado harvest of the world beside the survival of children, two lines that rise together with no link shown between them. The chapter ends with a look back over the house of the volume.
- Chapter 16 of Volume F12 homes one concept: `health-claim`. `confounder`, `control-group`, `risk-ratio`, `publication-bias` and `placebo` are promises.
- The simulation `sims/F5/logistic`: a population that grows to a limit, by the closed solution, by the rule of Runge and Kutta and by straight steps. The tests check that half the step makes the error of the rule 16 times smaller and that of straight steps 2 times smaller, and that the run agrees with the closed solution.
- The simulation `sims/F5/predprey`: prey and hunters that go round for ever, with fishing if the reader wants it. The tests check that the constant of Lotka and Volterra does not change, that a round closes, and that the means over a round are the level at rest.
- The simulation `sims/F5/outbreak`: the textbook model of susceptible, infected and recovered people in a town, with immune people from the start if the reader wants them. The tests check the final share against z = 1 - exp(-R0 z), the size of the peak, and that nobody is lost.
- The simulation `sims/F5/birthdeath`: molecules made and lost one at a time in 10,000 cells that are all alike. The tests check that the mean and the variance are both k/g, for three means and over 100 seeds.
- The simulation `sims/F5/front`: a species that spreads along a coast by diffusion and growth. The tests check that the speed comes close to 2 sqrt(rD) from below, that the gap falls as theory says, and that four times the diffusion makes the front twice as fast.
- The simulation `sims/F5/trade`: colonies of cells that divide and die, and a fit that looks for both rates again. The tests check that the means give the difference of the rates only, that the variances give the sum, and that the stated standard errors are right over 60 experiments.
- The shared package `sims/lib/kinetics`: logistic growth, the curves of Hill and of Michaelis and Menten, and making, loss, births and deaths for `sims/lib/ssa`. The tests check the curves by hand and the exact mean and variance of births and deaths.
- Chapter 1 of Volume F5 Mathematical Models in Biology, in English and Vietnamese, with its figures. Chapter 1, "What a model is for", teaches that a wrong map is useful for the question it was drawn for, that a short story becomes boxes and arrows in five steps, that a rule worked out by hand for four days of a made-up cold on a ship shows why the cold stops before it has reached everybody, that each arrow and each missing arrow is an assumption, and that to describe, to predict and to explain are three different things to ask of a model. It reads the note on thermometer crickets by Carl and Edward Bessey of 1898 as a test of a rule in another garden.
- Four F5 concepts now have their home in a section of Volume F5 Chapter 1: mathematical-model in Section 1, state-variable in Section 2, model-parameter in Section 3 and model-assumption in Section 4. The Vietnamese edition renders them as "mô hình toán học", "biến trạng thái", "tham số của mô hình" and "giả định của mô hình".
- Chapter 2 of Volume F5 Mathematical Models in Biology, in English and Vietnamese, with its figures. Chapter 2, "Discrete steps", teaches how a population goes from this year to the next. It begins with the winter counts of the whooping cranes of Texas and does the births and losses of each year as bookkeeping, then multiplies by one factor each year and tests the forecast on a survey of 2025. A meadow with room for 1,000 plants adds the crowd. The reader walks on a cobweb diagram, finds the fixed points, and proves that a fixed point pulls when the size of the slope there is below 1. The last sections show cycles and chaos in the same rule, and the jars of flour beetles in which a rule with three stages foretold them. A lab needs only a pocket calculator, and the new data set `whooping-cranes` holds the counts of 66 winters.
- Four F5 concepts now have their home in a section of Volume F5 Chapter 2: difference-equation in Section 1, fixed-point and cobweb-diagram in Section 4, and deterministic-chaos, a new concept, in Section 6. The Vietnamese edition renders them as "phương trình sai phân", "điểm bất động", "biểu đồ mạng nhện" and "hỗn loạn tất định". The symbols λ, K and f enter the notation registry.
- Chapter 3 of Volume F5 Mathematical Models in Biology, in English and Vietnamese, with its figures. Chapter 3, "Rates of change", teaches that an equation of change says in words: the change is what comes in minus what goes out. A patch of water hyacinth takes the reader from a rule with steps to a rate, and egrets on a rice field show how to turn a story into an equation. Caffeine in the blood is lost by equal shares and alcohol nearly by equal amounts, and logarithmic paper tells the two apart. The chapter finds the level at which making and losing are equal, shows that the rate of loss sets the pace, and proves that the number never goes below zero. It reads the cooling of quail eggs from open data of 2015, checks an equation by its units, and has a lab with two cups of warm water.
- Three F5 concepts now have their home in a section of Volume F5 Chapter 3: rate-equation in Section 2, exponential-decay in Section 3, and dimensional-check in Section 7. The Vietnamese edition renders them as "phương trình tốc độ", "suy giảm theo hàm mũ" and "kiểm tra thứ nguyên".
- Chapter 4 of Volume F5 Mathematical Models in Biology, in English and Vietnamese, with its figures. Chapter 4, "Limits to growth", teaches that growth stops because the growth of each individual falls as the crowd grows. A dish of duckweed with 200 places gives the logistic equation, and the yeast that T. Carlson measured hour by hour, printed again by Raymond Pearl in 1925, tests its straight line. The chapter shows that the whole population grows fastest at half of the ceiling, that births and deaths together make the ceiling, and that the free places for each individual shrink by equal shares, which gives the S-shaped curve. Then it doubts the equation: three curves miss the first seven readings of the yeast by the same small amount and forecast ceilings of 657, 7,706 and 255,000, and the ceilings once computed for Belgium and for the United States did not hold. It has a home lab with ten cups of duckweed, five crowded and five thinned.
- One F5 concept now has its home in a section of Volume F5 Chapter 4: logistic-equation in Section 1. The Vietnamese edition renders it as "phương trình logistic".
- Chapter 5 of Volume F5 Mathematical Models in Biology, in English and Vietnamese, with its figures. Chapter 5, "Phase lines and planes", teaches how to see where a system goes without solving its equations. A pond with snails turns the logistic equation into a line with arrows, and the slope of the rate tells whether a resting point pulls and how fast. Yeast on table sugar and the traps for the moth *Lymantria dispar* show a critical size below which a population dies out. A flowering bulb leads from the line to the plane, with a recipe in four steps for nullclines, and a flower with its only bee gives a critical line. A test of four slopes tells a node, a spiral and a saddle apart. Then the reader follows measured cultures of yeast that makes an enzyme and yeast that only takes: a sudden change killed five of six, and the same change in two steps killed none. The new data set `yeast-phase-plane` holds the points of these cultures, and a lab asks where their density stands still.
- Five F5 concepts now have their home in a section of Volume F5 Chapter 5: phase-line in Section 1, allee-effect in Section 3, phase-plane in Section 4, and nullcline and separatrix in Section 5. The concepts allee-effect and separatrix are new. The Vietnamese edition renders them as "đường pha", "hiệu ứng Allee", "mặt phẳng pha", "đường đứng yên (nullcline)" and "đường phân cách (separatrix)".
- Chapter 6 of Volume F5 Mathematical Models in Biology, in English and Vietnamese, with its figures. Chapter 6, "Binding and enzymes", asks how molecules that meet and part make a curve that bends. The receptors of a yeast cell show where binding comes to rest and why more scent settles sooner. An enzyme has a fast clock and a slow clock, and from the two the reader derives the Michaelis-Menten equation, then tests where the shortcut fails: in a leaf there is as much rubisco as there is sugar for it. The chapter states and proves how large a rise in the input a Hill function needs to go from 10 to 90 percent, reads the steep motors of *E. coli*, and has a lab in which paper discs with baker's yeast rise in weak peroxide.
- Two F5 concepts now have their home in a section of Volume F5 Chapter 6: quasi-steady-state in Section 3 and hill-function in Section 7. The Vietnamese edition renders them as "trạng thái tựa ổn định" and "hàm Hill".
- Chapter 7 of Volume F5 Mathematical Models in Biology, in English and Vietnamese, with its figures. Chapter 7, "Switches", teaches how a cell stays on or off after the signal has gone: why the mean of a flask hides full and empty bacteria, how to find the sign of a loop, the three states of rest of a protein that helps its own making, the two thresholds of the way up and the way down, a switch built from two repressors, and the frog egg that matures and does not go back.
- Three F5 concepts now have their home in a section of Volume F5 Chapter 7: feedback loop, bistability and hysteresis. The Vietnamese edition renders them as vòng điều hoà ngược, tính lưỡng ổn and hiện tượng trễ.
- Chapter 8 of Volume F5 Mathematical Models in Biology, in English and Vietnamese, with its figures. Chapter 8, "Rhythms", asks how a system can keep time with nothing outside to beat it, and answers with a brake that comes late. A hand at a shower tap shows it in a table, and the growth equation with a delay gives the border between rest and a swing, with a proof that a swing of constant size there lasts four delays. The reader sets 180 counts of Nicholson's caged blowflies beside a model with a delay of two weeks, and sees what it gets right (a period of 38 days) and wrong (the height of the peaks). The later sections explain the limit cycle, the ring of three genes called the repressilator, and the three proteins of a cyanobacterium that keep a daily rhythm in a tube. A lab with a die and paper steers a number that is reported late, and the new data set `blowflies` holds the counts.
- Two F5 concepts now have their home in a section of Volume F5 Chapter 8: time-delay in Section 1 and limit-cycle in Section 4. The Vietnamese edition renders them as "độ trễ" and "chu trình giới hạn". The symbols τ, ω, θ, α and others of the chapter enter the notation registry.
- Chapter 9 of Volume F5 Mathematical Models in Biology, in English and Vietnamese, with its figures. Chapter 9, "Two species", teaches why hunters and hunted rise and fall. It begins with the share of sharks on the fish markets of Trieste and Fiume in the First World War, turns the story into boxes, arrows and the equations of Lotka and Volterra, and follows hares and lynx by hand round the four quarters of the phase plane. The reader finds the quantity that each run keeps and proves that it does not change, and derives the time of a small turn and what fishing does to the averages. A lab holds the fur records of Canada against the model, and an experiment with fences and an island without lynx show what the model leaves out. A hunter that gets full gives a limit cycle, and two kinds of Paramecium on one food give the equations of competition. Three new data sets, `adriatic-fish`, `hare-lynx-furs` and `gause-paramecium`, hold the numbers.
- The F5 concept conserved-quantity now has its home in Volume F5 Chapter 9, Section 3. The Vietnamese edition renders it as "đại lượng bảo toàn". The symbols V, T, x*, y* and the letters of the two pairs of equations enter the notation registry, and Lynx canadensis, Paramecium aurelia and Didinium nasutum enter the list of organisms.
- Chapter 10 of Volume F5 Mathematical Models in Biology, in English and Vietnamese, with its figures. Chapter 10, "Epidemics", teaches that three boxes and two arrows are enough to make an outbreak that rises, falls and ends, that an outbreak grows only while the susceptible people number more than N/R0, that infections go on after the peak, that the share of people infected in the end solves z = 1 - exp(-R0 z) and leaves some people over, and that an immune share above 1 - 1/R0 keeps an outbreak from growing. It fits the model to the boys in bed of a boarding school in 1978, shows that the same fit gives a wrong count of the boys who were ill, and reads the two-year waves of measles in England and Wales as a sign of what the three boxes leave out.
- Three F5 concepts now have their home in a section of Volume F5 Chapter 10: sir-model in Section 1, epidemic-threshold in Section 2 and final-size in Section 4. The Vietnamese edition renders them as "mô hình SIR", "ngưỡng bùng phát dịch" and "quy mô cuối cùng".
- Chapter 11 of Volume F5 Mathematical Models in Biology, in English and Vietnamese, with its figures. Chapter 11, "The spike", teaches that a membrane is a circuit whose conductances follow the voltage, that holding the voltage still lets you read them, that gates which open and shut at measured rates give four equations, and that these equations draw the spike, its threshold and its speed of 18.8 metres per second against 21.2 measured, although nobody had seen a channel. It then shows what the good fit left open, and what single channels and their structure confirmed or corrected later.
- Two F5 concepts now have their home in a section of Volume F5 Chapter 11: membrane-conductance in Section 2 and gating-variable in Section 4. The Vietnamese edition renders them as "độ dẫn của màng" and "biến cổng".
- Chapter 12 of Volume F5 Mathematical Models in Biology, in English and Vietnamese, with its figures. Chapter 12, "Small numbers", teaches what changes when there are only ten molecules or ten animals. It turns the two arrows of a rate equation into chances for one step up and one step down, shows that such a count at rest has a variance equal to its mean, and tests this with messages counted in single yeast cells. It retells the experiment with two colours in one bacterium, carries out the method of Gillespie by hand, finds the chance that a growing flock of black robins dies out by bad luck, and explains the jackpots of Luria and Delbrück by early mutations. The home experiment plays ten colonies of dry beans with coins.
- Two F5 concepts now have their home in a section of Volume F5 Chapter 12: demographic stochasticity in Section 2 and the Gillespie algorithm in Section 4. The Vietnamese edition renders them as "biến động ngẫu nhiên sinh tử" and "thuật toán Gillespie".
- Chapter 13 of Volume F5 Mathematical Models in Biology, in English and Vietnamese, with its figures. Chapter 13, "Space", teaches that the root of the area of the muskrats around Prague grows along a straight line, that mixing by itself gets slower and slower, that growth and mixing together make a front which runs at the speed 2 root(rD), that this speed was known before the race for single cells in a channel and is a wide range for the muskrat, and that two substances which spread at different speeds can make a small difference grow into stripes and spots. It weighs the evidence for and against Turing's idea in angelfish, in the palate of the mouse, in the zebrafish and in the fly.
- Three F5 concepts now have their home in a section of Volume F5 Chapter 13: reaction-diffusion in Section 3, travelling-wave in Section 4 and diffusion-driven-instability in Section 6. The Vietnamese edition renders them as "phương trình phản ứng khuếch tán", "sóng chạy" and "mất ổn định do khuếch tán".
- Chapter 14 of Volume F5 Mathematical Models in Biology, in English and Vietnamese, with its figures. Chapter 14, "Fitting", teaches how the numbers of a model are found from data, and how far they can be trusted. It starts with the seven tubes of sugar of Michaelis and Menten from 1913 and finds the top speed and the half point with the smallest misfit by hand. It shows why the old straight-line plot stretches the errors of the slow tubes, and turns the chance of data into a likelihood with the 400 squares of yeast cells that Student counted in 1907. The last sections give a range for a fitted number, walk along a valley of pairs that fit equally well, and show that a total count gives births minus deaths and never the two rates, until the young are counted apart or the spread of many colonies is measured. A lab fits a second series of 1913 in two ways, and the data set `michaelis-menten-1913` holds the rates.
- Four F5 concepts now have their home in a section of Volume F5 Chapter 14: model-fitting in Section 1, likelihood-function and maximum-likelihood, a new concept, in Section 4, and identifiability in Section 7. The Vietnamese edition renders them as "khớp mô hình", "hàm hợp lí", "hợp lí cực đại" and "tính nhận dạng được". The symbols v, V_max, K_M, M, h, σ, μ, x, s, L, N, b, d and W enter the notation registry for this chapter.
- Chapter 15 of Volume F5 Mathematical Models in Biology, in English and Vietnamese, with its figures. Chapter 15, "Criticism", teaches how to find out whether a model that fits is wrong. It follows single rods of *E. coli* that divide in narrow channels for 70 generations. A timer with one parameter gives all their mean lengths, and it could not have failed there. A residual plot, lineages that the fit has not seen and a change of one percent each speak against it. The sizer fails the other way, and the adder, a rival with another mechanism, foretells how cells born too long come back. The last sections show two mechanisms behind the adder and the experiment that tells them apart in these cells. A lab judges the three rules at another temperature with a pocket calculator, and the new data set `dividing-rods` holds the lengths at birth and at division of the cells at three temperatures.
- Three F5 concepts now have their home in a section of Volume F5 Chapter 15: model-criticism in Section 1, residual-plot in Section 2 and sensitivity-analysis in Section 4. The Vietnamese edition renders them as "phê phán mô hình", "đồ thị phần dư" and "phân tích độ nhạy". The symbols L_b, L_d, L^*, Δ, c, f, S and s enter the notation registry.
- Chapter 16 of Volume F5 Mathematical Models in Biology, in English and Vietnamese, with its figures. Chapter 16, "A model that others can run", teaches what a stranger needs in order to run your model. It begins with 455 published models of which 169 did not run, and rebuilds the sunflower curve of H. S. Reed and R. H. Holland of 1919 from its printed page, where the word "log" decides between a good curve and a wrong one. The reader learns to give check values, sees how the size of a step changes the answer on another machine, writes the model as a file for machines, and chooses a licence and a version number. A hand-over sheet with seven lines closes the reader's own model, and a pause in the growth tells apart two mechanisms that draw the same curve. The new data set `sunflower-1919` holds the twelve mean heights and the model as a file.
- Three F5 concepts now have their home in a section of Volume F5 Chapter 16: check-value in Section 3, model-archive in Section 5 and open-licence in Section 6. The Vietnamese edition renders them as "giá trị kiểm tra", "kho lưu trữ mô hình" and "giấy phép mở".

### Changed

- The handbook uses bhb 0.2.2. A range such as `\qtyrange{5.5}{10}{µm}` and an angle such as `\ang{137.5}` now print as they should in Volumes A1 and F12. The page showed the command itself before. The rule S013 now also reads the text outside the mathematics.

## v0.10.1 (2026-12-29)

This patch release repairs the figures of five volumes and the statements that were wrong beside them. Each figure of F1, F2, F3, G1 and C1 was looked at as a picture, in English and in Vietnamese, in pull requests #132 to #136. No label, concept home or volume code changes.

### Changed

- F1 Biology by the Numbers: 99 of the 114 figures are repaired or redrawn, so that labels stand clear of lines and a drawing that says it is to scale is to scale. Chapter 8 has its first Vietnamese drawings, and the figure descriptions of Chapter 15 are now in Vietnamese.
- F2 Chemistry for Biology: 170 of the 175 figures are repaired or redrawn, and 24 have their first Vietnamese drawing. Curves follow their equations.
- F3 Organic Chemistry for Biology: all 191 figures are drawn anew. Structures, wedges, charges and electron arrows are checked. Chapters 1, 2 and 4 have their first Vietnamese drawings.
- G1 Genetics: 140 of the 155 figures have a new drawing, and four have their first Vietnamese drawing.
- C1 Cell Biology: about 252 of the 262 figures are repaired or redrawn, and 22 have their first Vietnamese drawing.
- The Vietnamese text of these volumes uses one form for each element name and acid name.

### Fixed

- F1 Chapter 2: the ruler example reads a pod of 7.45 cm, with the last digit estimated between two millimetre marks.
- F1 Chapter 6: the excluded volume is the room closed to the centre of a new molecule, not the share that is filled.
- F1 Chapter 10: the organs of a person lying still add to about 80 watts, and the brain and the liver take about 17 watts each.
- F1 Chapter 13: the onion has about three times the genes of a human, and these genes fill under a twentieth of its extra DNA. The largest genome known is that of the fork fern *Tmesipteris oblanceolata*. Two answers of the exercises are corrected.
- F1 Chapter 15: a mouse and an elephant have the same number of heartbeats in a life within a factor of two.
- F2: the iron of haemoglobin stays Fe2+ when it carries oxygen, blood is steady because the lung and the kidney keep its buffer pair open, oxygen carries more of the mass of glucose than carbon, and decay and vibration no longer stand on the ladder of the Arrhenius law. Chapter 13 shows the oxygen curve of a muscle at hard work. The Vietnamese laboratory work with vinegar asks for baking soda.
- F3: the carbon frame of alanine, the five large groups of glucose, the size of a phosphate group, the step from an aldehyde to an acid, and the arrows of the aldol and imine strips.
- G1: the age of the mother adds a little to the count of new mutations, one of the sons of Queen Victoria had haemophilia, sterilisation laws in the United States went on after 1945, and the yarrow figure shows measured heights. The drawings of the cross of four, of the snail shells and of gene conversion show the biology right.
- C1: karyotypes show 46 chromosomes, potassium leaves the cell through its channel, the counts of DNA in Chapters 13 and 14, the signal to the heart in Chapter 12, the Golgi protein of Chapter 8, the potato plot of Chapter 6, and the year of the first adult frogs from moved nuclei in Chapter 16. Drawings are no longer called photographs.
- C1 Chapters 4, 7 and 10: fifteen links were printed with their brackets, as in "[[Chapter 2>]]", in both languages. They are links now.

## v0.10.0 (2026-12-28)

This is the milestone release for Volume F4 Experiments and Statistics. All 16 chapters are written, with their figures, in English and Vietnamese, and the volume passes every check with no fault. The chapters came in pull requests #102 to #116 and #120. Four statements of the volume have a proof on paper and a proof in Lean, in biology-lean v0.10.0.

No second reader has read the volume yet. No person who teaches biology in Vietnamese has read the Vietnamese text, so it is a draft.

### Added

- Volume F4 Experiments and Statistics now has its skeleton: the volume file, the chapter list of 16 chapters, and the concept promises for the shelf. The volume sits at undergraduate level, year 1, and follows school Volume S25.
- Chapter 1 of Volume F4 Experiments and Statistics, in English and Vietnamese, with its figures. Chapter 1, "A fair question", teaches that every claim of cause hides a comparison, that a comparison teaches only when the groups differ in one thing and nothing else, that a second cause riding along tangles the result, that a sharp measure must be named before the test, and that an experiment sets the one thing that differs while an observation watches found groups.
- One F4 concept now has its home in a section of Volume F4: fair-test in Chapter 1 Section 2. The term is English only for now; the Vietnamese edition renders it as "phép thử công bằng".
- Chapter 2 of Volume F4 Experiments and Statistics, in English and Vietnamese, with its figures. Chapter 2, "Compare", teaches that a treated group that merely changed proves nothing, because living things grow and heal on their own, so you need a control group watched beside the treatment to show what would have happened anyway. It builds the three controls in turn: the untreated control for time and place, the blank for the act of treating, and the positive control for a live experiment, and reads James Lind's scurvy trial of 1747 as the first controlled comparison of a treatment.
- Three F4 concepts now have their home in a section of Volume F4 Chapter 2: control-group, blank and positive-control. The terms carry Vietnamese forms: "nhóm đối chứng", "mẫu trắng" and "đối chứng dương".
- Chapter 3 of Volume F4 Experiments and Statistics, in English and Vietnamese, with its figures. Chapter 3, "Chance as a tool", teaches that living things differ in ways you cannot name or hold the same, that random assignment hands the split to a chance device so no feature of a unit sways where it lands, that equal groups come from a random number per unit and a sorted cut, that blocking groups alike units and randomises within each block to hold a named nuisance the same, and that blind measurement hides the group from a person who could sway the reading.
- Two F4 concepts now have their home in a section of Volume F4: random-assignment in Chapter 3 Section 2 and blinding in Chapter 3 Section 5. A new concept, blocking, has its home in Chapter 3 Section 4; the Vietnamese edition renders it as "chia khối".
- Chapter 4 of Volume F4 Experiments and Statistics, in English and Vietnamese, with its figures. Chapter 4, "The unit", teaches what the experimental unit of a study is and how to tell it from the thing measured, the difference between a biological replicate and a technical replicate, the common fault of pseudoreplication, why counting repeat looks as independent units shrinks the error bars without making the result surer, and the two-step cure of making one number per unit and then comparing the units.
- Three more F4 concepts now have their home in sections of Chapter 4: experimental-unit in Section 1, replication in Section 2, and pseudoreplication in Section 3. The terms are English only for now.
- Chapter 5 of Volume F4 Experiments and Statistics, in English and Vietnamese, with its figures. Chapter 5, "Taking a sample", teaches that a sample stands in for a population only when every member has a known chance to be chosen, how a simple random sample gives that, how sampling bias lets the way you collect quietly favour some members and miss others, and why a bigger biased sample gives a confident wrong answer rather than a right one. It ends with drawing places at random so a field survey does not lean on the plots near the path.
- Two F4 concepts now have their home in a section of Volume F4 Chapter 5: random-sample in Section 2 and sampling-bias in Section 3. The terms carry Vietnamese forms: "mẫu ngẫu nhiên" and "thiên lệch lấy mẫu".
- Chapter 6 of Volume F4 Experiments and Statistics, in English and Vietnamese, with its figures. Chapter 6, "Look first", teaches that you draw and read the data before any test, that a small sample is best shown as every point, that the median and the quartiles give a middle and a spread that a far value cannot drag, that a box plot draws the five-number summary as one small picture, and that a bar with an error bar can hide the shape so well that four different data sets give the same bar.
- Chapter 7 of Volume F4 Experiments and Statistics, in English and Vietnamese, with its figures. Chapter 7, "Variation is the news", teaches that the spread of a group is a fact worth reporting, builds the variance as the mean squared deviation and the standard deviation as its root, shows that the spread of the individuals does not shrink as the sample grows while the uncertainty of the mean does, and uses the coefficient of variation to compare spreads across scales.
- Three F4 concepts now have their home in a section of Volume F4: variance in Chapter 7 Section 2, standard-deviation in Chapter 7 Section 3, and coefficient-of-variation in Chapter 7 Section 5. The Vietnamese edition renders them as "phương sai", "độ lệch chuẩn" and "hệ số biến thiên". The prerequisite of standard-error now includes standard-deviation.
- Four symbols enter the registry for Volume F4: the sample mean, the sample variance, the sample standard deviation, and the count of measurements in a sample.
- Chapter 8 of Volume F4 Experiments and Statistics, in English and Vietnamese, with its figures. Chapter 8, "How sure are you", teaches the difference between the spread of the data and the spread of the mean, builds the standard error as the standard deviation over the root of the sample size, builds the confidence interval and reads its 95 percent as the coverage of the method and not a chance for one interval, and lays down the rule that every error bar must say in its caption what it is.
- Two F4 concepts now have their homes in sections of Volume F4: standard-error in Chapter 8 Section 2, and confidence-interval in Chapter 8 Section 3.
- The notation registry gains one F4 statistics symbol used from Chapter 8: the standard error of a mean.
- Chapter 9 of Volume F4 Experiments and Statistics, in English and Vietnamese, with its figures. Chapter 9, "The shuffle", teaches that if the treatment did nothing the group labels are arbitrary, so you shuffle them across the fixed measurements, score each deal with a test statistic such as the difference of means, and collect the scores into a null distribution. It reads the p value off that distribution as the share of deals as extreme as the real result, tells a one-sided from a two-sided count, and shows how the shuffle count sets the sharpness when a sample is too large to list every deal.
- Two F4 concepts now have their home in a section of Volume F4 Chapter 9: permutation-test and null-distribution, both in Section 3. The terms are English only for now; the Vietnamese edition renders them as "phép thử hoán vị" and "phân bố không".
- Chapter 10 of Volume F4 Experiments and Statistics, in English and Vietnamese, with its figures. Chapter 10, "The p value", teaches that a p value is the chance, if the treatment does nothing, of a result at least as far from no effect as the one you saw, and that it is not the chance the treatment does nothing, not the chance the result was luck, and not a measure of how large the effect is. It draws the significance level as a line fixed before you look, names the two kinds of mistake at that line, the false alarm and the missed effect, and shows why many significant results are false when the effect you look for is rare.
- Three F4 concepts now have their home in Volume F4 Chapter 10, "The p value": significance-level, type-i-error and type-ii-error. The concept p-value, promised earlier, takes its home there too. The terms carry Vietnamese forms: "mức ý nghĩa", "sai lầm loại I" and "sai lầm loại II".
- Chapter 11 of Volume F4 Experiments and Statistics, in English and Vietnamese, with its figures. Chapter 11, "Two groups", teaches the two-sample t test as a signal over noise, the gap between two means divided by the standard error of that gap, how that t statistic is built and why Welch's form suits groups with unequal spread, why the t distribution is wider than the normal for a small sample and how the degrees of freedom set its width, and the paired t test for matched units, which removes a nuisance the way blocking does. It works a two-group comparison by hand and ties the test back to the permutation test and the confidence interval of the earlier chapters.
- Two F4 concepts now have their home in sections of Volume F4 Chapter 11: t-statistic in Section 2 and paired-t-test in Section 5. The terms carry Vietnamese forms: "thống kê t" and "phép kiểm định t ghép cặp". The chapter revisits the t test from school Volume S25 and the degrees of freedom from Volume G1 without re-homing them.
- Chapter 12 of Volume F4 Experiments and Statistics, in English and Vietnamese, with its figures. Chapter 12, "Counts", teaches that count data sort individuals into groups so the summary is a share with a standard error, not a mean with a spread, builds the chi-square statistic as the sum of squared gaps between observed and expected counts each over the expected count, tests a set of counts against a fixed ratio with the goodness-of-fit test, lays two groupings in a contingency table and works out the counts expected under no link, counts the degrees of freedom of a table, and swaps in the exact test when an expected count falls below 5.
- Two F4 concepts now have their home in a section of Volume F4 Chapter 12: proportion in Section 1 and contingency-table in Section 3. The Vietnamese edition renders them as "tỉ lệ" and "bảng liên hợp". The notation registry gains four count symbols used from Chapter 12: the sample proportion, the observed count, the expected count, and the chi-square statistic.
- Chapter 13 of Volume F4 Experiments and Statistics, in English and Vietnamese, with its figures. Chapter 13, "Many groups", teaches why you do not run a t test on every pair of groups, because the chance of a false alarm grows fast with the number of tests, and how analysis of variance answers the one question of whether the groups differ at all by splitting the spread into a between-group part and a within-group part and weighing one against the other. It builds the F statistic as the ratio of the two, counts the degrees of freedom that turn it into a p value, and ends with the planned comparison and the correction for many comparisons that follow a significant result.
- Three F4 concepts now have their home in a section of Volume F4 Chapter 13: multiple-comparisons in Section 1, analysis-of-variance in Section 2, and f-statistic in Section 3. The Vietnamese edition renders them as "so sánh bội", "phân tích phương sai" and "thống kê F".
- Two symbols enter the registry for Volume F4: the F statistic and the number of groups in a comparison.
- Chapter 14 of Volume F4 Experiments and Statistics, in English and Vietnamese, with its figures. Chapter 14, "Lines", teaches the straight-line relationship between two measurements made on each individual, starting from the scatter plot as the first look, building the correlation coefficient as one unitless number from minus one to one for the strength of a straight-line link, fitting the least-squares line and reading its slope in the units of the data, and ending with the two warnings that a correlation is not a cause and that a fitted line must not be read outside the range of the data. It works the cricket chirp rate against air temperature by hand throughout.
- Six F4 concepts now have their home in a section of Volume F4 Chapter 14: scatter-plot in Section 1, correlation in Section 2, least-squares and regression-line in Section 3, lurking-variable in Section 4, and extrapolation in Section 5. The Vietnamese edition renders them as "biểu đồ phân tán", "tương quan", "bình phương tối thiểu", "đường hồi quy", "biến ẩn" and "ngoại suy".
- Five symbols enter the registry for Volume F4: the two measurements on the horizontal and vertical axes, the slope and the intercept of the least-squares line, and the fitted value of the second measurement.
- Chapter 15 of Volume F4 Experiments and Statistics, in English and Vietnamese, with its figures. Chapter 15, "How many", teaches how to decide the size of a study before it runs, through the statistical power of a test, the chance it calls a real effect of a stated size significant. It names the two mistakes of Chapter 10 again, the false alarm set by the significance level and the missed effect whose rate is one minus the power, builds the effect size as the difference between the group means in units of the spread, and ties the four quantities, effect size, sample size, significance level and power, so that fixing any three sets the fourth. It reads the power curve, shows why an underpowered study wastes effort, and works out a sample size for a two-group comparison with the rule of sixteen.
- Three F4 concepts now have their home in a section of Volume F4 Chapter 15: statistical-power in Section 1, effect-size in Section 2, and sample-size-f4 in Section 3. The concept statistical-power, promised earlier for the chapter, moves from the chapter to its Section 1. The Vietnamese edition renders the terms as "lực thống kê", "cỡ hiệu ứng" and "cỡ mẫu".
- Two symbols enter the registry for Volume F4: the effect size and the chance of a missed effect, one minus the power.
- Chapter 16 of Volume F4 Experiments and Statistics, in English and Vietnamese, with its figures. Chapter 16, "The honest report", teaches that a plan written before you look keeps the false-alarm rate at the line you chose, how the garden of forking paths and a story told as a prediction empty a p value of its meaning, why a report gives the effect with its interval, and how open data and the registered report let another team check the work. It closes the volume.
- Four F4 concepts now have their home in a section of Volume F4 Chapter 16: preregistration in Section 1, p-hacking in Section 2, harking in Section 3, and reproducibility in Section 5. The concept preregistration, promised earlier for Volume F16, takes its home here. The Vietnamese edition renders them as "đăng kí trước", "p-hacking", "HARKing" and "khả năng tái lập".
- Five Lean boxes in Volume F4 Experiments and Statistics, in English and Vietnamese, with four new propositions and their proofs: the variance of a mean of alike looks in Chapter 4 (`prop:f4-04-alike-looks`), the variance of a mean of independent measurements in Chapter 8 (`prop:f4-08-variance-of-mean`), the false alarms of a permutation test in Chapter 10 (`prop:f4-10-false-alarms`), and chi-square with two groups in Chapter 12 (`prop:f4-12-two-groups`). The fifth box stands beside the definition of the permutation test in Chapter 9.

### Changed

- The handbook now pins biology-lean v0.10.0. The file `lean/book.json` is the asset of that release. It has 21 ties: 14 for Chapter 2 of Volume C1 and 7 for Volume F4. The earlier pin, v0.1.0, had none.

### Fixed

- Chapter 10 of Volume F4 said that the rate of type I errors is the significance level. The level is the ceiling on that rate, and in a small study the rate can be lower. The definition, the summary and the solutions now say so, in both languages.
- Chapter 13 of Volume F4, "Many groups", now shows its three missing figures in English and Vietnamese: the climb of the false-alarm chance, the spread between and within groups, and the F distribution for 3 and 16 degrees of freedom. The text now puts the hump of that F distribution near 0.3; it said a little below one.
- Five old long dashes in the sources of Volumes F2 and F3 are gone, so the dash check of `scripts/ci.sh` passes again.
- Two DNA figures of Chapter 5 of Volume F2, "Weak forces", now show the double helix. It was drawn about a thousand times too small, so the opening plate and the figure of entry 1BNA had an empty space in its place.
- Chapter 12 of Volume F1, "Growth", now shows the figure of the climb from one cell to the mass of the Earth, with clear labels and numbers on the mass axis. The text beside it no longer says that the clump is too small to see for most of the first day.
- Eight chapters of Volume F4 (6 to 9, 11 to 13, and 15) now say under the opening picture that the example measurements are made up for the chapter, as Chapter 14 did. A reader could take them for the data of a real study.
- The caption of the onion DNA picture in Chapter 7 of Volume C1 called the picture a photograph. It is a drawing, and the caption now says so in both languages.
- Chapter 7 of Volume C1, "The nucleus", pointed six times to sections of Volumes C2, C6 and C10 that are not written yet, so the books showed broken references. The text now names the volumes only, in both languages.
- Volume F4 now has its Vietnamese volume file, with the title "Thí nghiệm và thống kê". Without this file the release had no Vietnamese book of the volume.
- The Vietnamese text of Volumes C1, F1, F4 and G1 now writes its decimal numbers with a comma. In 334 places the text still had the English point.
- The figures of Volume F4 are drawn again where a label was on a line, a plot was squeezed or a Vietnamese label was missing. Every figure of the volume was then looked at in both languages.
- Some figures of Volume F4 showed a value that did not agree with the text, and they now show the right one. Examples are the box plot of Chapter 6, the hundred intervals of Chapter 8, the tail of Chapter 10 and the power curve of Chapter 15.
- Chapter 6 of Volume F4 explained the lower quartile of its example wrongly. It is the mean of the second and the third value, which is 5.5, and the text now says so.
- Chapter 2 of Volume F4 gave two results of Lind's scurvy trial wrongly. Lind saw no notable change in the sea water pair, and the cider pair did next best after the citrus pair. The text, the two figures and the exercise now agree with his report.
- The text of Volume F4 now names each figure before the figure appears. Nine figures had no mention in the text and four came too early.

## v0.9.2 (2026-12-24)

### Fixed

- The Vietnamese edition of Volume F1 Chapter 8, "The slow walk", is now complete. Eight sections had no Vietnamese file, so the Vietnamese edition of Volume F1 was left out of the v0.9.1 release. The sections now translated are the diffusion coefficient, the diffusion time, diffusion across scales, the wrong ideas to watch for, the exercises, the notes, the solutions and the summary.
- The Vietnamese metadata of Volume F3 Organic Chemistry for Biology matches the English again. The page budget change of v0.9.1 moved the English volume file, which left the Vietnamese file one step behind and dropped the Vietnamese PDF and EPUB of Volume F3 from that release. This patch restamps the Vietnamese file so both editions ship again.
- This patch rebuilds the handbook PDF and EPUB files for every volume so the Vietnamese editions of Volume F1 and Volume F3 return to the release.

## v0.9.1 (2026-12-24)

### Changed

- The page budget of Volume F3 Organic Chemistry for Biology rises from 400 to 460 pages. The first build of the finished volume measured 546 pages, in line with the other full volumes C1 at 552 and G1 at 536, which carry a budget of 460. The old budget of 400 was a scaffold estimate set before any chapter was written and was too low for a full sixteen-chapter volume. This patch also rebuilds the handbook PDF and EPUB files for every volume.

## v0.9.0 (2026-12-25)

This is the milestone release for Volume F1 Biology by the Numbers. All 16 chapters are written, with their figures in English and Vietnamese, and the volume passes every check with no fault.

### Added

- Chapters 1 and 2 of Volume F1 Biology by the Numbers, in English and Vietnamese, with their figures. Chapter 1, "The ladder of sizes", climbs from a water molecule and a ribosome to a bacterium, a human hair, a cat and a blue whale, each step ten times the last, and teaches how to read a size off a picture with a scale bar. Chapter 2, "Honest digits", teaches units, powers of ten, significant figures, and a range in place of a false point, so a number tells the truth about how much it knows.
- Four F1 concepts now have their home in a section of Volume F1: ladder-of-sizes and order-of-magnitude in Chapter 1, significant-figures and honest-range in Chapter 2.
- Chapter 3 of Volume F1 Biology by the Numbers, in English and Vietnamese, with its figures. Chapter 3, "The envelope", teaches the back-of-the-envelope estimate: split a quantity nobody told you into factors you can guess, bracket each factor with a low and a high, take the geometric mean, multiply, and check the answer from a second direction.
- Two F1 concepts now have their home in a section of Volume F1: fermi-estimate in Chapter 3 Section 1, and geometric-mean in Chapter 3 Section 4.
- Chapter 4 of Volume F1 Biology by the Numbers, in English and Vietnamese, with its figures. Chapter 4, "Rules of thumb", gathers a small set of benchmark numbers worth learning by heart, each tied to its organism and its condition, so an estimate starts from a number the reader already holds.
- One F1 concept now has its home in a section of Volume F1: benchmark-number in Chapter 4 Section 1. The term is English only for now; the Vietnamese edition renders it as "con số mốc".
- Chapter 5 of Volume F1 Biology by the Numbers, in English and Vietnamese, with its figures. Chapter 5, "Counting molecules", turns a concentration into a count of molecules in a cell and back. It shows that at one nanomolar a bacterium the size of E. coli holds about one copy of the molecule, so chance, not a smooth concentration, rules whether a reaction happens at all.
- One F1 concept now has its home in a section of Volume F1: molecules-per-cell in Chapter 5 Section 4.
- Chapter 6 of Volume F1 Biology by the Numbers, in English and Vietnamese, with its figures. Chapter 6, "Crowds", shows that the inside of a cell is not dilute water but a crowd of macromolecules at about 100 to 300 grams per litre, works out the few-nanometre spacing between them, and reads what that crowding does to the speed a molecule moves and to the push toward binding and folding.
- One F1 concept now has its home in a section of Volume F1: macromolecular-crowding in Chapter 6 Section 2.
- Chapter 7 of Volume F1 Biology by the Numbers, in English and Vietnamese, with its figures. Chapter 7, "Surface and volume", shows why a small cell has a large surface for its volume and a large body a small one. It works out the square-cube rule, reads the surface-to-volume ratio as it falls with size, and explains why a cell stays small, why a lung and a gut fold, and why heat loss sets a floor under the size of a warm animal.
- One F1 concept now has its home in a section of Volume F1: surface-to-volume-scaling in Chapter 7 Section 2. The chapter links surface-to-volume-ratio and diffusion-time with forward markers to their homes in Volume C1, which comes later in reading order.
- Chapter 8 of Volume F1 Biology by the Numbers, in English and Vietnamese, with its figures. Chapter 8, "The slow walk", shows why diffusion moves a molecule fast over a tiny distance and hopelessly slowly over a large one. It builds the random walk from a jiggling molecule, finds that the distance covered grows with the square root of time, reads the diffusion coefficient as the rate of that spread, and lands on the result that the time to cross a distance grows with the square of the distance. The chapter links diffusion-time with a forward marker to its home in Volume C1, which comes later in reading order.
- Chapter 9 of Volume F1 Biology by the Numbers, in English and Vietnamese, with its figures. Chapter 9, "The speed of making", reads how fast a cell builds its parts. It follows the assembly line from the ribosome adding amino acids to a protein, the two polymerases copying DNA and RNA, the time to copy a whole genome, and the time to build a whole cell, then reads the rates across scales. The chapter homes synthesis-rate in Section 1 and links diffusion-time and doubling-time with forward markers to their homes later in reading order.
- One F1 concept now has its home in a section of Volume F1: synthesis-rate in Chapter 9 Section 1.
- Chapter 10 of Volume F1 Biology by the Numbers, in English and Vietnamese, with its figures. Chapter 10, "Power", reads the rate at which a living thing turns over energy. It fixes the resting human at about 100 watts, ties a day's food to that power through the balance of energy in and out, divides power by body weight to show that a kilogram of living matter burns about seven thousand times brighter than a kilogram of the Sun, shares the resting power among the organs to show that the small busy organs cost the most, and carries the power per kilogram across the range of life to the fall with body size that Kleiber's law draws. The chapter links metabolic-rate with a forward marker to its home in Volume A3, which comes later in reading order, so it homes no new concept of its own.
- Chapter 11 of Volume F1 Biology by the Numbers, in English and Vietnamese, with its figures. Chapter 11, "Cells and passengers", counts the cells of a reference adult, about thirty trillion, and finds that about eighty-four per cent of them are red blood cells. It then counts the bacteria a person carries, about thirty-eight trillion, almost all in the colon, and sets the two side by side for a ratio close to one, not the old ten to one. It traces the ten to one claim to a single 1972 estimate repeated for forty years without a recount, and corrects the claim that the gut bacteria weigh a kilogram or two with the figure of about 0.2 kilograms. The chapter homes no new concept of its own.
- Chapter 12 of Volume F1 Biology by the Numbers, in English and Vietnamese, with its figures. Chapter 12, "Growth", reads the arithmetic of doubling. It takes the two-day question, whether one bacterium doubling every 20 minutes could outweigh the Earth, works out that 132 doublings cross the gap in about 44 hours on paper, then shows why food, waste and room always stop it at about 40 doublings in a flask and bend real growth into the S-shaped logistic curve, and links the doubling time to the growth rate through the formula that ties them. The chapter homes doubling-time in Section 2 and links exponential-growth and logistic-growth with forward markers to their homes in Volume L2, which comes later in reading order.
- One F1 concept now has its home in a section of Volume F1: doubling-time in Chapter 12 Section 2.
- Chapter 13 of Volume F1 Biology by the Numbers, in English and Vietnamese, with its figures. Chapter 13, "Genomes", keeps two numbers apart: the genome size, about 3.2 billion base pairs for a human, and the gene count, about 20000 protein-coding genes. It gives the genome size as a mass of DNA, the C-value of about 3.5 picograms, ties the two by the rule that one picogram is about a billion base pairs, and poses the onion test, that an onion carries about five times more DNA than a human with a similar gene count. It resolves the C-value paradox by showing that most of a large genome is filler, introns and repetitive DNA and transposable elements, not genes, and leaves the C-value enigma open. The chapter homes genome-size in Section 1 and c-value in Section 3.
- Two F1 concepts now have their home in a section of Volume F1: genome-size in Chapter 13 Section 1, and c-value in Chapter 13 Section 3.
- Chapter 14 of Volume F1 Biology by the Numbers, in English and Vietnamese, with its figures. Chapter 14, "The weight of life", weighs the whole living world in carbon. It fixes the unit of a gigatonne of carbon and the total of about 550 gigatonnes from the census of Bar-On, Phillips and Milo, shows that plants hold about four fifths of it and the microbes most of the rest, that all animals together are a sliver of about 2 gigatonnes, and that people now outweigh all wild mammals by about ten to one with livestock heavier still. The chapter homes biomass in Section 1.
- One F1 concept now has its home in a section of Volume F1: biomass in Chapter 14 Section 1.
- Chapter 15 of Volume F1 Biology by the Numbers, in English and Vietnamese, with its figures. Chapter 15, "Size and pace", reads how the rate of life scales with body size. It teaches the log-log line as the tool for a power law, lays the resting power of the mammals against their mass, reads Kleiber's three-quarter slope off the line, weighs it against the two-thirds slope of the surface rule in an argument that is still open, and reads the pace of life from the slope, that heart rate falls and lifespan rises by the same quarter power so a mouse heart and an elephant heart each beat about one thousand million times in a life. The chapter homes no new concept of its own; it links allometric-scaling, metabolic-rate and metabolic-scaling with forward markers to their homes in Volumes L18 and A3, which come later in reading order.
- Chapter 16 of Volume F1 Biology by the Numbers, in English and Vietnamese, with its figures. Chapter 16, "Where a number comes from", closes the volume with the skill of provenance. It teaches how to trace a number back from a textbook table through reviews to the primary paper that measured it, the difference between a primary and a secondary source, the four things a measured number carries, its method, its organism, its condition and its range, and how a number loses its source and lasts as a rumour, with the ten to one claim and the amoeba genome as the two warnings. It ends with how a checked number enters the number file of this handbook. The chapter homes provenance-of-a-number in Section 1.
- One F1 concept now has its home in a section of Volume F1: provenance-of-a-number in Chapter 16 Section 1.

### Changed

- Chapter 4 now links fermi-estimate and geometric-mean with a plain marker instead of a forward marker, since Chapter 3 defines both terms in an earlier chapter.
- Chapter 6 now links molecules-per-cell with a plain marker instead of a forward marker, since Chapter 5 defines the term in an earlier chapter.

## v0.8.12 (2026-12-24)

### Added

- Chapter 16 of Volume F3 Organic Chemistry for Biology, "Who is it", in English and Vietnamese, with its figures. The chapter closes the volume with the question of how a chemist learns what an unknown molecule is. It shows mass spectrometry and the molecular ion that gives the mass, infrared light that reports the bonds, nuclear magnetic resonance and the chemical shift that map the carbon and hydrogen skeleton, chromatography that separates a mixture first, a worked case that puts the methods together, and the same tools at work in biology.

### Changed

- Seven F3 concepts now have their home in a section of Chapter 16: spectroscopy in section "Four questions for an unknown", mass-spectrometry and molecular-ion in "Mass spectrometry", infrared-spectroscopy in "Infrared light", nuclear-magnetic-resonance and chemical-shift in "Nuclear magnetic resonance", and chromatography in "Chromatography".
- Chapter 16 links condensation-reaction with a plain marker instead of a forward marker, since Chapter 15 defines the term in an earlier chapter.

## v0.8.11 (2026-12-24)

### Added

- Chapter 15 of Volume F3 Organic Chemistry for Biology, "The molecules of life", in English and Vietnamese, with its figures. The chapter gathers the whole volume into the four families of large molecules the cell builds. It shows the monomer and the polymer, the condensation reaction that joins units with the loss of water and the hydrolysis that cuts them, then the glycosidic bond of carbohydrates, the ester of a fatty acid and the bilayer it builds, the peptide bond of proteins, and the phosphodiester bond of nucleic acids.

### Changed

- Six F3 concepts now have their home in a section of Chapter 15: monomer and polymer in section "The unit and the chain", condensation-reaction in "Join with water, cut with water", glycosidic-bond in "Carbohydrates, chains of sugars", fatty-acid in "Lipids, fatty acids and the bilayer", and phosphodiester-bond in "Nucleotides and the phosphodiester bond".
- Chapter 15 links redox-reaction with a plain marker instead of a forward marker, since Volume F2 defines the term in an earlier volume.

## v0.8.10 (2026-12-24)

### Added

- Chapter 14 of Volume F3 Organic Chemistry for Biology, "Redox and radicals", in English and Vietnamese, with its figures. The chapter teaches oxidation and reduction in organic and biological chemistry, and the radical as a second way a bond breaks. It shows how to count the oxidation level of a carbon, oxidation as loss and reduction as gain of that level, the redox reactions of life, the hydride as the two-electron currency carried by NAD and flavin, then the radical with its unpaired electron, homolysis and the radical chain, why oxygen makes reactive species, and the antioxidant that stops a chain.

### Changed

- Nine F3 concepts now have their home in a section of Chapter 14: oxidation-level in section "Counting the oxidation level", hydride-transfer, nad and flavin in "The hydride currency", radical and homolysis in "The unpaired electron", radical-chain in "The radical chain", reactive-oxygen-species in "Oxygen and its reactive species", and antioxidant in "The antioxidant". The concepts radical and hydride-transfer moved from a promise record to their section home.

## v0.8.9 (2026-12-24)

### Added

- Chapter 13 of Volume F3 Organic Chemistry for Biology, "Nitrogen and aromatic rings", in English and Vietnamese, with its figures. The chapter brings nitrogen into the carbon skeleton and then builds the flat rings of the bases. It shows the amine, the imine and its Schiff base that form when an amine meets a carbonyl, the way vitamin B6 as pyridoxal phosphate uses an imine to move an amino group in transamination, what makes a flat ring aromatic and stable, the heterocycle that puts nitrogen in such a ring, and the purine and pyrimidine bases of DNA and RNA with their base pairs and their stacking.
- Ten F3 concepts now have their home in a section of Chapter 13: amine in section "Nitrogen joins the skeleton", imine and schiff-base in "The imine", pyridoxal-phosphate and transamination in "Vitamin B6 and transamination", aromaticity and aromatic-ring in "What makes a flat ring stable", heterocycle in "Aromatic rings with nitrogen", and purine and pyrimidine in "The bases of DNA and RNA".

## v0.8.8 (2026-12-24)

### Added

- Chapter 12 of Volume F3 Organic Chemistry for Biology, "Carbon beside a carbonyl", in English and Vietnamese, with its figures. The chapter teaches the chemistry of the carbon next to a carbonyl, the alpha carbon. It shows why an alpha hydrogen is weakly acidic, the enol and the enolate that form when it leaves, the change between the keto and the enol forms, the aldol reaction that joins two carbonyl molecules at the alpha carbon, the retro-aldol that cuts a sugar in two in the cell, and the Claisen condensation that builds a fatty acid two carbons at a time through the thioester acetyl-CoA.

### Changed

- Eight F3 concepts now have their home in a section of Chapter 12 instead of a promise record: alpha-carbon and alpha-hydrogen in section "The alpha carbon", enol, enolate and keto-enol-tautomerism in "The enol and the enolate", aldol-reaction in "A new carbon-to-carbon bond", retro-aldol in "Cutting a sugar in two", and claisen-condensation in "The thioester and the Claisen".
- Chapter 12 now links acetyl-coa, thioester and acyl-transfer with a plain marker instead of a forward marker, since Chapter 11 defines those terms in an earlier chapter.

## v0.8.7 (2026-12-24)

### Added

- Chapter 11 of Volume F3 Organic Chemistry for Biology, "Acyl transfer", in English and Vietnamese, with its figures. The chapter teaches how a cell makes and cuts an ester or an amide at an acyl group. It shows the family of carboxylic acid derivatives in order of reactivity, the add then eliminate path through a tetrahedral intermediate, the hydrolysis that cuts the bond with water, the peptide bond, the thioester acetyl-CoA, and two drugs that pass an acyl group to a protein: aspirin, which hands its acetyl group to a serine, and penicillin, which blocks a bacterial enzyme.

### Changed

- Several F3 concepts now have their home in a section of Chapter 11 instead of a promise record: acyl-group and carboxylic-acid-derivative in section "The acyl group and its family", acyl-transfer, ester, amide, thioester, acid-anhydride, tetrahedral-intermediate, nucleophilic-acyl-substitution, hydrolysis and acetyl-coa in their sections.
- Chapter 11 now links carbonyl-group with a plain marker instead of a forward marker, since Chapter 10 defines the term in an earlier chapter.

### Fixed

- The page budget of Chapters 1 and 2 of Volume F1 was raised from 20 to 30 to match the real length of the chapters and the budget of the sibling volumes. The first build of Volume F1 counted 28 pages for Chapter 2, which was over the old budget.

## v0.8.6 (2026-12-24)

### Added

- Chapter 10 of Volume F3 Organic Chemistry for Biology, "The carbonyl group", in English and Vietnamese, with its figures. The chapter teaches the carbon to oxygen double bond that sits at the heart of aldehydes and ketones. It shows why the carbon carries a positive edge, how a nucleophile adds across the double bond, the hemiacetal that forms when an alcohol adds once, and the acetal that forms when a second alcohol joins and water leaves. It builds toward the ring that a sugar closes on itself.

### Changed

- Four F3 concepts now have their home in a section of Volume F3 instead of a promise record. In Chapter 10 these are carbonyl-group, in section "The carbon to oxygen double bond", nucleophilic-addition in "Adding across the double bond", hemiacetal in "When one alcohol adds", and acetal in "When a second alcohol joins".
- The preview section of Chapter 3 that introduced the carbonyl group was renamed from "the carbonyl group" to "carbonyls", so its section label no longer collides with the full section in Chapter 10. The one inbound reference in Chapter 3 now points to the Chapter 10 section.

## v0.8.5 (2026-12-24)

### Added

- Chapter 8 of Volume F3 Organic Chemistry for Biology, "Substitution", in English and Vietnamese, with its figures. The chapter teaches how one group takes the place of another on a single carbon. It shows the nucleophile that arrives and the group that leaves, what makes a good leaving group, the one-step path that inverts the carbon like an umbrella in the wind, the two-step path that runs through a flat carbocation, what tips a reaction to one path or the other, and the cell's own methyl donor S-adenosylmethionine that moves a methyl group onto DNA and many other targets.

### Changed

- Eight F3 concepts now have their home in a section of Volume F3 instead of a promise record. In Chapter 8 these are substitution-reaction and nucleophilic-substitution, both in section "One group for another", leaving-group in "The leaving group", one-step-substitution in "Substitution in one step", inversion-of-configuration in "Inversion of the carbon", two-step-substitution in "Substitution in two steps", and s-adenosylmethionine and methylation, both in "The methyl donor of the cell".
- Chapter 9 now links substitution-reaction with a plain marker instead of a forward marker, since Chapter 8 defines the term in an earlier chapter.

## v0.8.4 (2026-12-24)

### Added

- Chapter 9 of Volume F3 Organic Chemistry for Biology, "Elimination and addition", in English and Vietnamese, with its figures. The chapter teaches how a double bond is made and used. It shows elimination that takes two groups off next-door carbons to make a double bond, addition that puts two groups back across one, the way the two reactions reverse each other, the dehydration and hydration of water that leave and return, the rule that tells which end takes which group, and the double bond at work in the cell, where fat is broken down by a dehydration and a hydration in turn.

### Changed

- Four F3 concepts now have their home in a section of Volume F3 instead of a promise record. In Chapter 9 these are elimination-reaction, in section "Making a double bond", addition-reaction in "Adding across a double bond", and dehydration and hydration, both in "Water that leaves and returns".

### Fixed

- The three Vietnamese figures of Chapter 7, f3-07-arrow-anatomy, f3-07-intermediate-energy and f3-07-summary, no longer fault on a label point size below the floor. The labels were shortened and the arrow-anatomy panels moved inward, so the Vietnamese assets of Volume F3 ship again.

## v0.8.3 (2026-12-23)

### Added

- Chapter 7 of Volume F3 Organic Chemistry for Biology, "The curved arrow", in English and Vietnamese, with its figures. The chapter teaches the curved arrow as the language of a reaction before the named reactions that follow. It shows the full-headed arrow for a pair of electrons and the fish-hook arrow for a single one, the nucleophile that brings a pair and the electrophile that takes it, a bond made and a bond broken drawn as arrows, the formal charge bookkeeping that keeps charge balanced, the three kinds of arrow and their three meanings, the rules that forbid a wrong arrow, and the reading of a one-step and a two-step mechanism with a reactive intermediate.

### Changed

- Seven F3 concepts now have their home in a section of Volume F3 instead of a promise record. In Chapter 7 these are curved-arrow and fish-hook-arrow, in section "The arrow that follows the electrons", nucleophile and electrophile in "The nucleophile and the electrophile", and reactive-intermediate, carbocation and carbanion in "Reading a mechanism".

## v0.8.2 (2026-12-23)

### Added

- Chapters 5 and 6 of Volume F3 Organic Chemistry for Biology, in English and Vietnamese, with their figures. Chapter 5, "Left and right", builds the handedness of a molecule from the single carbon with four different groups: the stereocentre, the two mirror forms that no turn can match, the R and S names for them, and the reason a living cell tells one hand from the other, closing with the case of a molecule that carries more than one centre. Chapter 6, "Acids and bases again", returns to the acid and base of Volume F2 and reads them off the structure of a molecule: why one acid gives up its proton more readily than another, how resonance spreads the charge of the anion that is left, how an amine takes a proton, and how an amino acid carries a positive and a negative charge at once at the pH of the body.

### Changed

- Six F3 concepts now have their home in a section of Volume F3 instead of a promise record. In Chapter 5 these are chirality, in section "A smell in the mirror", stereocentre in "The stereocentre", enantiomer in "The two mirror forms", and diastereomer in "More than one centre". In Chapter 6, resonance in "Resonance spreads a charge" and zwitterion in "The charge of an amino acid".

## v0.8.1 (2026-12-23)

### Added

- The first four chapters of Volume F3 Organic Chemistry for Biology, in English and Vietnamese, with their figures. Volume F3 is a first course in organic chemistry in which every molecule is one a cell makes or uses. Chapter 1, "Carbon", counts the four bonds of carbon, the tetrahedron they point to, and the chains, rings and branches that follow, and shows how one formula can give more than one molecule. Chapter 2, "Reading the drawings", teaches the molecular, condensed and skeletal formula, how to read the hidden hydrogens off a line, and the wedge and dash that put a molecule into three dimensions. Chapter 3, "Functional groups", introduces the hydroxyl, carboxyl, amino, thiol and phosphate group, the small clusters of atoms that do the chemistry while the carbon frame holds them in place. Chapter 4, "Chains that turn", shows the conformation a single bond allows, the chair of glucose, and the fixed cis kink of a double bond that makes one fat an oil and another a solid.

### Changed

- Fifteen F3 concepts now have their home in a section of Volume F3 instead of a promise record. In Chapter 1 these are tetravalent-carbon, in section "Four bonds", catenation in "Chains, rings and branches", constitutional-isomer in "The same formula, many forms", and hybridisation in "Double and triple bonds". In Chapter 2, skeletal-formula and condensed-formula, both in "The shorthand of chemists". In Chapter 3, functional-group, hydroxyl-group, carboxyl-group, amino-group, thiol-group and phosphate-group, one to each section. In Chapter 4, conformation in "The turning chain", chair-conformation in "The chair of glucose", and cis-trans-isomerism in "The kink of a cis bond".

## v0.8.0 (2026-12-24)

This is the milestone release for Volume F3 Organic Chemistry for Biology. All 16 chapters are written, with their figures in English and Vietnamese, and the volume passes every check with no fault.

### Added

- Volume F3 Organic Chemistry for Biology is complete at 16 chapters. It runs from carbon and its four bonds, through reading the drawings, functional groups, chains that turn, left and right, acids and bases again, the curved arrow, substitution, elimination and addition, the carbonyl group, acyl transfer, carbon beside a carbonyl, nitrogen and aromatic rings, redox and radicals, the four families of large molecules, to the methods that tell what an unknown molecule is. A reader who finishes can read any skeletal formula a biochemistry text draws, name the functional groups on it, push a curved arrow to show where the electrons go, and say what reaction each group does.

## v0.7.4 (2026-12-23)

### Added

- The last three chapters of Volume F2 Chemistry for Biology, in English and Vietnamese, with their figures. This completes the volume at sixteen chapters. Chapter 14, "Acids and bases", builds the Bronsted-Lowry acid and base, conjugate pairs, the self-ionisation of water, the pH scale and the ten-times step, strong against weak, and the acid dissociation constant with pKa. Chapter 15, "Buffers", shows how a weak acid and its conjugate base hold a pH steady, the Henderson-Hasselbalch equation, buffer capacity and the useful range near pKa, and the bicarbonate buffer of blood. Chapter 16, "Redox and metals", builds the redox reaction as a transfer of electrons, the oxidation number, oxidising and reducing agents, half-reactions, the pull on electrons, and the metals of life such as the iron of haem.

### Changed

- The concept acid now has its home in Volume F2 Chemistry for Biology, in Chapter 14. The concepts base and pH join it there. The concept buffer-solution now has its home in Chapter 15, and redox-reaction in Chapter 16. All were promise records before.
- The concept conjugate-acid-base-pair has one home, Chapter 14 of Volume F2. Chapter 15 now refers to it instead of defining it a second time.

## v0.7.3 (2026-12-23)

### Added

- Chapters 11 to 13 of Volume F2 Chemistry for Biology, in English and Vietnamese, with their figures. Chapter 11, "Direction", shows why a reaction goes one way: entropy as a count of arrangements, the second law, Gibbs free energy, and the energy coupling that lets a cell pay for an unfavourable step with ATP. Chapter 12, "Rates", builds the reaction rate, the rate law and reaction order, the half-life, the activation energy and the energy barrier from collision theory, and the catalyst, with the enzyme as the biological catalyst. Chapter 13, "Equilibrium", builds dynamic chemical equilibrium, the equilibrium constant, the reaction quotient, and Le Chatelier's principle, and reads oxygen binding and the carbon dioxide and bicarbonate balance of blood.

### Changed

- The concept gibbs-free-energy now has its home in Volume F2 Chemistry for Biology, in Chapter 11, section "Free energy". It was a promise record homed at the chapter folder before.
- The concept chemical-equilibrium now has its home in Volume F2 Chemistry for Biology, in Chapter 13, section "Nothing seems to change". It was a promise record homed at the chapter folder before.

## v0.7.2 (2026-12-23)

### Added

- Chapters 6 to 10 of Volume F2 Chemistry for Biology, in English and Vietnamese, with their figures. Chapter 6, "Water", shows why the bent, hydrogen-bonded molecule gives water its high specific heat capacity, its surface tension, and the solvation shell that lets it carry salts and sugars through a body. Chapter 7, "The mole", builds counting by weighing, the molar mass, concentration, and dilution, so a reader can weigh out the salt and the sugar for a litre of a drink. Chapter 8, "Balance", covers conservation of mass, the balanced chemical equation, stoichiometry, and the limiting reactant. Chapter 9, "Gases", builds the ideal gas law, partial pressure, and Henry's law, and reads the oxygen a litre of blood can carry from saturation data. Chapter 10, "Heat", covers enthalpy, the enthalpy change of a reaction, calorimetry measured with a burning peanut, and Hess's law, the rule that the heat of a reaction is the same by any route.

## v0.7.1 (2026-12-23)

### Added

- The first five chapters of Volume F2 Chemistry for Biology, in English and Vietnamese, with their figures. Volume F2 is a first course in general chemistry in which every idea starts from a living thing. Chapter 1, "The elements of life", counts protons, isotopes and mass, and shows why carbon, hydrogen, oxygen and nitrogen make about 96 percent of the mass of a body. Chapter 2, "Electrons and the table", builds electron shells and orbitals in pictures and reads the trends across the periodic table that decide which atoms give and which take. Chapter 3, "Bonds", covers the ionic and the covalent bond, sharing that is not equal, and bond energy, with the key correction that breaking a bond always costs energy. Chapter 4, "Shape", uses electron pairs that keep apart to explain why water is bent and what makes a molecule polar. Chapter 5, "Weak forces", covers the hydrogen bond, charge, van der Waals contacts and the hydrophobic effect, and reads the hydrogen bonds of DNA from Protein Data Bank entry 1BNA.

## v0.7.0 (2026-12-23)

This is the milestone release for Volume F2 Chemistry for Biology. All 16 chapters are written, with their figures in English and Vietnamese, and the volume passes every check with no fault.

### Added

- Volume F2 Chemistry for Biology is complete at 16 chapters. It runs from the elements of life, through electrons and the periodic table, bonds, shape, weak forces, water, the mole, balance, gases, heat, direction, rates and equilibrium, to acids and bases, buffers, and redox and metals. A reader who finishes can calculate the pH of blood from its carbon dioxide and hydrogencarbonate, predict what fast and slow breathing do to it, and make a safe kitchen buffer whose behaviour matches the calculation.

## v0.6.7 (2026-12-23)

### Added

- The last three chapters of Volume G1 Genetics, in English and Vietnamese, with their figures. Chapter 11, "Mutation", shows where new alleles come from, that mutation does not aim at need, how Muller measured induced mutation with X-rays, the mutation rate, and the genetic screen. Chapter 12, "Changed chromosomes", covers the deletion and pseudodominance, the duplication, the inversion, the translocation, and whole-set changes as autopolyploidy and allopolyploidy. Chapter 16, "Genetics misused", builds the carrier frequency and slow selection against a recessive allele, then reads the history of eugenics, positive and negative, and the harm done by genetic determinism.

### Changed

- The concept eugenics now has its home in Volume G1 Genetics, in Chapter 16. It was homed in Volume F9 before. Volume F9 is not yet written, so the home moves to the first volume that defines the term in bold.

## v0.6.6 (2026-12-23)

### Added

- Five more chapters of Volume G1 Genetics, in English and Vietnamese, with their figures. Chapter 9, "Three genes at once", builds the three-point cross, reads gene order and the double crossover from eight phenotype classes, measures interference and the coefficient of coincidence, and fits the Haldane and Kosambi map functions. Chapter 10, "Tetrads", reads the four products of a single meiosis from an ordered ascus, separates first-division from second-division segregation, finds the centromere distance, and sorts unordered yeast tetrads into parental ditype, non-parental ditype, and tetratype, then follows gene conversion. Chapter 13, "Outside Mendel's rules", covers reciprocal crosses that disagree, extranuclear and maternal inheritance, the maternal effect, genomic imprinting, and selfish genetic elements. Chapter 14, "Pedigrees", reads autosomal dominant, autosomal recessive, X-linked recessive, and X-linked dominant patterns from family charts, with the proband, carriers, and consanguinity. Chapter 15, "Many genes", shows how additive alleles at many loci give a quantitative trait with smooth variation, through Nilsson-Ehle's wheat, the norm of reaction, and threshold traits.

### Changed

- The concept pedigree now has its home in Volume G1 Genetics, in Chapter 14, where it is first defined in bold. It was homed in Volume S18 before. It keeps the note that a reader first meets it at school.

## v0.6.5 (2026-12-23)

### Changed

- The Vietnamese files of Volume G1 Genetics and Volume C1 Cell Biology record the current source hash of their English files, so both volumes build and ship in Vietnamese again. The Vietnamese volume file of G1 lagged the English chapter list after the v0.6.4 merge. In C1 the Vietnamese files of Chapter 9 carried no source hash, and three more files in Chapter 1 and Chapter 3 carried a stale hash, since the Chapter 9 merge. The prose was already translated in every case; only the recorded hash was wrong.

## v0.6.4 (2026-12-23)

### Added

- Three more chapters of Volume G1 Genetics, in English and Vietnamese, with their figures. Chapter 6, "Genes that act together", shows how two genes in one pathway give the modified dihybrid ratios, covering epistasis, recessive and dominant epistasis, duplicate genes, and Beadle and Tatum's one gene, one enzyme. Chapter 7, "One gene or two?", builds the complementation test and the complementation group, then follows Benzer's work on the rII region of the phage to the fine-structure map and deletion mapping. Chapter 8, "Linkage", measures how often linked genes stay together, defines the recombination frequency and the map unit, and draws a genetic map from a redrawing of Sturtevant's 1913 map.

## v0.6.3 (2026-12-23)

### Changed

- The Vietnamese files of Chapter 4 and Chapter 5 of Volume G1 record the current source hash of their English files, so the Vietnamese edition of the volume builds and ships again. The prose was already translated; only the recorded hash lagged after the concept home reconciliation of v0.6.2.

## v0.6.2 (2026-12-23)

### Added

- Four more chapters of Volume G1 Genetics, in English and Vietnamese, with their figures. Chapter 2, "Mendel's factors", derives the law of segregation and the law of independent assortment from counts of peas, and names the allele, the genotype and the phenotype. Chapter 3, "Chance and evidence", gives the product rule and the sum rule, the expected count of a cross, and the goodness of fit test that decides whether a count fits a prediction. Chapter 4, "Genes on chromosomes", places the factors on chromosomes through Morgan's white-eyed fly and the exceptional flies, and covers sex linkage and nondisjunction. Chapter 5, "What alleles do", covers incomplete dominance, codominance, multiple alleles, lethal alleles, pleiotropy, penetrance and expressivity.

### Changed

- The concepts allele, genotype and phenotype now home in Volume G1, Chapter 2, where the text defines each in bold, rather than in the school volume S18. Volume G1 still lists S18 as the place the reader first meets them.

## v0.6.1 (2026-12-23)

### Added

- Volume G1 Genetics starts. Chapter 1, "Like and unlike", in English and Vietnamese, with its figures. It sets the central puzzle of heredity: offspring resemble their parents yet never copy them, a trait can hide for a generation and return whole, and blending inheritance cannot explain that return. It covers Darwin's snapdragons, Johannsen's pure lines of beans of 1903, and the difference between the genotype and the phenotype. The volume ships with the first five concepts of shelf G.

## v0.6.0 (2026-12-23)

This is the milestone release for Volume G1 Genetics. All 16 chapters are written, with their figures in English and Vietnamese, and the volume passes every check with no fault.

### Added

- Volume G1 Genetics is complete at 16 chapters. It runs from how offspring resemble their parents, through Mendel's factors and the laws of segregation and assortment, the chromosome theory and what alleles do, genes that act together, one gene or two, linkage and the genetic map, three genes at once, tetrads, mutation, changed chromosomes, inheritance outside Mendel's rules, pedigrees, and many genes adding up to smooth variation, to how genetics was misused. A reader who finishes can predict the offspring of a cross, test the prediction by a count, map three genes from their recombinants, and read risk from a pedigree.

## v0.5.2 (2026-12-23)

### Added

- The Vietnamese prose of chapters 7, 8, 10, 11, 12, 13, 14, 15 and 16 of Volume C1 Cell Biology. With the earlier chapters 1 to 6 and chapter 9, the whole volume now reads in Vietnamese as well as English.

### Changed

- Some Vietnamese figure labels in chapters 10, 13 and 14 are shortened so they print at full size and clear the smallest label floor. The English figures and the figure widths are unchanged.

## v0.5.1 (2026-12-23)

### Added

- The Vietnamese prose of chapters 1 to 6 of Volume C1 Cell Biology. These chapters now read in Vietnamese as well as English.

### Changed

- The figures c1-01-leeuwenhoek-microscope, c1-01-first-look-setup and c1-03-haloferax are widened a little (to 0.72, 0.92 and 0.55) so the Vietnamese labels print at full size and clear the smallest label floor. The English editions use the same widths.

## v0.5.0 (2026-12-23)

This is the milestone release for Volume C1 Cell Biology. All 16 chapters are written, with their figures in English and Vietnamese, and the volume passes every check with no fault.

### Added

- Volume C1 Cell Biology is complete at 16 chapters. It runs from the first look at cells and the two rules of size, through the membrane and what crosses it, the nucleus and the book of DNA, the organelles that fold and ship and power the cell, the skeleton and its motors, how the cell reads its genes and divides, meiosis and the halving of the set, and how cells die on purpose or fail to stop. The volume ships with the simulations crossing, resolve and assort.

## v0.1.16 (2026-12-23)

### Added

- Chapter 15 of Volume C1 Cell Biology, "Cells that die, and cells that do not stop", with its figures. It covers why a cell dies on purpose, how the body keeps its cell count by matching death to division, how a cell takes itself apart in order, what goes wrong when cells do not stop dividing, and the same limit seen across scales.

## v0.1.15 (2026-12-23)

### Added

- Chapter 9 of Volume C1 Cell Biology, "Power stations", with its figures. It covers the two organelles that run the cell's energy budget, how the mitochondrion burns sugar with oxygen for ATP, how the chloroplast builds sugar from light and carbon dioxide, the inner membranes that hold the work, and the loop that links the two stations.

### Changed

- The concepts chloroplast, mitochondrion and endosymbiosis are homed in Volume C1 Cell Biology, where chapter 9 defines them. Their copies in shelf S take a suffix that names the shelf home volume (`chloroplast-s9`, `mitochondrion-s9`, `endosymbiosis-s17`), and the shelf S prerequisites point to the suffixed ids. This clears the double home.

## v0.1.14 (2026-12-23)

### Added

- Chapter 14 of Volume C1 Cell Biology, "Halving the set", with its figures. It covers why gametes carry one set, the two divisions of meiosis after a single copy, how the homologues pair, crossing over within a pair, independent assortment between the pairs, and what happens when a pair fails to separate.
- The simulation `assort` in `sims/C1/assort`. It deals the chromosome pairs into gametes many times over and counts the repeats, with crossing over off and on, to show why two gametes are almost never the same.

## v0.1.13 (2026-12-23)

### Added

- Chapter 13 of Volume C1 Cell Biology, "One cell becomes two", with its figures. It covers the full set of chromosomes each daughter must get, the ordered round of the cell cycle, how the copied chromosomes pair and condense, the spindle that pulls the sisters apart, the checkpoints that hold the cycle until each step is done, and how the cell splits in two.

### Changed

- The concept cell cycle is homed in Volume C1 Cell Biology, where chapter 13 defines it. Its copy in shelf S takes the suffix `-s17` (`cell-cycle-s17`), and the shelf S prerequisites point to the suffixed id. This clears the double home.

## v0.1.12 (2026-12-23)

### Added

- Chapter 7 of Volume C1 Cell Biology, "The nucleus", with its figures. It covers the two cells and the one book of DNA they share, the nuclear envelope and its pores, how two metres of DNA fits in a tiny box, the beads and fibres that pack it into chromosomes, and how the same book is read to different pages in different cells.

### Changed

- The labels of chapter 7 take the prefix c1-07, and its lab, across-scales and wrong-ideas section files take the chapter slug so they no longer clash with the base chapter.

## v0.1.11 (2026-12-23)

### Added

- Chapter 16 of Volume C1 Cell Biology, "Many kinds of cells", with its figures. It covers how one fertilised egg gives rise to many cell types, what a stem cell is, the ladder of potency from the egg down to a settled cell, and how a cell commits to a type and keeps it.

### Changed

- The labels of chapter 16 take the prefix c1-16, and its lab, across-scales and wrong-ideas section files take the chapter slug so they no longer clash with the base chapter.
- The concepts stem cell, self renewal and cell type are homed in Volume C1 Cell Biology, where the chapter defines them. Their copies in shelf D take the suffix `-d` (`stem-cell-d`, `self-renewal-d`, `cell-type-d`) and the shelf D prerequisites point to the suffixed ids. This clears the double home.

### Added

- Chapter 12 of Volume C1 Cell Biology, "How cells talk", with its figures. It follows a fright to the heart: the signal molecule, the receptor, the cyclic AMP relay, and how one signal makes a big response.

### Changed

- The labels of chapter 12 take the prefix c1-12, and its wrong-ideas section file takes the chapter slug so it no longer clashes with the base chapter.
- The beta-2 receptor figure is called a schematic in its alt text, not a ribbon drawing, since the figure library draws generic protein shapes and not a ribbon traced from the structure.

## v0.1.9 (2026-12-23)

### Added

- Chapter 11 of Volume C1 Cell Biology, "Holding on", with its figures. It covers how a sheet of cells is sealed by tight junctions, held by adherens junctions and desmosomes, joined by gap junctions, anchored to the basement membrane by integrins, and walled in plants.

### Changed

- The labels of chapter 11 take the prefix c1-11, and its lab, across-scales and wrong-ideas section files take the chapter slug. The in-text references move with them.
- The tight-junction figure block is reconciled with the figure. The figure draws the four numbered steps of the seal mechanism, so the alt text and caption now describe the four panels rather than a side and front view.

## v0.1.8 (2026-12-23)

### Added

- Chapter 8 of Volume C1 Cell Biology, "The export route", with its figures. It follows a protein from the endoplasmic reticulum through the folding and quality check, along the journey to the Golgi apparatus, into packing and release by exocytosis, and the mannose-6-phosphate tag that turns a lysosome enzyme aside.

### Changed

- The labels of chapter 8 take the prefix c1-08, and its lab, across-scales and wrong-ideas section files take the chapter slug. The in-text references move with them.
- The grid figure of the protein-places lab is redrawn with matching alt text and caption. It shows one row for each of nine genes and one column for each place a protein can sit, split into the six proteins on the route and the three of the cytosol and the skeleton.

## v0.1.7 (2026-12-23)

### Added

- Chapter 10 of Volume C1 Cell Biology, "Skeleton and motors", with its figures. It covers the three kinds of thread, the motors that walk along them, how a cell moves things inside and how a cell crawls.

### Changed

- The labels of chapter 10 take the prefix c1-10, its example ex:axon becomes ex:c1-10-axon so it no longer clashes with chapter 2, and its lab, across-scales and wrong-ideas section files take the chapter slug. The in-text references move with them.

## v0.1.6 (2026-12-23)

### Added

- Chapter 2 of Volume C1 Cell Biology, "Why cells are small", with its figures. It covers the surface to volume ratio, how diffusion takes time, the race between supply and need, the ways cells beat the limit, and the giant cells that break the rule.

### Changed

- The labels of chapter 2 take the prefix c1-02, and its lab, across-scales and wrong-ideas section files take the chapter slug, so they no longer clash with the released chapter 3. The in-text references move with them.

## v0.1.5 (2026-12-23)

### Added

- Chapter 1 of Volume C1 Cell Biology, "See a cell", with its figures and the resolve simulation. It covers the cork and the word, the little animals, every cell from a cell, why the light stops, seeing the very small, a first look, and the sweep across scales.
- The resolve simulation in sims/C1/resolve. It spreads two points of light into their Airy discs, adds them, and finds the separation at which the two peaks just merge. The merge sits near the Abbe distance d = lambda / (2 NA), and more magnification does not pull the points apart.

### Changed

- The labels of chapter 1 take the prefix c1-01, and its across-scales and wrong-ideas section files take the chapter slug, so they no longer clash with the released chapter 3. The in-text references move with them.
- The concept `resolution` of the F shelf becomes `resolution-f13`, so the bare id stays with Cell Biology, where chapter 1 defines it.

## v0.1.4 (2026-12-22)

### Added

- Chapter 5 of Volume C1 Cell Biology, "The skin of the cell", with its figures. It covers the two-ended molecule, the sheet that builds itself, the mosaic of proteins and the fluid membrane.

### Fixed

- The in-text references @sec:lab, @sec:across-scales and @sec:wrong-ideas in chapters 4 and 6 pointed at chapter 3's sections by mistake. They now point at their own chapter's sections.

## v0.1.3 (2026-12-22)

### Added

- Chapter 4 of Volume C1 Cell Biology, "What fills a cell", with its figures. It covers the water, the dry mass, the ions and small molecules, the count of the molecules and the crowded cell.
- Chapter 6 of Volume C1 Cell Biology, "In and out", with its figures. It covers selective permeability, osmosis, tonicity, channels, carriers and pumps, and the sodium-potassium pump, with a potato lab.

### Changed

- The concept `diffusion` of the School shelf becomes `diffusion-s17` and `active-transport` becomes `active-transport-s17`, so the bare ids stay with Cell Biology, where chapter 6 now defines them.
- The concept `ion-channel` of the Neuroscience shelf becomes `ion-channel-n4`, so the bare id stays with Cell Biology, where chapter 6 now defines it.

## v0.1.2 (2026-12-22)

### Added

- The volume C1, Cell Biology, with the English text of its second chapter, "Why cells are small": six sections, a lab with two parts and a data lab, 18 problems with answers. The figures are not drawn yet (#6).
- The data set `C1/cell-sizes`: 16 cells from the papers, with the organism, the condition and the source.
- Concepts with a home in this chapter: mean square displacement, diffusion coefficient, cytoplasmic streaming and microvillus.
- The shared packages of the simulations in `sims/lib`: `ode`, `walk`, `ssa`, `wf` and `grid`, each with a fixed seed where chance is in the model, and a test against a known result.
- The simulation `sims/C1/crossing`: how long a molecule needs to cross a cell of each size, against t = L²/(2nD), with diffusion coefficients that have a source.
- Chapter 3 of Volume C1 Cell Biology, "Two plans of cells", the first written chapter of the handbook. It covers the two cell plans, the three domains and the sizes and genomes of cells, with its own figures. The draft C1 volume now builds to PDF and EPUB in the English edition.

### Changed

- The homes of cell size, surface-to-volume ratio, random walk and diffusion time are now sections of C1, Chapter 2. A random walk now comes before the diffusion time, as in the text.

## v0.1.1 (2026-12-22)

### Added

- The detailed plans of 72 volumes that v0.1.0 held as catalogue entries. The shelves G, T and X are complete, and the plans of H9, H11, H16 to H18, N15 to N20, B10 to B16, M12 to M16 and P8 to P14 join their shelves (#26).

### Changed

- The home of the Hardy-Weinberg theorem moves from G1 to E2 in the Lean plan, two home labs are added for shelf G, and a link in the B3 plan points to G6 and not G5 (#26).
- `tools/held.txt` now holds only M10, M11 and N14. These three wait for a decision of the author (#26).

## v0.1.0 (2026-12-22)

The first release of the handbook: the plan, the registries and the checks. No volume has text yet.

### Added

- The plan of Biology 3.0 in `docs/plan`, with the 15 shelves, the reading paths and the tools that check them (#21).
- `roadmap.yaml` with 260 volumes and 97,800 pages, and `content/series.yaml`. `tools/roadmap_export.py` writes both files from the plan (#21).
- `EDITION`, which pins the releases of biology-agent and biology-lean and the commits of math3-handbook and physics3-handbook (#24).
- `SECURITY.md`, with the private channel for a passage that could help someone to harm many people (#24).
- The templates for issues and pull requests, with a template for an unsafe lab, and Dependabot for the actions (#24).
- `scripts/ci.sh` and the CI workflow. They check the roadmap, the dashes, the Go modules and the text with `bhb check`, in English and in Vietnamese (#24).
- The registries: 928 concepts with their home volumes, the first organisms, molecules, numbers, quantities and constants, 76 references, and the rules for names (#23).
- A Vietnamese glossary of 620 terms, the list of banned words, and the Go modules `sims/` and `examples/` (#23).
- The guides for writers in `docs/`: the format of the content, the style, the figures, the Lean links, the languages and the content policy (#22).
- `lean/book.json` from the release v0.1.0 of biology-lean (#24).
