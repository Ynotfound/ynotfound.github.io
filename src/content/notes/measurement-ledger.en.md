---
translationKey: measurement-ledger
lang: en
englishOnly: true
title: When two measurements print the same number
description: An audit of eighteen synthetic observations, from exact unit conversion to a conflict hidden by rounding.
category: SCIENTIFIC SOFTWARE
tags: [Measure Ledger, Units, Reproducibility]
date: 2026-12-29
order: 16
draft: false
---

[Read the PDF](/papers/measurement-ledger.pdf) · [Python check](/checks/measurement-ledger.py) · Version 1.0 · 29 December 2026

Two source cells report 40.041 kW and 40.042 kW. A table with one decimal place prints 40.0 for both. Another pair reports 620 kW and 0.62 MW. A text comparison misses the equality of the second pair. A comparison of displayed numbers invents an equality for the first. This experiment isolates the step at which an importer must decide whether two observations agree.

The case study uses the synthetic two-quarter grid bulletin in Measure Ledger. All eighteen source cells are public fixtures. The experiment keeps the codebook fixed while changing the equality test, then damages one coordinate and one output value in separate controls. The result is a reproducible account of how a six-row clean table can coexist with an eighteen-row audit trail.

## Which rows are allowed to compete?

The observation unit is one reading for a zone, quarter and indicator. A cell address identifies the source of a claim. It cannot be the comparison key because two different cells may report the same observation. Conversely, a key without the quarter would compare measurements made at different times.

Let $s_i$ denote the source address, $k_i$ the canonical key and $r_i$ the unparsed reading. The example normalizes the zone text, restricts the quarter vocabulary and gives the indicator mean_power the canonical name load. A second indicator, utilization, has a different target scale. In the first quarter, load and utilization in N-01 occupy different groups despite sharing the same location and reporting period.

The codebook gives the meaning of three quality flags. P passes, W warns and X excludes. The numeric value alone cannot recover any of these distinctions. In particular an excluded 80 kW reading is perfectly plausible as a magnitude. It remains excluded.

## A comparison value and a publication value

For a decimal token with integer significand $m$ and decimal exponent $e$, write the parsed number as $m10^e$. If the codebook assigns the source unit a rational multiplier $p/q$ relative to the target, the exact comparison value is

$$
v=m10^e\frac pq.
$$

A decimal exponent can be negative. The result is still rational. For this example the multipliers for MW, kW and W in a kW column are 1000, 1 and $1/1000$. A dimensionless fraction in the utilization column is multiplied by 100 to report percent. A number already labeled percent is left alone. Unit identity must be checked before multiplication. The symbol kWh measures energy. No multiplier alone converts it to average power without a duration.

The printed value is a separate function $q_d(v)$ that rounds to $d$ decimal places. Equality of exact values implies equality after applying the same deterministic display rule. The converse fails on every rounding interval with positive width. In the present example the exact difference

$$
40.042-40.041=\frac{1}{1000}\ {\rm kW}=1\ {\rm W}
$$

is smaller than the display increment of 100 W. Neither value is close to a rounding tie. Changing the tie-breaking convention cannot restore the distinction.

This is an audit of exact **reported** numbers. It makes no claim that the two underlying physical loads differ by a statistically significant amount. A scientific uncertainty model might declare readings compatible. That is a separate operation with its own inputs and decision threshold.

## Walking the three competing pairs

**Rows 1 and 2.** The first record uses full-width decimal characters for 0.50, the unit MW and the name mean_power. The second has surrounding whitespace in its zone, uses load and records 5e2 kW. After text and metric normalization the two records share a key. The exact conversions are $50\times10^{-2}\times1000=500$ and $5\times10^2=500$. Both pass quality control. One representative suffices for this group, with the other source still attached.

**Rows 3 and 4.** The first reading contains an inline unit, 620 kW, and carries a warning. The other reads 0.62 with a separate MW unit and passes. The load rule permits an inline unit. Conversion gives $62\times10^{-2}\times1000=620$. The passing record can represent the observation without losing the warning on the other source.

**Rows 5 and 6.** The zone is W-03, the quarter is unchanged and both readings pass. Their canonical magnitudes are $40041/1000$ and $20021/500$ kW. A quality preference does not decide a dispute between these exact numbers. Both rows enter the conflict record. Neither supplies a clean observation.

A useful implementation test is to remove the source address from the raw row and compare every other field literally. That stringent comparison returns zero repeated groups. It fails because value notation, aliases, units or flags differ even where the observation agrees. At the other extreme, using the printed value after conversion returns three equal groups. The exact stage returns two.

## The other twelve cells

