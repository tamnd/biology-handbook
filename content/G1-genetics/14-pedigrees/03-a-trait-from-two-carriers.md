---
title: A trait from two carriers
---

The House of Habsburg ruled Spain for nearly two hundred years, and to keep the crown in the family they married close kin: uncles wed nieces, cousins wed cousins, generation after generation. The last of the line, Charles II, was so ill from birth that he could barely eat or speak, and he died without an heir. A study of the family's records traced how the inbreeding rose over the generations and how the children's survival fell as it rose [@alvarez2009]. The Habsburgs are an extreme case of a general rule: a recessive trait surfaces most where parents share ancestors. To see why, follow a recessive allele through a family.

A recessive allele shows only in a person who carries two copies of it. Write the recessive allele $a$ and the working one $A$. An affected person is $aa$; a person with one copy, $Aa$, is unaffected, because the working allele covers for the faulty one. That single hidden copy is the heart of the pattern.

::: definition def:g1-14-carrier (Carrier)
A **carrier** is a person who holds one copy of a recessive allele but does not show the trait, because a working allele covers for it. A carrier is a [[heterozygous|heterozygote]], $Aa$. Carriers pass the allele on unseen, so a recessive trait can travel for generations through healthy people and then appear when two carriers have a child together.
:::

Now the pattern follows. For a child to be $aa$, both parents must supply an $a$, so both parents must carry the allele. Most often both are carriers, $Aa$, and neither shows the trait. Cross two carriers and the law of segregation gives children in the ratio one $AA$ to two $Aa$ to one $aa$: a quarter are affected, and three quarters are not. So a recessive trait is typically born to two unaffected parents, falls on about a quarter of their children, and then may vanish again for generations while it travels inside carriers. It skips, where a dominant trait never does.

::: figure fig:g1-14-autosomal-recessive {fig=g1-14-autosomal-recessive width=1 alt="A pedigree over four generations, rows labelled I to IV. Squares are male, circles are female; a filled symbol is affected and a circle or square with a small central dot is an unaffected carrier. Row I: a couple, the shared great-grandparents, both open. Row II: two of their children, a son and a daughter, each a carrier and each married to an unrelated partner who married into the family. Row III: a daughter from the son's family and a son from the daughter's family, both carriers; these two are first cousins and they are joined by a double line, a mating between relatives. Row IV: their one child, a filled square, affected, marked as the proband by an arrow labelled P. The affected child's two recessive alleles can be traced back to the one shared couple in row I."}
An autosomal recessive trait with a mating between relatives. The affected child in row IV is born to two unaffected carriers. Follow the two recessive alleles up the tree: both trace to the one couple in row I, passed down two separate lines to two first cousins who then married. One of the couple in row I must carry the allele too; both are drawn open, because the family record does not show which of them it is. The double line in row III marks that mating between relatives. The trait falls on both sexes and skips the generations in which it travels inside carriers.
:::

The pattern has three marks, shown in @fig:g1-14-autosomal-recessive. First, the trait skips generations: it is absent in a row, then present in the next, because it rides unseen through carriers. Second, affected children are born to unaffected parents, each a carrier. Third, the trait falls on sons and daughters alike, which separates it from the X-linked recessive pattern of @sec:genes-on-the-x. When two affected $aa$ parents do have children, every child is $aa$ and affected, but this is rare, because two affected people seldom meet and marry.

::: definition def:g1-14-autosomal-recessive (Autosomal recessive inheritance)
A trait is **autosomal recessive** when its allele is recessive and sits on an autosome. Two copies are needed to show the trait, so an affected person is $aa$ and is usually born to two unaffected carriers, $Aa$. In a pedigree the trait skips generations, falls on both sexes, and appears in children of unaffected parents. About a quarter of the children of two carriers are affected.
:::

Now the Habsburgs make sense. A rare recessive allele is carried by few people, so two unrelated partners are unlikely both to hold the same one. Relatives are different: two cousins share grandparents, and an allele in a grandparent can come down both lines to meet in their child. A mating between relatives therefore raises the chance that both parents carry the same rare allele, and so raises the chance of an affected child. This is why recessive disease clusters in families that marry kin.

::: definition def:g1-14-consanguinity (Consanguinity)
**Consanguinity** is a mating between people who share a recent ancestor, such as first cousins. In a pedigree it is drawn as a double line between the partners. Consanguinity raises the chance that both parents carry the same rare recessive allele, inherited from their shared ancestor, so it is a common feature of pedigrees for rare recessive disease.
:::

A double mating line in a pedigree is therefore a strong hint. If a trait is rare and the affected child's parents are related, suspect an autosomal recessive allele, and look for the shared ancestor from whom both parents could have drawn the same copy. @fig:g1-14-autosomal-recessive traces exactly this: the two alleles in the affected child both trace back to the one couple at the top of the tree.

::: example ex:g1-14-two-carriers (Two carriers and their children)
Two carriers, each $Aa$, have children. Each parent passes $A$ or $a$ with equal chance, independently of the other. The four equally likely combinations are $AA$, $Aa$, $aA$ and $aa$. Collecting them, one quarter are $AA$, one half are $Aa$, and one quarter are $aa$. So a quarter of the children are affected, and of the unaffected three quarters, two out of three are themselves carriers. That last count is the key to the risk computed in @sec:a-risk-from-a-pedigree.
:::

::: check chk:g1-14-recessive-tests
Give the three features that mark an autosomal recessive trait in a pedigree. Why does such a trait skip generations when an autosomal dominant trait does not?
:::

::: check chk:g1-14-carrier-meaning
What is a carrier, and what is a carrier's genotype for a recessive allele $a$? Explain how a recessive trait can be absent for several generations and then appear.
:::

::: check chk:g1-14-why-cousins
A rare recessive disease appears in a child whose parents are first cousins. Explain why a mating between cousins makes such a disease more likely than a mating between unrelated people.
:::
