---
translationKey: completion-openings
lang: en
englishOnly: true
title: "Averaging field counterterms over the edges of a completion"
description: "Edge averages relate two-point counterterms to completed graphs. The higher-loop comparison uses external scalar data."
category: "SCALAR FIELD THEORY"
tags: ["Graph completion", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/completion-openings.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 2 pages in the PDF

**Abstract.** Deleting different edges of a completed graph gives a family of two-point graphs. The field calculation eventually sums their counterterms with weights. The opening manuscript constructs a common integrand for the average before evaluating any special constants. Its orbit tests use additional scalar information and must be read separately from the construction.

## The domain of the opening operation

Let $B$ be a simple four-regular graph on $n\ge5$ vertices. Require every subset of size two through $n-2$ to have at least six edges to its complement. This is a completed primitive condition, with background in O. Schnetz, arXiv:0801.2856. Removing an edge $ij$ produces a connected graph with $2n-1$ edges and $n$ vertices, hence $n$ loops. The two distinguished vertices are its external points. No cut propagator replaces the removed edge.

Use massless unit powers at $D=4-2e$ and $p^2=\mu^2=1$. The normalized loop measure contains $e^{\gamma_E e}/\pi^{D/2}$. Denote the pole counterterm before vertex signs and symmetry weights by $X=-KR'$.

## What the common graph supplies

Remove a vertex $f$ of the completion to obtain $H$. Give each remaining edge a positive conductance $a_e$. In this convention $T$ is the sum of products **inside** spanning trees. For every pair $u,v$ the resistance $R_{uv}$ is the sum of conductance products inside separating spanning two-forests divided by $T$. The formula includes pairs without an edge. For an endpoint at $f$ set the formal resistance to one.

Write $\langle h\rangle$ for integration of $h/T^2$ on the unit simplex of conductances and $P_B=\langle1\rangle$. Set $A=\log T+\sum_{uv\in E(H)}\log R_{uv}$ and $S_u=\sum_{v\ne u}\log R_{uv}$. The two coefficients in the source are

$$
[e^{-2}]X_{ij}=-P_B/(2n),
$$

$$
[e^{-1}]X_{ij}=
\frac{\langle(n-2)/4+A-S_i-S_j+(n-2)\log R_{ij}\rangle}{n(n-2)}.
$$

The constant includes the finite sunset contribution of the subtraction forest. Forgetting it would leave a consistent difference between openings and an incorrect absolute coefficient.

## Why a uniform average is simpler

Each vertex belongs to four of the $2n$ possible openings. Averaging $S_i+S_j$ therefore produces $4/n$ times the sum over unordered finite vertex pairs. The last resistance term contributes $(n-2)/(2n)$ times the edge sum. Adding the edge sum already in $A$ gives its final coefficient $(3n-2)/(2n)$. These counts recover the averaged kernel in equation (3) without a separate integral for each orbit. Translating that kernel into the physical weighted sum additionally requires the orbit and tensor normalization in the source.

## What has been compared

The source lists 1, 1, 2 and 5 completed primitive graphs at five through eight loops respectively. Their opening classes number 1, 1, 4 and 16. Four coefficient comparisons per class give 88 comparisons across nine completions. For $K_5$ the period is $6\zeta(3)$ and the reported simple pole is $3\zeta(3)/10+3\zeta(4)/5$. The double pole from the first formula is $-3\zeta(3)/5$.

The eight-loop comparison imports scalar information. It must not be used to imply a new evaluation of every eight-loop graph from the empty-table route. This report records the active version. Check the choice of deleted vertex, the boundary hypotheses and the signs of the primitive subtractions in an independent review.
