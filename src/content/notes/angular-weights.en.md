---
translationKey: angular-weights
lang: en
englishOnly: true
title: "Which angular weights leave only endpoints?"
description: "A simultaneous primitive criterion, an explicit recurrence and the degree-eleven angular weight."
category: FEYNMAN PERIODS
tags: ["Physical periods", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/angular-weights.pdf
draft: false
---

Version 0.1 · Part 5 of 11 · 5 pages in the PDF

[Series contents](/en/research/feynman-periods/#physical-periods-of-feynman-graphs) · [Collected edition, 63 pages](/papers/physical-periods.pdf#page=26)

**Abstract.** In an angular projection of the heavy-quark interference, a polynomial acceptance can remove open outer integrals while retaining their physical endpoints. We formulate this as simultaneous exactness on one quartic and two conics. A single higher derivative generates every admissible quartic numerator. Four moments at infinity then select the joint solutions. The smallest nonzero weight has degree eleven in the symmetric angular coordinate. A rational specialization verifies the rank and gives a reproducible procedure for constructing the weight.

## What must be eliminated

Let $b$ denote the angular coordinate, $w=b(1-b)$ and $q$ the dimensionless energy parameter of the angular reduction. Work over $\mathbb C(q)$, with a polynomial weight $P(w)$. We impose the requirement on the differentials themselves, before fixing an experimental bin. A cancellation at one chosen endpoint pair is a weaker condition.

The angular input in §§1432–1434 of the source is as follows. The beam-axis pole requires $P=wS(w)$. After stripping this factor, the two angular rows have numerators proportional to $b^2S$ and $b^2(1-b)S$. For the alternating box the radical is

$$
 Y^2=F(b)=w(4-qw).
$$

The other two orderings have conic radicals $\sqrt{k(u)}$, $k(u)=u(u-c)$, with $c=4/(q+4)$ and $u=b$ or $1-b$. The same weight must work on every arc. This article takes these angular inputs as given. It solves the resulting exactness problem without using numerical values of the inner periods.

Reflecting $b\mapsto1-b$ preserves $w$ and the quartic. Together the four polynomials

$$
 b^2,\quad b^2(1-b),\quad(1-b)^2,\quad b(1-b)^2
$$

span the cubics. For example the second plus the fourth is $w$, and $b=w+b^2$ then gives the linear monomial. The reflected square recovers the constant and $b^2-b^2(1-b)$ recovers the cubic. Thus the quartic test is exactness of $b^j S(w)\,db/Y$ for $0\le j<4$. The conics impose the corresponding four tests in their own coordinates.

## A simultaneous primitive criterion

Let $F$ be any square-free nonconstant polynomial in characteristic zero and $Y^2=F$. For a polynomial $S_0(b)$ and an integer $r\ge1$, the forms $b^j S_0\,db/Y$ for $0\le j<r$ have algebraic primitives exactly when

$$
 S_0=Y\,\partial_b^r(Y^{2r-1}T)
$$

for a polynomial $T(b)$. If a primitive is initially defined over a finite extension, its trace divided by the extension degree descends it to the curve. Taking its odd part under $Y\mapsto-Y$ leaves the desired derivative unchanged.

**Necessity.** Take these odd primitives $I_j$ and define

$$
 G=\frac1{(r-1)!}\sum_{j=0}^{r-1}(-1)^j
       \binom{r-1}j b^{r-1-j}I_j .
$$

For $r>1$ the sum of the terms from differentiating the $I_j$ contains $(b-b)^{r-1}$. The remaining terms give the same formula with $r$ lowered by one. Iterating to $I_0$ proves $G^{(r)}=S_0/Y$. For $r=1$ this is immediate.

The original forms are regular on the affine smooth curve. A primitive with a finite pole would have a pole in its derivative. Consequently the odd affine-regular function $G$ equals $YH(b)$ for polynomial $H$. At a simple branch point $b_*$ take a local parameter $z=\sqrt{b-b_*}$. If the first nonzero term of $G$ has order $2l+1$, then $\partial_b^r G$ has order $2l+1-2r$. No factor of the derivative vanishes because the original exponent in $b-b_*$ is half-integral. Since $S_0/Y$ has order at least $-1$, one has $l\ge r-1$. At every branch point this forces $F^{r-1}$ to divide $H$. This gives the asserted form of $G$.

**Sufficiency.** For any $R$ of degree below $r$ the primitive is explicit:

$$
 \int R G^{(r)}\,db
   =\sum_{i=0}^{r-1}(-1)^i R^{(i)}G^{(r-1-i)} .
$$

Differentiation telescopes, with the last term zero because $R^{(r)}=0$. Each displayed derivative of $G$ vanishes at a moving simple branch point. At a fixed boundary its actual value must be retained. The odd solution $G$ is unique since two solutions differ by a polynomial of degree less than $r$, invariant under the involution.

## Generate the quartic image without radicals

With $r=4$ reflection symmetry and uniqueness imply that $T$ is symmetric. Indeed $G(1-b)$ solves the same fourth-derivative equation upon choosing the lift fixing $Y$. The invariant polynomials are exactly polynomials in $w$. A basis of the image is therefore

$$
 S_j(w)=Y\partial_b^4(Y^7 w^j),\qquad j\ge0 .
$$

The following polynomial recursion implements the differential operator:

$$
 T_{0j}=w^j,\qquad
 T_{i+1,j}=F T_{ij}'+(7/2-i)F'T_{ij},\quad S_j=T_{4j}.
$$

For the induction note that after $i$ derivatives the expression is $F^{7/2-i}T_{ij}$. The last multiplication by $Y$ removes $F^{-1/2}$. Since $Y$ has degree two at infinity for generic $q$, the leading degree of $S_j$ in $b$ is $14+2j-4+2=12+2j$. The leading derivative coefficient is nonzero. Thus $\deg_w S_j=j+6$. This triangularity gives an independent coefficient for each permitted degree.

## Four constraints from a rational curve

On the conic $v^2=b(b-c)$ the differential $b^i S(w)\,db/v$ has poles only at infinity. The conic is rational, so a meromorphic differential is exact if and only if its residues vanish. This follows by partial fractions in a rational coordinate. The two infinity residues have opposite signs. Up to that sign the one relevant coefficient follows from

$$
 \frac1{\sqrt{b(b-c)}}=\frac1b\sum_{n\ge0}
          \binom{2n}n(c/4)^n b^{-n}.
$$

Define $\mathcal M_c[b^n]=\binom{2n}n(c/4)^n$ by linearity. The reflected conic introduces the same four constraints because the span of the cubics is stable under reflection. For $S=\sum_j t_jS_j$ the complete condition is

$$
 Mt=0,\qquad M_{ij}=\mathcal M_c[b^i S_j(w)],\quad i=0,1,2,3 .
$$

Vanishing of these moments removes the possible logarithm at infinity. It does not prescribe the value of the primitive at the fixed edge of the bin.

## Minimum degree and an executable construction

At $q=-2$ one has $c=2$. Applying the polynomial recursion and reducing the first five columns modulo $101$ gives

$$
 \begin{pmatrix}
 68&31&40&96&70\\
 48&51&69&31&25\\
 53&90&65&52&84\\
 85&1&11&69&41
 \end{pmatrix}.
$$

The leading four columns have determinant $18$ modulo $101$. All denominators in this computation are units there. A rational determinant identically zero would stay zero at this regular specialization. Hence those columns are independent over $\mathbb C(q)$. For the fifth column set $t_4=1$ and solve

$$
 (t_0,t_1,t_2,t_3)^T=-M_{0:3,0:3}^{-1}M_{0:3,4},
$$

where the endpoints of the index ranges are inclusive. Then $P=w\sum_{j=0}^4t_jS_j$ is the desired minimal solution. Equivalently signed maximal minors clear the common determinant. The highest power is $w^{11}$ and cannot cancel against any preceding column.

More generally a degree bound $D$ on $P$ permits $j\le D-7$. For $D<7$ there is no column. The first four available columns are independent and the full row rank is four. The dimension of the joint solution space is therefore $\max(0,D-10)$. The accompanying script reconstructs the matrix from the polynomials, solves the specialized system, and checks the four moments exactly over the rationals.

## Which information survives

For $r=4$ the primitive at a fixed edge $d$ is

$$
 R(d)G'''(d)-R'(d)G''(d)+R''(d)G'(d)-R'''(d)G(d).
$$

It is zero at the moving branch endpoint but generally nonzero at $d$. In the interferometric application it multiplies the inner compact periods. The source reports a two-row check at $q=-2,d=1/3$ after dividing out the common prefactors and the respective square roots. The rows reduce to $(80,89)$ and $(92,35)$ modulo $101$, with determinant $66$. Reversing one orientation changes the corresponding sign. This endpoint calculation is a separate source input. It explains how a weight can remove the open outer primitive while the inner elliptic periods remain measurable.

The theorem is about signed polynomial weights over the rational energy field. It does not establish the same minimum for a nonnegative acceptance, for a single numerical endpoint pair or at singular values of $q$. It also places no limitation on cancellations outside the three stated differential families.

## Source

Yu Zhehao, *Physical periods of Feynman graphs*, §§1432–1435, proof of the diphoton angular reduction with endpoints retained. The graph-to-angle reduction is inherited. The recurrence, exactness proof and matrix specialization above constitute the independent algebraic part of the argument.

## Companion calculations and reading order

[Example checks](/checks/physical-periods.py) · [Angular matrix reconstruction](/checks/diphoton-rank.py)

The scripts use Python 3 with SymPy, NumPy and SciPy. They check selected identities and numerical examples. They do not reproduce all physical input reductions.

[Previous · Why eight diphoton helicities give five directions, then two](/en/notes/diphoton-rank/)

[Next · One virtual photon and the full normal cut](/en/notes/off-shell/)
