---
translationKey: mellin-contraction
lang: en
englishOnly: true
title: "What the fast Mellin contraction actually saves"
description: "Eighteen recorded runs compare two circular contractions with the same truncation. The timing advantage depends on the instance."
category: "NUMERICAL INTEGRATION"
tags: ["Mellin transforms", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/mellin-contraction.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 2 pages in the PDF

**Abstract.** The benchmark compares two implementations of the same finite circular convolution for massive two-point graphs. Sharing the truncation makes the timing comparison meaningful. It also makes agreement between the two implementations insufficient as evidence for the continuous integral. The nine-loop case has a separate position-space check.

## From branches to arrays

In the series-parallel calculation each propagator contributes a mass-dependent leaf table. A Mellin axis carries the accumulated exponent. At a series composition exponents add. A parallel composition with $r$ branches also subtracts $2(r-1)$ in the four-dimensional convention. The strict power margins provide a compatible choice of real parts. The contour discretization leaves arrays indexed by the frequency lattice.

Circular convolution contracts two arrays. For uniform axis length $N$ and $m$ edges the direct arithmetic count is of order $mN^2$ and the transform method uses $mN\log N$. These estimates exclude leaf generation and precision management. The reference implementation already uses conjugation symmetry, a half-spectrum and vector dot products. Both implementations use the same Gamma preparation.

## Recovering the timings

The original protocol used a single Linux worker with Python 3.12.3 and python-flint 0.8.0. Each run starts at graph input and includes route selection, table building, evaluation, error accounting and necessary precision increases. Compilation, module import and final output serialization are excluded. Each cell below is the median of three runs.

~~~text
family      loops  edges  frequencies   direct s    fast s    ratio
strip8         8     17       8192        86.317     3.575    24.14
fork10        10     31       4096        44.886     2.163    20.75
arms9          9     20       8192        93.292     1.399    66.67
~~~

This edition recomputed medians from total elapsed seconds, grouped by backend. The ratio divides medians. All three pairs clear the predeclared factor of two. The archive records a common graph digest and mass-point digest within each six-run file. Exact conversion of the stored dyadic endpoints gives a nonempty six-way intersection per family.

~~~text
graph   backend          run 1      run 2      run 3    median
strip8  native-direct    86.7861   86.3173   86.1242   86.3173
strip8  native-fft        3.7055    3.5738    3.5753    3.5753
fork10  native-direct    44.9781   44.8859   44.6436   44.8859
fork10  native-fft        2.1582    2.1667    2.1627    2.1627
arms9   native-direct    93.1014  102.6739   93.2924   93.2924
arms9   native-fft        1.4115    1.3992    1.3978    1.3992
~~~

## The comparison that changes the conclusion

For arms9 a separate 80-bit evaluation uses angular integrations and the logarithmic series of the position-space Bessel kernel. The report places it inside all six original intervals. A dedicated 32-bit method takes about 0.01791 seconds. Thus a large gain in one discretization leaves open a much faster route adapted to the graph. The independent position-space comparison has greater value for assessing shared truncation error.

## A held-out change of terminal

In the nine-loop example with joined three-loop and five-loop blocks, two terminal choices have minimum cut three. For the first, one Green-equation recursion takes 0.559 seconds against 3.246 for the fast Mellin method. For the second, a series node has two children with loops and that one-edge recursion no longer closes directly. The fast Mellin calculation takes 3.724 seconds against 129.407 for the direct contraction.

A subsequent bridging operator achieves 1.677 seconds on this second case. The improvement was devised after the selection test. It belongs in a revised catalogue of methods and cannot be used as a successful prediction by the original selector. The present audit reaggregates recorded outcomes. It leaves the full truncation proof, timing reproducibility on new hardware and independence of the external representation for author review.
