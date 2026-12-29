---
translationKey: relative-interface
lang: en
englishOnly: true
title: "When equal sunrise integrals fail a replacement test"
description: "A determinant in three tensor slots distinguishes equal physical readings under a specified relative-chain model."
category: "FEYNMAN PERIODS"
tags: ["Relative chains", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/relative-interface.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 5 pages in the PDF

**Abstract.** Two choices of three numerators on one nine-edge graph give the same ordered physical functions and the same one-block ordinary kernels. The distinction first appears on taking three copies. The example separates two operations on the relative integral, projection onto its physical chain and tensor product with the outside graph. We give a necessary and sufficient replacement test in the seven-coordinate model of the source draft, with explicit witnesses using at most two additional blocks. The linear algebra below assumes the stated analytic description of the relative chains.

## What an outside graph can ask

Fix a positive mass and three internally disjoint paths of three unit edges each. Join blocks at their terminals, without intermediate attachments along a path. The same external momentum flows through each block. Work at the complete bare coefficient of order zero in $D=4-2\epsilon$ on convergent terms. Use $v=-P^2/m^2>0$ on the Euclidean germ and scale the common mass to one. The coefficient field $K$ is $\mathbb C(v)$, extended when needed to the field of fractions $\mathbb B$ of ordinary iterated logarithmic integrals on algebraic covers, with algebraic prefactors and complex constants.

A table is a list in the ordered tensor product of the local scalar numerator spaces. We allow linear combinations with rational external coefficients, clearing a common denominator before realizing a polynomial numerator. For each table, $r_{\rm all}$ is the linear rank modulo ordinary readings on the specified full relative chain model, $r$ the corresponding rank on the physical chain, and $t$ the transcendence degree of the physical functions over $\mathbb B$. A kernel here is the space of input combinations which become ordinary. A *zero kernel* requires every reading to vanish.

The difference matters even in a one-dimensional example. A nonzero constant and zero both have ordinary rank zero. Multiplying them by the same nonordinary function gives different ranks. For relative chains even matching all physical constants cannot exclude this possibility on a hidden component.

## Three columns on the original graph

With $q_1+q_2+q_3=P$ write $D_i=1-q_i^2$ in Minkowski convention with the usual prescription. Let $I_{ijk}$ denote the insertion $D_1^{3-i}D_2^{3-j}D_3^{3-k}$ on the fixed graph. The same letter also denotes its linear image under integration. Use $\exp(\gamma_E\epsilon)d^Dq/(i\pi^{D/2})$ per loop. Define

$$
\begin{aligned}
 J&=I_{122}+I_{212}+I_{221}, &Y&=-I_{222},\\
 L_2&=2I_{222}-2(I_{322}+I_{232}+I_{223}),&
 p&=v(v+1)(v+9),\\
 C&=\big((v+1)(v+9)L_2+p'Y+(v+3)J\big)/6,\\
 R_1&=v(I_{122}-I_{212}), &R_2&=v(I_{212}-I_{221}),\\
 H_1&=2(v+1)^2(I_{322}-I_{232}),&
 H_2&=2(v+1)^2(I_{232}-I_{223}).
\end{aligned}
$$

No path has been removed. In particular $R_1$ vanishes physically by swapping the first two paths. On a relative chain with labelled boundary the same operation exchanges boundary data. This makes $R_1$ useful as a probe.

The analytic inputs from the source are the normalized physical values $C=1$ and $Y=J'(v)$, independence of the two active coordinates, and the seven-dimensional relative model described next. These include a choice of relative boundary and a differential equation. Path symmetry alone establishes none of the dimension or group assertions.

## A representation and its projection

Write $W=A\oplus Z$, where $A$ has ordered basis $C,J,Y$ and $Z$ has basis $H_1,H_2,R_1,R_2$. A local table on the input space $L$ gives $T=(\pi,\sigma):L\to W$. Its physical reading is $\pi_C+\pi_J J+\pi_Y J'$. For equal physical columns we take the same $\pi$.

In the model, $G={\rm SL}_2\ltimes\mathbb G_a^2$ acts by the standard plane action on $J,Y$ together with independent translations adding multiples of $C$ to either vector. It fixes $C$ and $Z$. The full-chain ordinary subspace is the invariant subspace for the diagonal action at the same scale, with the other scale groups acting as required. The translations are indispensable. A calculation with the linear subgroup alone would admit an extra alternating tensor already at degree two.

For a fixed physical map define

$$
 Z_0=\ker T,\qquad
 D(T)=\begin{cases}
 \ker\sigma&\text{if }\pi(\ker\sigma)=A,\\
 \bot&\text{otherwise}.
 \end{cases}
$$

Here $\bot$ is a single unavailable flag. When the full three-space is attainable without boundary components, the actual subspace of inputs attaining it must be supplied. Its dimension would lose the position of these lifts.

## Sufficiency of the two data

**Proposition.** With equal $\pi$, equality of $Z_0$ and $D(T)$ preserves the three ranks and both ordinary kernels in every allowed scalar tensor environment. Conversely, preservation of the truth of $r_{\rm all}=r=t$ for every single input with at most two extra same-scale blocks forces equality of these data.

For sufficiency put $P=T(L)$. The largest stable subspace contained in $P$ is

$$
 P_0=\begin{cases}
 P & A\subseteq P,\\
 P\cap(\mathbb B C+Z)& A\not\subseteq P.
 \end{cases}
$$

Indeed a stable subspace containing a vector with active component contains that component by subtracting its image under $-I$. The plane action then generates both active directions and translation adds $C$. If $A$ is present, $P=A\oplus(P\cap Z)$ is stable. This proves the formula without invoking complete reducibility.

Let an invariant tensor belong to $P\otimes V$ for an outside representation $V$. Contraction against all of $V^*$ has image in $P$ and the image is stable, since invariance transfers the group action to the dual variable. Thus the tensor lies in $P_0\otimes V$. This single observation reduces the comparison to the stable parts.

Equal true kernels induce an isomorphism $Tx\mapsto T'x$ respecting the physical projection. In the unavailable case it identifies both fixed subspaces by the equations $\pi_J=\pi_Y=0$. In the available case it is the identity on $A$ by equality of the pure lifts and identifies the remaining trivial spaces. In either case its restriction to the stable part intertwines the group actions. Tensoring with the identity therefore carries exactly the ordinary combinations to ordinary combinations in both directions. The physical map already preserves every physical product. This proves sufficiency for arbitrary sublists, including coupled linear combinations.

## Necessity and a determinant that detects the difference

If the true kernels differ, choose $N$ zero on just one side. The other reading is a nonzero vector in $Z$ because the physical maps agree. Testing $N\otimes J$ gives zero physically on both sides. Just one of the full readings is invariant.

Otherwise suppose the availability data differ. On an available side choose lifts $x_0,x_1,x_2$ mapping exactly to $C,J,Y$. On the other side at least one acquires a nonzero $Z$ component, since pure lifts together with the common zero kernel span the entire pure preimage. Use the ordered tensor determinant

$$
 \sum_{\tau\in S_3}\operatorname{sgn}(\tau)
 x_{\tau(0)}\otimes a_{\tau(1)}\otimes a_{\tau(2)},
 \qquad (a_0,a_1,a_2)=(C,J,Y).
$$

Only after expansion should one multiply physical readings. The physical image vanishes. The pure tensor is fixed since the affine matrices have determinant one. The difference on the second side is a nonzero element of $Z\otimes\bigwedge^2 A$ since the three cofactors are independent. The plane subgroup fixes only the line through $J\wedge Y$ in the exterior square. Translation of $J$ by $C$ adds $C\wedge Y$, excluding even that line. Hence the full reading changes from ordinary to nonordinary, giving the triples $(0,0,0)$ and $(1,0,0)$. This proves necessity.

## A sharp example and a check on counts

Use $\mathcal A=(C,J,Y)$ and $\mathcal B=(C+R_1,J,Y)$. With one extra block the only additional rotation invariant using both active planes is $J\otimes Y-Y\otimes J$. Translation changes it, and tensors with both factors fixed cannot compensate. Two extra blocks are required in this model. Adding the product of the first columns to the alternating test makes both physical values one while retaining the separation.

For one, two and three identical copies the physical nonconstant monomials in $J,J'$ have counts $2,5,9$, obtained by deleting the constant from all monomials of degree at most the number of copies. Their transcendence degree is two. For two copies only the product of first columns survives as a full invariant among nine ordered inputs. For three pure copies there is also the alternating invariant. To see the count, rotation invariants with two active factors have three possible placements. Translation forces their coefficients into the single alternating combination. Three active factors have no rotation invariant by $-I$. With the shifted first column the stable part is only the fixed line, so just one invariant survives. This gives full ranks $2,8,25$ and $2,8,26$ respectively. The calculation checks the source table without evaluating an elliptic integral numerically.

## Scope of the interface

A physical-only consumer can multiply the supplied functions directly. A consumer retaining the specified relative chains needs the extra data above. If the outside numerator contains uncontracted vector indices, first transmit the tensor components and carry out the Gaussian contractions. The scalar proposition starts after this step. Changing the allowed boundary, the mass action or the class of external probes changes its premises. The underlying relative reduction and analytic monodromy identification remain separate items for author review.
