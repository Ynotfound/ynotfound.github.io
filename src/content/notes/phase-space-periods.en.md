---
translationKey: phase-space-periods
lang: en
englishOnly: true
title: From a pendulum to three-particle phase space
description: An undergraduate lecture on integration domains, moving roots and the difference between a period and an observed rate.
category: MATHEMATICAL PHYSICS
tags: [Feynman periods, Phase space, Elliptic integrals]
date: 2026-12-29
order: 17
draft: false
---

[Read the PDF](/papers/phase-space-periods.pdf) · [Python check](/checks/phase-space-periods.py) · Version 1.0 · 29 December 2026

An ideal pendulum takes longer to return when it is released from a larger angle. A source with constant decay amplitude still has a nontrivial three-particle rate. Both observations can be understood by locating the endpoints of an integral before trying to evaluate it. In the first case the endpoints are turning points. In the second they are the smallest and largest invariant masses available to a pair of particles.

This lecture connects those two examples to a simple graph integral. It assumes calculus, elementary mechanics and the relativistic energy relation. We use natural units for particle kinematics. All phase-space factors refer to labeled, positive-energy particles in four spacetime dimensions unless explicitly stated otherwise.

## A numerical constant with two integration variables

Consider the unit square and the integral

$$
I=\int_0^1\!\int_0^1\frac{dx\,dy}{1-xy}.
$$

There is a singular point at the upper right corner. Expanding the denominator produces nonnegative terms on the square except at that one point, so monotone convergence justifies integration term by term. The two integrals are independent for a fixed power,

$$
I=\sum_{n\ge0}\left(\int_0^1 x^n\,dx\right)^2
=\sum_{n\ge0}\frac{1}{(n+1)^2}
=\zeta(2)=\frac{\pi^2}{6}.
$$

Each variable produces an integer denominator. The convergence of the resulting series also proves integrability at the corner. The partial sum through denominator $M$ has a positive remainder between $1/(M+1)$ and $1/M$, by comparing the tail with two integrals of $t^{-2}$.

Now replace $xy$ by $zxy$. For $|z|<1$ the geometric expansion is uniformly absolutely convergent on the square. In this disk,

$$
I(z)=\sum_{n\ge0}\frac{z^n}{(n+1)^2}
=\frac{\operatorname{Li}_2(z)}{z},\qquad I(0)=1.
$$

The same family gives a number at a fixed parameter and a function when that parameter varies. One can ask for a differential equation before evaluating either. Differentiating the power series gives

$$
\frac{d}{dz}\big[zI(z)\big]=-\frac{\log(1-z)}{z}.
$$

The apparent singularity on the right at zero is removable. The point at one is quite different. The value $I(1)$ exists, but the derivative of $zI(z)$ is unbounded as $z$ approaches one from below. A finite value at the endpoint does not imply analytic continuation through it.

## How a graph supplies a domain

An internal scalar line with Euclidean momentum $q$ and mass $m$ supplies a denominator $q^2+m^2$. For two positive denominators $A,B$ there is an elementary way to combine them,

$$
\frac{1}{AB}=\int_0^1\frac{dx}{[xA+(1-x)B]^2}.
$$

For $A\ne B$ one integration proves it. For $A=B$ the integrand is constant. In a two-line loop take $A=k^2+m_1^2$ and $B=(k-p)^2+m_2^2$. Completing the square gives

$$
xA+(1-x)B=(k-(1-x)p)^2+
xm_1^2+(1-x)m_2^2+x(1-x)p^2.
$$

The loop variable has been separated from a polynomial on a fixed interval. The integration step still has to converge or be regularized. In two Euclidean dimensions and for $M^2>0$, polar coordinates give

$$
\int_{\mathbb R^2}\frac{d^2q}{\pi(q^2+M^2)^2}
=\int_0^\infty\frac{2r\,dr}{(r^2+M^2)^2}
=\frac{1}{M^2}.
$$

For equal positive masses the two-dimensional integral therefore becomes

$$
B(Q^2)=\int_0^1\frac{dx}{m^2+x(1-x)Q^2}.
$$

At $Q^2=0$ it is $1/m^2$. On continuing $Q^2$ to $-s$ the denominator first vanishes inside the interval at $x=1/2$ and $s=4m^2$, because $x(1-x)$ has maximum $1/4$. A root outside the integration interval would not have the same immediate effect. The graph gave us a polynomial and a path, and the threshold calculation used both.

## A mechanical period without the small-angle approximation

