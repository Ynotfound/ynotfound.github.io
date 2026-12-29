---
translationKey: eight-loop-projection
lang: en
englishOnly: true
title: "Seven missing expansion slots in the eight-loop N⁵ projection"
description: "Seven missing slots lead to a candidate eight-loop coefficient. The projection weights are inherited inputs."
category: "SCALAR FIELD THEORY"
tags: ["Eight loops", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/eight-loop-projection.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 4 pages in the PDF

**Abstract.** Seven graph calculations complete a fixed projection with 80 expansion slots. They produce a 27-term candidate for one coefficient. This report tracks each route, the change of variables that initially failed, and an independent numerical test of the resulting expression. The MS forest weights still require a separate reconstruction.

## What an expansion slot measures

Take the interaction $16\pi^2g(\phi^2)^2/4!$, $\beta=\mu\,dg/d\mu$ and one-loop coefficient $(N+8)/3$. Set $D=4-\epsilon=4-2u$. Use unit squared separation with measure $d^Dx/\pi^{D/2}$ at each integration. The target is $[g^9N^5]\beta(g)$. For a raw integral $P_n$ the intermediate normalization is

$$
F_n=(u\Gamma(2-u))^{n-2}P_n.
$$

Each row asks for $[u^7]\widehat J$ after its own normalization. The prefactor starts at $u^{n-2}$, explaining the required raw order $9-n$ when converting the Laurent series. Lower powers, including poles, must be retained because the gamma factor also contributes. The input weights and constant term are inherited. A slot can therefore be satisfied while the underlying projection remains open to challenge.

## The three graph reductions

The December 26 report starts with 73 filled slots. The Rust worker computed the missing rows with whole-graph lookup disabled. Three frozen executables correspond to successive stages. Python assembled the requests and checked the arithmetic. The following are the actual single-job timings and peak resident sizes from the handoff. The Laurent ranges refer to the raw results.

~~~text
row  net weight       powers   terms  seconds     KiB
  2  −256/6561        −2…1       50    16.84    61768
 13  −16/6561         −2…1       50    16.59    61880
 23  −16/729          −3…0       50    33.95    61864
 27  −8/729           −7…0      108    83.39    27132
  5  −256/6561        0…1        16    19.68   700760
 16  −16/6561         0…1        16    20.43   700992
 31  −32/729          −1…0       16    21.17   700948
~~~

Rows 2, 13 and 23 use inclusion and exclusion at two poles, star reduction and a slope tensor on a seven-loop complement. The order of the reductions was checked with the actual propagator powers. Ten integration-by-parts inputs and two held-out checks constrain the response. The remaining component was compared with a Green integral before its weight was applied.

Row 27 has four nested poles. Two directions through the resulting six-point ladder yield identical Laurent vectors. Two maximal forests give $64/315$ for the coefficient of $\epsilon^{-7}$. This is a leading-order check, independent of the finite-part comparison.

Rows 5, 16 and 31 use planar duality to separate a star and two ladders. Row 31 first requires a double-line residue. The second coordinate system exposed a missing $-2\log Y$ from the measure transformation. Eight coordinates detect the change. The early comparison cannot be repaired by taking absolute values. The corrected differential systems have recorded ranks 8 and 64 and zero exact residuals. The pre-correction branch is excluded.

Summing the seven durations gives 212.05 s. The largest recorded process used 700,992 KiB. These times exclude compilation and earlier reductions. They are evidence for these requests on one installation, with no baseline for a comparative speed claim.

## Two routes through the projection

Let $B_{77}$ be the accumulated value before the grid rows and $c_i$ the weighted contribution after normalization. The ledger compares

$$
B_{77}+c_5+c_{16}+c_{31}=A+\frac{2}{15309}X.
$$

Here $A$ is the affine constant of the earlier reduction and $X$ its ten-coordinate grid projection. The right side is a check on the left. Summing both would double the result. The archive records byte agreement of the filled ledger with the closed expression. An upstream review should derive the weights from the original graphs and forest subtractions before using this agreement as evidence for the beta function.

## The frozen candidate

For each line multiply the rational coefficient by the listed product and sum the lines. The unit has weight zero. Use the strictly decreasing convention $\zeta(a,b)=\sum_{i>j\ge1}i^{-a}j^{-b}$, with the same convention at depth three. The weight column checks the sum of all arguments.

~~~text
weight   coefficient          product
    0    6693263/22044960     1
    3    7549627/14696640     zeta(3)
    4      897133/4898880     zeta(4)
    5    -46841057/11022480     zeta(5)
    6       146599/918540     zeta(3) zeta(3)
    6        221395/52488     zeta(6)
    7      -121883/612360     zeta(3) zeta(4)
    7    -5204135/2939328     zeta(7)
    8        -17560/15309     zeta(3) zeta(5)
    8        -10777/17010     zeta(5,3)
    8    67529473/7348320     zeta(8)
    9         -1403/19683     zeta(3) zeta(3) zeta(3)
    9         -8690/45927     zeta(3) zeta(6)
    9        -48311/30618     zeta(5) zeta(4)
    9    -17576987/826686     zeta(9)
   10      4760611/321489     zeta(10)
   10           1304/5103     zeta(3) zeta(3) zeta(4)
   10        232048/45927     zeta(3) zeta(7)
   10      -583060/321489     zeta(5) zeta(5)
   10       -18824/107163     zeta(7,3)
   11     -1188419/367416     zeta(11)
   11         -2788/45927     zeta(3) zeta(3) zeta(5)
   11        -2468/229635     zeta(3) zeta(5,3)
   11        -37606/25515     zeta(3) zeta(8)
   11          4468/45927     zeta(3,5,3)
   11         22100/45927     zeta(5) zeta(6)
   11          -3586/5103     zeta(7) zeta(4)
~~~

## A second evaluation with a loose rigorous tail

For a word $(a,w)$ write $H_M(a,w)$ for its sum with outer index at most $M$. Starting with the empty word equal to one, update longer words first at each step. This preserves the strict inequality since the inner sum still ends at $M-1$.

$$
H_M(a,w)=H_{M-1}(a,w)+M^{-a}H_{M-1}(w).
$$

Every argument here is at least three. Discarding the ordering in the suffix bounds its sum by $2^{|w|}$. Integrating the remaining decreasing power gives an absolute truncation error at most $2^{|w|}M^{1-a}/(a-1)$. In a negative term use the upper endpoints of its positive factors for the lower bound. The companion arithmetic check uses directed 32-digit decimal operations and checks all 27 distinct products. At $M=32768$ the enclosure rounded outward is

$$
[-2.437277974080,\ -2.437277969150].
$$

It contains the much tighter reported interval $[-2.437277970977858,-2.437277970977855]$. This independently checks the scale and sign of the stored expression. It does not certify the last digits or integrate the graphs. Review priorities are the forest weights, the grid measure, and independence of the conversion tables used on the two sides.
