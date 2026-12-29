---
translationKey: reflected-graphs
lang: en
englishOnly: true
title: "What a reflected graph can transmit across a cut"
description: "Reflected wheel examples separate the cost of a single contraction from the rank of a table of possible attachments."
category: "GRAPH INTEGRALS"
tags: ["Reflection", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/reflected-graphs.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 2 pages in the PDF

**Abstract.** Computing a single decorated graph and precomputing every possible left-right combination impose different demands. The reflected examples isolate the second task as a matrix-rank problem. They also show why a minimum cut alone cannot identify the transmitted function.

## A curvature test on three eight-loop graphs

Take a four-spoke wheel rooted at 0 with real external points 1 and 2. Choose one edge from each of the pairs $(03,23)$ and $(04,14)$. Replace each selected edge $ij$ by $iu,iv,ju,jv,uv$ with its own distinct vertices. All lines have unit mass and power. Classify by the number $i$ of selected spokes. Reflection identifies the two mixed choices. The maximum degrees are four, five and six.

The common period is $20\zeta(5)(6\zeta(3))^2$. Use the unnormalized local MS finite terms $F_i(t)$ with $D=4-2\epsilon$. The archived midpoint calculation gives

$$
J=F_2-2F_1+F_0,\qquad
J(t)\ge J(0)/(1+t)>2^{-53}/(1+t).
$$

It also reports $J'<0$ and $J(\infty)=0$. Thus the mixed wiring lies strictly below the average at every finite Euclidean point. The rectangle comparison gives a positive margin. The reflected square representation sharpens its momentum dependence.

## A matrix of whole responses

Now join two reflected halves sharing a single root, with matched non-root vertices joined pairwise by positive lines. Keep the specified matching pair as external points. Require the central graph and each reclosed replacement to be primitive logarithmic. For $m$ allowed half-configurations define $B_{ij}=F_{ij}/P_{ij}$. Each left configuration determines a product law $\tau_i$ of effective squared masses on labelled replacement positions.

Let $r$ be the dimension of their linear span and $\mathcal N$ the kernel of the map $c\mapsto\sum_i c_i\tau_i$. T1690 assigns rank $r$ and kernel $\mathcal N$ both to $B(s)-B(t)$ for $0\le s<t$ and to $-B'(t)$. If the added loop counts agree, the centered matrix $\Pi B(t)\Pi$ has rank $r-1$. Here $\Pi$ subtracts the coordinate mean.

The proof first forms a momentum difference or a zero-sum combination, retaining the subtraction terms. Only then does the four-dimensional integral split into a square. The reverse direction uses independent momentum injection, an open set of squared edge lengths and uniqueness of two Laplace transforms. Positivity alone would give a weaker conclusion.

## Two diagnostics for rank

In the five-row twelve-loop example every endpoint vector equals $(1,2,2)$. The momentum-difference kernel is nevertheless only the span of $(0,-1,0,0,1)$. The expected rank is four. A test that merges all equal endpoint vectors loses three dimensions. Swapping ports and changing internal masses can have different effects on the full laws.

For even $n\ge4$, take two length-$n$ rings joined by matching lines and connect alternating positions to the common root. The source gives two allowed openings at each of $3n/2$ positions per side. Their cut masses distinguish the bit strings. The resulting $14n$-loop family has exact difference rank $2^{3n/2}$. At $n=4$ this means 64 independent directions. A column sweep on one specified graph needs a bag of only seven central vertices plus the local leaf construction.

## Scope of the separation

The exponential comparison concerns one bilinear representation serving all pairs. It is compatible with efficient evaluation of an individual instance. The equal-loop requirement must be checked before using centering. The audit should recover the null vector from the actual five input rows and examine the independence hypothesis in the reflected square argument. Endpoint coincidences by themselves license no exact merge.
