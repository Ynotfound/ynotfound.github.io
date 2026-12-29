---
translationKey: fixed-gram-power
lang: en
englishOnly: true
title: "Two variations for a fixed Gram power"
description: "Two variations test a joint cancellation at fixed positive Gram power. The conclusion depends on the physical contours and subtraction estimates."
category: "FEYNMAN INTEGRALS"
tags: ["Gram determinants", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/fixed-gram-power.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 5 pages in the PDF

**Abstract.** We reconstruct the argument of the 1 December joint Gram report. Two seven-line contributions and one genuine six-line contact share a dimension shift. A central elliptic variation sees only two independent rows. A second operation, transport from a physical angular endpoint followed by variation at the centre, tests the remaining combination. The reduction to rational coefficients before taking the endpoint loop is essential. The conclusion about complete Laurent coefficients is conditional here on the original causal-chain, forest and irreducibility inputs itemized below.

## Three integrals in one routing

Use all-incoming lightlike momenta with sum zero, $q=p_1+p_2$, $s=q^2$, $t=(p_1+p_3)^2$, $a=1+2t/s$. Fix $0<|a|<1$, squared mass $M>0$, scale $\mu$ and integer $j\ge1$. The denominators with common positive prescription are

$$
\begin{aligned}
 A_1&=k_1^2,& A_4&=(k_1-p_1)^2,& A_6&=(k_1-q)^2,\\
 A_2&=k_2^2-M,& A_8&=(k_2-q-p_3)^2-M,\\
 A_3&=(k_1-k_2)^2-M,& A_7&=(k_1-k_2+p_3)^2-M .
\end{aligned}
$$

Write $v=(k_1+p_3)^2$, $C=v(v+s)-vA_1-vA_6+A_1A_6$. This polynomial must be used off the cut too. Use the unit propagator integral $I_d$ with measure $\exp(\gamma_E\epsilon)(\mu^2)^\epsilon d^dk/(i\pi^{d/2})$ per loop. In dimension $4+2j-2\epsilon$ denote the integrals with insertions $1,C^j,A_4$ by $J_7,J_C,J_6$. The last really cancels $A_4$. Write $j_i=[\epsilon^0]J_i$.

All comparisons concern nonsingular energy germs modulo ordinary multiple polylogarithms with algebraic arguments, letters and prefactors, with fixed constants allowed. Coefficients may belong to a finite algebraic extension of $\mathbb C(s)$. Specializing $s$ before applying this test would destroy the distinction.

## The light cut and the angular split

In the window $0<s<M$ the cited cut analysis selects $A_1,A_6$ with positive energies. Write $z$ for the outgoing angular cosine and $x=az+\sqrt{(1-a^2)(1-z^2)}\cos\phi$ for the incoming cosine. On this cut $A_4=-s(1-x)/2$ and $C=-s^2(1-z^2)/4$. The remaining box is the entire simplex integral

$$
 B=\exp(\gamma_E\epsilon)(\mu^2)^\epsilon\Gamma(2-j+\epsilon)
 \int_{\Delta_3} F_b^{j-2-\epsilon}d^3\alpha ,
\quad F_b=M+\frac{s}{2}\big((1-z)\alpha_0\alpha_2+(1+z)\alpha_1\alpha_3\big).
$$

Reflection reduces the calculation to $a>0$. Let $w=z^2$, $\alpha_j=(1/2)_j/j!$, $Q_0=1/|a-z|$. The azimuthal average has the recursion

$$
 Q_j=\frac{-(a-z)^2Q_{j-1}+(1-az)\alpha_{j-1}(1-w)^{j-1}}{1-a^2},
 \qquad W_j=Q_j/\alpha_j .
$$

It comes from dividing the angular numerator $\sin^{2j}\phi$ by $1-x$ after extracting $(1-w)^j$. The absolute value at level zero forces separate polynomials $W_L,W_R$ on the two sides of $a$. Define $U_i$ by integrating $[\epsilon^0]B$ from $-1$ to 1 with weights $W_j,(1-w)^j W_j,(1-w)^j$ respectively. The source cut normalization modulo ordinary functions is $\operatorname{Disc} j_i=L_i U_i$ with

$$
 L_7=\frac{-2i\pi s^{j-1}}{4^j j!},\qquad
 L_C=L_7(-s^2/4)^j,\qquad L_6=\frac{i\pi s^j}{4^j j!}.
$$

For $j\ge2$ the box pole has polynomial residue since the integrand then contains $F_b^{j-2}$. Its angular corrections at fixed angle produce ordinary terms. The extension of this observation to all negative coefficients and UV forests uses the earlier endpoint analysis. It is needed when returning from the cut to the original functions.

## Inverting before combining columns

The box is even in $z$. Fold onto $z\ge0$ with an overall factor two and write $P_j=\operatorname{even}(W_L)$, $J=(W_R-W_L)/2$, $E_j=\operatorname{even}(J)$. The first folded weight is $P_j+\mathbf1_{z>a}J$. The second has the extra factor $(1-w)^j$, the third is smooth. Subtracting the two recurrences gives

$$
 J=\frac{(-1)^j(z-a)^{2j-1}}{(1-a^2)^j\alpha_j}.
$$

All even coefficients of this polynomial have the same nonzero sign for positive $a$. Also $P_j(1)=-J(1)\ne0$ by the endpoint zeros of the two branches.

Set $\delta=1+16M/s$, $y^2=(1-z^2)(\delta-z^2)$ and $\theta=s\partial_s$. The common mass reduction uses $\mathcal L=\prod_{r=0}^{j-1}(j-2-r-\theta)$. Acting on an individual $U_Q$ it gives $(-1)^jM^j$ times the angular integral of $F_b^{-2}$ plus a polynomial from the box pole. The identity

$$
 \mathcal L(s^{j-2}f(\delta))=(16M)^j s^{-2} f^{(j)}(\delta)
$$

follows by applying the factors successively using $\theta\delta=-(\delta-1)$. Thus the homogeneous freedom is $s^{j-2}$ times a polynomial of degree below $j$ in $\delta-1$, rational at fixed mass. Invert for each column separately. Applying this differential operator to an energy-dependent combination would differentiate the unknown coefficients.

## What the two physical variations supply

The source changes simplex variables to $\alpha_{0,1}=u(1\pm V)/2$, $\alpha_{2,3}=(1-u)(1\pm W)/2$. With $C_u=su(1-u)/4$, $T=M+C_u(1-z^2)$, one has $F_b=T+C_u(V-z)(W-z)$ and $\partial_V\partial_W\log F_b=C_u T/F_b^2$. Taking the four corners therefore leaves a logarithmic numerator over $T$. Its central pinch occurs at $u=1/2,z=0,s=-16M$. The original contour argument, including a possible half-integer branch when $a=1/2$, uses half the difference after two circuits. With the inner real cycle $\gamma$ the normalized central readings are proportional to

$$
 \oint_\gamma (\delta-w)^j (P_j,(1-w)^jP_j,(1-w)^j)\frac{dz}{y}.
$$

The common factor is $(-1)^j16\pi^2s^{j-2}/(16^j(1/2)_j)$. Indeed differentiating the weighted integral $j$ times removes the extra power and gives $(1/2)_j$. Earlier boundary terms vanish and the last integrand is integrable.

At $s_a=-16M/(1-a^2)$ the jump of the piecewise weight gives the relative integral from $\sqrt\delta$ to $a$ of $J_Q(z)(z^2-\delta)^{j-1/2}/\sqrt{1-z^2}$. Transport towards zero along $0<\delta<a^2$. The odd part is regular after $w=z^2$. For the even part expand near zero and integrate the moments $I_n=\int_{\sqrt\delta}^b z^{2n}dz/\sqrt{z^2-\delta}$ for fixed $b<a$. Integration by parts gives

$$
 I_n=\frac{b^{2n-1}\sqrt{b^2-\delta}}{2n}
 +\frac{(2n-1)\delta}{2n}I_{n-1},
\quad I_0=\log(b+\sqrt{b^2-\delta})-\tfrac12\log\delta .
$$

Reading the logarithmic coefficient by a central circuit yields the second row family, with weights $(E_j,(1-w)^j E_j,0)$ and twice the preceding common factor. Identifying the relative integral with the actual causal variation relies on the endpoint contour results in the original report.

## A rank argument valid at fixed positive power

For $S=(1-w)(\delta-w)$ reduce each polynomial weight, including $(\delta-w)^j$, modulo $2wS h'+(S+wS')h$. This is the exact differential $d(zhy)$ in units $dz/y$. A monomial of degree $n$ in $h$ gives leading coefficient $2n+3$ at degree $n+2$. Successive subtraction leaves coefficients of $1,w$ and hence two rational matrices with three columns.

