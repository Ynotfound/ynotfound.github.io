---
translationKey: euclidean-response
lang: en
englishOnly: true
title: "From a minimum cut to a uniform Euclidean response table"
description: "A minimum cut gives a support estimate for a positive scalar family and helps size a uniform approximation table."
category: "NUMERICAL INTEGRATION"
tags: ["Minimum cuts", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/euclidean-response.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 2 pages in the PDF

**Abstract.** The cost of storing a response curve can be estimated before choosing its integral evaluator. For a positive scalar family, a minimum cut bounds the support of a one-dimensional measure. In a precise information model that support controls the number of readings. An eight-loop example then reverses the order suggested by the reading counts when measured in seconds.

## Scaling and positivity

Let $\Lambda$ be the upper momentum square. Set $t=p^2/\Lambda$, $M_e=m_e^2/\Lambda$, $\kappa=\sum_e\nu_e-2L$ and $F(t)=\Lambda^\kappa I(\Lambda t)$. Use the complete uncut scalar integral with normalized four-dimensional loop measure, positive masses and powers, and strict convergence for every nonempty edge subset. Take $0\le t\le1$ and $M_e\ge1$.

At fixed Schwinger shape let $A=\sum_e M_ex_e$ and let $R$ be effective resistance between the terminals with edge resistances $x_e$. Sending equal currents over $k$ edge-disjoint paths costs at most $\sum_e x_e/k^2$, where $k$ is the edge connectivity. The minimum-energy characterization gives $R/A\le k^{-2}$. After scale integration, push the positive shape measure to $z=R/A$ to obtain

$$
F(t)=\int_0^{1/k^2}(1+tz)^{-\kappa}\,d\mu(z).
$$

For known masses the sharper cut uses capacities $\sqrt{M_e}$. A unit flow obtained by rescaling a maximum flow bounds the support by the inverse squared cut capacity. Shrinking resistances on each side and making the cut resistances proportional to reciprocal capacities approaches equality.

## What does one reading buy?

At $\kappa=1$ consider every nonzero finite positive measure with the prescribed support. An algorithm may read $n$ real linear functionals before learning the query point and then decode nonlinearly. Write $s=(\sqrt{k^2+1}+k)^{-1}$. The manuscript expresses the worst optimal pointwise relative error as the square of the least uniform magnitude on $[-s,s]$ of

$$
B(u)=\prod_{i=1}^n\frac{u-a_i}{1-a_i u},
\qquad |a_i|\le s.
$$

The fractional-linear change of variables produces a Cauchy kernel. Interpolation at the zeros gives relative residual $B(u)B(v)$. For the converse, alternating extrema furnish positive weights. A null vector of the readings along that branch perturbs the weights in two opposite directions while preserving the answers. Positivity of the ordered minors supplies the lower bound. The proof is over the entire measure class. An individual physical graph may obey extra identities.

## Which accuracy is being requested?

For a positive interval $[L,U]$ with $(U-L)/L\le2^{-b}$, the balanced relative-error estimate has error at most $1/(2^{b+1}+1)$. This follows by equalizing the two endpoint relative errors using $2LU/(L+U)$. Confusing a bound relative to the lower endpoint with an absolute radius changes the integer budget near a decision threshold.

The source compares two placements on the same eight-loop graph with 17 edges and the same ordered masses. Terminals 0 and 1 give cut eight and four readings. Terminals 0 and 3 give cut two and six readings. At the 32-bit target the radial tables take 1.688 and 0.805 seconds respectively. A shared Mellin construction takes 3.486 and 4.138 seconds. The smaller output therefore incurs the larger radial construction time.

## Choosing a representation

The archived repeated construction gives speed ratios 2.054 and 5.258. The original reports that four rebuilt tables agree byte for byte. A grid of 1,001 rational points checks consistency, while the continuous certificate depends on the separately supplied interpolation and evaluation bounds. The test assumes real Euclidean input. It does not cover continuation through a threshold, a renormalized divergent parent, tensor numerators or higher Laurent coefficients.

For review, inspect the information class before using any minimum count, then check whether the actual implementation pays for independent readings or shares a root computation. The two costs have different units and answer different design questions.
