---
translationKey: banana-threshold
lang: en
englishOnly: true
title: The normal threshold of a two-dimensional banana graph
description: Derive the leading cut density from a positive parameter integral. Two roots fix the normalization for two lines, and a small determinant checks the three-line limit.
category: MATHEMATICAL PHYSICS
tags: [Feynman periods, Banana graph, Thresholds, Phase space]
date: 2026-12-29
order: 4
draft: false
---

With two massive propagators in parallel, the cut density diverges at threshold. Add a third and the density approaches a finite, nonzero limit as we approach threshold from above. With four lines it rises from zero. The volume near a minimum accounts for all three behaviours.

This note revisits a known threshold, using the normalization of [equation (T) of the working manuscript](https://github.com/Ynotfound/YuPhysics/blob/8513d3ff28edb2d3efd8ad5d8dc69a5c5426847f/feynman-periods/english/feynman_periods_long_paper_en.tex#L459-L543). Here $h$ counts **propagators**, so the loop number is $n=h-1$. Take $h\ge2$ in two dimensions, with unit propagator powers and $m_i>0$. The positive parameter integral below omits the external factors of the momentum-space measure.

For the cut and dispersion relation of banana graphs in general dimension, see [Dirk Kreimer, *Bananas: multi-edge graphs and their Feynman integrals*, §1.2](https://doi.org/10.1007/s11005-023-01660-4). The calculation here checks the coefficient in this two-dimensional convention.

## Fix one parameter

A spanning tree selects just one of the $h$ edges between the two vertices. Hence $\mathcal U=(\prod_i\alpha_i)\sum_i\alpha_i^{-1}$. In the chart $\alpha_h=1$ the integral is

$$
I_h(s)=\int_{(0,\infty)^n}
\frac{d^n\alpha}{(\sum_i m_i^2\alpha_i)\mathcal U-s\prod_i\alpha_i}.
$$

Put $y_i=\log(m_i\alpha_i/m_h)$, so $y_h=0$. Factoring $\prod_i\alpha_i$ out of the denominator cancels the Jacobian. With $M=\sum_i m_i$ we have $I_h(s)=\int_{\mathbb R^n}d^ny/(f(y)-s)$, where

$$
f(y)-M^2=2\sum_{i<j}m_i m_j
\bigl(\cosh(y_i-y_j)-1\bigr).
$$

Every term is nonnegative. They vanish together only when every $y_i$ equals $y_h$. Thus the unique minimum is at $y=0$ and the normal threshold is $s_0=M^2$. The terms involving the last line force $f$ to grow at infinity, so sufficiently low level sets stay near the minimum.

## Count both roots for two lines

Define $\rho_h(t)=\int\delta(f(y)-t)\,d^ny$. With this sign in the denominator, the upper boundary value minus the lower one is $2\pi i\rho_h(t)$. The density is per unit of the real invariant $t$.

For $h=2$ write $\varepsilon=t-s_0>0$. The equation $2m_1m_2(\cosh y-1)=\varepsilon$ has two opposite roots. Each contributes $1/|f'(y)|$, giving

$$
\rho_2(s_0+\varepsilon)=
\frac{2}{\sqrt{\varepsilon(4m_1m_2+\varepsilon)}}.
$$

Keeping only the positive root would halve the leading coefficient.

## Read the exponent from a quadratic form

Write $v=(m_1,\ldots,m_n)^T$. Expanding the hyperbolic cosine gives $f-s_0=y^TAy+O(\|y\|^4)$, where $A=M\operatorname{diag}(v)-vv^T$ is half the Hessian. The quadratic form $\sum_{i<j}m_i m_j(y_i-y_j)^2$ is positive definite. The matrix determinant lemma gives

$$
\begin{aligned}
\det A&=M^n\left(\prod_{i=1}^n m_i\right)
\left(1-\frac{\sum_{i=1}^n m_i}{M}\right)\\
&=M^{h-2}\prod_{i=1}^h m_i .
\end{aligned}
$$

Local Morse coordinates give $f-s_0=\|u\|^2$ with volume factor $1/\sqrt{\det A}$ at the origin. Spherical averaging cancels the linear term in the Jacobian. The sphere of radius $r=\sqrt{\varepsilon}$ contributes $r^{n-1}$ and the radial delta function divides by $2r$. Combining these factors gives

$$
\rho_h(s_0+\varepsilon)=
\frac{\pi^{n/2}}{\Gamma(n/2)\sqrt{\det A}}\,
\varepsilon^{(h-3)/2}\bigl(1+O(\varepsilon)\bigr).
$$

This recovers the two-root answer. For $m=(1,2,3)$ we have $s_0=36$. The diagonal entries of $A$ are $5,8$ and both off-diagonal entries are $-2$. Thus $\det A=36$ and the right-hand limit of the density is $\pi/6$. With four lines the exponent becomes $1/2$.

## Reproduce the check

[Download the Python script](/checks/banana-threshold.py) and run `python banana-threshold.py` with Python 3.8 or later. It builds the matrix from pairwise squared differences and evaluates the determinant by permutation expansion. Running over all ordered tuples with $2\le h\le5$ and $m_i\in\{1,2,3\}$ gives

~~~text
360 determinants agree
m = (1, 2, 3), det A = 36
~~~

This checks only the quadratic form and its determinant. The local argument supplies the threshold exponent. A zero mass breaks the logarithmic coordinates. Anomalous thresholds and global contours require separate analysis. For background on residues and local variation see [Mühlbauer’s one-loop study, §2.3](https://arxiv.org/abs/2206.08402).

[Research and editions](/en/research/feynman-periods/) · [Introduction to the parameter representation](/en/notes/feynman-periods/)
