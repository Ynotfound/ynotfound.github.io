---
translationKey: mellin-bubble
lang: en
englishOnly: true
title: A Mellin check for a massive bubble
description: Reduce three propagators to a one-dimensional integral, recover its moments from a Mellin transform, and enclose the response using rational arithmetic.
category: MATHEMATICAL PHYSICS
tags: [Feynman integrals, Mellin transform, Error bounds]
date: 2026-12-29
order: 5
draft: false
---

**Abstract.** A one-loop graph with three edges makes a useful test for a two-point integral evaluator. An edge subdivision changes a propagator power, the equal masses allow a symmetry reduction, and a compact measure controls the entire Euclidean response. We derive the Mellin transform and two series with explicit remainders. The same input can then test normalization, signs, convergence guards and precision without a table of master integrals.

[Read the PDF](/papers/mellin-bubble.pdf) · [Get the Python check](/checks/mellin_bubble.py) · Version 1.0 · 29 December 2026

## The extra edge matters

Put the two external vertices at $0$ and $1$. Join them by a direct edge and by a path through vertex $2$. Each of the three edges has mass $m>0$ and power one. The external Euclidean momentum is $p$. No momentum enters at vertex $2$.

The two edges of the longer path therefore carry the same momentum $q$ up to orientation. Their scalar denominators multiply. With $t=p^2/m^2$, define

$$
F(t)=m^2\int_{\mathbb R^4}\frac{d^4q}{\pi^2}
\frac{1}{(q^2+m^2)^2((q+p)^2+m^2)}.
$$

This definition fixes the measure and includes no symmetry factor. The prefactor removes the mass dimension $4-2(2+1)=-2$. The argument of $F$ is dimensionless.

> **First diagnostic.** Contracting the middle vertex while keeping only a single power would turn a finite integral into a logarithmically divergent one.

Indeed the radial tail here behaves like $r^3/r^6$. Both denominators stay positive on the real integration domain. These two facts permit the changes of variables below at fixed $t\ge0$. A test at $t=0$ will already detect a lost power or a missing normalization.

## A parameter integral with a built-in check

For positive $A,B$, differentiating the elementary parameter formula for $1/(AB)$ with respect to $A$ gives

$$
\frac{1}{A^2B}=2\int_0^1
\frac{x\,dx}{[xA+(1-x)B]^3}.
$$

Take $A=q^2+m^2$ and $B=(q+p)^2+m^2$. Complete the square by shifting $k=q+(1-x)p$. The constant term becomes $\Delta=m^2+x(1-x)p^2$. Radial integration with $u=k^2$ yields

$$
\int\frac{d^4k}{\pi^2(k^2+\Delta)^3}
=\int_0^\infty\frac{u\,du}{(u+\Delta)^3}
=\frac{1}{2\Delta}.
$$

The factor of two from the parameter identity cancels the radial factor. Thus

$$
F(t)=\int_0^1\frac{x\,dx}{1+t x(1-x)}
=\frac12\int_0^1\frac{dx}{1+t x(1-x)}.
$$

The last equality follows by adding the expression obtained under $x\mapsto1-x$. It depends on the equality of the masses. For different masses the affine mass term also changes under the reflection.

**Check at the origin.** The parameter integral gives $F(0)=1/2$. The same number follows directly from the radial integral at $\Delta=m^2$.

## An exact value away from the origin

Set $y=2x-1$. The integrand becomes even in $y$. Folding the interval gives

$$
F(t)=\frac{2}{4+t}\int_0^1\frac{dy}{1-z y^2},
\qquad z=\frac{t}{4+t}.
$$

For $t>0$ the denominator stays positive, and an elementary antiderivative gives

$$
F(t)=\frac{2}{\sqrt{t(4+t)}}
\operatorname{artanh}\sqrt{\frac{t}{4+t}}.
$$

To avoid subtracting nearly equal quantities inside a logarithm when $t$ is large, use $\tanh(\operatorname{arsinh} u)=u/\sqrt{1+u^2}$. The inverse hyperbolic tangent above becomes $\operatorname{arsinh}(\sqrt{t}/2)$.

At $t=1$ one obtains

$$
F(1)=\frac{2}{\sqrt5}
\log\frac{1+\sqrt5}{2}
\simeq 0.430408940964004.
$$

The expression at $t=0$ has a removable singularity. The implementation branches to $1/2$ there. This matters when the testing grid includes its left endpoint.

