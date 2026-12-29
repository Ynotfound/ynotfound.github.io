---
translationKey: energy-characters
lang: en
englishOnly: true
title: Energy characters and the geometry of graph families
description: A deletion test for generic energy support and the additional checks needed after specialization.
category: MATHEMATICAL PHYSICS
tags: [Feynman periods, Graph theory, Energy characters]
date: 2026-12-29
order: 11
draft: false
---

**Abstract.** For independent energy variables the support of a sign character can be tested on a deletion graph. We follow the pole argument through dual-critical orderings, parallel edges and a finite recurrence. The companion analysis of series graphs shows where a combinatorial test ends and comparison with a physical sum begins.

[Read the full article · 30 pages](/papers/energy-characters.pdf) · [Research collection](/en/research/feynman-periods/)

## A test on the complement

For an edge set $S$, let $R_\epsilon$ flip the signs of independent root variables according to a vector of signs. The projector onto the corresponding character is

$$
e_S=2^{-|E|}\sum_{\epsilon}
\left(\prod_{e\in S}\epsilon_e\right)R_\epsilon .
$$

The paper tests whether the projected energy function is identically zero by examining the graph left after deleting $S$. A good ordering starts with one vertex. Each later vertex must have an odd number of incident edges to earlier vertices, counted with multiplicity. A remaining self-loop fails the test.

For a triangle, the last vertex sees two earlier edges in every ordering. Delete one edge and the remaining path admits a good ordering starting at an endpoint. This example distinguishes two generic character sectors without evaluating an integral. Identifying masses or fixing energies can still cancel a sector. The accompanying series-graph analysis addresses the extra comparison with physical sums.

## Where to find the argument

Use the deletion criterion before compressing parallel edges. Then compare its generic assumptions with the specializations and numerator tests in S1. The latter are essential when several terms represent the same physical contribution.

- [p. 2 · Energy characters and covering geometry](/papers/energy-characters.pdf#page=2)
- [p. 11 · Series graphs, physical sums, and finite skeletons](/papers/energy-characters.pdf#page=11)
- [p. 28 · References](/papers/energy-characters.pdf#page=28)

## Edition and evidence

**Thematic edition 1.0 · 29 December 2026.** Main 3 and Supplement S1 of [Visible Structures and Renormalization of Feynman Periods](/en/publications/visible-structures-renormalization/), 13 October 2026. This edition retains the working paper's arguments, assumptions and numbering. The section and equation references were checked against both English source documents. This editorial check does not independently establish the research claims.

[Source files at the archived revision](https://github.com/Ynotfound/YuPhysics/tree/8513d3ff28edb2d3efd8ad5d8dc69a5c5426847f/feynman-periods/english)

**Related editions**

[Which parts of a Feynman period are visible?](/en/notes/period-visibility/) · [The four-edge banana beyond its pure period](/en/notes/banana-geometry/)
