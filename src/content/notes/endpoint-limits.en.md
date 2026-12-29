---
translationKey: endpoint-limits
lang: en
englishOnly: true
title: When may a limit pass through an integral?
description: A family of polynomial peaks vanishes at every point. Its integrals can vanish, stay positive or grow. An endpoint estimate distinguishes the three cases.
category: MATHEMATICS
tags: [Real analysis, Convergence, Asymptotics]
date: 2026-12-29
order: 8
draft: false
---

**Abstract.** A sequence of continuous functions can converge to zero at every point of a closed interval while its integrals approach one. We find the missing mass in a strip of width proportional to the reciprocal of the index. An exact polynomial integral, an endpoint estimate and a rescaled limit give three ways to see the same transition. We also quantify what a fixed quadrature rule misses.

[Read the PDF](/papers/endpoint-limits.pdf) · [Run the exact checks](/checks/endpoint_limits.py) · Version 1.0 · 29 December 2026

## A peak with zero at both ends

For integers $n\ge 1$ consider the polynomial

$$
f_n(x)=n^2x^n(1-x),\qquad 0\le x\le1.
$$

Both endpoint values are zero. At every fixed interior $x$, the ratio $f_{n+1}(x)/f_n(x)$ tends to $x<1$, so the values eventually decrease at least geometrically. The pointwise limit on the entire interval is zero.

Direct integration gives a surprise,

$$
\int_0^1 f_n(x)\,dx
=\frac{n^2}{(n+1)(n+2)}\longrightarrow1.
$$

The derivative vanishes in the interior only at $x_n=n/(n+1)$. At that point the height is

$$
\frac{n^2}{n+1}\left(\frac{n}{n+1}\right)^n
\sim\frac ne.
$$

The peak moves as it grows. Evaluating the limit at the endpoint cannot see it. To decide whether the integral detects it, we need to measure an interval whose width changes with $n$.

## A criterion near one endpoint

Suppose $g_n$ is nonnegative and continuous on $[0,1]$, and converges uniformly to zero on every $[0,1-\delta]$ for fixed $0<\delta<1$. Then $\int_0^1g_n\to0$ holds exactly when

$$
\lim_{\delta\downarrow0}\limsup_{n\to\infty}
\int_{1-\delta}^1 g_n(x)\,dx=0.
$$

**Proof.** Necessity follows by comparing the end strip with the entire integral. For sufficiency, choose the strip so that its limiting upper mass is less than $\varepsilon/3$. Eventually the strip contributes less than $2\varepsilon/3$. Uniform convergence on the remaining interval makes its contribution less than $\varepsilon/3$. Add the bounds.

The order of limits matters. Shrinking the strip first gives zero for every single continuous function, regardless of what the sequence does. For the opening example the interior contribution is bounded by $n^2(1-\delta)^n$. Every fixed strip therefore receives limiting mass one, however narrow we make it.

For signed functions the same strip estimate applied to absolute values is sufficient. Cancellation can make it stronger than necessary for convergence of the signed integrals.

## Varying the height

Fix a positive integer $b$ and a real $a$. Put

$$
g_n(x)=n^a x^n(1-x)^b.
$$

As before, the functions tend to zero pointwise and uniformly away from one. To evaluate their mass let $J_{n,b}$ be the integral without $n^a$. Integrating $x^n$ and differentiating $(1-x)^b$ leaves no boundary term for $b\ge1$, giving

$$
J_{n,b}=\frac{b}{n+1}J_{n+1,b-1},
\qquad J_{n,0}=\frac1{n+1}.
$$

After $b$ steps we have the exact formula

$$
\int_0^1 g_n(x)\,dx
=\frac{b!\,n^a}{\prod_{j=1}^{b+1}(n+j)}.
$$

Factor $n$ out of each denominator. The remaining finite product of $1+j/n$ tends to one, so the integral is asymptotic to $b!\,n^{a-b-1}$.

**Three outcomes.** The integral tends to zero for $a<b+1$, to $b!$ at equality and to infinity for $a>b+1$. Only the first case allows us to integrate the pointwise limit and recover the limiting integral.

## An integrable bound below the transition

The preceding formula uses exact integration. A bound can justify the exchange even when an extra bounded factor makes exact integration inconvenient.

Set $y=1-x$. For $a>0$, use $(1-y)^n\le e^{-ny}$ and maximize $u^a e^{-u}$ over $u\ge0$. Its maximum occurs at $u=a$. Thus for $0<y<1$,

$$
g_n(1-y)\le (a/e)^a y^{b-a}.
$$

When $a<b+1$, the exponent $b-a$ exceeds $-1$. Integrating the upper bound over $0<y<\delta$ gives

