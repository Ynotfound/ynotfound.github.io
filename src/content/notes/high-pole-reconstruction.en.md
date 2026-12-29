---
translationKey: high-pole-reconstruction
lang: en
englishOnly: true
title: "Recovering counterterm sums from high poles at eight and nine loops"
description: "High-pole constraints recover lower-loop counterterm sums. The nine-loop comparison distinguishes checked predictions from those with no reference."
category: "SCALAR FIELD THEORY"
tags: ["High poles", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/high-pole-reconstruction.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 3 pages in the PDF

**Abstract.** In a massless two-point function, the logarithms multiplying the poles carry information about four-point subtractions two loop orders below. Eliminating the bare amplitude turns the problem into one of recovering vertex values from sums on edges. A radial projection can bypass part of that inversion. A crossover observable supplies a counterexample to a broader use of the shortcut.

## The forest and its endpoint labels

Put $D=4-2e$ and $L=\log(p^2/\mu^2)$ at Euclidean momentum. Use unweighted two-point coefficients after removing $p^2$, in the MS convention of the physics report. For an $n$-loop graph with $n>2$, inserting a four-point subtraction of order $n-2$ leaves at least two loops for a nonzero quotient. The quotient is therefore the three-line sunset. The subgraph uses all but one vertex, and external-leg counting forces the omitted vertex to be one of the two ends.

Write $X_i,X_j$ for the two possible counterterms and $Y=X_i+X_j$. A missing end contributes zero and a repeated end contributes twice. Write $S$ for the sunset with $S_{-1}=-1/4$, $A$ for the unknown bare series and $D_j$ for known forest terms indexed by the loop number of the quotient. Up to local terms the scale dependence is

$$
A\exp(-neL)+\sum_{j<n}D_j\exp(-jeL)+SY\exp(-2eL).
$$

## Recovering the observable equations

No pole may depend on $L$. The linear logarithm therefore sets the coefficients of orders at most $-2$ of $nA+\sum jD_j+2SY$ to zero. The quadratic logarithm gives the analogous constraint on $n^2A+\sum j^2D_j+4SY$ at orders at most $-3$. Subtract twice the first equation from the second on their common range. With brackets denoting Laurent truncation,

$$
A_{\le-3}=-\frac{[\sum j(j-2)D_j]_{\le-3}}{n(n-2)}.
$$

The linear equation now determines $Y_{\le-2}$ by division by $2S$. In order $-2$ the unknowns $x_i=[e^{-1}]X_i$ enter via the sunset residue. Thus

$$
A_{-2}=-\frac{[\sum jD_j+2S Y_{\le-2}]_{-2}}{n}
+\frac{x_i+x_j}{2n}.
$$

In particular there is no equation here for $A_{-1}$. Multiplication by $eL$ has already turned its contribution into a finite term.

The measurement rows are unsigned incidences. For three consecutive edges of a triangle, $2x_1=y_{12}-y_{23}+y_{31}$ with $y_{ij}=x_i+x_j$. A square without an anchor leaves the alternating vector invisible. The archive gives rank 624 on 627 six-loop four-point columns from eight-loop incidence data. Product identities fix the other three directions. Together with the stated reduction relations this route reads 476 double poles and 1,124 other coefficients out of 10,031 candidates on 1,433 two-point graphs. Its target is the eight-loop field and six-loop coupling.

## A projection that forgets the root

Close the four legs at a new vertex. In the resulting four-regular graph $Q$ let $H$ denote a vertex deletion and $G$ an undirected edge cut. Use the symmetry factors of the report, with vertex stabilizer $S_H$ and edge stabilizer $2S_G/b_G$, including permutations of parallel edges. Each admissible root is incident to four legal cuts. Counting each endpoint of each undirected edge gives

$$
\sum_{H\to Q}x_H/S_H=\tfrac18\sum_{G\to Q} b_G y_G/S_G.
$$

The radial colour contraction is independent of the opening, so this scalar identity suffices for that projection. In the recorded masked example transfer an amount $d$ from root 1863 to 0803, or from 1867 to 1814. The derivative of the eighth-order field exponent vanishes on both branches. The derivatives of the sixth-order crossover value are $35/2592$ and $7/1296$. These are variations of the measurement map. They need not be independently adjustable physical couplings. Averaging the pairs would lose a reported positive amount between 0.04229472087694 and 0.04229472087695.

## Reading the nine-loop experiment

The archived run predicts orders $-8$ through $-2$ for 6,776 graphs before comparison. It reports 107,661 matching monomials on 5,723 graphs with references. The remaining 1,053 have predictions only. The companion arithmetic check compares those 1,053 IDs and table indices between the two stored files. It also checks the 17 internal edges, degree four after restoring the legs, and allowed Laurent orders for each missing graph. This audits the comparison population without regrowing the forests or validating any missing reference. No nine-loop field anomalous dimension follows from this test.
