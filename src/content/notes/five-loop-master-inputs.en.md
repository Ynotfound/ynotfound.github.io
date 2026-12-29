---
translationKey: five-loop-master-inputs
lang: en
englishOnly: true
title: "Which five-loop master coefficients suffice for a seven-loop reconstruction?"
description: "A comparison of reconstruction methods tracks which coefficients of the published masters enter at each order."
category: "SCALAR FIELD THEORY"
tags: ["Master integrals", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/five-loop-master-inputs.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 2 pages in the PDF

**Abstract.** A route through published five-loop masters provides a useful control for the later empty-table reconstruction. It specifies precisely which coefficients enter, how much rank they add and which downstream calculations they share. This distinction matters when judging the independence of agreement at seven loops.

## The target and the reduction

The starting point is the massless $N$-component scalar model with an isotropic quartic and a cubic-anisotropy coupling. Use a nonzero Euclidean momentum, $D=4-2e$, the source's modified minimal subtraction normalization and labelled tensor structures. The field problem is at seven loops. The vertex and quadratic-source problems are at six. Momentum subtraction at seven loops keeps a scale difference whose constant cancels.

The archive generates 472 scalar coefficient requests by enumerating diagrams, injections and locality constraints. Partial fractions remove logarithmic face contributions at each completed graph. Fixing the integral center allows several requests to share a single interpolation space. Starting with a full collection of constraints is unnecessary if a row basis can be extracted first.

## A rank budget with an external input ledger

After initial interpolation there are 23 remaining coordinates. Further identities determine four directions and two integration-by-parts constraints bring the recorded rank to six. Seventeen selected coefficients from the five-loop massless propagator calculation of Georgoudis et al. (arXiv:2104.08272) then raise it to 23. The original numbering matters. The input list below is read from the stored master-selection certificate.

~~~text
coefficient   master identifiers
0             12, 13, 32, 76, 80, 86, 107, 109, 110, 113, 118, 119, 159, 169, 199
1             31, 121
~~~

Fifteen requests use the coefficient of $e^0$ and two use $e^1$. Treating all seventeen as finite constants would silently lose the two higher-order terms. A multiplier with a simple pole can move those contributions into the final finite part. Any implementation translating a table written in $4-D$ must account for $\tau=2e$ before comparing orders and coefficients.

## What the physical assembly adds

Once the scalar requests are resolved, the source describes local subtraction for 1,064 unweighted graphs and 276 two-point Laurent expansions. The comparison with the scalar-table route encompasses 8,711 pole monomials and 3,838 two-point expansion monomials. These are workload counts at distinct stages. One must not add them up as independent observables or as a number of proofs.

The output carries group and vertex weights. For example, the isotropic tensor averages three Kronecker-delta pairings, whereas the anisotropic tensor selects equal indices. Equality of scalar coordinates is necessary for the intended cross-check but cannot detect a common error in the conversion from contractions to weighted diagrams.

## A controlled comparison

The compact audit reads the rank progression $(4,6,23)$, checks the selected master indices and orders, and compares the complete coordinate array with the direct certificate. All 23 entries and the stored output digests agree. The direct system also passes a separate coefficientwise residual test. The comparison controls the choice of analytic input while retaining common conventions and part of the processing pipeline.

For review, map each master identifier back to its original graph and normalization. Check the two positive-order entries first. Confirm which assembly stages are shared before characterizing the methods as independent. The published master results are imported hypotheses in this route. No claim is made that this edition rederived them.
