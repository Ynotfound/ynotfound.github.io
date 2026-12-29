---
translationKey: projective-replacement
lang: en
englishOnly: true
title: "Closing a recursion across a seam"
description: "A logarithmic correction survives replacing a propagator in a divergent parent. The calculation tracks the projective normalization."
category: "GRAPH INTEGRALS"
tags: ["Projective measure", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/projective-replacement.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 6 pages in the PDF

**Abstract.** Replacing a propagator by a two-terminal graph raises a normalization question. Its convergent four-dimensional response is a mixture of propagators. For the complete finite part of a logarithmically divergent parent, an additive term survives. We derive the term from projective factorization, track the data passed through nested replacements and give separate checks for the mass average and logarithmic correction.

## Which graphs and which coefficient?

Take a connected scalar graph $G$ with $h\ge1$ loops, unit powers, positive masses and no symmetry factor. Two fixed vertices of the parent carry Euclidean momentum with square $t\ge0$. For every subset of edges write $\ell(S)$ for its cycle rank. Require

$$
|E|=2h,\qquad |S|>2\ell(S)
$$

for every nonempty proper subset $S$. The graph is logarithmically divergent overall and has no ultraviolet subdivergences. We work at $D=4-2\epsilon$ with measure

$$
e^{\gamma_E\epsilon}(\mu^2)^\epsilon
\,d^D k/\pi^{D/2}
$$

per loop. The desired $F_G$ is the coefficient of $\epsilon^0$ after subtracting the pole. We keep its entire momentum-independent constant.

For positive lengths $\alpha_e$, write $\Psi$ for the sum over spanning trees of the product of lengths outside the tree. Define $\Phi$ by the same rule using spanning two-forests separating the terminals. Set $M=\sum m_e^2\alpha_e$ and $R=\Phi/\Psi$. The latter is the effective resistance with edge resistances $\alpha_e$. All logarithms of mass parameters below use one common unit.

## The finite part before substitution

Write $\Omega$ for the positive projective integration element, represented on $\sum_e\alpha_e=1$ by eliminating one coordinate. Define

$$
P_G=\int\frac{\Omega}{\Psi^2},\qquad
d\pi_G=\frac{\Omega}{P_G\Psi^2}.
$$

For a common scale $\lambda$, the tree polynomial scales as $\lambda^h$, and $M+tR$ scales as $\lambda$. The radial integral has weight $\lambda^{h\epsilon-1}$ and gives $\Gamma(h\epsilon)(M+tR)^{-h\epsilon}$. The shape integrand contains $\Psi^{-2+\epsilon}$.

Expanding the exponential normalization against the gamma factor cancels the Euler constant. The pole coefficient is $P_G/h$. The finite term is

$$
\frac{F_G(t)}{P_G}=\log\mu^2+
\mathbb E_{\pi_G}\left[\frac{\log\Psi}{h}
-\log(M+tR)\right].
$$

The combination in brackets is invariant under common rescaling. We use convergence of the shape integrals with logarithmic insertions. In ordered length sectors the strict proper-subset inequalities give positive power margins for the shrinking prefixes, which absorb finite powers of logarithms. The projection onto the finite coefficient would need extra terms for subdivergent inputs.

## Opening one marked edge

Delete an edge $a$ joining distinct vertices of a graph satisfying the preceding hypotheses. Denote the remaining two-terminal graph by $H$ and use the ends of $a$ as terminals. Put $d=h-1$, so $|E(H)|=2d+1$. Tree expansion gives

$$
\Psi_G=\alpha_a\Psi_H+\Phi_H .
$$

At fixed shape of $H$, integration of $\alpha_a$ from zero to infinity in $1/\Psi_G^2$ gives $1/(\Psi_H\Phi_H)$. Thus the following is a probability measure,

$$
d\rho_H=\frac{\Omega_H}{P_G\Psi_H\Phi_H}.
$$

Normalize the shape by $\beta_e=\alpha_e/R_H$ so $R_H(\beta)=1$. Define $Z_H=\sum m_e^2\beta_e$ and $L_H=\mathbb E_{\rho_H}\log\Psi_H(\beta)$. The open integral in four dimensions has scale exponent one, hence

$$
\begin{aligned}
I_H(q^2)&=\int\frac{\Omega_H}{\Psi_H^2(M_H+q^2R_H)}\\
&=P_G\,\mathbb E_{\rho_H}(q^2+Z_H)^{-1}.
\end{aligned}
$$

This explains the effective random mass. It leaves the logarithmic datum $L_H$ invisible in the open response, which is why a separate finite-part computation matters.

## Why the graph class survives

Replace one parent edge by an open block, identifying just its terminals. Denote the new graph by $X$. Let $K$ be the selected edges inside the block and $T$ the selected edges on the parent side, with the replaced edge removed. Each side can be closed by restoring its own marked edge.

Define the margin $m(S)=|S|-2\ell(S)$. Within each open side every nonempty subset has positive margin. For a proper subset connecting the terminals, adding its closing edge creates one cycle, decreasing its margin by one. The enlarged subset is still proper in the closed graph, so the original margin was at least two. The entire open side has margin one.

A cycle using both sides adds one independent cycle precisely when each side connects the terminals. This follows by joining two terminal paths and reducing any other joining cycle modulo cycles internal to the two sides. In this case the combined margin is $m(K)+m(T)-2$. It is positive unless both sides are complete. If there is no joining cycle, the margins simply add.

It follows that the proper-subset condition persists. A replacement with $d$ open loops adds $d$ loops and $2d$ net edges. Repeating the argument gives $h_X=h+\sum_i d_i$ and the required overall equality.

## Factoring the projective measure

For each original edge $i$, let $H_i$ be its replacement, with loop count $d_i$, closed period $P_i$, and open data $Z_i,L_i$. An unchanged edge contributes $d_i=L_i=0$, $P_i=1$ and $Z_i=m_i^2$. Write $s_i=R_{H_i}$ and $\alpha^{(i)}=s_i\beta^{(i)}$.

A spanning tree restricted to each block gives either a tree or a separating two-forest. The blocks of the first type form a tree of the parent after contraction of their internal structure. Factoring out each tree polynomial leaves one factor $s_i$ for each block of the second type. Thus

$$
\Psi_X=\Psi_G(s)\prod_i s_i^{d_i}\Psi_{H_i}(\beta^{(i)}).
$$

Effective resistance composes as $R_X=R_G(s)$ because both external terminals remain on the parent. Also $M_X=\sum_i s_i Z_i$.

For an ordinary simplex shape $y$ inside one block use $\alpha=\lambda y$ and $s=\lambda R_H(y)$. Dividing $\lambda^{2d}\,d\lambda$ by the squared tree scaling leaves $ds/R_H(y)$. Together with $\Psi_H(y)^{-2}$ this gives the shape weight $1/(\Psi_H\Phi_H)$. Removing the common projective scale yields

$$
P_X=P_G\prod_i P_i,\quad
d\pi_X=d\pi_G(s)\prod_i d\rho_{H_i}.
$$

## The constant missed by averaging

Define the parent constants
$C_{G,i}=\mathbb E_{\pi_G}[(\log\Psi_G)/h-\log s_i]$.
Average the parent finite part over independent replacements $m_i^2=Z_i$ and compare it with the actual normalized finite part of $X$.

The mass and momentum logarithms agree by factorization. The remaining difference is

$$
\begin{aligned}
&\left(\frac1{h_X}-\frac1h\right)\mathbb E\log\Psi_G\\
&\quad+\frac1{h_X}\sum_i(d_i\mathbb E\log s_i+L_i).
\end{aligned}
$$

Using $h_X-h=\sum_i d_i$ gives the proposed formula T494,

$$
\frac{F_X}{P_X}
=\mathbb E\frac{F_G(t;Z)}{P_G}
+\frac{\sum_i(L_i-d_iC_{G,i})}{h_X}.
$$

The correction disappears from $F_X(t)-F_X(0)$. Agreement of momentum differences alone cannot check the constant. For unmodified edges every summand vanishes. The denominator is the loop count of the final graph.

For a one-loop parent of two parallel lines, choose shapes $x,1-x$. Then $\Psi_G=1$ and the shape is uniform, so each $C_{G,i}=\int_0^1-\log x\,dx=1$.

## Passing an open block up a tree

Keep a marked edge $a$ of the parent unchanged and finally open it. In the normalized open shape, the relative length $r$ of the closing edge has density $(1+r)^{-2}$ on the positive axis, independent of the remaining shape. This follows from the linear formula for $\Psi_G$ in the closing length.

The substitution $r\mapsto1/r$ gives $\mathbb E\log r=0$. Integrating $\log(1+r)/(1+r)^2$ gives one. In this gauge $\log\Psi_G=\log\Psi_{G-a}(\beta)+\log(1+r)$. Consequently

$$
\begin{aligned}
L_{G-a}&=h C_{G,a}-1,\\
\mathbb E\log\beta_i&=C_{G,a}-C_{G,i}.
\end{aligned}
$$

The same product rule now gives the output period $P_G\prod_{i\ne a}P_i$, loop count $h-1+\sum_{i\ne a}d_i$ and random mass $\sum_{i\ne a}\beta_i Z_i$. Taking logarithms in the tree factorization gives

$$
L_{\rm out}=h C_{G,a}-1+
\sum_{i\ne a}[L_i+d_i(C_{G,a}-C_{G,i})].
$$

All parent coefficients $\beta_i$ come from **one joint draw**. Sampling their marginal distributions independently would generally change the output law. Distinct child draws are independent of one another and of the parent shape.

## Two checks with different purposes

For the parallel-line parent take squared masses $1,4$ at $t=0$ and $\mu^2=1$. The finite part is

$$
-\int_0^1\log(1+3x)\,dx=1-\frac43\log4.
$$

The recorded computation bounds the negative integral by left and right rectangle sums. Their gap is $\log 4/N$ on $N$ equal intervals. This checks the mass dependence with trivial child blocks. No nonzero correction occurs here.

For a separate algebra test, use **synthetic** parent data $h=3$, $\mathbb E\log\Psi_G=6$, $\mathbb E\log s_i=1/2$ and one child with $d_i=2$, $L_i=4$. These are inputs to the formula, with no claim that they represent an actual graph. The raw difference is

$$
(1/5-1/3)6+(2/2+4)/5=1/5.
$$

The grouped expression gives $[4-2(2-1/2)]/5=1/5$ as well. Omitting the constant fails this test.

Neither check evaluates a nontrivial inserted multiloop graph. Such a case remains a priority for independent review.

## Evidence and limitations

**Scope.** The argument requires the primitive logarithmic margin, positive masses, two distinct seam vertices, unit powers and fixed external terminals on the parent. Changing their location can change the data that a block has to transmit. No statement about general numerator insertions or massless limits is implied.

**Outstanding checks.** Verify the logarithmic moment bounds in every ordered sector, the choice of projective gauge and the joint law for nested openings. Compare a nontrivial replacement against an independent calculation of the full finite part in the same subtraction convention. This comparison does not establish priority.

**Sources and context**

- Research manuscript §5.25, T486–494, especially the proof by spanning trees and separating forests. The present draft omits the later threshold, classification and complexity claims.
- O. Schnetz, *Quantum periods: A census of φ⁴-transcendentals*, arXiv:0801.2856, §2.5, for prior period product identities.
- F. Brown, *On the periods of some Feynman integrals*, arXiv:0910.0114, for parametric and graph-polynomial context.
