---
translationKey: feynman-periods
lang: en
title: Geometric structures of Feynman integrals and periods
description: Classifying Feynman periods from graph topology, Symanzik polynomials and algebraic geometry, with an emphasis on their relation to renormalization.
category: MATHEMATICAL PHYSICS
status: active
tags: [Feynman periods, Graph geometry, Picard-Fuchs, Renormalization]
date: 2026-11-12
updated: 2026-12-29
featured: true
draft: false
---

## Physical periods of Feynman graphs

**Unreviewed Working Draft — not peer-reviewed; results may change**

[Expanded edition · 89 pages](/en/notes/physical-periods-expanded/) · [Download PDF](/papers/physical-periods-expanded.pdf)

[From a marked heavy box to the diphoton amplitude · 37 pages](/en/notes/marked-box/) · [Download PDF](/papers/marked-box.pdf)

The expanded edition integrates the helicity and angular-weight chapters below into a single argument, with additional derivations and checks.

### Original eleven articles

[Read the collected edition · 63 pages](/papers/physical-periods.pdf)

These eleven articles follow a single question. When a period occurs in the geometry of a diagram, what evidence shows that a measurement needs it? Start with the two bounds on the physical kernel. The five-line construction supplies an upper bound, while the helicity and off-shell examples test what survives in a measured sum. The final articles follow the function through phase space and beam averaging. This is a selection from a longer manuscript.

1. [Which periods survive a physical measurement?](/en/notes/physical-kernel/) · [PDF, 6 pages](/papers/physical-kernel.pdf)
2. [A five-line integral on its causal sheet](/en/notes/five-lines/) · [PDF, 6 pages](/papers/five-lines.pdf)
3. [From integral coefficients to diphoton amplitudes](/en/notes/amplitudes/) · [PDF, 6 pages](/papers/amplitudes.pdf)
4. [Why eight diphoton helicities give five directions, then two](/en/notes/diphoton-rank/) · [PDF, 6 pages](/papers/diphoton-rank.pdf)
5. [Which angular weights leave only endpoints?](/en/notes/angular-weights/) · [PDF, 5 pages](/papers/angular-weights.pdf)
6. [One virtual photon and the full normal cut](/en/notes/off-shell/) · [PDF, 6 pages](/papers/off-shell.pdf)
7. [Six elliptic integrals and one logarithm](/en/notes/five-classes/) · [PDF, 6 pages](/papers/five-classes.pdf)
8. [Rational Taylor coefficients at zero momentum](/en/notes/low-energy/) · [PDF, 5 pages](/papers/low-energy.pdf)
9. [From a measured three-body cut to the uncut sunrise](/en/notes/sunrise/) · [PDF, 6 pages](/papers/sunrise.pdf)
10. [Recovering a hard process from Compton spectra](/en/notes/beam-recovery/) · [PDF, 5 pages](/papers/beam-recovery.pdf)
11. [A finite conversion distance changes the function class](/en/notes/finite-distance/) · [PDF, 5 pages](/papers/finite-distance.pdf)

[Example checks](/checks/physical-periods.py) · [Helicity matrix calculation](/checks/diphoton-rank.py)

## Objective

Build testable connections from Feynman-graph topology to parametric geometry and ultimately to physical observables. The goal is not merely to find closed forms for individual integrals, but to identify structures shared by graph families under geometric classification, function-space selection and physical operations.

## Central questions

- How can Symanzik polynomials, elimination structures and Picard–Fuchs equations reveal the period class?
- Are there operational graph-theoretic criteria separating MZV, elliptic, K3-type and higher-dimensional structures?
- Can parameter differentiation, cuts, UV contractions, forest subtraction and physical projection be organized into a unified calculus?
- Can geometric data make falsifiable predictions about thresholds, integral bases, RG coefficients or analytic function spaces?

## Methods and evidence standards

The main physical setting is four dimensions and the $D=4-\epsilon$ expansion, while retaining structures that may extend to general dimension. Every result should record its definitions, assumptions, derivation, independent checks and unresolved gaps. Numerical evidence is useful for discovery and testing, but it is not a substitute for a general proof.

## Which edition should I read?

**13 October 2026 · Working manuscript.** The [English main text and supplement](/en/publications/visible-structures-renormalization/) form one working paper. A [Chinese comparison edition](/publications/visible-structures-renormalization/) is also available. One question to follow through the paper is how to tell whether a particular integration contour produces a nonzero jump at a threshold.

**14 October · Research collection.** The [13-page classification table](https://github.com/Ynotfound/YuPhysics/blob/8513d3ff28edb2d3efd8ad5d8dc69a5c5426847f/feynman-periods/research/manuscripts/GRAPH_FAMILY_CLASSIFICATION.pdf) lists assumptions, evidence and gaps for individual examples. To trace an argument, follow one example into the [191-page structural manuscript](https://github.com/Ynotfound/YuPhysics/blob/8513d3ff28edb2d3efd8ad5d8dc69a5c5426847f/feynman-periods/research/manuscripts/UNIFIED_STRUCTURE_THEOREM.pdf). For connections across topics, see the [329-page unified volume](https://github.com/Ynotfound/YuPhysics/blob/8513d3ff28edb2d3efd8ad5d8dc69a5c5426847f/feynman-periods/research/manuscripts/feynman_periods_research_unified.pdf). The documents overlap. The previous day’s English manuscript includes only some of the later material.

## A worked example

For the two-dimensional banana graph with positive masses, the positive parameter contour passes through a nondegenerate minimum. Two lines give two roots. With three lines, the quadratic approximation to a nearby level set is an ellipse. This local picture determines the leading cut density at the normal threshold. Which other branches appear under continuation along larger paths?

[Follow the derivation and check the determinant](/en/notes/banana-threshold/) · [Edition history](https://github.com/Ynotfound/YuPhysics/blob/8513d3ff28edb2d3efd8ad5d8dc69a5c5426847f/feynman-periods/research/README.md)

## Thematic editions of the working paper

The five English editions pair each argument with its supporting material. Section numbers refer to the October manuscript. These are reading editions of one working paper.

- [Which parts of a Feynman period are visible?](/en/notes/period-visibility/) · [PDF, 45 pages](/papers/period-visibility.pdf)

- [Energy characters and the geometry of graph families](/en/notes/energy-characters/) · [PDF, 30 pages](/papers/energy-characters.pdf)

- [The four-edge banana beyond its pure period](/en/notes/banana-geometry/) · [PDF, 37 pages](/papers/banana-geometry.pdf)

- [Cuts, contraction and the geometry of subtraction](/en/notes/forest-boundaries/) · [PDF, 45 pages](/papers/forest-boundaries.pdf)

- [Massive momentum subtraction and a physical benchmark](/en/notes/massive-mom/) · [PDF, 35 pages](/papers/massive-mom.pdf)
