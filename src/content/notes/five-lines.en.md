---
translationKey: five-lines
lang: en
englishOnly: true
title: "A five-line integral on its causal sheet"
description: "From the squared propagator and the original simplex to a finite word formula, its integration constants and a transported contour."
category: FEYNMAN PERIODS
tags: ["Physical periods", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/five-lines.pdf
draft: false
---

Version 0.1 · Part 2 of 11 · 6 pages in the PDF

[Series contents](/en/research/feynman-periods/#physical-periods-of-feynman-graphs) · [Collected edition, 63 pages](/papers/physical-periods.pdf#page=8)

**Abstract.** A squared massive propagator in a two-loop light-by-light integral provides a useful test of what a finite polylogarithmic representation must specify. We integrate three variables on the original positive domain and rationalize the remaining two square roots on a single interval. Divisors of rational functions give the letters and an interior base point fixes the constants. The Euclidean formula has weight at most three. We track the lift of the contour beyond a physical threshold and give a numerical check that can be run directly from the initial integral.

## The precise input

Let four null momenta be incoming with sum zero, $Q=p_i+p_j+p_k$, $s=(p_i+p_j)^2$, $t=(p_j+p_k)^2$. Set $M=m^2>0$, $S=s/M$ and $T=t/M$. In $D=4-2\epsilon$ dimensions use

$$
[d\ell]=\frac{e^{\gamma_E\epsilon}M^\epsilon}{i\pi^{D/2}}d^D\ell,\qquad
I(\epsilon)=\int\frac{[d\ell_1][d\ell_2]}{D_aD_bD_cD_d^2D_e}.
$$

The denominators, with a common $+i0$, are

$$
\begin{aligned}
 D_a&=\ell_1^2-M,&D_b&=(\ell_1+p_i)^2-M,\\
 D_c&=(\ell_1+p_i+p_j)^2-M,&D_d&=(\ell_2+Q)^2-M,\\
 D_e&=(\ell_1-\ell_2)^2 .
\end{aligned}
$$

Start at $S,T<0$ and choose the positive root

$$
 \mathcal R^2=S\{S(T-1)^2-4T^2\}.
$$

**Claim.** The integral is analytic near $\epsilon=0$. Put $\mathcal I=M^2 I(0)$. The coefficient

$$
 H=[\epsilon^3](-\epsilon^3 M^2\mathcal R I(\epsilon))
   =-\mathcal R\mathcal I
$$

has a finite expression in ordinary generalized polylogarithms (GPLs) with algebraic letters and arguments and total weight at most three. The physical germ is fixed by continuing the entire construction from the Euclidean chain.

## Positivity fixes the endpoint problem

Assign parameters in denominator order. Completing the squares gives

$$
 U=(a+b+c)(d+e)+de,\qquad
 \mathcal F=M(a+b+c+d)U-sac(d+e)-tbde .
$$

Indeed the two diagonal entries of the loop quadratic form are $a+b+c+e$ and $d+e$, and the off-diagonal entry is $-e$. Their determinant gives $U$. The two shift vectors are $bp_i+c(p_i+p_j)$ and $dQ$. Using $Q^2=0$ in the adjugate term leaves the two kinematic monomials above.

Take the Cheng–Wu section $a+b+c=1$ with $b=1-a-c$. Write $\triangle=\{a,c\ge0,\ a+c\le1\}$. Then

$$
 U=d+(1+d)e,\qquad \mathcal F/M=eA+dB,
$$

$$
 A=(1+d)^2-Sac-Tbd,\qquad B=1+d-Sac.
$$

The total power is six. Apart from the analytic factor $e^{2\gamma_E\epsilon}\Gamma(2+2\epsilon)$, the dimensionless integrand is $d\,U^{3\epsilon}/(\mathcal F/M)^{2+2\epsilon}$. The factor $d$ comes from the squared propagator. On compact Euclidean sets,

$$
 (1+d)U\le\mathcal F/M\le C(1+d)U .
$$

For the upper bound use $ac\le1/4$, $d+e\le U$ and $de\le U$. With $x=\operatorname{Re}\epsilon$ the absolute integrand is bounded by a constant times $d U^{-2+x}(1+d)^{-2-2x}$. Its $e$ integral is

$$
 \frac{d^x}{(1-x)(1+d)^{3+2x}}.
$$

This is integrable at both ends in $d$ for $-1<x<1$. Compact substrips about zero provide a common majorant, and a slightly wider substrip absorbs logarithmic derivatives. The gamma factor is regular at zero. This proves analyticity there and justifies integrating at $\epsilon=0$.

First integrate $e$ on its positive half-line. The $d$ in the numerator cancels the lower-end factor from the primitive, giving

$$
 \mathcal I=\int_{\triangle}da\,dc\int_0^\infty\frac{dd}{AB},
 \qquad 0<\mathcal I\le\frac12\int_0^\infty\frac{dd}{(1+d)^3}=\frac14.
$$

As a boundary check the bound becomes an equality at $S=T=0$ by dominated convergence. The normalized coefficient then vanishes with its root.

## From two linear factors to six logarithms

Both $A$ and $B$ are affine in $a$. Use the subscripts $0$ and $e$ for the endpoints $0$ and $1-c$:

$$
\begin{aligned}
 A_0&=(1+d)^2-Td(1-c),& B_0&=1+d,\\
 A_e&=(1+d)^2-Sc(1-c),& B_e&=1+d-Sc(1-c).
\end{aligned}
$$

Define $q=T+Sc$, $\beta=q-STc(1-c)$, $K=d(qd+\beta)$. The identity $A'B-AB'=K$ with prime denoting $\partial_a$ gives

$$
 \int_0^{1-c}\frac{da}{AB}=\frac1K\log\frac{A_e B_0}{B_e A_0}.
$$

On the open domain $q,\beta,K<0$. At $d=0$ the logarithm vanishes, so the apparent endpoint pole is removable in the product. Set

$$
 r_1^2=Sc(1-c),\quad r_2^2=T(1-c)[T(1-c)-4],\quad z=-\beta/q .
$$

Choose $\operatorname{Im}r_1>0$ and $r_2>0$. List the roots with positive sign first and negative sign second:

$$
\begin{aligned}
 \rho_1,\rho_2,\rho_3&=-1+r_1,\ -1-r_1,\ -1,\\
 \rho_4&=-1+Sc(1-c),\\
 \rho_{5,6}&=-1+T(1-c)/2\pm r_2/2 .
\end{aligned}
$$

Let $\sigma=(1,1,1,-1,-1,-1)$. The last pair has product one and negative sum. All six roots have negative real part, while $z<-1$ in the interior. Factoring at $d=0$ fixes the logarithm without any additive ambiguity:

$$
 \log\frac{A_e B_0}{B_e A_0}=\sum_j\sigma_j\log(1-d/\rho_j),\qquad
 \frac1K=\frac1\beta\left(\frac1d-\frac1{d-z}\right).
$$

With $d=-zx$, each term reduces to the same convergent integral. For $\operatorname{Re}h>0$,

$$
 \int_0^\infty\frac{\log(1+hx)}{x(1+x)}dx
 =\zeta(2)-\operatorname{Li}_2(1-h).
$$

The derivative is $\log h/(h-1)$ by partial fractions. At $h=1$, the substitution $u=1/(1+x)$ gives $\int_0^1-\log u/(1-u)\,du=\zeta(2)$. Taking $h=z/\rho_j$ is legitimate since its real part is positive. All six constant terms cancel. Thus

$$
 \mathcal I=-\int_0^1 \frac{dc}{\beta(c)}
       \sum_{j=1}^6\sigma_j\operatorname{Li}_2(1-z/\rho_j).
$$

This is already a one-dimensional quadrature. A finite word expression requires another step.

## A single real parameter for both radicals

The shared branch point at $c=1$ permits a common rationalization. Put $k=4-T$ and

$$
 D(v)=(1-v^2)^2+kv^2,\qquad c(v)=\frac{kv^2}{D(v)}.
$$

Then $1-c=(1-v^2)^2/D$ and

$$
 c'(v)=\frac{2kv(1-v^4)}{D(v)^2},\quad
 r_1=\sqrt{Sk}\frac{v(1-v^2)}{D(v)},\quad
 r_2=\sqrt{T(T-4)}\frac{1-v^4}{D(v)}.
$$

The derivative is positive in the interior and the endpoints map to $0,1$ in order. To verify the second radical, expand $T(1-v^2)^2-4D=(T-4)(1+v^2)^2$. No additional choice of sheet is hidden in the substitution.

Define

$$
 c_\pm=\frac{-S(1-T)\pm\mathcal R}{2ST},\quad
 W=\frac{c(v)-c_+}{c(v)-c_-},\quad
 x_j=1-z(c(v))/\rho_j(c(v)).
$$

The quadratic $\beta=ST(c-c_+)(c-c_-)$ gives $d\log W=\mathcal R\,dc/\beta$. The sign of the normalized coefficient is consequently fixed:

$$
 H=\sum_j\sigma_j\int_0^1 \operatorname{Li}_2(x_j)\,d\log W .
$$

The functions $W,x_j,1-x_j$ are rational in $v$ over a finite algebraic extension of the external field. Individual square roots in the original variables would have obscured this property.

## The finite formula

For a nonzero rational function $f$ let $[f]_a$ be its order at the finite point $a$, negative for a pole. Cancel common factors first. Use $N_\nu=[W]_\nu$, $n_{ja}=[x_j]_a$ and $m_{jb}=[1-x_j]_b$. Each list is finite. The divisor expansion of $d\log f$ is $\sum_a[f]_a\,dv/(v-a)$.

Choose an ordinary algebraic base point $v_0$ in the interval and write $G(a,w;v)$ for the GPL from $v_0$ with outer letter $a$ and suffix $w$. It has derivative $G(w;v)/(v-a)$, empty word $1$, and zero initial value for a nonempty regular word. Put $L_j=\log(1-x_j(v_0))$ and $D_j=\operatorname{Li}_2(x_j(v_0))$ with the branches fixed above. Now form

$$
\begin{aligned}
 P_j(v)=\sum_\nu N_\nu\bigg[&
 D_jG(\nu;v)-L_j\sum_a n_{ja}G(\nu,a;v)\\
 &-\sum_{a,b} n_{ja}m_{jb}G(\nu,a,b;v)\bigg].
\end{aligned}
$$

**Endpoint formula.**

$$
 \boxed{H=\sum_{j=1}^6\sigma_j[P_j(1)-P_j(0)] .}
$$

Indeed $d\operatorname{Li}_2(x)=-\log(1-x)d\log x$. Integrating this identity from $v_0$ gives the constant $D_j$, the one-letter term weighted by $-L_j$, and the two-letter term weighted by $-n_{ja}m_{jb}$. Differentiating $P_j$ inserts exactly the outer form. Taking a difference eliminates the primitive constant but does not eliminate $L_j$ or $D_j$. All terms have total weight at most three.

For convergence note that $W$ has no zero or pole on the closed real interval. In the interior $1-x_j$ is finite and nonzero. A zero of $x_j$ would require $z=\rho_j$. The complex pair and $-1$ are excluded immediately. With $p=-S>0$, $r=-T>0$ one has $-z=1+prc(1-c)/(r+pc)$. This lies strictly between $1$ and $1+pc(1-c)$ and also below $1+r(1-c)$. The larger positive root of $y^2-(2+r(1-c))y+1=0$ exceeds $1+r(1-c)$, while the smaller is below one. This excludes the other three roots. Thus $v_0=1/2$ works. Endpoint letters in the suffix yield at worst logarithm squared growth and the outer form is regular, so each endpoint term converges.

## Continuing the chain

Write $\mathcal F/M=P-SX-TY$ with $P=(1+d)U$, $X=ac(d+e)$ and $Y=bde$. Each is nonnegative. In the product of upper half-planes the convex expression $\alpha-\beta S-\gamma T$, for nonnegative coefficients summing to one, cannot vanish. Its imaginary part would force $\beta=\gamma=0$, leaving one. Compactness therefore bounds $|\mathcal F/M|$ below by a positive multiple of $P+X+Y$ on every compact kinematic set. The preceding convergence proof gives the causal continuation of the unnormalized integral.

The inverse coordinate clarifies the geometry:

$$
 \xi=\sqrt{4-T}\sqrt{(1-c)/c},\qquad
 v=\frac2{\sqrt{\xi^2+4}+\xi}.
$$

At $T+i0>4$ the first root approaches the negative imaginary axis. As $c$ increases, write $\xi=-i h$ with $h$ decreasing from infinity to zero. For $h>2$ the contour goes up the imaginary axis to $i$. For $0<h<2$ the denominator has modulus two, and $v$ travels along the first quadrant of the unit circle to one. Keeping a real $v$ interval would therefore prescribe a different path.

Transport a fixed interior $c_0$ to its image, along with the base-point values, the letters and $\mathcal R$. If the convention at the end requires the positive real square root of $\Delta=\mathcal R^2$, first recover $\mathcal I=-H_{\rm cont}/\mathcal R_{\rm cont}$ and then set $H_{\rm end}=-\sqrt{\Delta}\,\mathcal I$. This keeps the physical ratio unchanged.

## A check at Euclidean unit kinematics

At $S=T=-1$ the root is $\sqrt8$. The original positive integral can be integrated on a cube by setting $a=(1-c)y$, $d=x/(1-x)$. With $r=1-x$, the transformed density is

$$
 \frac{(1-c)r}{(1-Sac\,r^2-Tb\,xr)(1-Sac\,r)}.
$$

This formula retains the Jacobian. The manuscript records $H=-0.6131998663592924$ from the exported word expression and $-0.613199866358979596748033597\ldots$ from a separate kernel evaluation. Their difference is approximately $3.13\times10^{-13}$. The accompanying script compares the cube integral with the dilogarithm formula independently of the exported word list. Numerical agreement tests normalization and constants. It does not establish a rigorous error bound.

## Literature and scope

The coefficient is the five-line input of [Ajjath, Chaubey and Shao, equation (59) and Appendix B](https://arxiv.org/abs/2312.16966v2). For the larger family and its canonical sectors see [Bonciani et al., §3.2 and Appendix A](https://arxiv.org/abs/1609.06685v1). The construction follows Yu Zhehao, *Physical periods of Feynman graphs*, §§2–5, equations (1)–(15).

The proof here concerns the leading normalized coefficient. The manuscript treats higher fixed orders by further denominator analysis. That extension and a minimal-weight statement do not follow from the displayed weight bound. A finite GPL formula by itself gives no claim about which numerical evaluator is faster.

## Companion calculations and reading order

[Example checks](/checks/physical-periods.py) · [Angular matrix reconstruction](/checks/diphoton-rank.py)

The scripts use Python 3 with SymPy, NumPy and SciPy. They check selected identities and numerical examples. They do not reproduce all physical input reductions.

[Previous · Which periods survive a physical measurement?](/en/notes/physical-kernel/)

[Next · From integral coefficients to diphoton amplitudes](/en/notes/amplitudes/)