The central matrix has rank two. Compare the first and third columns on the intervals $(0,\sqrt\delta)$ and $(\sqrt\delta,1)$ with fixed phases. As $\delta$ tends to one from below, the outer ratio of the contact integral to the first is bounded by a constant times $(1-\delta)^j$ because $P_j(1)\ne0$. Inside, the first integral stays bounded and the contact integral tends to a positive multiple of $\int_0^1(1-z^2)^{2j-1}dz$. A common proportionality is impossible. For the endpoint matrix the ratios of the second to first column on these intervals are positive weighted averages of $(1-w)^j$. One lies strictly above $(1-\delta)^j$ and the other below, since $E_j$ has fixed sign. The first two columns are independent. The auxiliary second cycle serves only to test the polynomial remainders.

Assume the cited finite-cover irreducibility result for the actual inner period. A candidate ordinary combination must then lie on the central kernel line. Its generator $n$ can be taken rational by crossing the rows. Divide out the common algebraic scalar before taking one endpoint circuit. Otherwise a covering loop might erase the half-integer branch. The second matrix forces $n_7=n_C=0$, and the central contact column then forces $n_6=0$.

For $j=2,a=1/3$ the recorded central null vector is

$$
 \left(1,-\frac{\delta+23}{3(\delta-1)^2},
 -\frac{(\delta-5)(\delta+5)}{3(\delta-1)^2}\right).
