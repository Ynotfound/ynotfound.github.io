---
translationKey: forest-boundaries
lang: en
englishOnly: true
title: Cuts, contraction and the geometry of subtraction
description: A common reading path through residues, subgraph contraction, forest subtraction and a worked two-loop lift.
category: MATHEMATICAL PHYSICS
tags: [Feynman periods, Forest formula, Renormalization]
date: 2026-12-29
order: 13
draft: false
---

**Abstract.** The residue of an integrand becomes a cut period only after the chain is specified. We follow this distinction through subgraph contraction and forest subtraction. A two-loop calculation, a multiple-residue complex and the boundary proof for zero-momentum subtraction accompany the general construction.

[Read the full article · 45 pages](/papers/forest-boundaries.pdf) · [Research collection](/en/research/feynman-periods/)

## What is contracted?

In the complementary-tree convention the first graph polynomial is

$$
U_G=\sum_{T\text{ spanning tree}}\prod_{e\notin T}\alpha_e .
$$

Scale the parameters of a connected subgraph $\gamma$ by $\lambda$. A spanning tree can contain at most $|V_\gamma|-1$ edges of that subgraph. The lowest power of $\lambda$ therefore counts its loops. At that power a tree inside $\gamma$ and a tree of $G/\gamma$ give the two factors $U_\gamma U_{G/\gamma}$.

This leading term explains the occurrence of contraction on the boundary. It does not yet justify a subtraction formula under an integral. The two-loop example in S7 follows the terms through the corners of the parameter domain. Appendix B supplies the convergence argument for the stated positive-mass zero-momentum setting.

The residue complex in S5 addresses a separate question. One must still identify the integration chain that pairs with the residue to interpret a geometric operation as a physical cut.

## Where to find the argument

Start with the two-loop worked example in S7. Return to Sections 8 and 9 for its contraction and subtraction maps. Section 10 and Appendix B give the positive-mass zero-momentum argument and its convergence requirements.

- [p. 2 · Cuts, the residue filtration, and maximal cuts](/papers/forest-boundaries.pdf#page=2)
- [p. 7 · Subgraph Contraction and Forest Boundaries](/papers/forest-boundaries.pdf#page=7)
- [p. 14 · Primitive Subtraction and Common Forest Lifts](/papers/forest-boundaries.pdf#page=14)
- [p. 21 · Zero-Momentum Forests and Geometric Endpoint Descent](/papers/forest-boundaries.pdf#page=21)
- [p. 30 · Boundary and convergence proofs for zero-momentum forests](/papers/forest-boundaries.pdf#page=30)
- [p. 35 · The multiple-residue complex](/papers/forest-boundaries.pdf#page=35)
- [p. 36 · Scale comparison and finite subtraction](/papers/forest-boundaries.pdf#page=36)
- [p. 37 · A two-loop example of the common forest lift](/papers/forest-boundaries.pdf#page=37)
- [p. 41 · Scales and finite schemes](/papers/forest-boundaries.pdf#page=41)
- [p. 43 · References](/papers/forest-boundaries.pdf#page=43)

## Edition and evidence

**Thematic edition 1.0 · 29 December 2026.** Main 7–10, Appendix B and Supplement S5–S8 of [Visible Structures and Renormalization of Feynman Periods](/en/publications/visible-structures-renormalization/), 13 October 2026. This edition retains the working paper's arguments, assumptions and numbering. The section and equation references were checked against both English source documents. This editorial check does not independently establish the research claims.

[Source files at the archived revision](https://github.com/Ynotfound/YuPhysics/tree/8513d3ff28edb2d3efd8ad5d8dc69a5c5426847f/feynman-periods/english)

**Related editions**

[The four-edge banana beyond its pure period](/en/notes/banana-geometry/) · [Massive momentum subtraction and a physical benchmark](/en/notes/massive-mom/)
