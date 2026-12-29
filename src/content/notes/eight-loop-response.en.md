---
translationKey: eight-loop-response
lang: en
englishOnly: true
title: "Replaying an eight-loop response at 188 bits"
description: "Five rational spot checks probe a high-precision response table. A uniform error bound needs a separate certificate."
category: "NUMERICAL INTEGRATION"
tags: ["High precision", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/eight-loop-response.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 2 pages in the PDF

**Abstract.** At high target precision two questions are easy to conflate. Can the response be transmitted with one fewer coefficient, and does computing it take less time? The eight-loop spoke record permits a close comparison of two representations at 188 bits. A separate 40-bit example shows that the same reduction in length can accompany a slowdown.

## Fixing the observable

Use the 17-edge Euclidean scalar graph in the port comparison with terminals 0 and 3. The minimum cut is two. All masses are positive and fixed, and the external momentum square in units of the reference scale runs from zero to one. The target is the complete function on the interval, measured by enclosure width divided by the positive lower endpoint.

The period archive stores a 31-reading construction with a second 32-reading table. A previous six-reading table provides an additional low-precision comparison. These counts refer to the stored information. The calculation of one table used a radial Green solution, while the comparison used a Mellin discretization with 131072 frequencies.

## Why a single term can matter

For a positive Cauchy kernel with support bounded by the cut, a rational interpolant has a product-form relative remainder. Equioscillation gives the information bound in the abstract measure class. The archived 31-reading lower envelope uses approximately 93.68 percent of the target budget. The explicit total bound is below 96.014 percent. The difference between those percentages is the room spent on a realizable construction. Any rounding allowance has to fit inside the remaining margin.

Reading a table requires carrying its stated enclosures through the rational evaluations. Rounding coefficients to displayed decimals before combining them destroys most of the 188-bit information. A useful independent check is to form all intervals at a rational argument, compare the largest lower endpoint with the smallest upper endpoint, and check each required width separately.

## Five reproducible checkpoints

The local reader used rational inputs 0, one quarter, one half, three quarters and one. The stored high-precision enclosures met the width target and intersected the lower-precision result. Approximate midpoints, for orientation only, were

~~~text
0      5368.814690340974
1/4    5346.232349867642
1/2    5324.523184556052
3/4    5303.618195103348
1      5283.456497035440
~~~

These decrease with momentum, as differentiation of a positive integral of $(1+tz)^{-1}$ predicts. Agreement at five points cannot establish a uniform 188-bit claim. The original suite also checked 1,001 points. The full-interval error budget in the proof must be assessed separately.

## Shorter tables and slower construction

The spoke comparison records 4.404 versus 58.419 seconds. Two changes occurred together, so attributing the gap to one reading would be unjustified. At 40 bits the centre example goes from seven readings to six but takes 6.184 seconds against 6.008. A shared representation and a prior independent anchor provide a different level of evidence from the two continuous routes in the spoke case.

The five sample values test the evaluation of the stored rational tables. A full reproduction would also require reconstructing those tables. Review construction error, rational interpolation and endpoint conventions as three distinct checks. The selected scope excludes a moving cross-edge mass. That larger response surface has a different table and a different error budget.