**Two roles for the formula.** It gives an exact analytic reference. A floating-point evaluation of that reference is useful for orientation, but the certified intervals later in this note come from rational operations.

## Reading the response as a measure

Let $r=x(1-x)$. Each interior value $0<r<1/4$ has two preimages. On both branches $|dx/dr|=(1-4r)^{-1/2}$. The factor $1/2$ from the symmetry reduction cancels the number of branches.

$$
F(t)=\int_0^{1/4}\frac{d\mu(r)}{1+t r},
\qquad
d\mu(r)=\frac{dr}{\sqrt{1-4r}}.
$$

The edge of the support is integrable. Direct integration gives $\mu([0,1/4])=1/2$, which checks the factor again. Since the support is compact, we may differentiate at any $t\ge0$ under the integral. For every nonnegative integer $j$,

$$
(-1)^j F^{(j)}(t)=j!\int_0^{1/4}
\frac{r^j\,d\mu(r)}{(1+t r)^{j+1}}>0 .
$$

Consequently the response is decreasing and convex. It lies between $1/[2(1+t/4)]$ and $1/2$. At $t=1$ these bounds already put the answer between $0.4$ and $0.5$.

> A normalization error can preserve monotonicity. A sign error in the momentum term can preserve the value at zero. Use both tests.

## The Mellin strip

Use the convention $\widehat F(s)=\int_0^\infty t^{s-1}F(t)\,dt$. The value at zero requires $\Re s>0$. At infinity the elementary formula gives $F(t)\sim(\log t)/t$, so $\Re s<1$ is required there.

For $0<\sigma=\Re s<1$ the absolute integral is bounded by the corresponding positive integral at $\sigma$. At fixed $0<r\le1/4$, substitute $v=rt$ and use Euler's beta integral,

$$
\int_0^\infty\frac{t^{s-1}\,dt}{1+r t}
=r^{-s}\Gamma(s)\Gamma(1-s).
$$

The remaining factor is a beta integral. Substituting $r=x(1-x)$ under the original measure gives

$$
\int r^{-s}\,d\mu(r)
=\tfrac12 B(1-s,1-s)
=\frac{\Gamma(1-s)^2}{2\Gamma(2-2s)}.
$$

Evaluating first at $\sigma$ justifies Fubini's theorem for the full complex integral. Combining the factors gives

$$
\widehat F(s)=
\frac{\Gamma(s)\Gamma(1-s)^3}{2\Gamma(2-2s)}.
$$

**Convention check.** The inverse transform must carry $t^{-s}$. Changing that sign without reflecting the strip would exchange the two endpoint regimes.

## Which poles give the moments?

