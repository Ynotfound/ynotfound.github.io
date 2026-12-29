---
translationKey: transverse-flux
lang: en
englishOnly: true
title: "A transverse numerator that leaves a projective period"
description: "A transverse insertion recovers a projective period in a restricted convergent family. The broader classification was left unfinished."
category: "FEYNMAN PERIODS"
tags: ["Boundary terms", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/transverse-flux.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 5 pages in the PDF

This manuscript isolates a nonzero ordinary direction in an integral whose internal kinematic dependence would normally have to be computed first. The construction uses two edge-disjoint paths and a transverse contraction. A mass term supplies one part of a projective partition of unity. The transverse term supplies the other. We derive the identity, identify its convergence requirements and specialize it to a seven-edge example with three positive input columns. The four-loop extension is an existence statement. The source was stopped before a general classification was attempted.

## Which graph must be logarithmic?

Let a connected graph $H$ have two distinct ports, $h>0$ independent loops and $2h$ edges. For every nonempty proper subset $S$ of its edges assume

$$
|S|>2\ell(S),
$$

where $\ell(S)$ is its cycle rank. This condition applies to the compressed graph. The actual input is obtained by subdividing every edge once. The two resulting segments carry the same momentum $q_e$, have the same positive mass square $A_e$ and each occurs to power one. The denominator of this part of the input is thus $\prod_e D_e^2$ with $D_e=q_e^2+A_e$.

Use Euclidean contractions in $D=4-2\epsilon$ and the loop factor $e^{\gamma_E\epsilon}(\mu^2)^\epsilon d^Dq/\pi^{D/2}$. The momentum through the subgraph is $k$ and $t=k^2$. It can be an integration variable of the exterior graph. Only the two prescribed ports meet the exterior.

There is no bridge in $H$. Removing one would preserve all $h$ cycles in only $2h-1$ edges, contradicting the strict condition. The minimum edge cut separating the ports is therefore at least two. Choose two edge-disjoint unit paths $u,v$ oriented from entrance to exit. In a fixed edge orientation their coordinates are $0,\pm1$.

## The two contributions

Define the polynomial

$$
M=\sum_e A_e\prod_{j\ne e}D_j.
$$

For two different edges put $B_{ef}=t(q_e\cdot q_f)-(k\cdot q_e)(k\cdot q_f)$. The second polynomial is

$$
T_{uv}=-\frac23\sum_{e,f}u_ev_f B_{ef}\prod_{j\notin\{e,f\}}D_j.
$$

There is no diagonal contribution by disjointness. In particular no term asks for a second marking on one and the same doubled line. For $t>0$ the bilinear form is $t$ times the product perpendicular to $k$. Its polynomial expression also makes sense at zero momentum.

Write $\Psi_H=\sum_{\mathcal T}\prod_{e\notin\mathcal T}x_e$, summing over spanning trees. The claimed four-dimensional value on the actual input is

$$
I_H[M+T_{uv}](k)=\mathcal P_H=
\int_{\sum x_e=1,\ x_e>0}\frac{d^{2h-1}x}{\Psi_H(x)^2}.
$$

This number is strictly positive. The claim removes $k$, the masses and the choice of paths from the answer. It does not classify the arithmetic nature of the resulting constant.

## Projecting the loop currents

Take an integral fundamental-cycle matrix $C$ with edges indexing its rows. Write the currents as $q=uk+Cr$ for loop momenta $r$. At a positive simplex point define the diagonal matrix $X$ with entries $x_e$ and put

$$
K=C^{\mathsf T}XC,\qquad L=CK^{-1}C^{\mathsf T}.
$$

The matrix $K$ is positive definite. Cauchy–Binet expands its determinant into products of the $x_e$ times squared maximal minors. For a fundamental-cycle matrix a nonzero such minor has absolute value one and selects exactly a spanning-tree complement. Hence $\det K=\Psi_H$.

Completing the square in the loop currents minimizes the quadratic energy of a unit flow. Its minimum, the effective resistance, is

$$
R=u^{\mathsf T}(X-XLX)u=u^{\mathsf T}(X-XLX)v.
$$

For the second equality, $v-u$ is a cycle flow and $(X-XLX)C=0$. The path supports are disjoint, so $u^{\mathsf T}Xv=0$. This last cancellation fixes the minus sign in the numerator,

$$
R=-\sum_{e,f}u_ev_f x_e x_f L_{ef}.
$$

If the chosen paths overlapped, the discarded diagonal energy would have to be restored. The formula as written would no longer follow.

## The scale integral

Use parameters $\rho x_e$ for the single powers on the compressed graph. After integration of the loop variables their mean currents are parallel to $k$. The covariance of components $q_e^\mu,q_f^\nu$ is $L_{ef}\delta^{\mu\nu}/(2\rho)$. Subtracting the longitudinal part cancels the means and removes precisely one of the $D$ components. Thus

$$
\langle B_{ef}\rangle=\frac{D-1}{2\rho}\,t L_{ef}.
$$

Relative to the single-power scalar, each mass summand has one extra denominator, giving a factor $\rho x_e$. Each transverse summand has two distinct extra denominators, giving $\rho^2x_ex_f$. The respective Gaussian weights become $\rho A$ and $(D-1)\rho tR/3$, with $A=\sum A_ex_e$.

The scalar radial density is proportional to $\rho^{h\epsilon-1}\exp[-\rho(A+tR)]$ and the shape density is $\Psi_H^{-2+\epsilon}dx$. At four dimensions the additional factor of $\rho$ cancels the radial singularity. With $d\omega=dx/\Psi_H^2$ the radial integral gives

$$
I_H[M]=\int\frac{A}{A+tR}\,d\omega,\qquad
I_H[T_{uv}]=\int\frac{tR}{A+tR}\,d\omega.
$$

The fractions add to one at each point. For $t>0$ each integrated part is positive although the transverse polynomial was not assumed pointwise positive. For two path pairs the difference of their transverse contributions is a true zero direction. This also distinguishes a vanishing difference from the ordinary positive sum.

## Convergence before cancellation

The projective argument has to apply to the actual integral. In a sector order the parameters from smallest to largest and write successive ratios $y_j=x_j/x_{j+1}$. Normalize the largest parameter to one temporarily. Greedy selection of a spanning tree gives the leading factor $\prod_j y_j^{\ell(S_j)}$ of $\Psi_H$, where $S_j$ is the prefix of length $j$. All remaining terms have nonnegative exponents and at least one constant term. The residual factor is therefore bounded above and below by positive constants. The Jacobian supplies $\prod_j y_j^{j-1}$.

Strictness gives $j-1-2\ell(S_j)\ge0$. The smallest parameter is the product of the successive ratios up to a uniformly bounded normalization. For any $0<\eta<1$ it follows that

$$
\int(\min_e x_e)^{-1+\eta}\,d\omega<\infty.
$$

The mass part causes no sign issue. For an absolute bound on an individual transverse term use $|B_{ef}|\le t|q_e||q_f|$ and $|q_e|\le\sqrt{D_e}$. The resulting scalar majorant has two extra half powers relative to the compressed graph. Their joint parameter factor is $\rho\sqrt{x_ex_f}/\pi$. At fixed $t$ the positive lower bound on $A$ controls the radial integral and the shape integral converges. To estimate growth in an exterior loop use $R\ge c_H\min_e x_e$. This follows by Cauchy–Schwarz on the incident currents at the entrance, whose signed sum is one. The ratio $t/(A+tR)$ is bounded by a constant times $t^\eta R^{-1+\eta}$. Choose $\eta$ small enough to preserve the strict power-counting margins of the exterior integral. A merely logarithmic exterior requires a separate treatment.

## A seven-edge check

In the smallest example take two parallel compressed edges carrying $q,k-q$ with squared masses $a,b$. Their doubled denominators are $D_1^2 D_2^2$. Outside place a single edge of squared mass $d$ carrying $k$ and two serial edges of squared mass $c$ with momentum $P-k$. The input has seven edges and two loops. The transverse expression reduces to

$$
T=\frac23(tq^2-(k\cdot q)^2),\quad U=aD_2,\quad V=bD_1.
$$

Choose $R_1=U+T$, $R_2=V+T$, $R_3=U+V+3T$. Then $2R_1+2R_2-R_3=U+V+T$. The compressed bubble has $\Psi=x_1+x_2=1$ on its simplex and period one. Its insertion leaves only the exterior one-loop integral. Combining the single and doubled propagators gives

$$
2I[R_1]+2I[R_2]-I[R_3]=
\int_0^1\frac{1-x}{d\,x+c(1-x)+w x(1-x)}\,dx,\quad w=P^2.
$$

In the denominator $dx$ denotes the product of the mass square $d$ and the parameter $x$. Partial fractions of this quadratic give ordinary logarithms. For $w>0$ the integral is positive and differentiation under the integral gives a strictly negative derivative. The numerator combination therefore cannot belong to the true-zero kernel.

The recorded input $(a,b,c,d)=(25,1,9,4)$ has lower and upper squared thresholds $l=16,p=36$. The source's stronger uniqueness assumptions $0<d<l$ and $\sqrt l+2\sqrt c>\sqrt p$ both hold. Under the independent continuation result for $I[U],I[V]$ the ordinary kernel of the three columns is precisely the line through $(2,2,-1)$. Existence follows from the displayed integration alone. Uniqueness depends on that separate argument.

## Limits of the stopped draft

Replacing $T$ by $3T/(D-1)$ inside the sum gives the dimensional identity $I_{H,D}[M+3T/(D-1)]=h\epsilon I_{H,D}^{\rm single}[1]$ by the gamma recurrence in the scale integral. The modified and original numerators differ by an evanescent term. Multiplying by a pole in a larger graph can change the finite term. This is the reason for the exterior convergence restriction.

The fifteen-edge four-loop example in the handoff supplies a sum with value $6\zeta(3)$ times the same exterior function. A second independent ordinary direction has not been ruled out there. The frozen input cards encode predicted outcomes. Their generation does not constitute an independent solver. This article preserves the stopping boundary of the December manuscript and makes no general completeness claim for detection of such subgraphs.
