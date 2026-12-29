---
translationKey: rust-lookup-benchmark
lang: en
englishOnly: true
title: "Benchmarking the HP08 Rust rewrite without mixing lookup and integration"
description: "A corrected warm-cache comparison distinguishes primitive lookup, indexed retrieval and fresh integration in the Rust implementation."
category: "SCIENTIFIC SOFTWARE"
tags: ["HP08", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/rust-lookup-benchmark.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 2 pages in the PDF

**Abstract.** A primitive-period benchmark originally reported a large speed advantage for a Rust implementation over Maple. The project's correction changes the interpretation of the entire experiment. This review places the corrected record alongside a small repeatable test of a different operation, retrieval by explicit row index.

## Three paths through the software

An indexed period table maps a supplied row number to a stored expression. A primitive graph lookup first determines a graph key and may use a completion and a canonical labelling step. A computation from symbolic integration has to produce an expression without taking the answer from the same table. The three paths share notation and can return identical values. Their cost models are different.

The May benchmark includes the tetrahedron, the four-spoke wheel and three named primitive cases at five and six loops. The first two reference forms use coefficients 6 and 20 multiplying the odd generators of weights three and five. The named fifth-loop case uses $441/8$ at weight seven. Replacing it by a five-spoke wheel with the same loop number would give 70 instead. A loop count is insufficient for selecting a reference.

## The correction and its consequence

The archived v2 report preserves the original 24–93-fold headline and a later correction dated 27 June. The measured Rust path was warm while the Maple comparison still contained cold work. The corrected like-for-like primitive lookup range is roughly 1–2.5-fold. This is a historical report. The present edition does not reconstruct individual corrected sample distributions or attest a current speed ratio.

A useful protocol separates process start, database initialization, first use of a loop-level cache and repeated queries. Either include the same initialization boundary on both sides or report both regimes. A single cache-clearing operation cannot be assumed to reset every internal table. The old figures remain in the provenance record so that a later summary cannot inadvertently revive them.

## What the regression count means

The README records 1220 of 1220 primitive lookup checks on the specified corpus. It also reports a distinct parallel shuffle improvement in a limited weight range. Lookup counts are tests of the database and indexing path. Shuffle timings concern word operations. Neither is a test of the full integration engine on an unknown graph. The compiled executable available for this review identifies itself as hlog 0.0.1. The current checkout and the binary were recorded separately because a checkout hash alone cannot establish the origin of an existing executable.

## A fresh control with no database dependency

A generated JSONL test assigns four wheel coefficients to nonconsecutive indices. Reversing clean input preserves the results. With two conflicting entries under the same key, the observed answer follows the first occurrence. A deliberately malformed row increments the skipped counter, while a wrong but well-formed coefficient is read unchanged. All 19 command assertions passed. This control tests only the info and lookup subcommands.

For 4, 64 and 512 generated rows the medians were 3.797, 3.527 and 7.569 milliseconds over nine measured launches per size. The first launch per size was discarded. Input bytes crossed a pipe and each command started a separate process. The timing includes startup and serialization transfer. It cannot be compared to the warm graph-keyed benchmark.

## Recommended acceptance record

Retain the graph definition, convention for completion, normalization, expected symbolic basis, cache state and whether the period table was available. Compare the result before collecting times. Where bases differ, test conversion on a nontrivial expression and retain exact coefficients. The public companion provides the generated fixture and the external driver. Access to the underlying project remains restricted. The historical measurements and the implementation details require independent review.