For $0<c<1$ the Mellin–Barnes kernel in [DLMF 5.13.1](https://dlmf.nist.gov/5.13.E1) gives

$$
F(t)=\frac{1}{2\pi i}\int_{c-i\infty}^{c+i\infty}
\widehat F(s)t^{-s}\,ds,\qquad t>0 .
$$

To see this directly, insert the inverse formula for $(1+rt)^{-1}$ into the measure integral. The product $\Gamma(s)\Gamma(1-s)=\pi/\sin(\pi s)$ decays exponentially on the line, and the $r^{-c}$ moment exists.

Moving left, the poles come from $\Gamma(s)$ at $s=-j$. The residue at each such pole is

$$
(-1)^j t^j\,\frac{(j!)^2}{2(2j+1)!}.
$$

For each fixed shift to $\Re s=-N+1/2$ with $N\ge1$, horizontal segments vanish by the same sine bound. The absolute $r$ moment is uniformly bounded over that finite strip. This shift exposes $N$ residues and leaves an integral of order $O(t^{N-1/2})$ as $t\downarrow0$.

The residue calculation identifies the coefficients. A finite geometric identity below gives a sharper remainder and makes the convergence domain transparent.

## A finite remainder before any limit

Write $a_j=\int r^j\,d\mu(r)$. The parameter integral evaluates these moments as $a_j=(j!)^2/[2(2j+1)!]$, in agreement with the residues. The stable recurrence for building them is

$$
a_0=\frac12,\qquad
\frac{a_{j+1}}{a_j}=
\frac{j+1}{2(2j+3)}.
$$

Keep $N$ terms in $S_N(t)=\sum_{j=0}^{N-1}(-t)^j a_j$. Multiplying the finite geometric sum by $1+tr$ proves the exact identity

$$
F(t)-S_N(t)=(-t)^N
\int\frac{r^N\,d\mu(r)}{1+tr}.
$$

In particular, for every $t\ge0$,

$$
\frac{t^N a_N}{1+t/4}
\le (-1)^N(F-S_N)\le t^N a_N .
$$

The simpler interval with endpoints $S_N$ and $S_{N+1}$ already encloses $F$. It is exact at $t=0$. For $t<4$, its width shrinks geometrically since $t a_{j+1}/a_j<t/4$.

**Important distinction.** The finite inequalities remain true at large $t$. The width need not shrink there. A stopping rule needs the latter property as well.

## The boundary at four

The ratio of successive moment magnitudes tends to $1/4$, so the direct Taylor series has radius four. Two different phenomena occur at the real endpoints of that disk.

At $t=4$ the magnitude $4^j a_j$ tends to zero. Indeed it is the integral of $(4r)^j$ against a finite measure with no atom at $1/4$. Dominated convergence applies. The alternating remainder bound therefore proves convergence at this endpoint. The decay is slow. Stirling's formula gives

$$
4^j a_j\sim \frac{\sqrt{\pi}}{4\sqrt{j}}.
$$

At $t=-4$ the denominator in the original parameter integral becomes $(2x-1)^2$. The central singularity is nonintegrable. Approaching it from $t=-4+\delta$ with $\delta>0$, the folded integral is

$$
2\int_0^1\frac{dy}{\delta+(4-\delta)y^2}
\sim \frac{\pi}{2\sqrt\delta}.
$$

This singularity lies on the continued, timelike side. Nothing diverges at the Euclidean point $t=4$.

> The example program sends $t=4$ to the second expansion. Its guard expresses a choice of convergence rate, not a claim of divergence at the positive endpoint.

## A positive expansion for every Euclidean point

Return to the folded variable $z=t/(4+t)$. For finite $t\ge0$, we always have $0\le z<1$. The geometric expansion of $1/(1-zy^2)$ now has only nonnegative terms.

$$
F(t)=C\sum_{j=0}^\infty\frac{z^j}{2j+1},
\qquad C=\frac{2}{4+t}.
$$

Termwise integration follows either by monotone convergence or by uniform convergence in $y$ at the chosen $z$. With $P_N$ the first $N$ terms including the factor $C$, set $b_N=Cz^N/(2N+1)$. Then

$$
P_N+b_N\le F(t)\le P_N+\frac{b_N}{1-z}.
$$

For the lower bound retain the first omitted term. For the upper bound replace every denominator in the tail by $2N+1$ before summing. The resulting width simplifies to

$$
W_N=\frac{z^{N+1}}{2(2N+1)}.
$$

Both endpoints are rational whenever the input is rational. At $t=12$, where the direct terms eventually grow, the new ratio is $3/4$. At arbitrarily large momentum that ratio approaches one, so this expansion also has a practical limit.

## Choosing a budget before evaluation

Suppose a whole interval $0\le t\le T$ must be queried at a relative width no larger than $2^{-b}$. Denote the computed endpoints by $L_N$ and $U_N$. The test used here is

$$
(U_N-L_N)2^b\le L_N .
$$

The positive denominator $L_N$ makes this test conservative for relative width measured against the exact value. For a midpoint approximation the absolute error is at most half the interval width.

There are two ways to choose $N$. One can increase it until the exact test succeeds at the point of interest. Alternatively $L_N\ge 2/(4+T)$ and $z\le z_T=T/(4+T)$ give the sufficient condition

$$
\frac{(4+T)z_T^{N+1}}{4(2N+1)}\le 2^{-b}.
$$

This single inequality covers every point of the interval. At $T=1$, $b=40$, taking $N=15$ gives a left side of $1/(4\cdot31\cdot5^{15})$, below $2^{-40}$. The bound follows before we evaluate a single moment.

**Cost convention.** The program counts $N$ summed terms and also evaluates $b_N$ for the endpoints. Comparing two routines by the printed $N$ alone would omit that work.

## An enclosure by hand

Take $t=1$. The first four signed moments are $1/2,-1/12,1/60,-1/280$. Summing the first three gives $13/30$, and the fourth reduces the sum to $361/840$. The direct bracket is therefore

$$
\frac{361}{840}\le F(1)\le\frac{13}{30}.
$$

The positive expansion has $C=2/5$ and $z=1/5$. Two terms suffice for a first comparison,

$$
P_2=\frac{32}{75},\quad b_2=\frac{2}{625},
\quad \frac{b_2}{1-z}=\frac{1}{250}.
$$

This yields the narrower interval

$$
\frac{32}{75}+\frac{2}{625}
\le F(1)\le \frac{32}{75}+\frac{1}{250}.
$$

Its width is $1/1250$. As a quick negative test, replace the plus sign in $1+tr$ by a minus sign. At $t=1$ the resulting integrand is larger than its zero-momentum value almost everywhere. Its integral exceeds $1/2$ and misses both intervals.

The sign test illustrates why an endpoint alone is weak evidence. The incorrect response still passes the test at $t=0$ exactly.

## A second identity for a numerical solver

The elementary formula yields a differential relation that checks both values and slopes. Write $D(t)=t(t+4)$ and $g(t)=\operatorname{arsinh}(\sqrt t/2)$. For $t>0$ one has $g'=1/(2\sqrt D)$ and $F=2g/\sqrt D$. Differentiation gives

$$
D(t)F'(t)+(t+2)F(t)=1.
$$

At zero the coefficient of $F'$ vanishes. A regular solution must satisfy $F(0)=1/2$. Differentiating the equation once and using regularity at zero gives $6F'(0)+F(0)=0$, hence $F'(0)=-1/12$, just as predicted by the first moment.

At $t=1$ the equation reads $5F'(1)+3F(1)=1$. An evaluator that computes the derivative by inserting a factor $-r/(1+tr)^2$ in the measure integral can test this linear combination directly.

**Independence matters.** If the evaluator obtains its slope by rearranging this very equation, the residual measures almost nothing. The accompanying script tests two series instead. The differential relation is a separate diagnostic for implementations that also return derivatives.

## Reproducing the numbers

Download [mellin_bubble.py](/checks/mellin_bubble.py) and run it with standard Python 3.9 or newer, with assertions enabled.

~~~text
python mellin_bubble.py
~~~

The table reports $N$ from the positive expansion at 40 bits of relative width. Values shown are midpoints rounded for display.

~~~text
t      N      midpoint
0      1      0.5000000000000
1/4    8      0.4801554634151
1     15      0.4304089409640
3     28      0.3419036239154
4     34      0.3116126200700
12    82      0.1900864990752
~~~

The code checks thirteen successive widths against factorial moments, intersects the two rational brackets at the four inputs below four, and checks that the direct routine rejects the final two requests. It also prints a floating-point reference from the inverse hyperbolic sine. The last displayed digit can differ because the stopping rule controls the enclosure before decimal formatting.

To vary the test, use a rational value such as `Fraction(7, 3)` and call `target(t, bits=60)`. The loop has an explicit budget. Failure to reach the target within that budget raises an exception.

## Scope, references and version

**Result.** For this equal-mass example the Mellin residues, geometric remainders and elementary integral describe the same dimensionless function. The five operations worth testing separately are graph reduction, scaling, sign choice, convergence guards and the final interval comparison.

The proof uses positivity, a single invariant, the powers $(2,1)$ and equal positive masses. It does not cover an ultraviolet subtraction, a massless limit or a physical boundary value across the cut. No conclusion about the complexity of higher-loop graphs follows from the term counts.

**References**

- [NIST Digital Library of Mathematical Functions, §5.12](https://dlmf.nist.gov/5.12) for Euler's beta integral and [§5.13](https://dlmf.nist.gov/5.13) for the inverse Mellin kernel.
- [V. A. Smirnov, *Some recent results on evaluating Feynman integrals*](https://arxiv.org/abs/hep-ph/0601268) for the broader use of Mellin–Barnes representations.
- [D. Kreimer, *Bananas: multi-edge graphs and their Feynman integrals*](https://doi.org/10.1007/s11005-023-01660-4) for related cut and dispersion representations.

**Version 1.0 · 29 December 2026.** Worked derivation and finite exact-arithmetic checks. The reference script was run with Python 3.11. The printed decimals carry no independent certification.

[Parameter representations](/en/notes/feynman-periods/) · [The two-dimensional threshold](/en/notes/banana-threshold/) · [Research guide](/en/research/feynman-periods/)
