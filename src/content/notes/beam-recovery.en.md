---
translationKey: beam-recovery
lang: en
englishOnly: true
title: "Recovering a hard process from Compton spectra"
description: "How variations and parameter derivatives recover the hard function, including the threshold strips and the normalization."
category: FEYNMAN PERIODS
tags: ["Physical periods", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/beam-recovery.pdf
draft: false
---

Version 0.1 · Part 10 of 11 · 5 pages in the PDF

[Series contents](/en/research/feynman-periods/#physical-periods-of-feynman-graphs) · [Collected edition, 63 pages](/papers/physical-periods.pdf#page=54)

**Abstract.** Suppose a hard cross section has a known obstruction to expression by ordinary multiple polylogarithms. Can that obstruction disappear after averaging over the two photon energies of a linear Compton collider? For the joint family in energy and beam parameter, an endpoint residue recovers the original function. The two-beam formula uses a second variation in the common endpoint followed by four derivatives. We keep the physical support, including the threshold in each strip, and explain why the same proof does not classify a scan at fixed beam parameter.

## The folded observable

Let $\xi>0$ be the linear Compton parameter and $x$ the ratio of the photon energy to that of the initial electron. Take independent identical beams with unpolarized incident particles and neglect multiple scattering, nonlinear effects and geometric selection. The endpoint and spectral kernel are

$$
 b=\frac{\xi}{1+\xi},\qquad
 k_\xi(x)=1-x+\frac1{1-x}-\frac{4x}{\xi(1-x)}
                         +\frac{4x^2}{\xi^2(1-x)^2}.
$$

Integrating between $0$ and $b$ gives

$$
 D(\xi)=\left(1-\frac4\xi-\frac8{\xi^2}\right)\log(1+\xi)
             +\frac12+\frac8\xi-\frac1{2(1+\xi)^2}.
$$

Indeed with $r=x/[\xi(1-x)]$ one has $k=1-x+(1-x)^{-1}-4r(1-r)$ and $0\le r\le1$. The first two terms sum to at least two while the subtracted term is at most one. Hence $D>0$ on the physical interval and $k/D$ is normalized.

Let $S$ denote the squared machine energy and $h(s)$ an accepted hard rate or a specified perturbative coefficient. Spectator parameters are held fixed. Its first threshold is $\tau$. Integrate only above threshold:

$$
\begin{aligned}
 U_1(S,\xi)&=\int_0^b k_\xi(x) h(Sx)\,dx,\\
 U_2(S,\xi)&=\int_0^b\int_0^b k_\xi(x)k_\xi(y) h(Sxy)\,dx\,dy,\\
 \Sigma_i&=U_i/D^i .
\end{aligned}
$$

Here $h=0$ below threshold denotes the real support prescription. In the second integral the support is $xy>\tau/S$. Thus for a given $x$ the lower limit of $y$ is $\tau/(Sx)$ and the lower limit of $x$ is $\tau/(Sb)$. Independent replacement of both energy fractions by their means has no such boundary.

## Which germ can be recovered?

Start strictly above the folded threshold, $Sb^i>\tau$ for the chosen experiment. Assume that $h$ is analytic along the interior up to $S$ and that the threshold admits, on the chosen side, a finite sum of terms

$$
 (s-\tau)^\lambda a_j(s)\log^j(s-\tau),\qquad
 \lambda>-1
$$

with analytic coefficients. We require transport of the resulting germ to a punctured neighbourhood of $w=(1+\xi)^{-1}=0$ along the same physical chain. These hypotheses suffice for one threshold. Passing other thresholds requires separate path data.

The assumption on the starting point has content. Take $S=2\tau$ and $\xi=1/2$. Then $b=1/3$ and neither experiment has support. The recorded function is identically zero in a neighbourhood even if the hard function above threshold is $(s-\tau)^{7/2}$. Its zero germ cannot recover the hard rate at $2\tau$.

Let $T$ denote counterclockwise continuation once around the small puncture at $w=0$, and $\Delta=T-1$. At a more distant base point this means conjugation by the specified transport path. No physical assumption about operating a machine at infinite $\xi$ is required.

## The endpoint residue

Write $E=S\partial_S$ and define

$$
 A_\xi=-1+\frac4\xi+\frac8{\xi^2},\qquad
 R_\xi(E)=A_\xi+\frac4{\xi^2}E .
$$

At $x=1+u$ the kernel has the exact expansion

$$
 k_\xi(1+u)=\frac4{\xi^2 u^2}+\frac{A_\xi}u
                      +\frac4\xi+\frac4{\xi^2}-u.
$$

Expanding a regular germ $g(Sx)=g(S)+uSg'(S)+O(u^2)$ gives

$$
 \operatorname{Res}_{x=1} k_\xi(x)g(Sx)\,dx=R_\xi(E)g(S).
$$

The double pole is essential. Its primitive alone has a single-valued inverse power, but its product with the linear Taylor term gives part of the logarithm. At the moving upper limit $x=1-w$ that logarithm is $\log(-w)$ up to the initial branch constant. The lower endpoint is separated from the pole. Thus

$$
 \Delta U_1=2\pi i\,R_\xi(E)h(S).
$$

The coefficients in $R_\xi$ are single valued near $w=0$ since $\xi^{-1}=w/(1-w)$. Replacing $U_1$ by the normalized rate inside this identity without restoring $D$ would introduce the monodromy of the normalization.

## Why the second variation isolates the corner

Choose $0<\delta<1$ sufficiently small that $S(1-\delta)^2>\tau$. Split the physical region at $x=1-\delta$ and $y=1-\delta$. The part with both coordinates below the split has a fixed domain once $w$ is small. Its coefficients depend on $\xi^{-1}$ by single-valued functions.

Consider the strip with $x$ near one and $y$ away from one. Its lower $y$ endpoint moves with $x$. In the inner integral substitute $v=Sxy-\tau$ in a threshold neighbourhood. The only nonanalytic factors at the new lower limit are integrable $v^\lambda\log^j v$. The remaining coefficients and the nonzero upper limit vary analytically with $x$ near one. Dominated integration on a smaller neighbourhood gives a single-valued inner germ. Therefore only the outer kernel can generate a logarithm of $w$. The other strip follows by interchange. In particular neither strip contributes a squared logarithm.

On the corner both coordinates lie above $1-\delta$ and the hard rate is analytic. The coefficient of $(\log w)^2$ is the double residue. The first operation acts on $h(Sy)$ by $R_\xi(E)$, since $S\partial_S$ acts on the combined argument. The second gives $R_\xi(E)^2 h(S)$. All remaining terms are single valued or linear in $\log w$ with single-valued coefficients.

Both endpoints wind on the **same** loop. Writing $L=\log w$ and $c=2\pi i$, the second difference is $(L+2c)^2-2(L+c)^2+L^2=2c^2$. Consequently

$$
 \Delta^2 U_2=2(2\pi i)^2 R_\xi(E)^2 h(S).
$$

Omitting the factor two would correspond to taking two separate endpoint parameters and varying each once.

## A finite inverse

Now $\xi^2 R_\xi(E)=-\xi^2+4\xi+8+4E$. The second derivative extracts $-2$ and the fourth derivative of its square extracts $24$. Because $\partial_\xi$ holds $S$ and all hard parameters fixed, it commutes with $E$. We obtain two reconstruction identities:

$$
 h(S)=-\frac1{4\pi i}\partial_\xi^2
               [\xi^2\Delta(D\Sigma_1)],
$$

$$
 h(S)=\frac1{48(2\pi i)^2}\partial_\xi^4
               [\xi^4\Delta^2(D^2\Sigma_2)] .
$$

As a normalization check take zero threshold and $h=1$. Then $U_1=D$ and $U_2=D^2$. Directly $\log(1+\xi)=-\log w$ gives $\Delta D=2\pi i A_\xi$ and $\Delta^2 D^2=2(2\pi i)^2 A_\xi^2$. Both inverses give one. For a less trivial check take $h=S^n$. Replace $E$ by $n$ in the residue polynomial. The leading coefficients remain $-1$ and $1$, so the same derivatives recover the monomial for any nonnegative integer $n$.

Ordinary multiple polylogarithms with algebraic arguments and prefactors are closed under continuation, finite differences, differentiation and multiplication by the rational-logarithmic normalization. If either joint function $\Sigma_i(S,\xi)$ were ordinary, these formulas would force $h(S)$ to be ordinary. This implication transfers a known obstruction of the hard process. It gives no converse assertion that convolution preserves an ordinary upper bound.

## A photon process with a nonempty threshold

Take four labelled neutral scalars of positive masses and a single contact interaction proportional to $F_{\mu\nu}F^{\mu\nu}\phi_1\phi_2\phi_3\phi_4$. Normalize its on-shell amplitude as

$$
 \mathcal A=g[(k_1\cdot k_2)(\varepsilon_1\cdot\varepsilon_2)
       -(k_1\cdot\varepsilon_2)(k_2\cdot\varepsilon_1)] .
$$

The transverse tensor $T_{\mu\nu}=(k_1\cdot k_2)g_{\mu\nu}-k_{2\mu}k_{1\nu}$ contracts with itself to $2(k_1\cdot k_2)^2=s^2/2$. The initial spin average divides by four and the flux divides by $2s$. Thus

$$
 h(s)=\frac{|g|^2s}{16}\Phi_4(s;m_1,m_2,m_3,m_4),\qquad
 \tau=(m_1+m_2+m_3+m_4)^2 .
$$

There is no final factorial for distinct species. The mass dimensions of $g$, $s$ and $\Phi_4$ are $-4,2,4$, giving a rate of dimension $-2$. Near threshold the four-body density has leading power $7/2$, as nine independent nonrelativistic momentum components remain after momentum conservation and the energy delta removes one radial power of the energy. This satisfies the integrability requirement.

The nonordinary classification of the four-body spectral function is a separate input from §9.7 of the source. Given that input and nonzero coupling, the inverse above transfers the obstruction to the full joint beam family. At fixed $\xi$ the parameter derivatives are unavailable. The fixed-beam statement in the source needs a different threshold argument. The inverse is an analytic identity, with no stability claim for high derivatives of experimental data.

## References and conventions

Yu Zhehao, *Physical periods of Feynman graphs*, §9.12, equations (BC1)–(BC12). The ideal linear Compton spectrum and luminosity construction follow the photon-collider work of Ginzburg, Kotkin, Serbo, Telnov and collaborators. For the geometric extension see [Ginzburg and Kotkin](https://arxiv.org/abs/hep-ph/9905462v2). Here the normalization is per effective photon luminosity. Conversion probabilities and machine luminosity must be restored for event counts.

## Companion calculations and reading order

[Example checks](/checks/physical-periods.py) · [Angular matrix reconstruction](/checks/diphoton-rank.py)

The scripts use Python 3 with SymPy, NumPy and SciPy. They check selected identities and numerical examples. They do not reproduce all physical input reductions.

[Previous · From a measured three-body cut to the uncut sunrise](/en/notes/sunrise/)

[Next · A finite conversion distance changes the function class](/en/notes/finite-distance/)
