---
translationKey: scalar-interface
lang: en
englishOnly: true
title: "What a scalar period loses at a two-terminal interface"
description: "Equal scalar periods can hide distinct spaces of admissible numerators. Two three-loop examples expose the role of moment data."
category: "GRAPH INTEGRALS"
tags: ["Two-terminal graphs", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/scalar-interface.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 3 pages in the PDF

**Abstract.** Two three-loop integrals have the same scalar value and different spaces of integrable numerators. The contrast is already visible from the tight subgraphs. Determining which numerators integrate to zero requires additional moment data. This distinction also identifies the current information that has to cross a two-terminal interface.

## A zero rank with a nontrivial kernel problem

Consider massless unit-power integrals in $D=4-2\epsilon$ at one Euclidean scale $x=P_E^2>0$. Normalize the loop integration by $e^{\gamma_E\epsilon}\mu^{2\epsilon}/\pi^{D/2}$. Take the bare finite coefficient and keep numerator contractions in the full dimension. For a homogeneous term the scale dependence at fixed dimension is a power of $x$ times $(x/\mu^2)^{-L\epsilon}$. On expanding against a Laurent series with finitely many negative powers, each coefficient is a finite sum of powers of $x$ times polynomials in $\log(x/\mu^2)$.

Thus, allowing arbitrary complex constants in ordinary multiple polylogarithms, the entire space maps to that function class. This leaves open the much finer question of vanishing. A true zero requires cancellation of all powers and logarithms. The scale argument also leaves the arithmetic class of the coefficients undetermined.

## Counting admissible scalar products

Let $h(I)$ be the cycle rank on edges $I$. The archived power-counting criterion tests the degree of the complete numerator in the independent large flows on $I$ against $2(|I|-2h(I))$, with a strict inequality. For a nonempty soft set $J$ whose removal leaves source and sink connected, one tests

$$
4[L-h(E\setminus J)]-2|J|+\nu_J>0,
$$

where $\nu_J$ is the order of vanishing when those flows go to zero. The full criterion treats nested regions. A cancellation visible only after specializing the dimension need not pass the formal numerator test.

For a strictly convergent scalar, consider the constant and terms linear in scalar products. There are $L+1$ independent vector arguments after flow conservation, including the external momentum. The symmetric pair count is $(L+1)(L+2)/2$. The report identifies maximal induced sets with $2|U|-3$ edges. Within such a tight component of loop rank $l_i$, all $l_i(l_i+1)/2$ internal quadratic terms are excluded. Mixed terms across components survive. The claimed dimensions in this regime are

$$
\dim V=1+\binom{L+2}{2}-\sum_i\binom{l_i+1}{2},
\qquad \dim K_0=\dim V-2.
$$

The second count uses the two scale powers attained by the unit and its external squared-momentum multiple. A count alone cannot specify the kernel basis.

## The three-loop comparison

Open one edge of $K_{3,3}$ or a vertical edge of a triangular prism. Each resulting graph has eight internal edges and three loops. The reported unit integral is $20\zeta(5)/x^2$ for both. The first count starts at $1+10=11$ and loses no cyclic component. The two intact triangles in the prism each have rank one, removing two directions. Hence the pairs $(\dim V,\dim K_0)$ are $(11,9)$ and $(9,7)$.

Let $A,B$ denote the oriented average flows on the upper and lower triangles. Each contraction with $P$ integrates to zero. The joint moment instead gives

$$
I[P^2/3-A\cdot B]=6\zeta(3)/x.
$$

Replacing each flow by its individual average would lose this contribution. The example separates the count of admissible directions from both the scalar period and the actual linear functionals on them.

## What passes across an interface

For the strictly convergent scalar blocks inserted into the outer loop in the report, $E-2L=1$ and the admissible local polynomial is at most linear in internal loop flow. With opening $f$, record the normalized oriented first moment $\langle q_e\rangle_f=B_{ef}P$ alongside the scalar period. Integration over two disjoint blocks then factors a mixed bilinear term into an oriented outer product. The prism example concerns correlated flows inside a block and therefore does not contradict this factorization.

The manuscript proves further claims about the projection $B/2$ and recovery of the seam from two directed rank conditions. Review those claims against the orientation conventions in the interface and flow proofs. For a divergent scalar the insertion must be tested again. Even a regular block next to $b$ serial simple poles can contribute its order-$b$ coefficient to the finite term. The strict four-dimensional count does not justify discarding those coefficients.
