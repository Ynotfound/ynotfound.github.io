---
translationKey: low-energy
lang: en
englishOnly: true
title: "Rational Taylor coefficients at zero momentum"
description: "How a graph cut into two massive arcs gives one gamma factor, and why the complete on-shell tensor has rational Taylor coefficients."
category: FEYNMAN PERIODS
tags: ["Physical periods", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/low-energy.pdf
draft: false
---

Version 0.1 · Part 8 of 11 · 5 pages in the PDF

[Series contents](/en/research/feynman-periods/#physical-periods-of-feynman-graphs) · [Collected edition, 63 pages](/papers/physical-periods.pdf#page=43)

**Abstract.** At two loops, a massive fermion polygon with a single massless photon chord has a special zero-momentum expansion. After stripping dimensions, every fixed Cartesian Taylor coefficient of a bare diagram is a rational function of the regulator times the same product of gamma functions. In the complete on-shell vector-QED sum the rational factor is regular at the origin. This gives rational finite Taylor coefficients even when continuation of a physical projection encounters an elliptic obstruction. We derive the vacuum formula, the common analytic domain and the counterterm prescription that make this statement possible.

## Specify the tensor before taking the limit

Fix an even number $N\ge4$ of external photons. Consider all orderings on one closed massive Dirac loop with one internal massless photon chord. Include the one-loop on-shell mass counterterm and restrict to the one-particle-irreducible kernel. Work in Feynman gauge with $\operatorname{tr}1=4$, internal dimension $d=4-2\epsilon$ and the HV prescription. The external photons can be off shell. Choose independent components of $N-1$ external momenta and write $x=p/m$ componentwise, with $m>0$.

Use the Cartesian kernel before inserting any normalized polarization frame. A frame containing a Gram denominator can be singular at the expansion point. Strip the external propagators, couplings, overall phase, mass dimension and conventional loop factors. The dimensionless Euclidean measure per loop is $e^{\gamma_E\epsilon}d^dK/\pi^{d/2}$. Fix the scale to $m$ only after mass differentiation. Assume rational tensor inputs and diagram weights.

**Statement.** For any finite multi-index $\alpha$ the normalized coefficient factors as

$$
 [x^\alpha]\widehat\Gamma_N^{(2)}(x,\epsilon)
 =\Omega(\epsilon)R_{N,\alpha}(\epsilon),\qquad
 \Omega=e^{2\gamma_E\epsilon}\Gamma(1+\epsilon)^2,
$$

where $R_{N,\alpha}$ is rational over $\mathbb Q$ and regular at zero for the full on-shell sum. The same factorization allows poles for individual bare diagrams. Hence the finite normalized tensor coefficient is rational. The three claims about bare coefficients, the renormalized sum and a continued physical function must be kept separate.

## The vacuum integral

With the exponential factors temporarily stripped, set

$$
 J_{abc}=\int\frac{d^dk\,d^d\ell}{\pi^d}
 \frac1{(k^2+m^2)^a(\ell^2+m^2)^b((k-\ell)^2)^c}.
$$

Begin with positive real parts of $a,b,c$ such that $d/2-c$, $a+c-d/2$, $b+c-d/2$ and $a+b+c-d$ also have positive real parts. The Gaussian determinant of the Schwinger form is $\alpha\beta+\gamma(\alpha+\beta)$. The mass exponential is $\exp[-m^2(\alpha+\beta)]$.

Set $\gamma=\alpha\beta u/(\alpha+\beta)$. Then the $u$ integral is $\mathrm B(c,d/2-c)$, and the remaining factor from the determinant and $\gamma$ measure is $(\alpha\beta)^{c-d/2}(\alpha+\beta)^{-c}$. Write $\alpha=\rho v$, $\beta=\rho(1-v)$. Including the Jacobian $\rho$, the scale power becomes $\rho^{a+b+c-d-1}$. The $v$ integral is $\mathrm B(a+c-d/2,b+c-d/2)$. Combining both beta integrals, the scale gamma integral and the original inverse gamma factors gives

$$
\begin{aligned}
 (m^2)^{a+b+c-d}J_{abc}
 &=\frac{\Gamma(a+b+c-d)\Gamma(d/2-c)}
 {\Gamma(a)\Gamma(b)\Gamma(d/2)}\\
 &\quad\times\frac{\Gamma(a+c-d/2)\Gamma(b+c-d/2)}
 {\Gamma(a+b+2c-d)} .
\end{aligned}
$$

Continue this meromorphic identity before specializing integer exponents. For positive integers the arguments in the first and last gamma functions of the full quotient differ by $c$. The two factors involving $d/2$ alone also differ by $c$. Recurrence converts both ratios to rational functions. Each remaining gamma factor is an integer shift of $\Gamma(1+\epsilon)$. Thus the normalized result belongs to $\Gamma(1+\epsilon)^2\mathbb Q(\epsilon)$.

For example $a=b=c=1$ leaves

$$
 \frac{(m^2)^{3-d}J_{111}}{\Gamma(1+\epsilon)^2}
 =\frac1{(2\epsilon-1)(1-\epsilon)\epsilon^2}
 =-\frac1{\epsilon^2}-\frac3\epsilon-7+O(\epsilon).
$$

The sign pertains to the meromorphic continuation. It conflicts with no positivity statement in the initial convergence domain. For $c=0$ the two massive tadpoles factorize. Negative $c$ introduces only polynomial numerators. If one massive denominator is absent, translate the remaining massless subloop and expand the polynomial. A scaleless integral vanishes in dimensional regularization.

## Why the same factor covers every derivative

Deleting the chord divides the polygon into two arcs. Route momenta along them as $k+P_e$ and $\ell+Q_e$, with each shift a finite sum of external momenta. Choose the loop variables so the photon carries $k-\ell$. None of the external derivatives acts on that soft denominator.

At zero external momentum each derivative produces a finite tensor numerator and integer powers of the same three denominators. Vacuum tensor coefficients are rational in $d$. For example rotational invariance replaces $k_\mu k_\nu$ under the integral by $g_{\mu\nu}k^2/d$. Higher ranks are determined by the finite system obtained by contracting the allowed metric pairings in generic dimension. Four-dimensional external projections introduce factors of $4$ and $d$ but no new periods.

For scalar products use

$$
 k^2=(k^2+m^2)-m^2,\qquad
 \ell^2=(\ell^2+m^2)-m^2,\qquad
 2k\cdot\ell=k^2+\ell^2-(k-\ell)^2 .
$$

Each operation reduces a finite polynomial to the vacuum integrals just evaluated. For instance inserting $2k\cdot\ell$ with powers $(a,b,c)$ gives $J_{a-1,b,c}+J_{a,b-1,c}-J_{a,b,c-1}-2m^2J_{abc}$. Every term has the same dimension. This also gives a practical termination rule at any fixed Taylor order.

## An analytic germ, including the soft region

For a complex Euclidean shift $P=u+iv$ choose $|u|^2+|v|^2\le m^2/2$. Completing the elementary estimate on the real part gives

$$
 \operatorname{Re}[(k+P)^2+m^2]
 \ge k^2/2+m^2-|u|^2-|v|^2\ge(k^2+m^2)/2.
$$

There are finitely many shifts, hence a common neighbourhood. The only soft denominator behaves as $|k-\ell|^{-2}$, locally integrable for $\operatorname{Re}d>2$. The worst chord-containing one-loop subgraph has UV degree $\operatorname{Re}d-3$. The complete graph has degree $2\operatorname{Re}d-N-4$ and the fermion polygon has degree $\operatorname{Re}d-N-2$. Thus $2<\operatorname{Re}d<3$ supplies a common initial strip. Differentiation of a massive fermion propagator inserts a gamma matrix between two propagators, which does not worsen the large-momentum estimates.

Consequently finite Taylor differentiation is legitimate in the initial strip. For continuation use local Taylor subtraction in the UV sectors with cutoffs supported at large momentum. This leaves the integrable photon soft region undisturbed. Subtracted remainders are uniformly integrable on smaller momentum polydiscs. The added radial powers have poles determined by the degrees of the sectors, independent of the external shifts. For a sufficiently large fixed integer $L$, $\epsilon^L\Gamma_N$ is jointly holomorphic there near zero regulator. Two Cauchy contours now allow coefficient extraction in either order. Pointwise cancellation of poles alone would not justify that exchange.

## Which counterterms matter

Vector gauge invariance applies to the complete set of orders. In a background field a propagator transforms by endpoint phases, which cancel in the closed product

$$
 \operatorname{tr}[\gamma^\mu S_A(x,y)\gamma^\nu S_A(y,x)].
$$

Equivalently the sum of wave-function insertions in the one-loop polygon is $-N\delta Z_2$ times the original tensor, and the vertex sum gives $N\delta Z_1$. They cancel by the vector Ward identity. The external charge and background field enter through $e_0A_0=\mu^\epsilon eA$. The only potentially divergent proper chord subgraphs have one or two fermion edges, corresponding to self-energy and vertex corrections. Their remaining mass contribution is the one-loop on-shell shift times the mass derivative.

For $N=4$ a possible overall local pole has degree zero. A momentum-independent tensor transverse to every first external momentum must vanish componentwise. For $N>4$ the overall degree is negative. With the massive denominators controlled in the common neighbourhood there is no additional IR pole at zero momentum. These statements require the full gauge-invariant sum.

With conventional factors restored the mass shift is

$$
 \frac{\delta m_{\rm OS}}m
 =-\frac{e^2}{(4\pi)^2}
 \left(\frac{4\pi\mu^2}{m^2}\right)^\epsilon
 \Gamma(1+\epsilon)\frac{3-2\epsilon}{\epsilon(1-2\epsilon)} .
$$

The one-loop Taylor coefficient contributes the second $\Gamma(1+\epsilon)$ through a massive tadpole. To obtain the rational factor correctly, differentiate at fixed $p,\mu,e$. If $\Gamma_N^{(1)}=m^{d-N}G(x,\epsilon)$ up to mass-independent factors, then

$$
 m\partial_m\Gamma_N^{(1)}
 =m^{d-N}(d-N-x\cdot\partial_x)G .
$$

For degree $|\alpha|$ this gives $d-N-|\alpha|$. At $N=4$ and degree four the multiplier is $-4-2\epsilon$, whereas holding $x$ fixed would give only $-2\epsilon$. The difference survives multiplication by a mass pole.

## Why the rational conclusion needs the sum

Every contribution now has the same unit $\Omega$ after scale conventions are aligned. The complete coefficient is finite and $\Omega(0)=1$. The rational function multiplying it must therefore be regular. Its value at zero is rational, proving the assertion. At higher regulator orders the expansion

$$
 \log\Omega=2\sum_{n\ge2}\frac{(-1)^n}{n}\zeta(n)\epsilon^n
$$

allows ordinary zeta values. In an individual bare term the double pole can already turn the quadratic term of $\Omega$ into a finite zeta contribution. Dropping the poles before summation would give the wrong argument.

The result concerns each finite multi-index. It places no finite bound on the function space needed after summing infinitely many orders and analytically continuing across thresholds. In particular a rational low-energy sequence and a nonordinary physical discontinuity can coexist. A change of scheme by arbitrary transcendental finite constants is outside the stated hypotheses.

## References

- Yu Zhehao, *Physical periods of Feynman graphs*, Appendix A.19, equations (135)–(142).
- [Ajjath, Chaubey and Shao, §2.1](https://arxiv.org/abs/2604.00099v1), for the expansion and vacuum-reduction precedent, and [the on-shell convention](https://arxiv.org/abs/2312.16966v2), §4.2.
- [Bonciani et al., equation (3.2)](https://arxiv.org/abs/1505.00567), for the mass conversion with the Abelian colour factor. The vacuum method is established. The scope here is the specified many-photon tensor and the common regulator factor.

## Companion calculations and reading order

[Example checks](/checks/physical-periods.py) · [Angular matrix reconstruction](/checks/diphoton-rank.py)

The scripts use Python 3 with SymPy, NumPy and SciPy. They check selected identities and numerical examples. They do not reproduce all physical input reductions.

[Previous · Six elliptic integrals and one logarithm](/en/notes/five-classes/)

[Next · From a measured three-body cut to the uncut sunrise](/en/notes/sunrise/)