The remaining observations establish why equality checking is only one step of the import. The power scale admits zero and uses a range from zero to 15,000 kW. The missing token minus 999 is specific to the load metric. Testing the range before interpreting that sentinel would misclassify the record as an outlier.

- Row 7 is a real zero. Rows 8 and 9 carry the missing codes for no reading and not detected.
- Row 10 reports a strict bound below 0.5 kW. A bound is not a point value. Row 11 carries the incompatible energy unit.
- Rows 12 and 13 report 23.5 percent and the fraction 0.25. The latter becomes 25 percent under the declared rule. Row 14 gives 108 percent, outside the utilization range. Row 15 marks a withheld value.
- Row 16 carries the exclusion flag. Row 17 reports 12 MW in the second quarter. Its 12,000 kW lies inside the allowed range and cannot compete with the first quarter. Row 18 contains an unrecognized question mark.

The bound, incompatible unit and unknown token require review. Keeping their source strings lets the next reviewer distinguish a missing qualifier from a physical dimension error. Substituting zero for any of them would conflate three problems with the valid observation in row 7.

## An accounting identity and its limits

The demonstration at revision 8b310c5 produced the following decision counts. These count source rows, including both sides of the conflict.

~~~text
decision        count    interpretation
keep                6    representative enters the clean table
duplicate           2    exact copy linked to a representative
conflict            2    both incompatible claims retained
missing             3    known code, reason retained
exclude             2    failed a declared eligibility rule
review              3    manual interpretation required
total              18
~~~

These categories partition the observations for this run. The six kept rows consist of two representatives, one genuine zero, two first-quarter utilization values and one second-quarter power reading. Nothing in the identity $6+2+2+3+2+3=18$ establishes that the right six observations were selected.

The first negative control replaces the second coordinate with a second occurrence of the first. There are still eighteen records. Write $c(s)$ for the multiplicity of a coordinate. The difference between observed and expected multiplicities has value $+1$ at T1:A01, $-1$ at T1:A02 and zero elsewhere. Its sum vanishes. Its absolute sum is two. The demonstration reports the missing and unexpected occurrences separately.

A second control changes a numeric cell in an isolated copy of the cleaned output. Coordinates, row counts and action totals can all survive. The project verifier catches the discrepancy in the regenerated clean table. Even this stronger test checks consistency with an input and rule set. A wrong but consistently applied codebook could pass.

## A smaller independent replay

The accompanying Python file implements the three pair comparisons using exact fractions. It consumes no project modules. A full-width decimal is normalized explicitly, and the scientific notation is parsed without first converting to binary floating point. The display comparison uses the exact scaled rational with nearest-even rounding. The reported pair collision persists under either common tie convention.

The script also contrasts decimal strings that differ beyond the precision of a binary double. If a JSON reader has already converted those lexical tokens to the same floating-point value, converting that value to an exact fraction only records the approximation more precisely. The lost distinction has to be protected at the input boundary.

To reproduce the project run, check out revision 8b310c5a847371da3ef9932989b2fb3499102efd in a separate directory. With Python 3.10 or later, run the following from the repository root.

~~~text
python -B skills/measure-ledger/scripts/demo.py
~~~

The expected counts of equal groups are 0 for the raw comparison, 3 after rounding and 2 before rounding. The hidden conflict has indices 5 and 6. The changed measurement must be detected, and the coordinate comparison must fail even though both totals are eighteen. The program uses a temporary output directory. The independent replay exercises the mathematical mechanism, while the project run tests its integration with the actual importer.

## Reuse and boundaries

These choices depend on what one source cell represents. Two legitimate repeated trials can share the same zone, period and metric. For those data a trial identifier belongs in the key, and collapsing identical results merely because they agree would destroy information. A table of interval estimates needs endpoints and their roles preserved. For a temperature scale with an offset, the conversion for a temperature difference is different from the conversion for an absolute reading.

There is also a distinction between a repeated source coordinate and repeated evidence. Two tables can reproduce the same underlying study at two different addresses. A complete coordinate audit would accept both addresses. Independence must be established at the level of the experimental unit. The grid example makes the unit explicit precisely so that the equality experiment has a well-defined answer.

## Sources and verification

- Ynotfound, [Measure Ledger at the tested revision](https://github.com/Ynotfound/measure-ledger/tree/8b310c5a847371da3ef9932989b2fb3499102efd), MIT license. The inputs are grid.csv and grid.rules.json under the measurement skill's assets directory. The public demonstration and its two negative controls were rerun for this edition.
- Python documentation on [fractions](https://docs.python.org/3/library/fractions.html) and [decimal arithmetic](https://docs.python.org/3/library/decimal.html).

All values come from a synthetic bulletin. There are no human subjects or production data in this example. The observed result concerns this fixture and the pinned rules.
