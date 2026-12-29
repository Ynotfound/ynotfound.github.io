---
translationKey: six-loop-qed-pilot
lang: en
englishOnly: true
title: "A dressed self-energy test in six-loop QED"
description: "A six-word off-shell pilot gives a zero target coefficient and saves no integral slots. The full six-loop polarization remains outside its scope."
category: "QED"
tags: ["UV forests", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/six-loop-qed-pilot.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 4 pages in the PDF

**Abstract.** The pilot isolates six oriented assignments of two disjoint dressed self-energies in the off-shell transverse polarization. One photon carries one fermion bubble and the other carries two. We describe a reduction to shifted one-loop gamma products, derive the Laurent data required by the forest subtraction, and compare early with late combination of coefficients. The archived computation reports a zero coefficient of $\zeta(3)^2$ and no reduction in integral slots. This negative outcome limits both the arithmetic and performance conclusions.

## The experiment and its counting convention

Use massless QED in Landau gauge with $D=4-2\epsilon$. Fix the normalization in which the transverse one-loop bare polarization has residue $+4/3$. An entry below is the pole of the prepared polarization $R'\Pi_T$. Its contribution to the photon field counterterm has the opposite sign. Keep the external momentum off shell throughout the UV calculation. We restore the scale logarithm for the locality test.

Draw the fermion cycle with labelled external vertices $A,B$ and distinguish the two arcs. Put two disjoint electron self-energies on this cycle. The original loop contributes one loop, the self-energies two and their bubbles three, totalling six. There are four closed fermion loops. For serial placement there are two arcs and two orders of the distinguishable insertions, hence four words. Opposite arcs allow two allocations. Reversing an orientation or removing the external labels during this count can silently change the factor.

The relevant momentum-dependent subdivergences are the bubbles and their enclosing electron self-energies. The source treats the possible local four-photon subtractions with massless tadpole cographs as scaleless for this coefficient. This assumption belongs to the off-shell calculation. A global infrared rearrangement would need a fresh accounting of its induced soft counterterms.

## Reduction before expansion

At $p^2=1$ write $x=k^2$, $y=(p-k)^2$, $r=p\cdot k=(1+x-y)/2$ and $h=D/2$. The implemented numerator projections are

$$
 N_S=(3-D)(1-r)-2(r-x)r/x,\qquad
 N_P=\frac{2}{D-1}\big((3-D)(x+y-1)-(x-y)^2+1\big).
$$

Keeping $D$ here is necessary because an evanescent coefficient can multiply a pole. For $a=1+u\epsilon$, $b=1+v\epsilon$ define

$$
 G(a,b)=e^{\gamma_E\epsilon}
 \frac{\Gamma(a+b-h)\Gamma(h-a)\Gamma(h-b)}
 {\Gamma(a)\Gamma(b)\Gamma(2h-a-b)},\qquad J_{uv}=G(a,b).
$$

A monomial $x^iy^j$ shifts $(a,b)$ to $(a-i,b-j)$. With $(z)_n=\Gamma(z+n)/\Gamma(z)$ the exact ratio is

$$
 R_{ij}=\frac{(a+b-h)_{-i-j}(h-a)_i(h-b)_j
 (a-i)_i(b-j)_j}{(2h-a-b)_{i+j}} .
$$

For negative $n$ use reciprocal products. Summing the monomial coefficients times $R_{ij}$ defines $\mathcal R(N;u,v)$. In particular $R_{00}=1$, while $R_{10}=(h-a)(a-1)/((a+b-h-1)(2h-a-b))$. This supplies a simple sign check on the shift direction. The archived verifier records 30 direct gamma-function comparisons.

## Exact series and the forest recursion

Set $c=1+u+v$, $t=2+u+v$. Extract the rational prefactor $1/(c\epsilon(1-t\epsilon))$ from $J_{uv}$. The logarithm of the remaining regular unit has coefficient at $n\ge2$

$$
 L_n=\frac{\zeta(n)}{n}
 \big((-1)^n(c^n-u^n-v^n)+(1+u)^n+(1+v)^n-t^n\big).
$$

This follows from the Taylor series for $\log\Gamma(1+z)$ after cancellation of the Euler constant. Exponentiation can be done recursively by $E_0=1$ and $nE_n=\sum_{j=1}^n jL_jE_{n-j}$ with $L_1=0$. No transcendental values need to be rounded.

Write $B=2(D-2)J_{00}/(D-1)$, $b_{-1}=4/3$ and $T_j=\mathcal R(N_S;j,0)J_{j0}$. For an insertion with $n$ bubbles the archived recursion retains a map indexed by the remaining scale power. Its uncontracted entries are

$$
 F_n(j+1)=\binom nj(-1)^j B^j(b_{-1}/\epsilon)^{n-j}T_j,
 \qquad 0\le j\le n .
$$

The sign tracks the surviving bare bubbles. Counterterm bubbles supply the complementary pole powers. The entry at index zero is $-K\sum_{j=0}^nF_n(j+1)$ where $K$ selects negative orders. For example the two-bubble sum before the self-energy subtraction is $(b_{-1}/\epsilon)^2T_0-2B(b_{-1}/\epsilon)T_1+B^2T_2$. The factor two counts which bubble is removed. Subtracting the pole of only the last term would lose the proper mixed forests.

## Which outer integrals are read

For a pair $F_1(u)F_2(v)$, use index $(0,u+v)$ on the same arc and the sorted pair $(u,v)$ on opposite arcs. Collect equal pairs, multiply by $\mathcal R(N_P;u',v')$ for the *outer* pair and contract with $J_{u'v'}$. The simple pole of a term $A J$ is $\sum_k A_k J_{-1-k}$. Thus the input set can be predicted while the outer integrals are still symbolic.

The recorded pairs are $(0,0),(0,2),(0,3),(0,4),(0,5),(2,2),(2,3)$. Each needs the four orders $-1,0,1,2$. Both the cached separate route and the route combining the two weighted coefficient vectors before reduction require seven reductions and 28 pair-order entries. Equality of final residues alone would be a weak test. The archived comparison checks the coefficients at every relevant order before contraction. Its list of removed entries is empty.

The saved medians for the small coefficient operation were 0.695461 and 0.616583 milliseconds respectively. Traced Python peaks were 11,160 and 6,948 bytes. The protocol used 21 alternating timing samples and five allocation measurements per route. These numbers measure neither total resident memory nor the cost of a five-loop integration-by-parts reduction. The slot count is the stronger portable comparison.

## Pole reconstruction and arithmetic screening

The two recorded series, in descending pole order through the simple pole, are

$$
\begin{aligned}
 S&=\frac{208}{405\epsilon^4}-\frac{176}{135\epsilon^3}
 +\frac{1256}{3645\epsilon^2}
 +\frac{32\zeta(3)/27+5488/3645}{\epsilon},\\
 O&=\frac{208}{405\epsilon^4}-\frac{176}{135\epsilon^3}
 +\frac{2984}{3645\epsilon^2}
 +\frac{32\zeta(3)/27+1168/3645}{\epsilon}.
\end{aligned}
$$

As an independent recombination, $(4\cdot5488+2\cdot1168)/3645=8096/1215$ and $6\cdot32/27=64/9$. Thus the weighted simple pole is $8096/1215+64\zeta(3)/9$. The saved locality flag refers to cancellation of scale logarithms at all pole orders. The higher poles themselves need not vanish.

For a gamma product of the form $\epsilon^{-p}r(\epsilon)\exp(\sum_{n\ge2}c_n\zeta(n)\epsilon^n)$ with rational regular $r$, the coefficient of order $k$ has weight at most $p+k$. Each zeta factor consumes its weight in powers of the regulator. For products the bounds add, and sums or extracting a pole do not increase them. Provided $p$ is bounded termwise by the loop order, a six-loop simple pole has weight at most five. This excludes $\zeta(3)^2$. A representation containing spurious higher poles needs a separate analysis before applying this rule.

## Reproduction and scope

The archived package contains the calculation, a verifier, a JSON record and its README. A fresh run would first check the shift ratios, then the subtracted coefficients and locality at symbolic scale, and finally compare the two read sets before timing them. This edition uses the recorded output and a separate arithmetic recombination. The program was not rerun.

The pilot fails its proposed nonzero-channel criterion. The crossed-chord core described in the README still requires the transverse Taylor coefficient and full subtraction. No value for it follows from the six words. Comparison with arXiv 2611.15366v1 concerns the distinction between this off-shell subset and the global calculation. Neither gauge invariance of this subset nor a complete six-loop polarization is claimed.