Let the pendulum have length $\ell$, gravitational acceleration $g$ and maximum angle $0<\theta_0<\pi$. Conservation of energy per unit mass gives

$$
\tfrac12\ell^2\dot\theta^2+g\ell(1-\cos\theta)
=g\ell(1-\cos\theta_0).
$$

The motion from the lowest point to the turning point occupies one quarter of the period. Solving for the positive angular velocity and integrating gives

$$
\frac{T}{4}=\sqrt{\frac{\ell}{2g}}
\int_0^{\theta_0}\frac{d\theta}{\sqrt{\cos\theta-\cos\theta_0}}.
$$

Write $k=\sin(\theta_0/2)$ and put $\sin(\theta/2)=k\sin\varphi$. The square root in the denominator becomes $\sqrt2 k\cos\varphi$. The differential contributes $2k\cos\varphi/\sqrt{1-k^2\sin^2\varphi}$. Cancellation gives

$$
T=4\sqrt{\ell/g}\,K(k),\qquad
K(k)=\int_0^{\pi/2}\frac{d\varphi}{\sqrt{1-k^2\sin^2\varphi}}.
$$

A convention matters here. We write $K$ as a function of the modulus $k$. A library using the parameter $m$ expects $m=k^2$. For a release angle of $60$ degrees the two inputs would be $1/2$ and $1/4$.

For fixed $k_0<1$ the binomial series converges uniformly for $|k|\le k_0$. Using integration by parts to reduce the even powers of sine gives

$$
\frac{2K(k)}{\pi}=\sum_{n\ge0}
\left(\frac{\binom{2n}{n}}{4^n}\right)^2 k^{2n}
=1+\frac{k^2}{4}+\frac{9k^4}{64}+\cdots.
$$

In particular the first relative correction to the small-amplitude period is $\theta_0^2/16$ for angles measured in radians. At the opposite extreme $k\to1$, the integrand increases toward $1/\cos\varphi$. Its integral diverges logarithmically at $\pi/2$. This is the slow approach to the upright unstable equilibrium.

## What four roots contribute

The substitution $t=\sin\varphi$ puts the mechanical integral in the form

$$
K(k)=\int_0^1\frac{dt}{\sqrt{(1-t^2)(1-k^2t^2)}}.
$$

For $0<k<1$ the four roots are $-1/k,-1,1,1/k$. Imagine taking two sheets of the complex $t$-plane, one for each choice of the square root. Going once around a simple root changes sheets. On the compactified double cover there are four simple branch points. The Riemann–Hurwitz formula gives $2-2g=2\cdot2-4=0$, hence genus one. This is why the integral belongs to elliptic geometry.

The mechanical interval is a segment of a real path on that curve. Reflection and return on the other sheet turn suitable segments into a closed cycle. The construction specifies more than a list of zeros. It also specifies a differential, a branch and an integration path. When two roots meet, the smooth genus-one description has to be reconsidered.

## The two-particle normalization

Now take a parent particle with $P^2=s$ in its rest frame and positive daughter masses $m_a,m_b$. Use the measure

$$
d\Phi_n=(2\pi)^4\delta^{(4)}\left(P-\sum_i k_i\right)
\prod_i\frac{d^3\mathbf{k}_i}{(2\pi)^3\,2E_i}.
$$

For two daughters the spatial delta function sets their momenta opposite. Let the common magnitude be $p$. Integrating the angles leaves

$$
\Phi_2=\frac{1}{4\pi}\int_0^\infty
\frac{p^2\,dp}{E_a E_b}\,
\delta(\sqrt{s}-E_a-E_b).
$$

At the energy-conserving root, $d(E_a+E_b)/dp=p\sqrt{s}/(E_aE_b)$. The delta function supplies the inverse of this derivative. Solving the energy relation gives

$$
p_*=\frac{\sqrt{\lambda(s,m_a^2,m_b^2)}}{2\sqrt{s}},
\qquad
\lambda(x,y,z)=(x-y-z)^2-4yz.
$$

Thus $\Phi_2=p_*/(4\pi\sqrt{s})=\sqrt{\lambda(s,m_a^2,m_b^2)}/(8\pi s)$ above threshold. The root must have positive energies. Merely obtaining a nonnegative discriminant could also select an unphysical region below the difference-of-masses point.

## The three-particle integral

