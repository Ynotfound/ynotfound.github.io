---
translationKey: matched-update-scores
lang: en
englishOnly: true
title: "Do support-only scores distinguish harmful updates of the same size?"
description: "A retrospective comparison across six held-out groups tests whether support residuals detect harmful updates at fixed magnitude."
category: "STATISTICAL LEARNING"
tags: ["Matched comparisons", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/matched-update-scores.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 3 pages in the PDF

**Abstract.** A residual score ranks harmful updates above beneficial ones in 59.71% of matched comparisons when six held-out groups receive equal weight. The advantage over ranking by update magnitude occurs in only four groups. A second score based on the geometry of the support observations fares worse. The small matched fraction and substantial variation across groups determine how far either result travels.

## Frozen experiment

The September 9 report uses eight groups, fifteen environments, six existing strategies and 24 actual additional measurements per trajectory. The archive contains 120 panels and 995,328 correlated updates. Groups 1 and 2 were used for development. Thresholds were locked before processing held-out labels for groups 3 through 8. Aggregate results for the eight groups had already been seen. This is a retrospective holdout exercise on an existing archive.

For an update at step $t$ let $D_t$ be balanced query mean squared error immediately after the update minus the same quantity immediately before it. A positive difference is harmful. Differences of absolute value at most $10^{-10}$ are neutral. The two scores are the smallest to largest Gram eigenvalue ratio on the support and the normalized fit residual of the current raw coefficients on that support. Both use only already acquired support observations and solver outputs. A higher value was assigned the riskier direction in advance.

## Which comparisons count?

A large update has absolute raw log-ratio change at least $\log 2$. This is a descriptive stratum. The experiment applied no clipping. An invalid ratio with default log value zero is separately flagged. Exact strata include group, environment, strategy, pre-update observation count, direction and the complete pre-to-post admissibility transition.

Within each stratum, pair one harmful and one beneficial update by nearest magnitude without reuse. For magnitudes $a,b$ require $|a-b|\le0.01+0.05\min(a,b)$. Pair selection never uses either score. In the primary four stress environments the mean absolute matched difference is 0.02597 and the largest is 0.09559. A magnitude-only ranking remains a meaningful comparator.

## Ranking and reproducible aggregation

For a score $s$ let $R_g$ be the fraction of pairs in group $g$ with $s_{\rm harmful}>s_{\rm beneficial}$, counting a tie as half. Report the unweighted mean of the six $R_g$. The original group percentages below allow a check of the aggregate to rounding precision.

~~~text
group    pairs    geometry    residual    magnitude
  3        43       44.19       72.09       30.23
  4        66       45.45       54.55       45.45
  5        36       41.67       66.67       33.33
  6        61       42.62       52.46       72.13
  7        48       45.83       45.83       20.83
  8        36       50.00       66.67       83.33
~~~

The archive gives 44.96%, 59.71% and 47.55% respectively. On group 7 the residual beats the comparator by 25 percentage points but is still below chance. On group 8 it ranks correctly two thirds of the time yet loses to magnitude. The decision required performance against both comparators. The original Holm-adjusted value is 0.6875 for each score. Neither meets the fixed decision rule. The six groups are the units of replication.

## Coverage determines the estimand

Of 442,368 primary holdout updates, 427,366 are small and 10,183 are large but neutral. Among the 4,819 remaining updates, 1,180 lack an opposite outcome in their exact stratum and 3,059 fail tolerance or one-to-one selection. This leaves $580=2(43+66+36+61+48+36)$ matched observations. The matched fraction is 12.04%. Their positive harm mass is 195.453 compared with 10.058 and 2,219.708 in the two unmatched groups. The matched share is only 8.06% of the large-update harm, and the reported improvement share is 0.645%. A result about this matched set cannot describe the full tail.

## Static flags and interventions

The development-set 75th-percentile thresholds produced identical flags for the two scores on every primary holdout update. On the matched subset they flagged 72 of 290 harmful updates and 105 of 290 beneficial ones. Those flags measure coverage. Suppressing an update would alter subsequent trajectories, so the totals do not estimate the effect of such an intervention.

The source report records array comparisons on all 120 panels. This edition rechecks the reported group arithmetic and partition counts only. New training, additional features, and reuse of the holdout for tuning fall outside this diagnostic.
