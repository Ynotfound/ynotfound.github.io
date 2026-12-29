---
translationKey: recursive-descent
lang: en
englishOnly: true
title: "Recursive descent for a two-point graph"
description: "A fixed decomposition tree controls shared momenta and an angular reduction. No global optimality claim is needed."
category: "GRAPH INTEGRALS"
tags: ["Decomposition", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/recursive-descent.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 5 pages in the PDF

**Abstract.** What has to be kept when two subgraphs are joined? We derive the count of shared momenta and newly created loops for a fixed tree. A rotation integral then removes one vector at a time. A strictly convergent two-loop example tests the count and a Gaussian calculation checks its measure. This draft isolates the local construction in T419–424. It makes no global optimality or renormalization claim.

## The external momentum as a marked edge

Let $G$ be a connected oriented multigraph with distinct terminals $a,b$, with $p$ entering at $a$ and leaving at $b$. Write $h=|E|-|V|+1$. We use positive masses and positive integer powers, Euclidean dimension $d$ and normalized measure $d^dq/\pi^{d/2}$ per loop. Assume absolute convergence and scalar propagators.

Adjoin an edge $0:b\to a$ to form $X$. Its flow is fixed to $p$. It has no propagator. For one Cartesian component let $Z$ be the kernel of the incidence matrix of $X$. Then $R=\dim Z=h+1$. Varying the external flow while constructing the interfaces counts its direction even at a later evaluation with $p=0$.

For any edge set $S$, let $Z_S$ consist of flows supported on $S$ and put $\ell(S)=\dim Z_S$. Equivalently,

$$
\ell(S)=|S|-|V|+c(S),
$$

where $c(S)$ counts connected components including isolated vertices. This follows from the incidence rank formula applied separately to each component. All complements below are in $X$.

Choose an unrooted trivalent tree whose leaves are the edges of $X$. Orient its computation towards leaf zero. Each internal vertex merges the two subtrees away from that leaf.

## What crosses a cut

Write $\rho_e(z)=z_e$ and $P_S=\operatorname{span}\{\rho_e:e\in S\}\subset Z^*$. A flow killed by all of $P_S$ is supported on the complement. In finite dimension this gives

$$
P_S=\operatorname{Ann} Z_{\bar S}.
$$

The forms shared by both sides constitute $I_S=P_S\cap P_{\bar S}$. Since together the two spans generate the full dual, the number of shared vector arguments is

$$
b_S=R-\ell(S)-\ell(\bar S).
$$

To see why these serve as inputs, extend a basis of $I_S$ to a basis of $P_S$. Restricting to $Z_S$ kills exactly the shared subspace, because a form vanishing there belongs to $P_{\bar S}$. The added forms therefore give $\ell(S)$ internal coordinates. The complement cannot see variations in these coordinates at fixed shared arguments.

After those internal vectors have been integrated, the result on the $S$ side is a function of the shared vectors. The count concerns a choice of linear coordinates. Particular masses, vanishing momenta or symmetries can make that function depend on fewer combinations.

## The extra directions at a merge

Let the tree branches at a vertex carry disjoint sets $A,B,C$ and put $S=A\cup B$. Before eliminating anything at that vertex the child factors together use $J=I_A+I_B$. One has

$$
J=\operatorname{Ann}(Z_A\oplus Z_B\oplus Z_C).
$$

Indeed, each summand of $J$ annihilates all three spaces. Conversely a form in this annihilator belongs to $P_A+P_B$ and can be written $a+b$ with $a\in P_A$, $b\in P_B$. On $Z_A$ the second term already vanishes, so the first belongs to $I_A$. The same argument on $Z_B$ puts the second in $I_B$.

The output $I_S$ lies inside $J$. Subtraction of dimensions gives

$$
\begin{aligned}
w&=R-\ell(A)-\ell(B)-\ell(C),\\
k&=w-b_S=\ell(S)-\ell(A)-\ell(B).
\end{aligned}
$$

Thus $k$ new vectors must be integrated in this routing. Extend an output basis by $k$ forms. When $k>0$ the successive vector counts including the integration variable are $w,w-1,\ldots,b_S+1$. Counting only the output misses the other new vectors still present. At $k=0$ simply multiply after changing arguments.

## Removing a single vector

For this step let $m$ vectors remain, with Gram matrix $Y=LL^\top$, and take integer $d>m$. Rotate the retained vectors into the first $m$ axes. A rank-deficient configuration can be completed with unused axes. Decompose the integration vector into its first $m$ components $u$ and an orthogonal remainder of squared length $v$. The augmented Gram matrix is

$$
H=\begin{pmatrix}Y&Lu\\ u^\top L^\top&u^\top u+v\end{pmatrix}.
$$

For an invariant integrand $f$ the new function of $Y$ is

$$
\frac{\displaystyle\int_{\mathbb R^m}du\int_0^\infty
 v^{(d-m)/2-1} f(H)\,dv}
{\pi^{m/2}\Gamma((d-m)/2)}.
$$

The surface area of the unit sphere in $d-m$ dimensions is $2\pi^{(d-m)/2}/\Gamma((d-m)/2)$. Changing radius to squared radius divides its prefactor by two. The remaining power of $\pi$ comes from the original loop measure.

The operation uses $m+1$ scalar variables. At a merge its first call has $m=w-1$. We assume $d$ is large enough for each such call. This derivation does not by itself define the formula at noninteger dimension.

## A Gaussian normalization test

At fixed positive Schwinger lengths, isolate one vector $q$. Write the quadratic form in the exponent as

$$
c q^2+2q\cdot v_0+D,\qquad c>0,
$$

where $v_0$ is a combination of retained vectors. Completing the square and translating $q$ gives the normalized integral

$$
c^{-d/2}\exp(-D+v_0^2/c).
$$

The same result follows by integrating the squared radius in the previous formula. It gives $\Gamma((d-m)/2)c^{-(d-m)/2}$. The remaining Gaussian in $u$ gives $(\pi/c)^{m/2}$ and the translated exponential. This calculation verifies the radial normalization and the sign of the Schur complement.

There is also a routing Jacobian. For a change of independent loop coordinates $q'=Tq+bp$ at fixed $p$, each Cartesian component contributes $|\det T|^{-1}$. The measure in primed coordinates thus needs $|\det T|^{-d}$. An integral cycle basis related by a unimodular transformation makes this one. Arbitrary rational choices need an explicit determinant check.

## A two-loop example

Take three parallel edges between the terminals, each squared and with unit mass. At $d=4$ the integrand has denominators built from $q$, $r$ and $p-q-r$. The common large-momentum degree is $8-12=-4$ and each one-loop pair has degree $4-8=-4$. Positive masses remove the soft singularities.

Add the marked fourth edge. Any nonempty bundle of $j$ edges has nullity $j-1$. Group the first two edges against the remaining physical edge and the marker. At the first vertex $(\ell_A,\ell_B,\ell_C)=(0,0,1)$ with $R=3$. This yields $w=2$, $b_S=1$ and $k=1$. The second vertex has nullities $(1,0,0)$, again giving $(w,b_S,k)=(2,1,1)$.

With $s=q+r$, integrate $q$ at fixed $s$, then $s$ at fixed $p$. The map $(q,r)\mapsto(q,s)$ has determinant one. Each call uses one parallel component and one squared radius. There are two such calls, and the intermediate function must remain available for arbitrary $s^2$.

## A check at fixed lengths

Choose positive Schwinger parameters $a,b,c$ in physical edge order. The exponent before integration is

$$
a q^2+b(s-q)^2+c(p-s)^2 .
$$

Eliminating $q$ gives $a+b$ as first pivot and $ab/(a+b)$ as coefficient of $s^2$ before the last edge. Eliminating $s$ gives second pivot $c+ab/(a+b)$. Their product and the final external coefficient are

$$
\Psi=ab+ac+bc,\qquad R_{\rm eff}=abc/\Psi .
$$

Direct expansion in $(q,r)$ gives a matrix with diagonal $a+c,b+c$ and off-diagonal $c$. Its determinant is $\Psi$ and the Schur complement gives the same resistance. At $(2,3,5)$ these are $31$ and $30/31$. The common mass exponential and squared-propagator weights are untouched in both routes.

The finite check compares the pivots with the full matrix at 64 positive length triples. This is a finite algebraic check, without numerical integration of the original propagators.

## Scope and review questions

**What is derived here.** The cut count, the dimension at a specified merge and the rotation formula hold under the stated scalar and convergence assumptions. The example checks the local mechanism on a particular tree. An optimization over all trees needs additional arguments. A bound on integration dimension gives no bound on the effort required to represent intermediate functions.

**Limits and checks.** Confirm the intended restriction to convergent Euclidean scalar terms. Check the coordinate Jacobian when combining different subtrees. Review any proposed extension to dimensional continuation, tensor numerators or subtraction forests separately. No claims about the full archive's verification suite or priority are made.

**Sources and context**

- Research manuscript §5.24, T419 and T421–424, especially the coordinate and measure arguments. This draft excludes the optimality statement T420.
- P. Hliněný and G. Whittle, *Matroid tree-width*, DOI 10.1016/j.ejc.2006.06.005 and addendum DOI 10.1016/j.ejc.2008.09.028, for the underlying width notion.
- H. Frellesvig, *The Loop-by-Loop Baikov Representation*, arXiv:2412.01804, for context on loop-wise changes of integration variables.
