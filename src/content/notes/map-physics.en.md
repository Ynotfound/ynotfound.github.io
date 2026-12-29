---
translationKey: map-physics
lang: en
englishOnly: true
title: "Map Physics and the problem of reconstructing observable processes"
description: "A finite model of observational equivalence and an open reconstruction programme. The PDF includes the full English review."
category: "MATHEMATICAL PHYSICS"
tags: ["Operational theories", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/map-physics.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 63 pages in the PDF

**Abstract.** A finite laboratory records outcomes of closed experiments. A candidate process theory additionally describes open devices and the ways they can be composed. This introduction follows the August manuscript from one completely specified finite example to the conditions that would be required to infer such a theory from noisy data. The full original review follows this reading guide in the PDF.

## Reading the proposal

The review separates the syntax of a permitted wiring diagram, an assignment of observations to closed diagrams, and a mathematical representation of the devices. Fix a class of contexts $C$ that turn a device of a given type into a closed experiment. For exact behavior $b$, define $f\sim g$ when $b(C[f])=b(C[g])$ for every admissible context. Replacing a component inside an allowed network preserves this relation if inserting that network into any test again produces an admissible context. This closure premise carries the proof. Without it, a test of the larger device can distinguish two small devices that the original test family could not distinguish.

An operational quantity additionally specifies the measurement protocol and the functional applied to its outcome distribution. Different matrix representations can induce the same observable quantity. The quotient identifies observational equivalence for a declared set of experiments. Extending the experiments can refine it.

## An exact finite model

The worked appendix has two preparations $P_0,P_1$, a transformation $F$, two effects $E_0,E_1$ and discard. Sequential experiments obey

$$
b(E_y F^n P_x)=\mathbf 1\{y=x\oplus(n\bmod 2)\}.
$$

Discard always returns one. With $x=0$ and $n=0,1,2,3$, the probability for effect $E_0$ is $1,0,1,0$. More generally adding two uses of $F$ leaves every allowed sequential context unchanged. The test with $x=y=0$ distinguishes the even and odd classes. Hence the transformation quotient has exactly two classes and its composition is addition modulo two. The involution has been inferred from the complete ideal behavior in this example.

That conclusion relies on the full rule for every $n$. Four reported values by themselves cannot exclude a machine that deviates after its fourth step. Finiteness of the test table and finiteness of the admissible model class are separate assumptions.

## What would have to be shown next

The appendix on theorem dependencies begins with well-typed composition, operational congruence and a finite-context separation criterion. Those are separate obligations. A finite-context theorem needs a specified class of candidate processes and a reason that the chosen experiments separate all relevant equivalence classes. Stability under noise would additionally need a distance on observations, a tolerance and control of error under composition.

For review, read the finite model alongside the sections on semantics and reconstruction. Then compare the indexed family proposed for scale and locality against the later dependency list. The manuscript treats quantum theory as a realization and leaves the general reconstruction program open. Its bibliography is retained as supplied. This edition does not certify every external citation or the proposed extensions to field theory.

## Edition boundary

The source is the English working review dated 28 August 2026. The PDF includes the review with its contents, numbering, appendices and references. The Chinese companion is another language edition of the same work. The related matched-update diagnostic illustrates limits of finite evidence in a separate project and provides no validation of this proposal.
