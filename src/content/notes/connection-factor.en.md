---
translationKey: connection-factor
lang: en
englishOnly: true
title: "Two faces of a connection constant and a missing rational factor"
description: "A corrected rational factor resolves a sign discrepancy while the connection constant remains unidentified."
category: "FEYNMAN PERIODS"
tags: ["Connection constants", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/connection-factor.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 3 pages in the PDF

**Abstract.** A partial-fraction error in an optional rewriting changed the sign of a positive-kernel contribution. Reproducing that error gives a useful test of a new derivation of the two marked components. This study separates the repaired identity from the quantity that actually enters the period ledger.

## Locating the error

The W51 rewriting expands a rational pole, with coefficient $r$, and then looks up the word coefficient $c$ of a remaining sum. If the orientation contributes a sign $\eta$, linearity gives $\eta r c$. The old path used $\eta c$. In the first example the offsets were $(1,1,1,2)$, powers $(2,1,2,6)$, colour weight $(22,0)$ and $m=q=0$. The omitted coefficient was $-3/2$. The error survives any test that checks only support and disappears on a unit coefficient.

The repair evaluated 159 oriented inputs in the direct coordinates and compared each with the corresponding four-face difference. The report also records 1,272 original-coordinate sections. The following counts concern nonzero strict words in the four pieces. A difference can have fewer entries than either endpoint because coefficients sometimes agree.

~~~text
piece                            1    2    3    4
old, reproduced by omission     21   24   22   24
corrected                       20   24   22   26
difference                      20   24   14   26
~~~

Only the optional transformation was affected. The two previously booked tables in entry 27 do not depend on it. The corrected difference witnesses a change of representation. It has zero standing as an additional entry.

## A graded rational system

W52 returns to the original oriented domain. With $v=(X,Y,m,j)$, grading $G=(4,7,1,2)$ and the factorial weight $W$ of the two marked kernels, consider the moment series

$$
Z_{f,\nu}(t)=\sum_{v\in f}
\frac{t^{G\cdot v}W(v)v^\nu}{\prod_i(M_i v+b_i)^{e_i}}.
$$

Initially $X,Y,m\ge0$ and $j\ge1$. The mark data $M,b,e$ are held fixed in this display. Faces include $m=0$, $j=1,2$ and the intersections. If the translated factorial ratio gives $W(v+\delta)Q_\delta(v+\delta)=W(v)P_\delta(v)$, translating the sum introduces $t^{G\cdot\delta}$ and shifts the polynomial moment. The two sides have different support near the walls. Falling factorials remove some boundary terms in $X,Y$. Applying that shortcut to $m,j$ loses the very pieces tested by the repair.

Eliminating higher moments gives a rational differential system. At the endpoint the physical row has a continuous limit. Its Mellin transform has residue equal to that limit, as seen by multiplying by the Mellin variable and approaching zero along the positive real axis. Given the reported meromorphic continuation, higher poles must cancel on that row. They need not vanish in the individual coordinates. This distinction fixes the order of projection and regularization in equations (888)–(893).

## One summation index instead of four

At an interior matching point let $D_n$ be the scaled left Taylor column and $R_{h,n}$ the scaled right row for Laurent order $-h$. Group each pair of terms by its larger index. Assign the diagonal to the first product. Then

$$
T_{h,n}=\left(\sum_{j=0}^n R_{h,j}\right)D_n+
R_{h,n}\left(\sum_{j=0}^{n-1}D_j\right).
$$

For $n=1$ this adds exactly the pairs $(0,1),(1,1),(1,0)$. The manuscript bounds the Taylor growth and the right tail to justify absolute summation. The connection for each of periods 33 and 36 is the sum over $T_{1,n}$ plus its signed exclusion column. The analogous sums at higher pole orders vanish after projection. A finite prefix of those sums need not vanish.

## What enters once

The new entry 28 combines one connection with a signed Euler table of 44 rows including the unit. The table already carries the exclusion signs. The 11,997 differential coordinates describe the merged calculation. They do not count independent master periods. An independent unit subsystem uses 68 nodes and 252 low moments. Its first 13 shells agree in the archived two implementations. For the unit colour weight, the physical combination gives $5(248)-885/4=4075/4$.

Subtracting the completed group leaves counts of 56,698 and 56,651 in the two recorded conventions. The three component counts sum to these values as $1827+53330+1541$ and $1827+53283+1541$. A separate arithmetic check repeats these additions and the colour projection. It does not replay the differential elimination. In particular the sign of an increment is insufficient to infer the sign of a whole coefficient. Neither an ordinary multiple-zeta reduction nor its impossibility follows from the connection representation.
