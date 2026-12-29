---
translationKey: collinear-periods
lang: en
englishOnly: true
title: "The zero layer and the collinear sector of nine eight-loop periods"
description: "The angular expansion separates zero layers and collinear contributions. Noncollinear terms remain unresolved."
category: "FEYNMAN PERIODS"
tags: ["Angular expansions", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/collinear-periods.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 3 pages in the PDF

**Abstract.** Nine primitive periods admit a common outer index in the archived angular construction. For three of them, a full zero layer and a collinear part of the positive layers have subsequently been extracted. We derive the inverse coordinate test that keeps the sectors disjoint and identify precisely which sum remains in this version.

## Conventions and the reduction sequence

Use the four-dimensional position measure $d^4x/\pi^2$ with one common radial logarithm removed. For the interaction $16\pi^2g(\phi^2)^2/4!$ and $\beta=\mu\,dg/d\mu$, this stage reads only primitive periods at $\epsilon=0$ for simple poles. Seven-loop derivatives and the full MS inversion have separate inputs.

At W61 six graphs shared three outer labels. Summing the internal angular labels gave signed Euler sums of depth at most two and weight at most fourteen for each triple. W62 changed coordinates for the same six graphs, leaving two free labels with ordinary multiple zeta values at fixed labels. W63 included periods 39 and 40 with two labels and 41 with three. None of these operations licenses applying an infinite outer sum separately to every word coefficient.

The W64 reorganization fixes one common angular dimension $m+1$ and eliminates the remaining unbounded internal labels at fixed $m$. Equation (995) gives $P_{8,j}=\sum_{m\ge0} C_j(m)$. These are the stated upper bounds for the fixed-layer reduction.

~~~text
family    periods            free inner dimensions    word weight
A         30,33,37,38                  6                  14
B         35,36                        6                  13
F         39,40                        6                  13
G         41                           7                  16
~~~

A consistency test comes from the first radial grade at $m=0$. The reported value $10373517031/8294400$ for the weighted pair, multiplied by $-16/6561$, gives $-10373517031/3401222400$. This tests the projection at a single grade. The full zero layer requires all radial grades.

## Two failures that distinguish the families

An early version cancelled a true marked edge in B as if it were the trace in A. This changed periods 35 and 36 even though the sets of slopes were unchanged. The corrected formulas preserve both denominators. A second test concerns nonconstant numerators. Among 461 tested transitions the report records 214 failures after deleting degree-lowering terms and 399 after dropping the compensating strip. In a resonant case the missing initial term would be exactly $507609661/313528320000$ at degree three. Matching slopes or homogeneous recurrences alone would miss these errors.

W65 replaces $C_j(0)$ only for $j=33,36,37$. The archive starts with 12,966 cone readings and yields 39,783 convergent words of weight thirteen, 38,400 in the 5 to 1 combination. Letters use $dz/z$ and $z^a dz/[z(1-z^k)]$, outermost letter first. The first four columns have denominator $6^{13}12^6$ and the MS columns carry an additional divisor of 13,122. These conventions belong to the zero layer.

## Recognizing a collinear point

For $m\ge1$ place the two common vertices at $0,m$ on an oriented integer line. Put $D(i,j)=1+|i-j|$. The triple attached to $U$ is $(A,B,C)=(D(0,U),D(Q,U),D(m,U))$. Use a second point $V$ and the same $Q$ for the second triple. The common distances are $D(0,Q),D(m,Q)$. Taking the difference of the squared distances gives

$$
U=\frac{(A-1)^2+m^2-(C-1)^2}{2m}.
$$

The same operation recovers $V,Q$. For the two parallel dimensions $a=1+p+L$ and $b=1+p+m-L$ we get $p=(a+b-m-2)/2$ and $L=(a-b+m)/2$. Require integral coordinates, $p\ge0$ and $0\le L\le m$, then regenerate and compare all labels. Uniqueness uses the orientation and fails at $m=0$, explaining the separate treatment.

For instance $m=3,Q=1,U=-2$ gives $(A,B,C)=(3,4,6)$ and the inverse returns $(4+9-25)/6=-2$. At $p=1,L=3$ the pair is $(5,2)$. An implementation imposing $L<m$ would lose this point. The recorded negative control detects the missing endpoint.

## Disjoint replacement and remaining tail

For each of the three graphs the W66 split is

$$
P_{8,j}=C_j(0)+H_j+R_j+U_j.
$$

Here $H_j$ is the expanded portion of the collinear contribution, $R_j$ its finite unexpanded remainder and $U_j$ the sum over positive layers failing the full collinearity test. The explicit table expands 18,685 radial monomials to 148,932 convergent words. Its initial letter 3 uses $dz/[2(1+z)]$ only in first position. The W66 column divisors are 382,205,952 and 5,015,306,502,144. Reusing the zero-layer conventions would corrupt the assembly.

The alternative full collinear expression replaces $H_j+R_j$ together. Adding either representation to the full W64 sum would duplicate a sector. The archive compares factorial Racah evaluations on 7,154 cases per kernel, direct inputs on 183 cones per graph and low-degree series through degree five. These checks are recorded, with only the projection arithmetic repeated here. The noncollinear tail $U_j$ remains open in W66. The other six graphs retain their earlier representations. Any later handoff must be reconciled against this partition before changing the status.
