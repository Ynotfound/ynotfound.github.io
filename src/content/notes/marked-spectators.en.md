---
translationKey: marked-spectators
lang: en
englishOnly: true
title: "Why the uncut propagator must travel with the numerator"
description: "A spectator propagator can distinguish numerators that agree on a cut. Explicit examples test what must survive projection."
category: "FEYNMAN PERIODS"
tags: ["Spectator exchange", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/marked-spectators.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 5 pages in the PDF

A cut with two equal masses suggests an economical test. Average the numerator under exchange of the two equal particles and drop every odd component. The test fails when the uncut propagator distinguishes the particles. A two-loop example shows exactly where the missing term enters. We compute the ordinary answer in one assignment and the signed variation in the other. A moving pole then separates exchange symmetry from the direction of the ordinary kernel.

## The smallest geometry with a variable spectator

Give a two-point graph external vertices $L,R$ and one internal vertex $V$. Two edges run from $L$ to $V$, one from $L$ to $R$ and one from $V$ to $R$. Write $q_1,q_2,q_3$ for the first three momenta and $q_4=k=q_1+q_2$, $P=k+q_3$, $s=P^2$. Consider these masses, not mass squares.

~~~text
assignment     LV(1)     LV(2)     LR(3)     VR(4)
A                2         2         3         2
B                2         3         2         3
~~~

Putting $V$ on one side or the other gives exactly the two external partitions with cut sets 34 and 123. Both assignments give mass multisets $\{2,3\}$ and $\{2,2,3\}$ respectively. The normal openings in energy are five and seven.

A three-line cut between connected sides requires at least two loops. For an uncut tree edge to remain there must be at least four edges. At this size the lone nontrivial vertex must combine two of the three cut momenta to produce a variable invariant. An edge carrying only one particle or all three has fixed square on the cut. This explains the small topology without using a census of larger graphs.

Take $D_i=m_i^2-q_i^2-i0$, unit powers and the measure $e^{\gamma_E\epsilon}\mu^{2\epsilon}d^Dq/(i\pi^{D/2})$ with $D=4-2\epsilon$, $\mu=2$. We compare the complete bare coefficient of $\epsilon^0$ on the germ from negative $s$. The ordinary class here permits complex constants, algebraic prefactors and finite-length iterated logarithmic integrals after finite algebraic covering. The length argument below concerns this class of finite expressions.

## The same polynomial in both graphs

Use the off-shell polynomial

$$
N=(q_2^2-q_1^2)P\cdot(q_1-q_3)
 +(q_3^2-q_1^2)P\cdot(q_1-q_2).
$$

Swapping labels 2 and 3 interchanges the two summands. If the last denominator were removed, this change of variables would interchange A and B with absolute Jacobian one. On the cut 123 the two numerators reduce respectively to $5P\cdot(q_1-q_2)$ and $5P\cdot(q_1-q_3)$. Each is odd under its appropriate equal-mass exchange.

Let $\sigma$ be the relevant exchange. For a measure preserved by $\sigma$, the integrated contribution of an odd $N$ times the uncut weight $W$ equals the integral of

$$
\frac12 N\big(W-W\circ\sigma\big).
$$

This is a direct average of the two integrands. In A the fourth momentum is invariant under exchanging 1 and 2. In B exchanging 1 and 3 replaces the square of that momentum by another two-body invariant. The odd part of the weight is now as important as the odd part of the numerator.

## A survives through contact terms

For A the full denominators are symmetric under $1\leftrightarrow2$. Averaging the full polynomial before restricting to a shell gives $(D_1-D_2)P\cdot(q_1-q_2)$. Each denominator cancellation leaves a tadpole. At fixed $k$ the odd moment about the shifted integration origin is zero. The two surviving terms add to $2P\cdot k\,T_2$, where $T_m$ denotes the one-loop tadpole of mass $m$ in the chosen normalization.

Since $q_3=P-k$, the relation $2P\cdot k=s-5-D_4+D_3$ holds in A. Multiplying by the remaining propagators and integrating proves the meromorphic identity

$$
I_A=T_2\big[(s-5)B_{2,3}(s)+T_2-T_3\big].
$$

Here $B_{2,3}$ is the scalar one-loop bubble. Its quadratic parameter denominator factors over an algebraic extension, so the coefficients through first order in $\epsilon$ are ordinary logarithmic iterated integrals. The first-order coefficient is necessary because $T_2=-4/\epsilon-4+O(\epsilon)$.

Write $\lambda=(s-25)(s-1)$ and take upper minus lower boundary values. The two-body jump starts with $\sqrt\lambda/s$ in units of $2\pi i$ and has relative first-order coefficient $2+\log(4s/\lambda)$. Multiplication by both displayed tadpole terms gives

$$
\frac{\operatorname{Disc}F_A}{2\pi i}
=-4(s-5)\frac{\sqrt\lambda}{s}\left(3+\log\frac{4s}{\lambda}\right),
\qquad s>25.
$$

It follows that the ordinary answer is nonconstant. An examination of the three-body shell alone would miss it entirely.

## B has a positive three-body variation

Put $X=(q_1+q_2)^2$ and $Y=(q_3+q_2)^2$. On the shell of B, $q_1^2=q_3^2$ and $2P\cdot(q_1-q_3)=X-Y$. The exchange $1\leftrightarrow3$ swaps $X,Y$. After omitting the common nonzero normalization the variation is

$$
\rho=\int d\Phi_3\frac{5(X-Y)}{2(9-X)}
=\frac54\int d\Phi_3\frac{(X-Y)^2}{(9-X)(9-Y)}.
$$

Both $X,Y$ are at least 25 and they differ on an open set above energy seven. Both denominators in the second expression are negative. Positivity of phase space proves $\rho>0$. The sign comes from subtracting two reciprocal weights. Approximating the spectator by a constant, even one chosen at the center of the physical domain, removes the whole term.

Why is this a variation of the complete finite part? Off shell the differences of squares are $5+D_1-D_2$ and $D_1-D_3$. Cancellations leave tadpoles times one-loop functions or vacuum tensors. None opens a new channel at energy seven. For the rest integrate the first bubble into form factors $H(X)$. Their spectrum starts at 25 and they are regular at 9. The subtracted dispersion identity is

$$
\frac{H(X)}{9-X}=\frac{H(9)}{9-X}
-\int_{25}^{\infty}
\frac{\operatorname{Disc}H(z)/(2\pi i)}{(z-9)(z-X)}\,dz .
$$

The first term opens at five. The second has active range $25\le z\le(\sqrt{s}-2)^2$, which first becomes nonempty at seven. The interval is compact and separated from the subtraction point. Taking the variation removes local outer subtractions. The source performs the dispersive step in a convergent dimension range and continues the compact variation to four dimensions. This is why the earlier two-body jump cannot cancel the new local variation.

## From a nonzero variation to an obstruction

A positive integral by itself is no obstruction to ordinary polylogarithms. In this example set $E=\sqrt{s}$, $u=(E-2)^2$ and $w=(E+2)^2$. Factoring the three-body measure through $X$ gives the double cover

$$
y^2=(X-1)(X-25)(X-u)(X-w).
$$

The physical path runs from 25 to $u$ and back on the other sheet. Retain the punctures over $0,9,\infty$. At energy seven the roots $u,25$ collide. At energy three the pairs $u,1$ and $w,25$ collide simultaneously. Between these energies the middle arc connects $u$ to 25 and each outer arc intersects its lift once. Positive continuation of a labeled pair around a collision acts by a double twist. The two outer twists add on compact homology since their lifted cycles agree up to sign.

For the paths specified in the exchange manuscript, the two off-diagonal variation coefficients in an oriented intersection basis are $2,-4$. A detour around energy five can add puncture circles. The last variation at seven kills those circles since its collision disk contains no pole. Thus for positive integers $r,l$ the returning variation is

$$
(M_7^r-1)(M_3^l-1)\rho=-8rl\,\rho.
$$

Each transvection has square-zero difference on the compact two-dimensional space, explaining linear dependence on the powers. Choose powers lifting to any proposed common finite cover. For logarithmic iterated integrals each successive loop difference lowers the maximum length. Repeating the displayed pair never kills the nonzero physical variation. This proves the obstruction subject to the stated cycle identification. Energy three is a continuation point, not an additional physical input.

## A movable pole and a fixed numerator

A related two-column experiment makes the distinction sharper. Let $G$ be the Gram determinant of the three momenta. Differentiate in $X,Y$ at fixed $s$ and individual virtualities. Set

$$
U=(X-Y)(G_X+G_Y),\quad V=(X-Y)(XG_X+YG_Y+2G).
$$

Take masses $(2+t+r,3-2t-r,2+t,3-t)$ with $|r|,|t|\le1/8$ and put $z=(3-t)^2$. Both normal openings stay fixed. The equality of masses 1 and 3 depends on $r$ alone. For $A=(X-Y)G$ the product rule gives

$$
\frac{zU-V}{z-X}=\partial_X A+\partial_Y\left(\frac{z-Y}{z-X}A\right).
$$

The boundary of the four-dimensional disk has $G=0$. The integrated divergence consequently vanishes there. The dimensional angular weight leaves an evanescent factor in the full integral, and a pole elsewhere can still produce a finite two-body jump. The accompanying kernel study reports $\ker_{\rm ord}=\mathbb C(zU-V)$ with trivial true-zero kernel over the stated square. The divergence explains the direction. Excluding further directions requires the separate variation argument in that study.

Comparing $9U-V$ with the reported line gives $z=9$ precisely at $t=0$ on the square. For $(r,t)=(1/8,0)$ the masses are all different and this column is ordinary. For $(0,1/8)$ the equal pair is preserved but the column is outside the ordinary line. A test of the mass permutation alone gets both distinctions wrong.

## The larger marked-arm comparison

The 16-loop archive uses three central arms and a marked flow $k$. Each arm has two successive cells. In cell X the five edge masses in order $CD,Cp,pD,Cl,lp$ are $3,5,5,7,11$. Cell Y interchanges the first pattern to $5,3,3,7,11$. Compare three XY arms with a marked XY arm and two others XX and YY. There are 40 edges and 25 vertices, giving $40-25+1=16$ loops. The source records identical marked partition data for 1,026 connected external partitions.

The probe $(3k-r)\cdot(q_2-q_1)$ cancels by exchange of the two unmarked arms in the first graph. In the second the archived threshold coefficient is $-43(X_*-Y_*)^2/80$, where the starred quantities compare the two cell responses between invariants 9 and 16. Strict inequality of the responses is a separate Green-function lemma. The recorded ranks are eight and ten. Those numbers depend on the larger marked-arm proof and are not inferred from the four-edge example. What passes between the two examples is the requirement to retain the actual uncut weight before averaging.
