---
translationKey: weil-windows
lang: en
englishOnly: true
title: "What a finite Weil window certifies"
description: "Finite support certificates, a tail estimate and a gap in the proposed test family. These bounds do not establish the Riemann hypothesis."
category: "NUMBER THEORY"
tags: ["Weil positivity", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/weil-windows.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 4 pages in the PDF

**Abstract.** A finite matrix, a whole support window and the unrestricted Weil criterion are three distinct verification targets. We compare the finite-bandwidth manuscript with the certificates at half-widths 0.98 and 1. The analytic estimate that connects a residual Gram matrix to an infinite tail is given explicitly. A support inconsistency in the proposed countable test family is isolated. The recorded interval bounds are inputs to this review and have not been independently rerun. No proof of the Riemann hypothesis is asserted.

## Two length conventions

The finite-bandwidth notes use $I_L=(-L/2,L/2)$ while the later certificates label a support window by its half-width. Write $H$ for the latter. Thus the certificate headed width one concerns $[-1,1]$ and must be compared with $L=2$. With $X=\exp L$, use

$$
 h_f(z)=\int_{\mathbb R}f(u)e^{izu}\,du,\qquad
 \gamma_\rho=(\rho-1/2)/i,\qquad
 \mathcal W(f,g)=\sum_\rho m_\rho h_f(\gamma_\rho)
 \overline{h_g(\overline{\gamma_\rho})}.
$$

Here the sum is over distinct nontrivial zeros with multiplicity $m_\rho$. The conjugation inside the second transform is important. A pair $\rho=1/2+y+i\gamma$ and $1-\bar\rho$ gives the two frequencies $\gamma-iy,\gamma+iy$. Writing the two evaluations as $u,v$, their combined quadratic contribution for common multiplicity $m$ is

$$
 2m\Re(u\bar v)=\tfrac m2(|u+v|^2-|u-v|^2).
$$

A negative direction for this pair does not establish a negative direction of the complete sum. On the critical line each term is a nonnegative absolute square. The converse for the unrestricted family uses the Weil positivity criterion.

## How support enters the explicit formula

In the normalization of the August manuscript the form on smooth functions compactly supported in $I_L$ is the integral of $h_f\overline{h_g}$ against $\nu_X=\mu+\Pi_X+P_X$, where

$$
\begin{aligned}
 \mu(t)&=\frac{\Re\psi(1/4+it/2)-\log\pi}{2\pi},\\
 \Pi_X(t)&=\frac1{2\pi(1/4+t^2)}
 +\frac1\pi\Re\frac{X^{1/2+it}-1}{1/2+it},\\
 P_X(t)&=-\frac1\pi\sum_{n\le X}\frac{\Lambda(n)}{\sqrt n}\cos(t\log n).
\end{aligned}
$$

Here $\psi$ is the logarithmic derivative of the gamma function and $\Lambda$ is the von Mangoldt function. The finite prime sum is a shift operator after Fourier inversion. A shift by more than the diameter cannot meet the original support. For $H=1$ the cutoff is $e^2$, so only $2,3,4,5,7$ contribute. In particular the prime power 4 is required and the integer 6 contributes zero.

For fixed $L$ set $\|f\|_D=\|f\|_1+\|f''\|_1$. Two integrations by parts bound $|h_f(t)|$ by $2\|f\|_D/(1+t^2)$. The quantity $J_L=\int|\nu_{e^L}(t)|(1+t^2)^{-2}dt$ is finite because the gamma term grows logarithmically and the prime sum is finite. Polarizing the difference gives

$$
 |\mathcal W(f,f)-\mathcal W(g,g)|
 \le4J_L(\|f\|_D+\|g\|_D)\|f-g\|_D .
$$

This supplies the norm in which a density argument would have to work. If an input has energy $-\eta$, approximating it with error $d$ satisfying $4J_L d(2\|f\|_D+d)<\eta/2$ preserves a strict negative sign.

## A support issue in the proposed countable family

The earlier text asks for a function $\phi_L\in C_c^\infty(I_L)$ strictly positive everywhere on $I_L$, then uses its integer-frequency modulations as tests. A compact subset of an open bounded interval has positive distance from its ends. Such a function must vanish near both endpoints, contradicting the stipulated positivity. This affects the step that divides an arbitrary test function by a single fixed $\phi_L$.

The intended reasoning can be located precisely. If $f/\phi_L$ is smooth and zero near the endpoints, its periodic Fourier sums converge in $C^2$ and multiplication by the fixed smooth factor yields convergence in the preceding norm. The difficulty is guaranteeing that premise for every $f$ in the proposed test space. The finite interval calculations below use Legendre cores and separate estimates for a form domain. They do not certify this choice of smooth test family. The original theorem statement is therefore held for correction and review.

## The finite core needs a residual test

Let $Q$ be the Hermitian form on one parity sector. Choose an orthogonal splitting into a finite core and its complement, write the core vector as $f=\sum x_i f_i$, and let $g$ belong to the complementary form domain. The basis within the core need not be orthonormal. Define $E_{ij}=Q(f_i,f_j)$ in the matrix convention $Q(f)=x^*Ex$. Suppose the projected physical actions are represented by vectors $r_i$ in the tail Hilbert space. Their Gram matrix $G$ satisfies $\|\sum x_i r_i\|^2=x^*Gx$.

If $Q(g)\ge\beta\|g\|^2$ with $\beta>0$, complete the square in the coupling term to obtain

$$
 Q(f+g)\ge x^*Ex-\frac{x^*Gx}{\beta}.
$$

Consequently $E>0$ and $G<\alpha\beta E$ for $\alpha<1$ imply strict positivity for nonzero core coordinate. A pure tail uses the floor directly. The argument requires control of the *full* projected actions, including errors made in approximating them. A Cholesky factorization of the core alone supplies no bound on $G$. Freezing a rounded triangular basis transformation is legitimate only if every resulting cross term is evaluated in those coordinates.

## Estimating the high degrees

The unit-window record bounds the prime-shift norm by a weighted Schur test. Positive cell weights are assigned to the interval, with zero extension outside. Each signed shift of a cell reaches at most two target cells. Taking the maximum possible weight bounds the shifted value. Summing the weighted row inequalities and using symmetry supplies the operator norm bound reported below.

For the gamma tail, let $w=xj_n(x)$ with $j_n$ the spherical Bessel function. It begins positive and increasing, and satisfies $w''=(n(n+1)/x^2-1)w$ below the turning point. Positivity continues on that range. With $u=j_n/x^n$, integration of the differential equation gives

$$
 u'(x)=-x^{-2n-2}\int_0^x t^{2n+2}u(t)\,dt
 \le -xu(x)/(2n+3).
$$

The inequality follows since the integral first shows that $u$ decreases. Integrating the logarithmic inequality from zero and using the initial coefficient gives

$$
 j_n(x)\le \frac{x^n}{(2n+1)!!}
 \exp\left(-\frac{x^2}{2(2n+3)}\right).
$$

The source takes ratios at degrees $n+2$ and $n$ to majorize the parity tail, then integrates the squared envelope against the deficit of the increasing gamma multiplier below the chosen cutoff. The cellwise upper bound uses the left endpoint for the decreasing exponential and the nonnegative deficit. The cutoff must remain within the proven range. The first omitted degrees 126 and 127 exceed the corresponding cutoffs 118 and 119.

## Reading the archived certificates

At $H=0.98$ the prime-shift bound is 1.944535. The recorded even and odd floors are 0.79109910820513 and 0.80079234, with residual ratio caps 0.9 and 0.756219. At $H=1$ the shift bound is 1.950332. The 63 even degrees run from 0 through 124 and the 63 odd degrees from 1 through 125. The record gives a floor above 0.97641 for the even tail and above 0.98414 for the odd tail after the odd pole loss.

For the unit even sector the actual matrix comparison uses $G<0.9\cdot0.75E$. The weaker floor 0.75 suffices. Keeping these numbers distinct avoids mistaking a sufficient comparison parameter for the computed tail floor. For the odd sector the test reads $G<0.679978\cdot0.98414E$. Thus the respective retained core fractions in the square-completion argument are at least 0.1 and 0.320022 using those conservative floors. Reflection invariance makes the mixed parity term vanish.

## Limits of the evidence

The interval computations require the recorded cell brackets, the Bessel estimates, the two residual comparisons and control of the analytic action errors. A reload of a frozen core checks that matrix only. It cannot reproduce quadrature or the residual inequalities. A check of file identity cannot establish numerical correctness.

The finite-window report concerns the logarithmically weighted Fourier form domain at specified supports. Passing from a fixed window to arbitrarily large supports would require new bounds or a justified transfer argument. The finite results supply neither. A separate reconstruction project with imported estimates is outside this article and is not used to upgrade its status.
