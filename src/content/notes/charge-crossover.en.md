---
translationKey: charge-crossover
lang: en
englishOnly: true
title: "A one-dimensional charge calculation with a measured crossover"
description: "One-dimensional parallel paths provide an exact control for a measured crossover in charge-based evaluation."
category: "TENSOR GEOMETRY"
tags: ["Charge sums", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/charge-crossover.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 3 pages in the PDF

**Abstract.** A two-terminal graph with many parallel paths admits a particularly explicit integral in one dimension. The experiment compares several ways to group the same terms. Its principal result is a reversal of the preferred method between small and large members of a prescribed input family.

## The physical input

Take $n$ parallel paths of two edges each. Every edge has unit mass and power. At the midpoint of path $i$ inject nonzero integer momentum $p_i$. The sinks remove $T$ and $\sum_i p_i-T$. There are $n-1$ loops with measure $dx/\sqrt\pi$. The scalar benchmark uses the dimensionless quantity

$$
F=n\left(\prod_i p_i^2\right)I/\pi^{(n-1)/2}.
$$

This normalization is part of the error contract. The absolute target $2^{-32}$ applies to $F$. Changing normalization changes the meaning of the timing comparison.

## How the signs are retained

On the positive Fourier half-axis the two poles of each path occur at $\mathrm i$ and $p_i+\mathrm i$. Label their choices by $s_i=0,1$ and set $W_{i,s}=p_i/[p_i+(2s-1)2\mathrm i]$. The remaining exponential integral in the source gives

$$
F=\Re\sum_s \left(\prod_i W_{i,s_i}\right)
\frac{n}{n+\mathrm i(T-\sum_i p_i s_i)} .
$$

A term whose residual momentum is nonzero generally contributes. Its denominator permits a controlled approximation when the residual is far from the origin. For residuals $q+x$ in one group, expand at $q$ to order $L-1$. The exact geometric remainder is bounded in modulus by

$$
\frac n{\sqrt{n^2+(q+x)^2}}
\left(\frac{|x|}{\sqrt{n^2+q^2}}\right)^L .
$$

The archive budgets this error against a product of absolute weight sums. A grouped approximation has to account for every original term once, including signed cancellations. The final reduction uses rational midpoints and radii.

## The recorded comparison

The reference merges equal partial sums in two halves and evaluates distant groups adaptively. The scale method groups residual ranges at successive resolutions. The automatic method additionally selects a representation from the incidence information. The single-process measurements used the radix-64 diamond family in the original test file.

~~~text
paths   loops     merged (s)     auto (s)    normalized value
   8       7       0.00023      0.00230    4.075577113206
  12      11       0.00077      0.00459    8.319371599651
  16      15       0.00209      0.00856    17.076062285992
  20      19       0.00908      0.01458    35.193815293785
  24      23       0.02949      0.01920    72.729402956365
  28      27       0.18614      0.03414    150.507238596804
  32      31       0.78414      0.06692    311.556033303999
  36      35       4.30270      0.10532    644.579060833725
~~~

The small case $n=8$ takes 0.00023 seconds by the merged method and 0.00230 by the automatic method. At $n=20$ the merged method still leads. The first sampled reversal occurs at $n=24$. At $n=36$ the archive reports 202500 merged entries, 0.10532 seconds for the automatic method and 4.30270 for the comparator. The ratio is about 40.85. One comparator timing is available at that size, whereas the automatic timing is a median of three.

## What can be carried forward

For 35 loops the stored rational midpoint is $2834888689630457/4398046511104$, approximately 644.579060833725. It provides a compact consistency check when translating the benchmark. The raw file also records nonempty certificate intersections. This edition reads those records and recomputes the ratio from displayed seconds. It does not establish a new independent interval.

A general comparison must fix dimension, allowed momentum family, normalization and input assembly costs. The archived one-dimensional result cannot be transferred to four dimensions. The grouping precedents cited by the solver are Horowitz and Sahni, DOI 10.1145/321812.321823, and Greengard and Rokhlin, DOI 10.1016/0021-9991(87)90140-9. The implementation and its error accounting require separate review.
