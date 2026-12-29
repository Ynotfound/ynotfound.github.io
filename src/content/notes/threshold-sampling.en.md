---
translationKey: threshold-sampling
lang: en
englishOnly: true
title: "Threshold flags and sparse sampling of complete integrals"
description: "Sparse sampling reduces the number of requested Taylor orders in a near-threshold example under positivity assumptions."
category: "TENSOR GEOMETRY"
tags: ["Sparse sampling", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/threshold-sampling.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 2 pages in the PDF

**Abstract.** Near a threshold, a large sufficient Taylor order need not force an evaluator to calculate every coefficient separately. The December report links the first physical scale to a capacity problem and derives a positive moment sequence for interpolation. This article follows those dependencies and distinguishes a sparse query count from a measured evaluation time.

## The first scale and its exponent

Consider positive masses and powers in a scalar Euclidean graph convergent at zero external flow. All injections are multiples $b_vP$ of one direction, with $\sum_v b_v=0$. Write $W=P^2$, $h$ for the loop count and $\beta=\sum_e\nu_e-Dh/2$. Give each edge capacity equal to its mass. The proposed first threshold is $W=-T$ where $\sqrt T$ is the largest feasible multiplier of the injection vector.

The capacity locates the scale. To recover the singular order, take a nonempty union $B$ of saturating cuts and let $c(E\setminus B)$ count remaining connected components, including isolated vertices. Compute

$$
g(B)=\sum_{e\in B}\nu_e-
\frac{D+1}{2}\bigl(|B|-c(E\setminus B)+1\bigr).
$$

The source takes $\kappa$ to be the largest value and $\ell$ one less than the longest strict inclusion chain of maximizers, counting sets. Its projective flag result reads $[z^n]I(-Tz)\sim K n^{\kappa-1}(\log n)^\ell$ with positive $K$. The coefficient involves smaller quotient and complementary integrals. Locating the exponent alone leaves those factors unevaluated.

## A moment problem instead of a full expansion

For $W>-T$, define

$$
Z_j=\frac{(T+W)^j(-1)^j I^{(j)}(W)}{(\beta)_j}.
$$

The scale integral has a positive kernel. Differentiation supplies the rising factorial $(\beta)_j$. The capacity bound places the remaining normalized ratio in $[0,1]$, producing moments of a common positive measure. This is why the high orders can share samples. Sign-changing numerator insertions may lose that structure.

For orders through $m$ at $p$ relative bits, the manuscript sets $p_0=\min(m,p)$ and proposes a graph-dependent sample count of order $p_0(1+\log(m/p_0))$. The fixed graph and expansion point enter the constants. The aligned tree case can have rank one. A rank bound on a binary-labelled moment tensor does not automatically yield a lower bound for every adaptive evaluator.

## The near-threshold benchmark

The two-dimensional four-line example has three loops. At 64 target bits the sufficient dense order in the report is about $1.029\times10^{15}$. The sparse calculation requests 5360 selected orders and prepares 242 low-order values separately. It reports approximately 18.218352919350935402818. The archival check uses intersection with a position-space interval.

The recorded timings are about 2.45 seconds for sparse sampling and 0.040 for the position integral. For this one point the direct position representation wins. The sparse calculation demonstrates that the nominal Taylor cutoff can be avoided when the selected orders are economical to obtain.

## Where the assumption lies

Writing all $m$ outputs still costs at least the output size. Polynomial cost in the threshold-distance bit length also needs a suitable single-order evaluator. The report supplies one for a particular two-dimensional family. No general evaluator follows. The arithmetic comparisons in other parts of the archive require additional external hypotheses and are not needed to state this positive-measure example. Audit the threshold flags, availability of single-order values and the error budget independently.
