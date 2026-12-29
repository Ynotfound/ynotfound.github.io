---
translationKey: massive-attachment
lang: en
englishOnly: true
title: "Moving one attachment can reverse the order of finite parts"
description: "Two six-loop graphs share a period. Changing the massive opening can reverse the finite-part comparison under the stated assumptions."
category: "GRAPH INTEGRALS"
tags: ["Finite parts", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/massive-attachment.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 2 pages in the PDF

**Abstract.** Two six-loop graphs have the same projective period and different complete finite terms. The location of one massive opening reverses their order as Euclidean momentum increases. The key datum is a loop fraction that remains after taking the finite part. Omitting it would remove the crossing.

## A pair determined by twelve edges

Start with the wheel on hub 0 and rim 1,2,3,4. Use 0 and 1 as external points. Replace either spoke 03 or rim edge 23 by the graph obtained from a tetrahedron by deleting one edge. With endpoints $i,j$ its five new edges are $i5,i6,j5,j6,56$. Each has mass 40. Each of the seven retained wheel edges has mass one. Fix the subtraction scale to one.

There are twelve edges on seven vertices, hence six loops. The primitive logarithmic convention is $I=P/(H\epsilon)+F(t)+O(\epsilon)$ in dimension $4-2\epsilon$ with unit edge powers and no symmetry factor. Both periods are $120\zeta(3)\zeta(5)$. Define the signed comparison $\Delta=(F_{03}-F_{23})/P$. The terminal assignment and order in the numerator fix the sign.

## Where positivity enters

The calculation writes $a=\alpha_{01}$, $x=\alpha_{03}$ and $y=\alpha_{23}$ in a central projective measure. A single swap of $x$ and $y$ does not have fixed sign in the tree polynomial comparison. The proof in T1635 also swaps a matched pair on the back of the network. The four resulting terms favor the larger length at position 23. In particular $D_C=\mathbb E\log(y/x)>0$.

This comparison turns the oriented logarithmic integral from $x$ to $y$ into a positive averaged measure after division by $D_C$. For the stated symmetry the other background mass terms can be grouped into $U$. Normalize the terminal resistance in each opening to one. Let $Z_L,Z_R$ denote the effective squared masses, $v=Z_R-m_0^2$ the change from the reference line and $d_R$ the added loops on the right. Decompose the true external resistance on the left as $\delta+\sigma$ with $\sigma$ the squared coupling to the interface flow.

## The crossing equation

At an intermediate length $z$ the reported law is

$$
q=\frac{U+vz}{a}
=u\left(\frac{Z_L+t\delta}{1-u}+t\sigma\right),
\quad 0<u<1,
$$

$$
\frac{\Delta(t)}{D_C}
=\mathbb E\left[\frac{vz}{U+vz}u\right]-\frac{d_R}{H}.
$$

At fixed positive input $q$ the right side of the first equation increases with $u$. Under the heavy-opening condition the minimum cut mass exceeds $m_0$, so $v>0$. The solved $u$ decreases as $t$ increases. The first contribution to the comparison then decreases to zero. The negative constant comes from the projective logarithm in the MS finite part.

For the explicit tetrahedral opening $d_R/H=2/6$. At zero momentum the criterion for a positive crossing reduces to comparing the expectation of $vz/(U+vz+aZ_L)$ with this fraction. A strict positive margin and the decreasing law yield uniqueness.

## What the finite bounds imply

T1643 gives $\Delta(0)>253/9000$, $\Delta(t)>379/27000$ through $t=1$ and $\Delta(t)<-242081/7776000$ from $t=2^{30}$ onward. The reported strict derivative places the unique simple crossing inside that bracket. This is an equality of two Euclidean curves. It is unrelated to a production threshold.

The source proposes $p+30$ bisections with $p+105$ absolute bits per graph for the six-loop isolation problem. This is a sufficient precision prescription. The isolation program still needs a reliable finite-part evaluator. For review, check the two swapped pairs, the normalization of the joint distribution and the lower sign margin before attempting a root search. The order law need not survive unequal background masses that break the pairing.
