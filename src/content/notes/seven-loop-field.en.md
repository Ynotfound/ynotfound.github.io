---
translationKey: seven-loop-field
lang: en
englishOnly: true
title: "Reconstructing seven-loop field data from an empty integral table"
description: "An empty-table reconstruction reduces 472 requests to 23 coordinates. The finite-part prescription and inherited identities remain under review."
category: "SCALAR FIELD THEORY"
tags: ["Field renormalization", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/seven-loop-field.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 3 pages in the PDF

**Abstract.** The reconstruction reduces 472 scalar requests to an affine problem with 23 residual coordinates. This article follows the direct route through its 25 constraints. The saved certificate permits a small, exact test of the linear algebra without launching a graph-generation job or assuming numerical independence of multiple zeta values.

## What is being reconstructed?

The massless model has $N$ real components, cubic anisotropy and a Euclidean two-point scale $p^2>0$. In the source convention $D=4-2e$, $\tau=4-D=2e$. Apart from the common normalization the interaction is $g(\phi_i\phi_i)^2+h\sum_i\phi_i^4$. The vertex uses the symmetrized three-pairing tensor divided by three and the tensor supported where all four indices agree. The subtraction prescription is the modified minimal scheme used throughout this calculation.

The requested outputs include the seven-loop two-point local term, six-loop four-point terms, the six-loop finite two-point value and a seven-loop scale difference. A scale difference annihilates a momentum-independent constant. Recovering that constant is a different problem and is outside the layer described here. The source also discusses the field anomalous dimension, mass channels and two fixed-point branches. Those require a separate physical assembly beyond the scalar system.

## From injections to slopes

For the completed graph write $A_m=e^mJ_m$. After removing the logarithmic polar faces at layer $k$, the regular remainder is represented by a slope polynomial of degree at most $k-m$. Different injections through one integral center share its polynomial. Interpolation with graph symmetries and star-triangle specializations leaves the residual problem at layer five. The 23 coordinates belong to this interpolation choice. They are not a claimed universal lower bound.

The direct route supplies seven alternate star rows. Integration by parts and a tensor contraction increase the rank to nine. Five responses of the four-spoke wheel reach rank thirteen. Three split-slope equations from joining complete graphs reach fifteen. Two zigzag responses raise that to seventeen. Six central periods close the remaining six directions. The rows include dependent constraints, useful for testing normalization.

## Which inputs are analytic?

The source uses local forest relations, Gamma identities, finite sums in a formal period ring and specific angular reductions. In particular the Brown–Schnetz zigzag formula supplies $P(Z_6)=168\zeta(9)$ (arXiv:1208.1890). “Empty table” means that precomputed scalar master or RG coefficient tables are excluded from this route. It retains analytic input. The two-loop notation and external scales must follow the same convention throughout.

The six-loop angular argument includes a finite-part prescription for an endpoint arc. Dropping that arc can change the constant without changing the naive bulk integrand. Review of the regulator limit and the two-axis finite part deserves priority over another numerical comparison of the already assembled coefficients.

## Checking a row independently

In the saved representation, let $r_i$ be the regular contribution, $b_i$ the target and $x_j$ the solved coordinates. The check constructs

$$
r_i+\sum_{j=1}^{23} A_{ij} x_j-b_i
$$

as a dictionary keyed by the formal exponent tuple. It adds coefficients as exact fractions. Every coefficient must vanish. A second pass through the same rows reduces the rational matrix by ascending pivot column and checks the rank and independence flag after each row. The recovered terminal rank is 23 and all 25 residuals vanish. No comparison of decimal approximations is needed.

~~~text
row   constraint     rank   nonzero entries
  1   star            1      1
  2   star            2      1
  3   star            3      1
  4   star            4      2
  5   star            5      4
  6   star            6      1
  7   star            7      2
  8   ibp             8      2
  9   tensor          9      1
 10   spokes         10      6
 11   spokes         11      6
 12   spokes         11      5
 13   mixed          12      4
 14   rim2           13      3
 15   split-slope    14      3
 16   split-slope    15      3
 17   split-slope    15      3
 18   zigzag-e       16      3
 19   zigzag-log     17      2
 20   period         18      1
 21   period         19      1
 22   period         20      1
 23   period         21      1
 24   period         22      1
 25   period         23      1
~~~

## What remains open

The two routes agree exactly on the stored coordinate array and on the result digest. A matching digest is evidence of the recorded comparison, not independent regeneration of all 472 requests. To repeat the full direct calculation the source describes an isolated replay using only source code, then comparison after the subprocess completes. The present audit does not run it.

This is a live research archive. Freeze the graph input, the definition of the regular term and the assembly version before claiming an independent reconstruction. Review the fifth-layer interpolation and angular identities separately. In particular this report supplies no eight-loop field result or seventh-loop absolute MS constant.
