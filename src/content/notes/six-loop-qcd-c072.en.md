---
translationKey: six-loop-qcd-c072
lang: en
englishOnly: true
title: Two local tests in an unresolved six-loop graph
description: The six-loop QCD graph C072 remains unresolved in the n_f³ sector. Two local tests constrain the subtraction but do not determine the full coefficient.
category: QCD
tags: ["Infrared subtraction", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/six-loop-qcd-c072.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 5 pages in the PDF

**Abstract.** The mixed fermion graph C072 remains unresolved in the six-loop QCD calculation of the $n_f^3$ sector. Neither local test determines the full coefficient of $n_f^3$ in the beta function. We distinguish a change of terminal on an already renormalized hard region from the simultaneous insertion of two local infrared operators. The former first contributes one order beyond the targeted coefficient in its specified normalization. The latter vanishes by an incompatible pair of Taylor budgets for every compatible marked ultraviolet contraction. Neither calculation closes the graph.

## The scope of the graph calculation

At the time of these tests the calculation comprised 66 covered rows, 11 established zeros and 17 rows without complete closure. This is a count of 94 entries in the working classification. No new physical row was marked complete in either calculation. A nonzero contribution of one region, or a zero for one product of local counterterms, is insufficient to change this count.

The external momentum is $q=tw$ with $w^2=1$. Project transversely to $w$ before extracting the quadratic coefficient in $t$ in general $D=4-2\epsilon$. The calculation maps the typed predecessor routing into gluon lines $L,Lq,K,Kq,V$ and fermion lines $R,S,Rq,P,U,Q$. The old gluon momenta $k,q-k,l,q-l,k-l$ map in that order to the five gluon labels. The six fermion labels correspond to $r,r-k,r-q,p,p-l,p-k$. The artificial mass sits on the first segment of $L$. Bridge allocations are transported by the one-based permutation $(t_3,t_4,t_1,t_2,t_5)$. A routing map preserves the data used for the transfer. It gives no equality of the transverse graph with a different graph such as C084.

The letter $K$ below denotes a soft chain, distinct from a pole extractor. The $K$ chain contains the gluon bridges $K,Kq$ and an external Yang–Mills vertex. The $R$ chain contains the fermion lines $R,Rq$ and their external vertex. The first calculation takes the $R$ chain soft and studies its Q3 hard quotient. The second asks about two complete soft chains together.

## The hard quotient with marked bubbles

Use $b=4/3$. Let the nonnegative five-vector $t$ now label bubble placement, with $m=|t|\le2$, and let $r\le t$ label the bubbles left bare. For the normalized bubble $\widehat B$ define

$$
 w(t,r)=\prod_i\binom{t_i}{r_i}
 (-b\widehat B/\epsilon)^{|r|}(b/\epsilon)^{m-|r|},
 \qquad A=r_3+r_4,\quad B=r_5 .
$$

For unit auxiliary mass the sharp and smooth radial factors are respectively

$$
 R_{j,c}=\frac{\exp(\gamma_E\epsilon)}{\Gamma(2-\epsilon)j\epsilon},
 \qquad R_{j,s}=R_{j,c}(1-j\epsilon)\Gamma(1-j\epsilon)\Gamma(1+j\epsilon).
$$

The smooth multiplier is $k^4/(1+k^2)^2$. With $x=k^2$ its radial integral reduces to $\int_0^\infty x^{1-j\epsilon}(1+x)^{-2}dx=\Gamma(2-j\epsilon)\Gamma(j\epsilon)$ on $0<\Re(j\epsilon)<2$. This yields the relative factor above after extracting $1/(j\epsilon)$. Distinct slopes $j$ must be preserved. For a scaleless power the two analytically continued endpoint integrals give opposite residues. Setting either one individually to zero would erase the local subtraction.

Split the marks into outer and inner bridges $t_e,t_i$. With $F_{AB},Y_{AB}$ the two stored open-index projections, $\Delta_{Q3}$ the local counterterm and $c_3$ the inner subtraction coefficient, the recursion is

$$
\begin{aligned}
 H_\rho(t)={}&\Delta_{Q3}(t)\\
 &+\sum_{r\le t} w(t,r)
 \left(F_{AB}R_{3+|r|,\rho}+\frac b\epsilon Y_{AB}R_{2+|r|,\rho}\right)\\
 &+\frac{D-1}{D}c_3(t_i)
 \sum_{r_e\le t_e}w(t_e,r_e)R_{1+|r_e|,\rho}.
\end{aligned}
$$

The nested vertex, internal and bubble counterterms are already grouped. An additional independent correction for the other hard region would double count this prescription. At most two marks give $1+5+15=21$ placements by weak composition. The record reports cancellation of the tested negative coefficients for each placement in both prescriptions. It extended the six rays of $F$ from order two to four and $Y$ from three to four. The reported tests include 28 boundary comparisons, agreement with 72 previous coordinates and modular convolution through orders $-5$ to $1$. These results rely on the earlier integral and convergence certificates.

## What the terminal can change

Sum only the 15 fixed double-bubble placements and write $H=H_0+\epsilon H_1+O(\epsilon^2)$. The archived sharp values are approximately $140.964534850434$ and $790.911397422083$. The smooth values are $-1300.215087513840$ and $11683.572144062522$. These are finite parts and first positive coefficients of different hard regions. In particular their large difference cannot be used as a numerical error estimate.

For an exact check the smooth first-order sum in the source is

$$
\begin{aligned}
 H_1={}&-\frac{94816699\pi^4}{583200}-\frac{16859\pi^6}{1512}
 -\frac{92657\pi^2\zeta(3)}{486}-\frac{192608\zeta(3)^2}{405}\\
 &+\frac{1251871\zeta(3)}{7290}+\frac{189506\zeta(5)}{405}
 +\frac{939599077}{524880}+\frac{24544\zeta(7)}9\\
 &+\frac{2080\pi^2\zeta(5)}3+\frac{44249771\pi^2}{34992}
 +\frac{94432\pi^4\zeta(3)}{675}.
\end{aligned}
$$

In this factorized product use $\mathrm{raw}=\epsilon^2 W/b^2$. The local terminal trace before transverse division is $4(D-1)/(3\epsilon)$ and the nonzero-momentum terminal adds the factor $\widehat B=1+5\epsilon/3+(28/9-\zeta_2/2)\epsilon^2+\cdots$. Thus

$$
 \mathrm{raw}_{\rm loc}=-\frac{4\epsilon}{3b^2}H,\qquad
 \delta\mathrm{raw}=-\frac{4\epsilon}{3b^2}(\widehat B-1)H .
$$

Since $H$ has no negative orders, the change has no first-order coefficient. Explicitly the local first and second coefficients are $-3H_0/4$ and $-3H_1/4$, and the change at second order is $-5H_0/4$. For the sharp prescription this gives $-105.72340114,-593.18354807,-176.20566856$. The smooth prescription gives $975.16131564,-8762.67910805,1625.26885939$. Only the first raw order corresponds to the simple pole of $W$ after restoring $b^2$. Replacing a terminal before preparing the hard region could multiply a negative order and invalidate this argument.

## A second question involving both soft scales

Contract the hard complement $P,Q,U,S,L,Lq,V$ at generic hard momentum. For the complete chains in the compatible set there is a single common articulation point and independent soft loop variables. Keep all tensor indices open. Let $n$ marked bubbles lie on $K$, of which $c$ are contracted and $m=n-c$ remain bare. For $P(v)=g-vv/v^2$ the exact projector identity is

$$
 (P/v^2)(v^2P)(P/v^2)=P/v^2 .
$$

A bare bubble carries its scalar scale shift and a contracted bubble its pole, but neither lowers the integer degree in four dimensions. Counting measures, internal fermions, gluons, the external linear vertex and the local bubble tensors gives

$$
\begin{aligned}
 \delta_K&=(4-2\epsilon)(1+m)-2m-2(n+2)+1+2c
          =1-2(1+m)\epsilon,\\
 \delta_R&=4-2\epsilon-2=2-2\epsilon .
\end{aligned}
$$

Distribute the two derivatives as $j_K+j_R+j_H=2$, all nonnegative. A Taylor monomial in the hard test function has independent degrees $u,v\ge0$ in the two soft variables. Local endpoint poles require both integer conditions

$$
 1-j_K+u=0,\qquad 2-j_R+v=0 .
$$

They imply $j_K\ge1$ and $j_R\ge2$. This exceeds the total budget. Hence the simultaneous local product vanishes as an open-index distribution in this configuration. A hard coefficient with its own Laurent poles cannot change a strictly zero product. The common-scale margin $1+2-2=1$ is consistent but by itself would not establish the separate-scale result. Neither isolated soft operator was proved zero.

## Counting compatible insertions

The recorded enumeration has 367 proper UV spinneys across the 15 placements. Of these 67 contract the marked mass segment, decomposing as 30, 15 and 22 in the three recorded classes. These were routing checks. The other 300 preserve the mass. Of the latter 120 are compatible with both complete chains. Each has $\binom{4}{2}=6$ quadratic Taylor allocations. This gives 720 instances of the same exclusion proof.

A broader support list contains 182 entries. It consists of the 120 complete cases, 54 cases with a hard primitive bubble that can be completed by UV contraction, and eight single-fermion tadpole cases lacking the complete gluon chain. The map from 54 entries to completed configurations does not settle arbitrary nested terms. Nor do the eight belong to the 720 tests. The vanishing concerns this product at all Laurent orders and leaves the previously conditional sum unchanged.

## What remains unresolved

Soft supports involving extra lines such as $Lq,V,S$, internal IR subforests and the consistent assembly when the artificial mass segment is contracted still require a graph-level tensor $R^*$ analysis. The source cites Herzog and Ruijl, JHEP 05 (2017) 037, §§5.1–5.3 and 7 for the local counterterm framework. No commutation of general tensor UV and IR operations was assumed. Neither the earlier terminal comparison nor this zero resolves the outstanding 17 rows.

## Verification status

The calculation uses earlier integral reductions and convergence estimates. Separate checks covered the hard-region coefficients and the combinatorics of the simultaneous insertion. A repeat of the first calculation did not complete the final comparison of all outputs. The second calculation reproduced the recorded local result within its stated scope. This edition has not independently regenerated the upstream integrals. A full graph subtraction and a Ward-identity check remain necessary before drawing a conclusion about the six-loop $n_f^3$ coefficient.
