---
translationKey: massless-transfer
lang: en
englishOnly: true
title: "What two-terminal graphs retain after substitution"
description: "Two 32-loop examples test which pole moments survive substitution. The general converse requires an additional construction."
category: "FEYNMAN PERIODS"
tags: ["Massless graphs", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/massless-transfer.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 6 pages in the PDF

A numerator can disappear in an isolated two-point graph and reappear after a change of environment. This paper describes the data needed to predict that change in two massless families. For decorated complete bipartite graphs, two integer weights detect the extra finite-part direction. For networks made by series and parallel operations, separate pole tables for vector and contracted quadratic moments determine the answer. A 32-loop pair makes the distinction necessary. The same extra nine loops leave one rank unchanged and raise the other by one.

## The observable and its coefficient field

Take $D=4-2\delta$, $x=P^2>0$, zero internal masses and unit powers on actual lines. Normalize each momentum integral by $e^{\gamma_E\delta}\mu^{2\delta}/\pi^{D/2}$. Work with meromorphic continuations of the uncut bare integrals. A finite part means the coefficient of $\delta^0$ before local subtraction. The momentum continuation used in the source is $x=-s-i0$. Numerator scalar products remain $D$-dimensional throughout.

There is only one external scale. A homogeneous integral is therefore a power of $x$ times an exponential in $\delta\log(x/\mu^2)$ times a scalar Laurent series. At each Laurent order its dependence on $x$ belongs to the ordinary multiple-polylogarithm class if arbitrary complex constants are allowed. That observation settles a function-class question without evaluating a period. It says nothing about which numerator combinations vanish. Here rank means the dimension of the span of actual functions of $x$ over constants independent of both $x$ and $\delta$.

The older five-loop comparison illustrates the danger in keeping too little information even at scalar level. Remove an edge from $K_5$, mark two distinct remaining edges $f,l$, open $f$ and replace $l$ by a parallel pair. Use degrees before those last two operations. The incidence result of §5.16 assigns highest log degree three exactly when $f$ joins a trivalent vertex to a four-valent one and $l$ passes through that four-valent endpoint. The alternative degree is four. The two endpoint-degree multisets alone lose the incidence. We use this archived orbit calculation as motivation. The arguments below do not use the underlying five-loop data table.

## Decorated branches and the visible numerator space

In $K_{3,n}$ call the vertices on one side the source, sink and a vertex $O$ carrying no external momentum. On the other side write $v_1,\ldots,v_n$, with $n\ge3$. Replace each of its three incident edges independently by an internally disjoint two-terminal block of loop number $a_i,b_i,c_i$ respectively. A zero-loop block is a line. A strict $r$-loop block has $2r+1$ lines and becomes a logarithmic completion on adjoining the terminal edge. For every nonempty proper edge set $S$ of that completion require $|S|>2h(S)$, where $h$ denotes cycle rank. This is the strict convergence hypothesis used in the insertions.

Let $q_i$ denote the net flow out of $O$ into branch $i$. The defining relation is $\sum_i q_i=0$. The numerator space contains the constant, all pair products of the $q_i$ and all $P\cdot q_i$. A separate $P^2$ column is excluded. Choose the constant, all off-diagonal products and the first $n-1$ external products. Indeed

$$
q_i^2=-\sum_{j\ne i}q_i\cdot q_j.
$$

Conversely, after eliminating $q_n$, the products involving $q_n$ each introduce a distinct square of an independent flow. The remaining products between the first $n-1$ flows are independent. This gives $1+\binom n2+n-1=n(n+1)/2$ columns without an assumption on zeta-value independence.

Define $w_i=a_i+b_i+2c_i$ and $h_i=a_i-b_i$. Tildes subtract the mean over all branches. For a numerator with constant coefficient $d$, coefficients $m_{ij}$ for $i<j$ and coefficients $t_i$ on $P\cdot q_i$, set

$$
S=\sum_{i<j}m_{ij},\quad
U=\sum_{i<j}m_{ij}(\widetilde w_i+\widetilde w_j),
\quad V=\sum_i t_i\widetilde h_i.
$$

The last expression is invariant under adding the same number to every $t_i$, as conservation requires.

## The analytical input and the rank argument

Here we specify exactly which part of the branch integration is used. Write $u=z^2$, $v=(z-e)^2$ for a unit vector $e$, use $d^4z/\pi^2$ and define $T$ as the convolution of $1/z^2$ with $1/(uv)$. The positive constants in the branch reduction are

$$
B_n=\int \frac{T^{n-1}}{uv},\qquad
H_n=\int \frac{T^n}{u},\qquad
A_n=\int \frac{T^n z\cdot e}{u}.
$$

Let $Z$ multiply the strict leaf values at unit momentum, $L$ be the actual loop number and $C_n=(-1)^{n-3}Z/[L(n-3)!(n-2)!]$. The analytical input is the triangle inversion and contact calculation of theorem 65, equations (24)–(26). On $d=0$ the coefficient of $x^{n-3}\log(x/\mu^2)$ is $C_n L B_n S/(n-1)$. On the further subspace $S=0$ the entire finite term is

$$
C_n x^{n-3}\left(\frac{H_n}{2n}U-\frac{n-3}{2}A_n V\right).
$$

The original derivation separates the scalar branch normalization before differentiating the marked propagators. A second route cancels a net-flow square and evaluates the resulting contact by a star–triangle relation. The two archived derivations are separate references for the sign. This paper uses those identities as lemmas and derives the classification from them.

The scalar column has a different power of $x$ and is nonzero. The logarithmic row requires $S=0$. Once these two pivots have been taken the last display has only one possible image direction. It is present precisely if the last functional is nonzero on that subspace. If $w_i\ne w_j$, choose a third index $k$ and subtract the $jk$ product from the $ik$ product. This has $S=0$ and $U=w_i-w_j$. If $h_i\ne h_j$, take $P\cdot(q_i-q_j)$. This probes $V$ but is multiplied by $n-3$. Conversely both tests vanish identically in the complementary cases. Thus the finite function rank is

$$
2+\mathbf 1\{w\text{ nonconstant or }(n\ge4\text{ and } h\text{ nonconstant})\}.
$$

The kernel has codimension equal to that rank. In particular two variable weights cannot give rank four. Both surviving terms multiply the same scale power. Determining whether a specified rational mixture vanishes can still require the actual ratio of the two periods.

## A worked square subspace

For $\sum_i s_iq_i^2$ the off-diagonal coefficients are $-(s_i+s_j)$. Summing them gives $S=-(n-1)\sum_i s_i$. The corresponding $U$ equals $-(n-2)\sum_i s_i\widetilde w_i$ because the centered weights sum to zero. No external product occurs. Thus the square combination vanishes precisely when

$$
\sum_i s_i=0,\qquad \sum_i s_i w_i=0.
$$

For a concrete four-branch input take all leaves to be lines except for a strict two-loop block in the source arm of branch one. Then $w=h=(2,0,0,0)$. The square kernel requires $s_1=0$ and $s_2+s_3+s_4=0$. Two independent differences are $q_2^2-q_3^2$ and $q_3^2-q_4^2$. The full ten-column space has rank three. Replacing the two-loop block by a line makes both weights constant and drops the rank to two.

If $n=3$, alternating the same two-loop block between source and sink arms while keeping one block per branch makes $w$ constant but can change $h$. The orientation row still vanishes because its prefactor is zero. This small case explains the explicit exception in the criterion.

## Local operations for a general network

Start afresh with visible leaves of the same strict type. A network is built by binary series and parallel operations. A permitted common numerator factor can first cancel the propagators of an actual forest. Solving conservation from the leaves of that forest removes the corresponding variables with unit Jacobian. Quantities below refer to the resulting graph. Hidden internal flows are excluded unless their lines have been exposed as leaves.

Write $L$ for the loop count, $N$ for the number of internal vertices, $b=N+1-L$, and

$$
I[1]=x^{-b}(\mu^2/x)^{L\delta}C(\delta),\qquad v=\operatorname{ord}_0 C.
$$

Normalize each first moment by $I[1]P$ in the sense of its vector coefficient, and each contracted second moment by $I[1]x$. Include the external momentum in the marking space. For each regulator point take the largest pole order among the first moments and separately among the second moments. Call these tables $\mathcal M,\mathcal Q$. The pole positions concern the regulator. They are unrelated to physical thresholds.

In series, the total momentum passes through each block. Internal moments are inherited. A cross product between two blocks factors into separate means. Thus the first table is the pointwise maximum of the two first tables, and the second is the maximum of $\mathcal Q_1,\mathcal Q_2,\mathcal M_1+\mathcal M_2$. Add loop counts and scalar orders, and include the new junction in $N$.

For a parallel connection put $\lambda=1-\delta$, $u_i=(L_i+1)\lambda-N_i$, $U=u_1+u_2$ and $H=U-\lambda$. The normalized one-loop convolution gives the three weights

$$
a_i=\frac{u_i}{U},\qquad d_i=\frac{u_i(u_i-\lambda)}{UH},\qquad
c=\frac{u_1u_2}{UH}.
$$

The first weight multiplies means, the second internal quadratic moments and the third products of means across blocks. Summing gives $a_1+a_2=1$ and $d_1+d_2+2c=1$, as required by conservation. A weight $w$ changes a table $D$ at a point $t$ to $\max(0,D(t)-\operatorname{ord}_t w)$. Reduce fractions first. An apparent denominator that cancels its numerator has no effect.

For the scalar use $L=L_1+L_2+1$, $N=N_1+N_2$ and $\chi(b)=\mathbf1_{b\le0}-\mathbf1_{b\ge2}$. The gamma-factor rule gives $v=v_1+v_2+\chi(b_1)+\chi(b_2)-\chi(b)$. The leaf data are $L=N=r$, $v=0$ with empty tables.

## Recovering a coefficient rank

The principal-part span lemma in the source identifies the normalized moment spaces with the rational functions bounded at infinity and having at most the listed poles. Given a second table of total multiplicity $r$ with multiplicity $e$ at zero, put all columns over a common denominator of degree $r$. The numerator ranges over all polynomials of degree at most $r$. At zero the denominator is $\delta^e$ times a unit, so successive basis elements can be chosen with orders $-e,\ldots,r-e$.

Multiply by the scalar series of order $v$ and by the scale exponential. At Laurent order $j$ a column of normalized order $k$ contributes a polynomial in the logarithm with highest degree $j-v-k$ whenever this is nonnegative and $L>0$. The leading coefficient cannot vanish. The distinct degrees furnish independent pivots. Finally the scalar column has the other power of $x$. This proves the coefficient-rank formula under the cited span lemma,

$$
\mathbf1_{j\ge v}+\min(r+1,\max(0,j-v+e+1)).
$$

Over all orders the rank is $r+2$. The vector table does not appear in this last display. It was essential in computing the second table before the final projection.

## A context that sees what the scalar loses

Write $B(a,b,\ldots)$ for parallel strict leaves with the indicated loop counts. Take even $p\ge4$ and define $X=B(2p,0)$, $Z=B(p,p)$, $D=B(p-1,0,0)$, $W=B(0,0)$, $F=B(p/2,p/2)$ and a separate $H=B(2p,0)$. Connect $X,D$ in series on the upper path and $Z,W,W,W$ in series on the lower. Put these paths in parallel and append $F$ in series. The comparison graph interchanges $X$ and $Z$.

Both exchanged blocks have effective power $(2p+1)\delta$. Both scalar factors still occur once, so the complete scalar products agree without requiring the individual block constants to agree. The upper first-moment numerator is $3-(3p+3)\delta$. The lower is $2-(2p+5)\delta$. At $\delta=1/(p+1)$ only the upper numerator vanishes. This cancels the first-moment pole of $X$ when $X$ lies above. The terminal $F$ contributes a quadratic pole at the same place without a mean pole. Consequently the difference can be hidden in the quadratic table until a cross product is taken.

At $p=4$ both originals have 32 loops. The stored reduction gives $v=-6$ and rank eight in each. Appending $H$ supplies a mean pole at $1/5$. The cross product raises a simple pole to a double one only in the graph retaining the original mean pole. The two 41-loop ranks are eight and nine. With ten independent parallel flows and the external momentum the dimension is $1+11\cdot12/2=67$, leaving kernels of dimensions 59 and 58.

This witness establishes the need for separate moments. The general converse, recovering every member of the five-part invariant by suitable probe graphs, additionally needs the construction in theorem 75. The earlier 19-loop example was corrected from rank five to six after a simultaneous numerator cancellation. It is excluded as evidence for a rank difference. These qualifications matter whenever the table is reused outside the explicit families.
