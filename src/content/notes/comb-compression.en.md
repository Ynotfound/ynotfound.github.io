---
translationKey: comb-compression
lang: en
englishOnly: true
title: "Large orders and exact compression in a family of comb graphs"
description: "A bounded-width construction for comb graphs addresses large individual orders. The external curvature applications remain conditional."
category: "TENSOR GEOMETRY"
tags: ["Treewidth", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/comb-compression.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 2 pages in the PDF

**Abstract.** A later delivery addresses the single-order bottleneck in the earlier sparse sampling report. It sets out a bounded-width construction and gives working implementations for selected families. The distinction between a compressed representation, a particular high-order value and a fully expanded table determines which comparisons can be made.

## Fixed width and variable order

Assume fixed dimension and treewidth, a supplied decomposition, positive rational masses and lists of positive integer powers. The graph is absolutely convergent at zero flow for the smallest powers. Rational balanced injections are multiples of one momentum. Let $W=P^2$, $\beta=\sum\nu-Dh/2$ and $T$ be the capacity threshold scale.

The GW1 manuscript constructs a rational tree tensor representation of the normalized derivatives

$$
Z_n=(T+W)^n(-1)^n I_\nu^{(n)}(W)/(\beta)_n,\qquad 0\le n\le N .
$$

Edge powers serve as local labels and piecewise polynomials encode the order. The stated bit cost is polynomial in the input with powers counted by value, target precision and $\log(2+N)$. In the range $-T<W\le3T$ the number of nonzero injections may grow. For general $W>-T$ the analysis also counts distinct injection subset sums. Two terminals bound that extra parameter.

The source adapts boundary redistribution to the current momentum, protects analytic neighborhoods with cut partitions and leaves the oscillatory Cauchy factor to the final integration. The full solver is not implemented. The accompanying local checks cover projections and 18 residue comparisons. They cannot certify the global bit bound.

## Exact counting in three dimensions

For the two-terminal comb take $h=k+1$ loops and unit powers. At level $i$ choose two ordered distinct marks $a_i<b_i$ from a set of size $n_i$. Consecutive positive mark sets are strictly separated below the total leaf mass. Internal masses are half differences and the remaining leaf sums are means. The raw count and the proposed number of terminal functions are

$$
N_{\rm all}=\prod_i\binom{n_i}{2},\qquad
N_{\rm end}=2\prod_i(n_i-1)-1.
$$

The manuscript claims both a linear rank over $\mathbb C(P)$ and a transcendence degree in the specified setting. The numerical comparison tests expansion of the representation. It cannot establish algebraic independence. Audit those proof dependencies separately, including which later curvature conclusions use external GLN inputs.

## A full comparison and a partial one

At five loops $k=4$ with five marks per layer, the counts are $10^4$ and $2\cdot4^4-1=511$. The report reduces kernel applications from 11110 to 664 plus 498 constant differences. At 64 target bits all intervals intersect the prefix-cached direct results. Three-run medians including expansion are 0.555388 and 0.099010 seconds, a ratio near 5.61.

At thirteen loops the corresponding counts are $3^{12}=531441$ and $2\cdot2^{12}-1=8191$. The source constructs the compressed table with a uniform error budget and checks 25 entries. No full expansion timing is recorded.

## A single large coefficient

The 96-loop example at $W=0$ requests order $2^{160}$ with scale ratio $1/4$. The reported truncation width is 724 and the selected Taylor coefficient takes approximately 0.098 seconds. This implementation needs separated scales. There is no order-by-order baseline. A separate one-dimensional 703-loop dense example uses extremely light lines and certifies an endpoint at order $2^{120}$. Its graph has parallel path edges and differs from the earlier 666-loop complete graph.

The archived study cites the constantterm/gln project and its associated MIT verification page. Their current status has not been independently checked for this edition. Treat the external curvature applications as conditional. The newly archived follow-up supplements the earlier compression report and leaves arbitrary large treewidth outside the general construction.
