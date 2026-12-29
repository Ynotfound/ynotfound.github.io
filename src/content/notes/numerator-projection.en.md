---
translationKey: numerator-projection
lang: en
englishOnly: true
title: "When a numerator disappears only after projection"
description: "Full tensor values and equivalence modulo an ordinary function field lead to different notions of a vanishing numerator."
category: "GRAPH INTEGRALS"
tags: ["Tensor numerators", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/numerator-projection.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 2 pages in the PDF

**Abstract.** A scalar coefficient can be nonzero after integration yet vanish in the quotient used to classify functions. This distinction changes the meaning of a nullspace calculation for tensor insertions. Three families show how the answer depends on physical ports, contact terms and the definition of the output class.

## Three separate linear spaces

Use the full uncut finite term after covariant local MS in $D=4-2\epsilon$. Contractions are performed before restricting free indices to four dimensions. Fix positive masses and subtraction scale, and work with a Euclidean germ at $t=p_E^2>0$. The source allows arbitrary complex constants, algebraic functions and iterated logarithmic integrals on finite algebraic covers in the ordinary field $\mathbb B$.

For numerator space $\mathcal N$ write $F$ for the finite-term map, $K=F^{-1}(\mathbb B)$ and $K^0=\ker F$. Use constant complex coefficients independent of $t$. The quotient rank is $\rho=\dim\mathcal N-\dim K$. A nonzero vacuum value belongs to $K$ regardless of its arithmetic nature. Its inclusion does not certify membership in a zeta-value algebra.

## Contact terms and ports

The tetrahedron example begins with 17 directions of which 16 survive modulo the ordinary field. Allowing two scalar products produces 66 columns. The source reports rank 46 and ordinary kernel dimension 20. A tree-side measurement sees only 38 dimensions. The other eight require the full contact contribution. Thus a null vector of the first measurement is a candidate for further reduction.

On a six-loop Petersen graph the input space has 435 quartic directions. For ports 0 and 5 the reported ordinary kernel has dimension 44. Of these, 42 are actual zero directions and the remaining image is spanned by $1,t$. Moving the second port to 2 changes the surviving ordinary image to a positive vacuum contribution from a two-edge path. The underlying graph alone does not encode the observable.

## A seven-loop test in a fixed convention

Use a seven-spoke wheel with hub 0. Orient the rim cyclically and the spokes outward. Write $D_e=q_e^2+m_e^2$ and multiply the unit-power integrand by $L=m_{01}^2/D_{01}^2$. Thus the total power of edge 01 is three. For $j=1,2,3$ pair $q_{12}$ with $q_{j+1,j+2}$ using the same projected tensor insertion each time, obtaining $X_j$.

For the Weyl-type convention take $R=(u\wedge p)\odot(v\wedge p)$ with the averaged symmetric product. Subtract one half of the metric wedge with its Ricci contraction and add one sixth of the metric curvature tensor times its scalar trace. The output shape is $T=g\wedge_K pp-(2/3)tG_0$, with $G_{0,abcd}=g_{ac}g_{bd}-g_{ad}g_{bc}$. The archive reports

$$
\begin{aligned}
F[L(2X_2-2X_3/3)]&=T\zeta(5),\\
F[L(8X_2/7+16X_3/21)]&=T\zeta(7),\\
F[L(8X_1+8X_2+4X_3)/21]&=T\zeta(9).
\end{aligned}
$$

All three outputs are ordinary for this function-space question and nonzero in the full tensor problem. Nothing in these identities proves rational independence of the three constants. The original proof package also treats a determinant convention with a different tensor normalization. It must be kept separate.

## Audit priorities

The $K_{3,7}$ example identifies the risk of relying on one cut signal. A two-edge path and a pair of repeated edges both give zero there, but the source finds a vacuum contribution for one and a detectable bubble in another opening for the other. For each proposed kernel record the exact insertion, orientation, dimension before contraction and remaining contact graphs. The present review checks dimensions and conventions against the manuscripts. The tensor reductions have not been replayed.
