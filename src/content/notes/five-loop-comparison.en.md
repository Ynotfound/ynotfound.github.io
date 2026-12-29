---
translationKey: five-loop-comparison
lang: en
englishOnly: true
title: "What the 281-graph comparison establishes"
description: "Aggregate counts from 281 graphs distinguish structural checks, leading coefficients and missing reference values."
category: "NUMERICAL INTEGRATION"
tags: ["Five-loop graphs", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/five-loop-comparison.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 2 pages in the PDF

**Abstract.** The five-loop test starts from a specific 281-row corpus. Its reference table is partial and its graphs have different expansion depths. A single percentage would mix provable reductions, exact leading values and weaker structure checks. This report reconstructs the denominators of those counts without opening protected inputs.

## Preserve the problem before classifying it

Use the original massless unit-weight scalar coordinate-space two-point problem in $D=4-\epsilon$. Keep repeated edges and the two fixed coordinates. The 340/top corpus is a different index space. The same row number cannot be treated as an identity across the two.

The report records no direct matches to the initial gluing formulation. In 249 rows the first obstruction is an external-leaf transformation. In another 32 it is a product whose factors share the same pair of fixed coordinates. These are respectively the B1 and B2 bridges. In the second case one must identify the common external scale before multiplying. Introducing an extra integration over a supposedly shared coordinate changes the dimension of the problem.

## Four kinds of evidence

The following table transcribes the aggregate classification. Frozen includes the separately admitted analytic row. Prefix refers to a historical comparison of limited depth.

~~~text
family                    total  frozen  prefix  no reference
Gamma reduction             21      21       0          0
convergent closed core      24      20       1          3
logarithmic boundary       135      73      18         44
power boundary             101      29       2         70
all                         281     143      21        117
~~~

The frozen set contains 142 original rows and one additional analytic row. No new native timing measurement was made for the added row. Each other row retains its own last known order. Missing terms cannot be filled with zero.

## Interpreting the checks

All 114 predictable leading values in the frozen set agree according to the source. The remaining 29 frozen rows are in the power-boundary class. There the calculation constrains the lowest possible exponent without promising that the coefficient at that exponent is nonzero. This distinction explains the difference between 143 structural checks and 114 leading-value comparisons.

Across the entire corpus the first three classes yield 180 predicted leading terms. Of those, 47 have no reference. The Gamma family has 239 comparable coefficients. The source also counts 1,108 positions checked by Euler scaling and 24 relations among 42 rows grouped into 18 weighted-isomorphism classes. These checks overlap. A scaling relation can pass with an incorrect overall constant.

## Arithmetic scope and exclusions

The report supplies sufficient all-order MZV criteria for 21 Gamma reductions and 81 vertex-width cases after removal of the common Euler normalization. That leaves 179 cases unresolved by these criteria. A massless one-scale constant cannot classify a massive function of independent parameters.

The audit checked the aggregate partitions and their arithmetic against the handoff. It deliberately excludes frozen rows, unpublished graph encodings and timed challenge inputs. Predictions must be frozen before comparison with the reference values. Any future higher-order additions require a new per-row provenance record.