$$
(a/e)^a\frac{\delta^{b+1-a}}{b+1-a},
$$

which tends to zero uniformly in $n$. For $a\le0$, the simpler bound $y^b$ suffices. This proves the endpoint criterion throughout the subcritical range. In Lebesgue integration the same estimates supply a dominating function for the dominated convergence theorem.

At the critical exponent our estimate becomes proportional to $1/y$. Failure of one estimate alone would leave open the possibility of a better one. The nonzero limiting mass already rules out any integrable common majorant by dominated convergence.

## Finding the missing mass

At $a=b+1$ set $u=n(1-x)$. The Jacobian removes the last factor of $n$. The integral becomes

$$
\int_0^n u^b(1-u/n)^n\,du.
$$

Extend the integrand by zero for $u>n$. At fixed $u$ it tends to $u^b e^{-u}$ and is bounded by that same function. This majorant is integrable on the half-line. Integration by parts $b$ times gives its integral as $b!$. Dominated convergence now works in the new coordinate.

For fixed $c>0$ the strip $1-c/n\le x\le1$ corresponds to $0\le u\le c$ once $n\ge c$. At $b=1$ its limiting mass is

$$
\int_0^c u e^{-u}\,du=1-(1+c)e^{-c}.
$$

At $c=1$ this is only about $0.2642$. At $c=5$ it is about $0.9596$. The peak location alone does not tell us how wide the integration window should be.

The change of variable also gives a finite-$n$ bound. For $n\ge c$ and $b=1$, the mass outside the strip is at most $(1+c)e^{-c}$ by integrating the majorant over $[c,\infty)$.

## What a fixed quadrature rule sees

Fix finitely many nodes $x_j$ and weights $w_j$ independent of $n$. For the original $f_n$, pointwise convergence and finite addition imply

$$
Q(f_n)=\sum_{j=1}^m w_j f_n(x_j)\longrightarrow0.
$$

The absolute error tends to one. Even a rule that includes the endpoint samples a zero there. This argument applies to any fixed finite rule, regardless of its exactness on low-degree polynomials.

As a concrete example, use the trapezoidal rule on a uniform grid with eight subintervals. The last interior point is $7/8$. All weights are nonnegative and add to one, so

$$
0\le Q(f_n)\le n^2(7/8)^n.
$$

At $n=128$ this upper bound is already less than $1/1000$, while the true integral exceeds $97/100$. Both comparisons can be made with integers.

A useful response is to integrate in $u$ and choose a cutoff using the tail estimate. The remaining finite-interval quadrature error still needs its own control. The tail bound alone does not certify an entire numerical method.

## An independent polynomial check

Expand $(1-x)^b$ before integrating. For an upper endpoint $r\in[0,1]$ the result is

$$
\int_0^r g_n(x)\,dx
=n^a\sum_{k=0}^b
\frac{(-1)^k\binom bk r^{n+k+1}}{n+k+1}.
$$

At $r=1$ this gives an independent finite sum to compare with the product formula. For $r=1-c/n$, subtract the sum from the full integral to isolate the strip mass. In both calculations the terms can nearly cancel. The sample code uses rational numbers for integer exponents and rational endpoints.

For $b=1$, divide the mass below $r$ by the full mass. Simplifying the two terms in the sum gives

$$
r^{n+1}\bigl[1+(n+1)(1-r)\bigr].
$$

Taking $r=1-5/n$ shows that the fraction outside the strip tends to $6e^{-5}$. This checks the rescaled calculation without extending an integrand to the half-line. The program compares both finite expressions before taking any limit.

## Reproducing the checks

Download [endpoint_limits.py](/checks/endpoint_limits.py) and run with Python 3.9 or later, standard library only, assertions enabled.

~~~text
python endpoint_limits.py
72 full integrals, 8 strip checks
fixed grid below 1/1000, integral above 97/100
~~~

The test uses four values of $b$, three integer heights around each critical exponent and six indices. For the strips it checks $c=1,5$ at four indices. The quadrature comparison uses exact weights. No floating-point evaluation is needed.

The proofs apply to each fixed positive integer $b$ and real $a$. The code tests finitely many instances. A varying exponent or a sign-changing family would require a fresh bound.

**Reading**

- G. B. Folland, *Real Analysis*, second edition, Wiley, 1999, Theorem 2.24 on dominated convergence.
- [NIST Digital Library of Mathematical Functions, §5.12](https://dlmf.nist.gov/5.12), Euler's beta integral, for the product formula.
- [A Mellin check for a massive bubble](/en/notes/mellin-bubble/) uses a different endpoint estimate to justify an expansion at its radius of convergence.

**Version 1.0 · 29 December 2026.** Expository note with an exact finite check. [All notes](/en/notes/)
