---
translationKey: wheel-lookup
lang: en
englishOnly: true
title: What does a period-table lookup verify?
description: A black-box test of the hlog command line using wheel graphs, deliberately conflicting keys and an independent coefficient check.
category: SCIENTIFIC SOFTWARE
tags: [Feynman periods, HyperlogProcedures, Rust, Reproducibility]
date: 2026-12-29
order: 9
draft: false
---

**Abstract.** A period table can give exactly the expected answer for the wrong reason. We use a family of wheels with known coefficients to test the table reader of the Rust HyperlogProcedures rewrite. Reordering rows, introducing duplicate keys and changing a coefficient separate three operations that look similar in a successful run. A standalone checker reconstructs the examples, and an optional driver repeats 19 checks against the command line.

[Read the PDF](/papers/wheel-lookup.pdf) · [Download the driver](/checks/wheel_lookup.py) · Version 1.0 · 29 December 2026

## What is being tested?

Suppose a calculation has produced a graph and a number. The next program reads the row, prints the number and exits successfully. What evidence does this give about the number?

The project has a command for inspecting a line-oriented table and another for looking up an entry by its integer index. We tested these two commands on a Linux build identifying itself as hlog 0.0.1. The test uses small generated files. Its inputs contain no research database entries.

We want to distinguish four properties.

1. Each row can be parsed.
2. The requested key selects the intended row.
3. The graph in the row has the intended shape and weights.
4. The value agrees with an independent mathematical reference.

A deliberately wrong value makes the distinction observable. Keeping the graph and key fixed, we replace the first coefficient by 17. The reader returns 17. That is useful evidence about retrieval. A separate calculation must decide whether 17 belongs there.

## The wheel as a reference family

Let $W_n$ have a hub labelled zero, a rim cycle $1,\ldots,n$ and one spoke from each rim vertex to the hub. For $n\ge3$ it has $n+1$ vertices and $2n$ edges, hence $n$ independent loops. Use unit edge weights. In the usual four-dimensional projective normalization the known wheel formula is

$$
P(W_n)=c_n\zeta(2n-3),\quad
c_n=\binom{2n-2}{n-1}.
$$

The fixture stores **only the integer** $c_n$. It deliberately leaves out the zeta factor. A returned 6 for $W_3$ is the coefficient of $\zeta(3)$, not the value of the integral.

Dividing consecutive binomial coefficients gives

$$
c_1=1,\qquad c_{j+1}=\frac{4j-2}{j}c_j.
$$

Here $c_1$ starts an arithmetic recurrence. The graph test begins at three. Generation uses a binomial function while validation uses this recurrence. Both calculations depend on the same published formula, so their agreement tests arithmetic and data handling rather than establishing the formula.

## A table designed to expose mistakes

Place the four wheels in increasing loop order but give their rows the following keys.

~~~text
key      loops     stored coefficient
 7         3                6
 3         4               20
11         5               70
 2         6              252
~~~

The key is neither a line number nor the loop order. Looking up 3 selects the second row. Looking up 1 must fail even though the file has a first line. Reversing the entire file should preserve all four answers.

Each line is a JSON object. The generator writes an integer index, a labelled edge list with rational unit weights, an empty list of external labels and an expected rational tag. The driver constructs the bytes in memory. It also prints their SHA-256 digest so that a repeated run can check the exact serialization.

The reference checker compares the ordered list with the specified wheel construction. This intentionally strict rule detects changes to these fixtures. A general graph comparison would need to allow relabellings and edge permutations. The test uses no graph canonicalization.

## Reproducing the run

Download [wheel_lookup.py](/checks/wheel_lookup.py). The first command requires Python 3.9 or later and the standard library. It constructs the input, checks all four coefficients and rejects four damaged variants.

~~~text
python wheel_lookup.py
~~~

The reference output begins with

~~~text
reference: {7: 6, 3: 20, 11: 70, 2: 252}
~~~

The same line reports four rejections. The optional tests require access to a compatible Linux build of hlog. The project distribution is currently private. The standalone checks run without it.

