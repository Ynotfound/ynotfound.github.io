---
translationKey: compression-planner
lang: en
englishOnly: true
title: "What a compression planner has computed before integration"
description: "A comparison of exact table size, approximate rank and required measurements explains the limits of predicting runtime from a plan."
category: "TENSOR GEOMETRY"
tags: ["Rank estimates", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/compression-planner.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 2 pages in the PDF

**Abstract.** The compression report distinguishes exact table size, approximate rank, required independent readings and wall time. The distinction is visible in two complete graphs. One is numerically reduced by deleting sufficiently light, high-power edges. The other has a very large planned response table, with no reported evaluation of its selected high orders.

## A deletion rule that preserves normalization

Choose a connected spanning subgraph $H$ and obtain $G$ by adding edges $S$ without new vertices. Assume positive powers and masses and convergence of $H$ at zero flow. Set $q=D/2$. An added edge $f$ of mass $\mu_f$ and power $\eta_f>q$ contributes a reference factor

$$
Z_f=\frac{\Gamma(\eta_f-q)}{\Gamma(\eta_f)}\mu_f^{D-2\eta_f}.
$$

Define $J_G=I_G/\prod_f Z_f$. Choose in $H$ a simple path connecting each added pair. Let $a_f$ be the ceiling of the sum of path powers and $m_f^*$ its smallest mass. For $\eta_f\ge q+a_f+1$ the EP1 estimate uses

$$
B=\sum_f 2a_f\max(1,q)\mu_f/m_f^*,
\qquad e^{-B}\le J_G/I_H\le e^B .
$$

The report derives this by routing the extra loop momenta along the selected paths and bounding the normalized propagator change. A small mass on the added edge is useful only in relation to the path masses and powers. If $B<1$, a rational enclosure is $[1-B,1+B/(1-B)]$. The extracted factors must be put back when reporting $I_G$.

## Two complete graphs with different deliverables

In the one-dimensional $K_{38}$ example, 703 edges on 38 vertices give 666 loops. The source removes 631 extra edges of mass $2^{-60}$ and power four. The remaining graph has 72 edges and 35 loops. Its normalized value connects directly to the charge benchmark. The report gives 644.579060833725 with total radius below $6.04\times10^{-11}$ in about 0.18 seconds. There is no direct full-density timing to form a speed ratio.

For the four-dimensional 15-loop complete graph the recorded exact cut rank is 100020001. Through order 40000 the 32-bit plan selects 3530 orders. It also records $T=36$, $\kappa=21/2$, $\ell=0$. The selected integrals remain unevaluated. A large reduction in the planned table size has no direct conversion into elapsed seconds.

## Why the rank convention matters

With integer labels $s_i$ from zero to $N$, a matrix $A$ routes station labels to orthogonal injection directions. In the specified joint observation model the source identifies exact rank across side $I$ with the number of distinct partial sums $A_Is_I$. The invertible Gram comparison is a key hypothesis. At finite relative precision, positive Gamma mixing gives a different scale under the stated sufficient power conditions. Removing the total-order factor changes the tensor and can change its approximate rank.

The later claims involving simultaneous local comparisons depend on the specified external arithmetic manuscripts. The conditional discussion of algebraic independence requires additional geometric comparison. Neither claim follows from the rank or the charge benchmark. Keep them out of an unconditional summary.

## Delivery and checks

The 29 December package contains 94 files. All member digests were computed without extraction. Ninety-three matched the local files, including the stage report. The bundled README is a short distribution guide distinct from the full archive README. The full verification driver lists 18 programs. This edition verifies the package inventory and recorded examples only. Repeating the suite, validating the pathwise bound and reviewing the external inputs remain separate tasks.