$$

Its first endpoint remainder is $-\delta(3\delta^4+370\delta^3-1032\delta^2+398\delta-123)/(210(\delta-1)^2)$, a nonzero rational function. The original graph coefficients must be divided by the respective $L_i$.

## Returning to the regulator

Let $G$ be the Gram determinant of the negatives of the two-loop transverse dot products relative to $\operatorname{span}(p_1,q,p_3)$ and $H$ the corresponding determinant in the extra HV directions. For $P=1,C^j,A_4$ take numerator terms $P(f_PG^j+g_PH^j)$. The cited Gaussian identities give a common multiplier $(1/2-\epsilon)_j(-\epsilon)_j$ and effective coefficients

$$
 \chi_P=f_P-\frac{1+2\epsilon}{2j-1-2\epsilon}g_P .
$$

The multiplier has a simple zero. Given the forest and independence assumptions above, the first nonordinary order is $1+\min_P\operatorname{ord}_\epsilon\chi_P$ unless all vanish identically. A window through $Q$ is ordinary precisely when every $\chi_P=O(\epsilon^Q)$. For regular coefficients truncated modulo $\epsilon^Q$, each pair maps surjectively to one effective coefficient, giving rank and nullity $3Q$ each. An ordinary remainder may survive subtraction even on the protected line.

This reconstruction uses the 1 December report's dependencies R266, R282 and R306–309 for actual cycles, endpoint estimates and subtraction. These upstream claims have not been independently certified here. No conclusion is drawn for $a=0$, unequal masses, mixing different Gram powers or isolated higher coefficients beyond the onset.