~~~text
RAYON_NUM_THREADS=1 python3 wheel_lookup.py \
    --hlog ./hlog --time
~~~

For each invocation the driver sends a fresh fixture through standard input. The two operations are equivalent to the commands below with a saved copy called wheels.jsonl.

~~~text
hlog periods info --file wheels.jsonl
hlog periods lookup --file wheels.jsonl --index 3
~~~

In the clean case the second command returns 20. The driver checks the exit status as well as the final output line because a diagnostic can precede the answer.

## Nineteen observations

**Three summaries.** The clean file produced four entries with zero skipped. Inserting a line containing just an opening brace produced four entries with one skipped. Appending another well-formed row under key 7 produced five entries with zero skipped. The count of readable rows can exceed the number of distinct keys.

**Twelve lookups.** We queried all four valid keys in each of three files, namely the original, its reversal and the version with a malformed line. All twelve results agreed with the reference.

**Three conflicting values.** Replacing the coefficient 6 by 17 made the query return 17. Appending that conflicting row after the valid row returned 6. Reversing the five rows returned 17. For this build the first occurrence won in both duplicate tests.

**One missing key.** With the original four rows, querying index 1 returned a nonzero exit status.

> A successful summary with zero skipped lines can coexist with an ambiguous index. Check for repeated keys before using a file as a numerical reference. The observed order dependence is a regression test for this build, not a recommended interchange convention.

## Timing one complete command

For each size the driver cycles through the four wheels, assigning unique consecutive keys. The timed query asks for the last key, whose coefficient is always 252. We used one untimed preparation of the input bytes and ten process invocations per size. The first invocation was discarded. The table gives wall-clock times in milliseconds for the remaining nine.

~~~text
rows    bytes     min    median    max
   4     1220    2.687    3.797   4.982
  64    19575    3.223    3.527   4.569
 512   157076    6.472    7.569   7.730
~~~

The interval starts immediately before launching the child process and ends when its output has been captured. It includes startup, pipe transfer, loading the table, lookup and exit. Generating the fixture and checking the answer are outside the interval. The Linux run set the Rayon thread count to one.

The smallest two timing ranges overlap. Their medians differ by less than the observed variation within either size. These data do not establish a scaling law. In particular, dividing a process time by the number of rows would give a misleading estimate of an in-memory query cost.

## Using a table as evidence

For a regression test, keep the input identity and the expected mathematical object separate. First record the digest, row count and skipped count. Then reject conflicting keys, check the graph convention and recompute values for a family with a known answer. Preserve missing-key failures as a separate result.

Suppose a later version rejects duplicate keys outright. The current driver would flag a difference even though the new policy could be preferable. Inspect the changed behaviour, document the policy and update the regression expectation deliberately.

For a symbolic engine there is another distinction. An integer tag, a coefficient times a zeta value and a full expression in a specified basis have different equality tests. The present example only needs exact integer equality. A comparison of expressions in different bases would need a specified conversion and independent checks on that conversion.

The timing experiment measures a command that reads supplied answers. It provides no measurement of integration, symbolic reduction or comparison with Maple.

## Sources and verification status

**Mathematical input.** The wheel formula is established literature. See the wheel calculation in S. Bloch, H. Esnault and D. Kreimer, [*On motives associated to graph polynomials*](https://arxiv.org/abs/math/0510011), and the period conventions in O. Schnetz, [*Quantum periods: A census of φ⁴-transcendentals*](https://arxiv.org/abs/0801.2856). The binomial recurrence above follows by cancellation of factorials.

**Software context.** [HyperlogProcedures](https://github.com/oliverschnetz/HyperlogProcedures) is Oliver Schnetz's Maple project. The [rewrite](/en/projects/hyperlogprocedures/) is a separate implementation. The reported observations apply to the two table commands in the tested build. They do not certify equivalence of the two packages.

**Version 1.0 · 29 December 2026.** The portable reference and the optional 19 command checks were run on the same generated fixture. The sample timings describe one run. Readers without the executable can reproduce the coefficient and data checks only.

[Related note on shuffle coefficients](/en/notes/shuffle-checks/) · [All notes](/en/notes/)
