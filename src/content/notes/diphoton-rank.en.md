---
translationKey: diphoton-rank
lang: en
englishOnly: true
title: "Why eight diphoton helicities give five directions, then two"
description: "Reconstruct the five columns from angular kernels, identify the uncut representatives and distinguish constant weights from energy-dependent ones."
category: FEYNMAN PERIODS
tags: ["Physical periods", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/diphoton-rank.pdf
draft: false
---

Version 0.1 · Part 4 of 11 · 6 pages in the PDF

[Series contents](/en/research/feynman-periods/#physical-periods-of-feynman-graphs) · [Collected edition, 63 pages](/papers/physical-periods.pdf#page=20)

**Abstract.** The eight physical helicity slots of the two-loop heavy-quark diphoton hard amplitude do not measure eight independent non-polylogarithmic functions. Two slots are removed by Bose equalities. At a generic fixed interior angle the remaining six rows act on five period coordinates. At a right angle only two full moments remain. We construct the rational test from its angular kernels and prove the two rank statements conditional on the physical variation and uncut reduction inputs. A companion calculation regenerates the decisive minor from the kernels without evaluating a period.

## The energy field and the observable

Fix a single heavy-flavour charge contribution to $gg\to\gamma\gamma$ at two loops, a positive pole mass $m$, HV external states and a fixed scale ratio $\mu/m$. Strip the common colour tensor, couplings and external phases in the convention of the source. Write

$$
 x=s_{\rm phys}/m^2,\quad t/m^2=-bx,\quad
 u=b(1-b),\quad h=1-2b,\quad q=-x .
$$

Here $u$ is an angular product. The other Mandelstam invariant divided by $m^2$ is $-(1-b)x$. Work at $0<x<4$ and $0<b\le1/2$. Exchange the photon labels to obtain the other half. We classify functions of energy over $K=\mathbb C(x)$ at fixed angle. The background $\mathcal P$ consists of finite ordinary multiple polylogarithms with algebraic arguments and prefactors and fixed complex constants.

Denote the hard amplitudes by $H_i$ and use the normalized light-cut readings $R_i=\pi^2\operatorname{Disc}_s H_i/(2\pi i C_A)$. Bose symmetry gives $H_2=H_3$ and $H_4=H_5$, also for their cuts. The corresponding pairs of external weights are added. To simplify the six surviving readings put

$$
 r_{11}=4-2x+(8x-x^2)u+2x^2u^2,
$$

$$
\begin{aligned}
 R'_1&=-R_1/4,&R'_2&=-R_6-r_{11}R'_1,\\
 R'_3&=-R_4/4,&R'_4&=-(R_2-R_4)/2,\\
 R'_5&=R_7,&R'_6&=R_8 .
\end{aligned}
$$

This change of basis $M$ is invertible over $K$. It depends on energy, a point that matters when one requires the original weights to be constant. Apply the same change to the hard amplitudes. A row $a$ on the transformed readings corresponds to $aM$ on the original six.

## From an angular chain to five columns

Let $z$ be the internal angular variable, $w=z(1-z)$ and $X_z=D_0(-xz,-x(1-z))$ the alternating scalar half-box in the manuscript normalization. Its reflection leaves it invariant. Use the five functions

$$
\begin{aligned}
 C_b&=\int_0^1\frac{X_z-X_b}{|z-b|}\,dz,\\
 M_j&=\int_0^{1/2}w^jX_z\,dz,\qquad
 W_j=\int_b^{1/2}w^jX_z\,dz,\quad j=0,1 .
\end{aligned}
$$

The subtraction at $b$ is part of the definition. The $M$ terms read half of an even full-angle moment, while the $W$ terms record a moving boundary. We order the columns as $C_b,M_0,M_1,W_0,W_1$.

**Physical separation input.** For each fixed $0<b<1/2$ the manuscript's §§746–747 and 996 separate these five readings modulo $\mathcal P$ on the actual chain. In the continued $q$ variable the double return at $16$ detects the marked third-kind contribution and the two compact moments. Exchanging the marked sheets at $4/u$ before a return at $16$ exposes the endpoint moments. The extra threshold at $b=1/4$ requires its own path check. We use this result as a hypothesis. Matrix rank would only be an upper bound without independence of the period classes.

Write $R'\equiv D(C_b,M_0,M_1,W_0,W_1)^t$ modulo $\mathcal P$. The first four rows from the polarized sewing are

$$
\begin{aligned}
 D_1&=(1,0,0,0,0),\\
 D_2&=(0,0,0,h(8x-x^2+2x^2u),2hx^2),\\
 D_3&=(1+xu/2,-x/(4u),x/(2u),\\
 &\hspace{42mm}h(x/2+x/(4u)),-hx/(2u)),\\
 D_4&=(0,x-4+2/u,xh^2/u,-h(x+2/u),-xh(1-2u)/u).
\end{aligned}
$$

For instance the two full moments in rows three and four give determinant $-x(x+4)(1-2u)/(4u^2)$. This already forces two independent measured directions as long as the full moments themselves are independent.

## Construct the opposite-helicity rows

For row five take $v=b$, for row six take $v=1-b$. The crossed half-box coefficient is $p(z)=2[-x(1-z)-2]$. Subtract the common marked contribution $p(v)C_b$ before folding the two halves. Define

$$
\begin{aligned}
 l(z)&=\frac{p(z)[(1-v)/(1-z)]^2-p(v)}{v-z},\\
 r(z)&=\frac{p(z)[(1-z)/(1-v)]^2-p(v)}{z-v},\\
 t_0(z)&=\frac{p(z)(1-v-z)^3}{(1-v)^2(1-z)^2}.
\end{aligned}
$$

The first two are difference quotients with removable poles at $v$. Set $\bar z=1-z$. The lower segment has weight $A=l(z)+r(\bar z)+t_0(z)$. The central segment has weight

$$
 B=\begin{cases}
 r(z)+r(\bar z)+t_0(z)+t_0(\bar z),&v=b,\\
 l(z)+l(\bar z),&v=1-b.
 \end{cases}
$$

To convert these into full and truncated moments, extend $A$ to the entire half interval and integrate $B-A$ on the truncated part. This operation accounts for the sign of the endpoint terms.

For each weight average its rational expression with the reflection. The odd part has a factor $1-2z$ and reduces to ordinary terms by the source's parameter integration with $dw=(1-2z)dz$. On the even part cancel the removable poles. Multiplication by $w^2$ gives a polynomial of degree at most three in $w$. This can be checked without factoring over an extension by taking the constant at $z=0$, subtracting it and dividing by $w$ four times.

In the order $w^{-2},w^{-1},1,w$ the two-coordinate images are

$$
 (x/3,x(x-16)/6),\qquad(0,-x),\qquad(1,0),\qquad(0,1).
$$

To verify the negative powers, take $\mathcal F=(1-4w)w(4+xw)$ and the exact differential operator $\mathcal D H=\mathcal F H'+\mathcal F'H/2$. It gives

$$
 \mathcal D(w^{-1})=-2w^{-1}-2xw,\quad
 \mathcal D(w^{-2})=-6w^{-2}-(x-16)w^{-1}+2x .
$$

Use the first to eliminate $w^{-1}$ in the second. The substitution is for the measured classes after the endpoint and inhomogeneous terms of the box equation have been restored as ordinary functions. The manuscript establishes that boundary condition separately. One cannot simply throw away a divergent endpoint of a rational weight.

If $L$ denotes this two-coordinate reduction of the even part, the entire row is $(p(v),L(A),L(B-A))$. This formula determines both remaining rows using only rational arithmetic.

## A minor valid on every non-right interior ray

Delete the second row and expand the resulting determinant along $D_1$. The remaining determinant uses rows three to six in the last four columns. Its coefficient of $x^2$ is

$$
 [x^2]\det D_{\widehat 2}=-\frac{64h}{3u^3}.
$$

One way to reproduce this coefficient is to multiply the four entries of each signed permutation, carrying the constant, linear and quadratic coefficients only. If a running product has coefficients $(a,b,c)$ and the next factor starts with $(p_0,p_1,p_2)$, update them to

$$
 (ap_0,\ ap_1+bp_0,\ ap_2+bp_1+cp_0).
$$

The companion script constructs both folded rows, checks the polynomial remainder in $w$, then performs this finite determinant calculation symbolically. Since $h\ne0$ and $u>0$ on the stated half interval, the determinant cannot be the zero energy function. Rank five follows without specializing a period value.

The transformed left kernel is a line generated by $\eta_i=(-1)^{i-1}\det D_{\widehat i}$. Appending any column of $D$ as a repeated column and expanding the zero determinant proves $\eta D=0$. At $b=1/4,x=1$ the signed minors normalized by component two are

$$
 \left(-\frac{2367055}{972928},1,-\frac{257}{2764},
 \frac{26651}{7601},-\frac{20925}{60808},-\frac{8675}{60808}\right).
$$

This is a check of the rational matrix. Using this numerical vector unchanged as energy varies would generally lose the cancellation.

## The uncut side of the argument

For the same external convention the source uses seven non-planar inputs. Let $I_1[n]$ denote the uncut seven-line finite term with central numerator $n$, and $I_6[w^j]$ the corresponding contraction of the beam-axis edge, including the contact terms from converting the momentum numerator. The five uncut representatives are

$$
 \mathbf G=\begin{pmatrix}
 8x I_1[1]\\-4 I_6[1]\\-4 I_6[w]\\
 -4q I_1[z-b]\\-4q I_1[(z-b)w]
 \end{pmatrix}.
$$

To see the change from numerator coordinates, a row $(c,A,B,C,D')$ reconstructs, modulo ordinary terms,

$$
 cI_1[1]+(A+C/2)I_6[1]+(B+D'/2)I_6[w]
 -\frac q2 I_1[(z-b)(C+D'w)] .
$$

For example choosing $A=-4,C=8$ and other entries zero removes the full constant moment and gives the fourth representative. Similarly $B=-4,D'=8$ gives the fifth. Thus the two central numerator zeros still allow moving endpoints to be measured.

The independent upper-bound input of §§1002–1004 is the identity

$$
 \mathbf H'=N_c D\mathbf G+\mathbf P,\qquad \mathbf P\in\mathcal P^6 .
$$

It includes seven numerator reductions, the finite contributions of all other labels, and the prescribed counterterms. The source inventory of those other labels is $76+30$ from PL1, $21+8$ from PL2, $9+15$ from NPL1 and five products of one-loop integrals, giving $164$. If a coefficient is $c(\epsilon)$ and the associated integral is $F(\epsilon)$, the finite product is $\sum_j c^{[j]}F^{[-j]}$. Apparent fifth-order poles in intermediate PL1 and PL2 weights must cancel after combination for the reported fourth-order bounds to be sufficient. This is a dependency on the source dictionary, not a consequence of the angular minor.

Given that identity, $aD=0$ produces the uncut ordinary expression $a\mathbf P$. Conversely any ordinary uncut expression has an ordinary discontinuity. The separation input then requires $aD=0$. Thus the equivalence between a zero row, an ordinary light cut and an ordinary uncut function uses both directions of the argument. At a regular physical angle where separate rational coefficients have spurious poles, combine first and take the regular limit of the common germ.

## The right angle and the meaning of a constant weight

At $b=1/2$ the moving interval has length zero, and the marked term reduces to the ordinary class by the reflection input of §991. The full-moment rows of $D_3,D_4$ become $(-x,2x)$ and $(x+4,0)$. Their determinant $-2x(x+4)$ is nonzero in the energy field. With the right-angle uncut reduction, the rank is two. The curve can remain smooth while the observed interval disappears.

Restoring the original eight slots, the kernel over $\mathbb C(x)$ has dimension three off the right angle and six at it. Off the right angle two generators are the Bose differences. The remaining cofactor direction is ordinary and need not be the zero amplitude.

For energy-independent weights the answer changes. Only original slot six contributes a quadratic coefficient to the marked residue, with coefficient $u(1-2u)\ne0$. A constant cancelling vector must therefore omit that slot. The five remaining representatives differ from the nonzero minor just computed by a constant invertible change. They admit no further constant dependence. Only the two Bose differences survive.

At the right angle put $A=a_2+a_3$, $B=a_4+a_5$, $S=a_7+a_8$ in the original basis. The two source equations are

$$
 12(A+B)+(x-4)S=0,\qquad
 3(x-4)A+6xB+(7x+48)S=0 .
$$

Comparing coefficients first gives $S=0$ and $A+B=0$, then $A=B=0$. Three pair differences and the free slots one and six span a five-dimensional constant kernel. This distinction between five constant directions and six energy-dependent ones is part of the physical statement.

## Sources and limits

- [Original tensor and integral dictionary](https://zenodo.org/records/15154847) and [the external-state convention](https://arxiv.org/abs/2502.03282v1). These identify the physical inputs.
- Yu Zhehao, *Physical periods of Feynman graphs*, §§746–747, 824–827, 990–996 and 1002–1004. The marked-chain independence, uncut dictionary and regularized boundary reductions are source results awaiting independent review.
- The accompanying symbolic calculation verifies the matrix reconstruction from the rational kernels, its leading minor and the right-angle determinant. It does not reproduce the full amplitude from the external tensor files or the monodromy calculation.

## Companion calculations and reading order

[Example checks](/checks/physical-periods.py) · [Angular matrix reconstruction](/checks/diphoton-rank.py)

The scripts use Python 3 with SymPy, NumPy and SciPy. They check selected identities and numerical examples. They do not reproduce all physical input reductions.

[Previous · From integral coefficients to diphoton amplitudes](/en/notes/amplitudes/)

[Next · Which angular weights leave only endpoints?](/en/notes/angular-weights/)
