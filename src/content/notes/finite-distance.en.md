---
translationKey: finite-distance
lang: en
englishOnly: true
title: "A finite conversion distance changes the function class"
description: "An angular reduction for Gaussian beams, explicit moment coefficients, and an exact bound on exponential growth."
category: FEYNMAN PERIODS
tags: ["Physical periods", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/finite-distance.pdf
draft: false
---

Version 0.1 · Part 11 of 11 · 5 pages in the PDF

[Series contents](/en/research/feynman-periods/#physical-periods-of-feynman-graphs) · [Collected edition, 63 pages](/papers/physical-periods.pdf#page=59)

**Abstract.** At finite conversion distance a pair of backscattered photon beams carries both angular selection and induced linear polarization. We average out a common rotation of an aligned Gaussian model and derive the moments of the remaining geometry. The support of the physical rate determines its exact exponential growth under analytic continuation of the distance parameter. This growth excludes a finite regular-singular description in that parameter, even though every individual coefficient is an ordinary weighted integral of the original spectrum.

## A rate with specified normalization

Take two identical independent incident beams and the linear single-scattering, small-angle approximation. Fix $\xi>1$, aspect ratio $A=\sigma_x/\sigma_y>0$ and the squared electron-beam centre-of-mass energy $S$. Let $L$ be the physical conversion distance and $\gamma=E_e/m_e$. Set

$$
 q=\frac18\left[\left(\frac L{\gamma\sigma_x}\right)^2+
               \left(\frac L{\gamma\sigma_y}\right)^2\right],
 \qquad \alpha=\frac{A^2-1}{A^2+1}.
$$

Write $b=\xi/(1+\xi)$, $c=1+\xi$ and

$$
 u=u(x)=\xi/x-c=c(b/x-1),\qquad v=u(y).
$$

For definiteness consider the CP-even local two-photon contact process producing four labelled scalars of mass $m>0$ with $h(s)=|g|^2s\Phi_4(s)/16$ and $g\ne0$. Its threshold is $\tau=16m^2$. Take $S>\tau/b^2$. Integrate on $\mathcal D_S=\{0<x,y\le b:Sxy>\tau\}$. The hard rate is positive in the interior and integrable at threshold. The argument for growth will use both facts.

For $r_\gamma=x/[\xi(1-x)]$ define

$$
 k(x)=1-x+(1-x)^{-1}-4r_\gamma(1-r_\gamma),\qquad
 D=\int_0^b k(x)\,dx.
$$

The rate below is normalized to the geometric electron luminosity with conversion probabilities stripped. We retain $D^{-2}$ for the energy distributions. We do not divide again by a distance-dependent total photon luminosity. Such a quotient would change the analytic question.

## Polarization after scattering

Unpolarized incident particles can yield a linearly polarized backscattered photon at fixed azimuth. The degree and the correlation are

$$
 P(x)=\frac{4r_\gamma(1-r_\gamma)}{k(x)},\qquad
 \kappa=P(x)P(y).
$$

For $0<x\le b$ the inequality $1-x+(1-x)^{-1}>2$ and $8r_\gamma(1-r_\gamma)\le2$ give $0\le P<1$. In shared transverse axes take

$$
 \varrho_i=\tfrac12[1-P_i(\cos(2\phi_i)\sigma_3+\sin(2\phi_i)\sigma_1)].
$$

The CP-even transverse amplitude is proportional to $\delta_{ab}$. The relative factor in its probability is $2\operatorname{tr}(\varrho_1\varrho_2)=1+\kappa\cos(2\phi_1-2\phi_2)$. This follows directly from $\operatorname{tr}(\sigma_i\sigma_j)=2\delta_{ij}$. The factor is strictly positive. Keeping the common real axes also fixes the sign of the interference.

Put $X=\sqrt u\cos\phi_1+\sqrt v\cos\phi_2$ and $Y=\sqrt u\sin\phi_1+\sqrt v\sin\phi_2$. The Gaussian phase is

$$
 \psi_A=\frac{2(A^2X^2+Y^2)}{1+A^2}.
$$

With averages taken uniformly over both azimuths the kernel and rate are

$$
 K_A=\left\langle[1+\kappa\cos(2\phi_1-2\phi_2)]e^{-q\psi_A}\right\rangle,
$$

$$
 \Sigma_A(S,q)=D^{-2}\int_{\mathcal D_S}k(x)k(y)h(Sxy)K_A\,dx\,dy .
$$

The support remains the full two-beam support. Multiple scattering, nonlinear laser effects and higher-order corrections to $s=Sxy$ are excluded.

## Integrate one angle exactly

Let $\delta=\phi_2-\phi_1$, and write $w=X^2+Y^2=u+v+2\sqrt{uv}\cos\delta$. At fixed $\delta$ a common rotation gives a uniform direction $\theta$ of the sum. Hence $\psi_A=w(1+\alpha\cos2\theta)$. At $w=0$ take the continuous value.

Using the integer-order modified Bessel integral $I_j(z)=\langle e^{z\cos\theta}\cos(j\theta)\rangle$ gives

$$
 K_A=\int_0^{2\pi}(1+\kappa\cos2\delta)
          e^{-qw}I_0(q\alpha w)\frac{d\delta}{2\pi}.
$$

For $A=1$ this simplifies to

$$
 K_1=e^{-q(u+v)}
       [I_0(2q\sqrt{uv})+\kappa I_2(2q\sqrt{uv})].
$$

The even index accounts for the positive sign at negative argument. At fixed $q\ge0$ the first formula is unchanged by exchanging the two axes and increases with $|\alpha|$, since $I_0$ is even and increasing on the positive half-line. This comparison holds at fixed reduced distance. Changing the widths while holding the physical distance fixed can also change $q$.

## The entire series and its coefficients

Define $B_{jk}$ as the integral with kernel $u^jv^k$ in place of $K_A$, and $B^P_{jk}$ by inserting the additional factor $\kappa$. Both are energy moments with rational weights. Define

$$
 C_n(\alpha)=\sum_{\ell=0}^{\lfloor n/2\rfloor}
  \binom n{2\ell}\binom{2\ell}\ell\frac{\alpha^{2\ell}}{4^\ell}.
$$

This is the average of $(1+\alpha\cos2\theta)^n$. For the remaining angle, expand $w^n$ as the product of $(\sqrt u+\sqrt v e^{i\delta})^n$ and its conjugate. The constant Fourier coefficient comes from equal indices. The polarization term selects indices differing by two. The two orders of that difference cancel the one-half in $\cos2\delta$. Thus

$$
\begin{aligned}
 T_n={}&\sum_{j=0}^n\binom nj^2B_{j,n-j}\\
 &+\sum_{j=0}^{n-2}\binom nj\binom n{j+2}B^P_{n-j-1,j+1},\\
 \Sigma_A(S,q)&=\sum_{n\ge0}\frac{(-q)^n}{n!}C_n(\alpha)T_n .
\end{aligned}
$$

For $n=0,1$ the second sum is empty. The first entries are $T_0=B_{00}$, $T_1=B_{10}+B_{01}$ and

$$
 T_2=B_{20}+4B_{11}+B_{02}+B^P_{11}.
$$

Thus the induced polarization first enters at order $q^2$, which is fourth order in physical distance. The expansion of the round-beam Bessel formula gives the same result since $I_2(z)=z^2/8+O(z^4)$.

## Optimize on the actual support

Write $R=Sb^2/\tau>1$ and $r=u/c$, $s=v/c$ in this section only. Then $(1+r)(1+s)<R$. The phase is maximized in the angular variables by adding parallel vectors and aligning them with the stronger axis. With $z=\sqrt{rs}$ we have

$$
 (\sqrt r+\sqrt s)^2=r+s+2z\le R-(z-1)^2,
 \qquad 0\le z\le\sqrt R-1 .
$$

The last inequality follows from $(1+\sqrt{rs})^2\le(1+r)(1+s)$. The upper bound is sharp on the closure. For $R\le4$ choose $r=s=\sqrt R-1$. For $R\ge4$ choose the positive roots of $X^2-(R-2)X+1=0$ so $rs=1$. Therefore

$$
 W=c\begin{cases}4(\sqrt R-1),&1<R\le4,\\ R,&R\ge4,\end{cases}
 \qquad V_A=(1+|\alpha|)W .
$$

For example with $\xi=3$, $A=2$ and $R=9$ the extrema obey $r+s=7$ and $rs=1$. The maximal squared vector length is $36$ and the phase supremum is $288/5$. Restricting to equal fractions would have given $32$ for the squared length. This distinction determines the sharp growth rate.

## Error control and a comparison of positive rates

The support bound implies a finite positive measure of mass $T_0$ on $[0,V_A]$ with $\Sigma_A$ its Laplace transform. Thus the remainder after degree $N$ satisfies

$$
 |\mathcal E_N|\le T_0 e^{|q|V_A}
                    \frac{(|q|V_A)^{N+1}}{(N+1)!}.
$$

This proves local uniform convergence for every complex $q$ and validates the moment expansion. For real nonnegative $q$ the exponential can be omitted from the bound by the integral Taylor remainder, whose sign is $(-1)^{N+1}$. Moreover $T_0e^{-qV_A}\le\Sigma_A\le T_0$.

Define $\Sigma_{\rm sep}$ by using $e^{-q(u+v)}$ alone on the same domain. As $\sqrt{uv}\le c(\sqrt R-1)$, set $z_*=2qc(\sqrt R-1)$. The two angular formulas give

$$
 1\le\frac{\Sigma_1}{\Sigma_{\rm sep}}\le I_0(z_*)+I_2(z_*),\qquad
 1\le\frac{\Sigma_A}{\Sigma_1}\le I_0(q|\alpha|W).
$$

Here $\Sigma_1$ means the round **two-beam** rate. Both estimates follow by bounding a positive integrand before integration. They say nothing about an additional cut removing low-energy photons.

## Exponential growth of the integrated rate

The upper estimate on the negative real ray is $\Sigma_A(S,-T)\le T_0e^{TV_A}$. To prove sharpness one needs the support of the weighted measure. At a maximizing pair $(r_*,s_*)$ replace both by $\lambda r_*,\lambda s_*$ for $0<\lambda<1$, retaining the maximizing angles. This produces a strictly allowed point with phase $\lambda V_A$. Every sufficiently small interior neighbourhood has positive measure since the hard channel, spectra and polarization factor are positive. The hard rate vanishes at threshold, but the supremum remains in the support.

For every $\varepsilon>0$ let $m_\varepsilon>0$ be the measure above $V_A-\varepsilon$. The lower estimate $m_\varepsilon e^{T(V_A-\varepsilon)}$ together with the upper estimate yields

$$
 \lim_{T\to+\infty}\frac1T\log\frac{\Sigma_A(S,-T)}{T_0}=V_A>0 .
$$

Finite-rank algebraic connections regular singular at infinity have moderate growth, also after finite algebraic covers, algebraic prefactors and regular-singular extensions. This excludes such a description of the complete function in $q$, including an ordinary MPL expression. Observing a Bessel function inside the kernel alone would not establish the conclusion after integration. Positivity and the support calculation are decisive.

Negative $q$ is used solely for analytic continuation of the entire physical germ. This growth test makes no claim about the energy class at a fixed nonzero physical distance or the arithmetic of a single value.

## Sources

- I. Ginzburg and G. Kotkin, [geometric beam overlap, equations (6) and (8)](https://arxiv.org/abs/hep-ph/9905462v2). Ginzburg, Kotkin, Panfil, Serbo and Telnov, [1984 photon-collider analysis, §7.1](https://www.inp.nsk.su/~telnov/Gamma-gamma-GKPST-NIM-1984.pdf), for induced polarization.
- [NIST DLMF §10.32](https://dlmf.nist.gov/10.32), Bessel integrals. P. Deligne, *Équations différentielles à points singuliers réguliers*, II, for moderate growth.
- Yu Zhehao, *Physical periods of Feynman graphs*, §9.12, equations (FG1)–(FG11). The geometry and polarization model are inherited. The calculation here addresses the complete weighted support and its consequences.

## Companion calculations and reading order

[Example checks](/checks/physical-periods.py) · [Angular matrix reconstruction](/checks/diphoton-rank.py)

The scripts use Python 3 with SymPy, NumPy and SciPy. They check selected identities and numerical examples. They do not reproduce all physical input reductions.

[Previous · Recovering a hard process from Compton spectra](/en/notes/beam-recovery/)