For three daughters set $q=k_1+k_2$ and $t=q^2$. Insert the identity that integrates over $q$ with a four-dimensional delta function fixing this sum, then insert $\int dt\,\delta(t-q^2)=1$. The positive-energy part of the $q^0$ integration contributes $1/(2E_q)$. Matching the remaining powers of $2\pi$ to the two two-body measures gives

$$
d\Phi_3(P)=\frac{dt}{2\pi}\,
d\Phi_2(P;q,k_3)\,d\Phi_2(q;k_1,k_2).
$$

With unit weight both sets of angles can be integrated. The pair must have mass at least $m_1+m_2$, while the parent must have enough energy left for particle three. Consequently

$$
\Phi_3(s)=\frac{1}{128\pi^3s}
\int_{(m_1+m_2)^2}^{(\sqrt{s}-m_3)^2}
\frac{\sqrt{\lambda(s,t,m_3^2)\lambda(t,m_1^2,m_2^2)}}{t}\,dt.
$$

Take $s>(m_1+m_2+m_3)^2$ with all three masses positive. Define $a=(m_1-m_2)^2$, $b=(m_1+m_2)^2$, $c=(\sqrt{s}-m_3)^2$ and $d=(\sqrt{s}+m_3)^2$. On $[b,c]$ the radicand is $(t-a)(t-b)(c-t)(d-t)$, and the positive square root is required by the measure. Again we have a double cover with four distinct roots. The differential is now proportional to $y\,dt/t$ instead of $dt/y$. The common genus does not identify the two integrals.

## A threshold estimate that keeps the normalization

As the available kinetic energy tends to zero, $b$ and $c$ coalesce. Put $\delta=c-b$ and $t=b+\delta u$. The two vanishing factors contribute $\delta\sqrt{u(1-u)}$ and the differential contributes another $\delta$. The remaining factor tends uniformly to $\sqrt{(b-a)(d_0-b)}/b$, where $d_0$ denotes $d$ at threshold. Since $\int_0^1\sqrt{u(1-u)}\,du=\pi/8$, we obtain

$$
\Phi_3(s)\sim
\frac{\delta^2\sqrt{(b-a)(d_0-b)}}{1024\pi^2s_0 b},
\qquad s_0=(m_1+m_2+m_3)^2.
$$

For three equal masses $m$, write $\sqrt{s}=3m+Q$. Then $\delta=4mQ+Q^2$, $b=4m^2$ and $d_0=16m^2$. The result reduces to $\Phi_3\sim Q^2/(192\sqrt3\,\pi^2)$. The measure has mass dimension two as required. This estimate assumes positive masses. A zero mass can cause another pair of roots to collide, and uniformity of the remaining factor would require a new argument.

## An independent limit and a numerical exercise

Set all masses to zero directly in the two-body factorization. The pair measure is $1/(8\pi)$ and the outer measure is $(s-t)/(8\pi s)$. Integrating from zero to $s$ gives $\Phi_3=s/(256\pi^3)$. This elementary limit is a sensitive test of a missing factor of $2\pi$.

For positive masses, use $t=b+(c-b)\sin^2\varphi$ in the numerical integral. It smooths the square-root behavior at both endpoints. The accompanying program checks the pendulum series against quadrature, repeats the phase-space integral with each possible spectator, and shows the equal-mass threshold ratio approaching one. Spectator independence is a stronger check than repeating the same quadrature at a finer resolution because both the integration interval and the quartic change.

A decay rate would further include a flux factor, the squared matrix element and, when appropriate, a symmetry factor. A weighted observable may suppress a contribution visible in the full geometry. The derivation here fixes the phase-space measure. It makes no minimal-order or transcendence claim about every observable on the curve.

## Reading and sources

This English edition follows the square integral, pendulum and three-body sections of the author's undergraduate lecture on Feynman periods. The two-line parameter integral supplies a bridge between the examples. The numerical exercises and threshold expansion are included to make the conventions testable.

- S. Weinberg, *The Quantum Theory of Fields*, Volume I, Cambridge University Press, 1995, Chapter 3, for relativistic state normalization and rates.
- E. Byckling and K. Kajantie, *Particle Kinematics*, Wiley, 1973, for invariant phase space and its factorization.
- NIST Digital Library of Mathematical Functions, [Chapter 19](https://dlmf.nist.gov/19), for elliptic integrals, moduli and limiting cases.
- S. Bloch and P. Vanhove, [The elliptic dilogarithm for the sunset graph](https://arxiv.org/abs/1309.5865), for the relation between graph integrals and elliptic curves in a different dimension.
